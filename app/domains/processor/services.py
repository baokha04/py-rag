from sqlmodel import Session, select
from app.dependencies.database import engine
from app.domains.crawler.models import WebPage, DocumentChunk
from app.infrastructure.google_gemma import get_embedding
import uuid

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200):
    chunks = []
    for i in range(0, len(text), chunk_size - overlap):
        chunks.append(text[i:i + chunk_size])
    return chunks

async def process_web_page(web_page_id: uuid.UUID):
    with Session(engine) as session:
        web_page = session.get(WebPage, web_page_id)
        if not web_page or not web_page.markdown_content:
            return
        
        chunks = chunk_text(web_page.markdown_content)
        
        for chunk_content in chunks:
            embedding = get_embedding(chunk_content)
            doc_chunk = DocumentChunk(
                web_page_id=web_page.id,
                content=chunk_content,
                embedding=embedding
            )
            session.add(doc_chunk)
        
        web_page.processed = True
        session.add(web_page)
        session.commit()
