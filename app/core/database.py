from typing import Annotated, Iterator

from fastapi import Depends

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker, DeclarativeBase

from app.core.config import settings

engine = create_engine(
    settings.database_url,
    echo=settings.echo_sql,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,
)

class Base(DeclarativeBase):
    ...
    
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

def get_db() -> Iterator[Session]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
        
DbSession = Annotated[Session, Depends(get_db)]