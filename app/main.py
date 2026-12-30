from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from app.database.config import engine
from app.registry.routes import router
from app.registry import models
from app.registry.exception import register_exception_handlers
from app.core.logging import setup_logging
from app.core.middleware import execution_time_middleware
from app.module.rbac.dependance import require_permission
setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):

    yield
    await engine.dispose()


app = FastAPI(lifespan= lifespan)
app.middleware("http")(execution_time_middleware)
register_exception_handlers(app)
app.include_router(router)



@app.get("/", status_code=200)
def health():
    return {"message": "hello world"}