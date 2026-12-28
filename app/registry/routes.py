from fastapi import APIRouter
from app.module.authentication.routes import authentications


router = APIRouter()
router.include_router(authentications.router)