from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.domains.crawler.services import fetch_and_clean
from app.domains.processor.services import process_web_page
from app.domains.query.services import query_agent
import uuid

router = APIRouter()

class CrawlRequest(BaseModel):
    url: str

class QueryRequest(BaseModel):
    query: str

@router.post("/crawl")
async def crawl_url(request: CrawlRequest):
    try:
        web_page = await fetch_and_clean(request.url)
        return {"id": web_page.id, "message": "Crawled and saved to database"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/process/{page_id}")
async def process_page(page_id: uuid.UUID):
    try:
        await process_web_page(page_id)
        return {"message": "Processed and embedded"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/query")
async def run_query(request: QueryRequest):
    try:
        response = await query_agent(request.query)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
