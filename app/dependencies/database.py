from sqlmodel import create_engine, Session, SQLModel
from app.core.config import settings

engine = create_engine(settings.sqlalchemy_database_url)

def get_session():
    with Session(engine) as session:
        yield session

def init_db():
    with Session(engine) as session:
        session.execute(sqlalchemy.text("CREATE EXTENSION IF NOT EXISTS vector"))
        session.commit()
    SQLModel.metadata.create_all(engine)
