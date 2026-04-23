from typing import Annotated, List, TypedDict
from langgraph.graph import StateGraph, END
from app.infrastructure.google_gemma import get_chat_model, get_embedding
from app.dependencies.database import engine
from app.domains.crawler.models import DocumentChunk
from sqlmodel import Session, select
from pgvector.sqlalchemy import Vector
import sqlalchemy

class AgentState(TypedDict):
    query: str
    context: str
    response: str

def retrieve_node(state: AgentState):
    query_embedding = get_embedding(state["query"])
    
    with Session(engine) as session:
        # Vector similarity search
        # Using l2_distance or cosine_distance
        statement = select(DocumentChunk).order_by(
            DocumentChunk.embedding.l2_distance(query_embedding)
        ).limit(5)
        results = session.exec(statement).all()
        
        context = "\n\n".join([r.content for r in results])
        return {"context": context}

def synthesis_node(state: AgentState):
    model = get_chat_model()
    prompt = f"Context: {state['context']}\n\nQuestion: {state['query']}\n\nAnswer the question based only on the context provided."
    response = model.generate_content(prompt)
    return {"response": response.text}

def create_rag_graph():
    workflow = StateGraph(AgentState)
    
    workflow.add_node("retrieve", retrieve_node)
    workflow.add_node("synthesis", synthesis_node)
    
    workflow.set_entry_point("retrieve")
    workflow.add_edge("retrieve", "synthesis")
    workflow.add_edge("synthesis", END)
    
    return workflow.compile()

async def query_agent(query: str):
    graph = create_rag_graph()
    result = await graph.ainvoke({"query": query, "context": "", "response": ""})
    return result["response"]
