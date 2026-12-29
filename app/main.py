from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database.config import engine
from sqlalchemy import text
from app.registry.routes import router
from app.registry import models
from app.registry.exception import register_exception_handlers
from app.core.logging import setup_logging
from app.core.middleware import execution_time_middleware

setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):

    yield
    await engine.dispose()


app = FastAPI(lifespan= lifespan)
app.middleware("http")(execution_time_middleware)
register_exception_handlers(app)
app.include_router(router)

@app.get("/")
def health():
    return {"message": "hello world"}