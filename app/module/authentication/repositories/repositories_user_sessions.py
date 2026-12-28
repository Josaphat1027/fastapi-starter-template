from datetime import datetime
from uuid import UUID
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from app.module.authentication.models.users_sessions import UserSession


async def create_session(session : UserSession, db: AsyncSession) -> None:
    db.add(session)
    await db.commit()
   