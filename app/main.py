from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from app.core.database import DbSession


app = FastAPI(title="Service Desk API")

@app.get("/")
def root():
    return {"message" : "Api's UP"}

@app.get("/health")
def health():
    return {"message" : "API loaded"}

@app.get("/health/db")
def health_db(db: DbSession):
    try:
        db.execute(text("select 1"))
        return {
            "status" : "ok",
            "dabatase": "connected"
        }
    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="database unavailable"
        )