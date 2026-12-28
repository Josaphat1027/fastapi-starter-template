from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database.config import engine
from sqlalchemy import text
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.connect() as connection:
        await connection.execute(text("SELECT 1"))

    yield
    await engine.dispose()


app = FastAPI(lifespan= lifespan)


@app.get("/")
def health():
    return {"message": "hello world"}