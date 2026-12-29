from datetime import datetime , timezone
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import update, select
from app.module.authentication.models.users_sessions import UserSession


async def create_session(session : UserSession, db: AsyncSession) -> None:
    db.add(session)
    await db.commit()

async def revoke_session(user_id: UUID,token_id: UUID, db: AsyncSession) -> None:
    stmt = (
         update(UserSession)
         .where(UserSession.user_id == user_id,
                UserSession.refresh_token_jti == token_id,
                UserSession.revoked_at.is_(None))
         .values(revoked_at = datetime.now(timezone.utc))
    )

    await db.execute(stmt)
    await db.commit()

async def verify_session(user_id: UUID, token_id: UUID, db: AsyncSession) -> UserSession|None:
    stmt = (
        select(UserSession)
        .where(UserSession.user_id == user_id,
               UserSession.refresh_token_jti == token_id,
               UserSession.revoked_at.is_(None))
    )

    resultat = await db.execute(stmt)
    return resultat.scalar_one_or_none()
