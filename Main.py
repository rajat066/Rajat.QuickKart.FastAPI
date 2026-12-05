from fastapi import FastAPI
from sqlalchemy import text
from Routers.user_router import router as user_router

from Database import engine

app = FastAPI(
    title="QuickKart FastAPI",
    description="Python implementation of QuickKart API",
    version="1.0.0"
)

#Register User Router
app.include_router(user_router)

@app.get("/")
def home():
    return {
        "message":"Welcome to QuickKart FastAPI"
    }

@app.get("/test-db")
def test_database():
    with engine.connect() as connection:
        result = connection.execute(
            text("select db_name()")
        )
        
        database_name = result.scalar()
        
    return {
        "status":"Connected",
        "database": database_name
    }