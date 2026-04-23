from sqlmodel import SQLModel, Field, Column
from pgvector.sqlalchemy import Vector
from typing import Optional, List
from datetime import datetime
import uuid

class WebPage(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    url: str = Field(index=True, unique=True)
    html_content: Optional[str] = None
    markdown_content: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    processed: bool = Field(default=False)

class DocumentChunk(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    web_page_id: uuid.UUID = Field(foreign_key="webpage.id")
    content: str
    embedding: List[float] = Field(sa_column=Column(Vector(768))) # Assuming 768 for Gemma 4 embeddings
    metadata: Optional[str] = None # JSON string or specific fields
    created_at: datetime = Field(default_factory=datetime.utcnow)
