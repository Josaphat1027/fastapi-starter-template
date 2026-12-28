from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database.config import engine
from sqlalchemy import text
from app.registry.routes import router
from app.registry import models
from app.registry.exception import register_exception_handlers


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.connect() as connection:
        await connection.execute(text("SELECT 1"))

    yield
    await engine.dispose()


app = FastAPI(lifespan= lifespan)
register_exception_handlers(app)
app.include_router(router)

@app.get("/")
def health():
    return {"message": "hello world"}