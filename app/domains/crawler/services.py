import httpx
import trafilatura
from sqlmodel import Session, select
from app.domains.crawler.models import WebPage
from app.dependencies.database import engine

async def fetch_and_clean(url: str) -> WebPage:
    async with httpx.AsyncClient() as client:
        response = await client.get(url, follow_redirects=True)
        response.raise_for_status()
        html = response.text
    
    # Use trafilatura to extract and convert to markdown
    downloaded = html
    markdown = trafilatura.extract(downloaded, output_format="markdown")
    
    web_page = WebPage(
        url=url,
        html_content=html,
        markdown_content=markdown
    )
    
    with Session(engine) as session:
        # Check if exists
        statement = select(WebPage).where(WebPage.url == url)
        existing = session.exec(statement).first()
        if existing:
            existing.html_content = html
            existing.markdown_content = markdown
            existing.processed = False
            session.add(existing)
            session.commit()
            session.refresh(existing)
            return existing
        
        session.add(web_page)
        session.commit()
        session.refresh(web_page)
        return web_page
