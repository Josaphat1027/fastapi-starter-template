from sqlalchemy.ext.asyncio import AsyncSession
from app.module.authentication.schema.authentication import UserLogin
from app.core.config import settings
from app.module.users.exceptions import UserNotFoundException, InactiveUserException
from app.module.authentication.exceptions import UserSessionIntegrityException
from app.module.users.repositories import repositories_user
from app.core.token import create_access_token, create_refresh_token
from app.module.authentication.models.users_sessions import UserSession
from app.core.security import hash_refresh_token
from app.module.authentication.repositories import repositories_user_sessions
from sqlalchemy.exc import IntegrityError

async def login(data: UserLogin, db: AsyncSession) -> dict:
    user = await repositories_user.get_user_by_email(email= data.email, db=db)

    if not user:
        raise UserNotFoundException()

    if not user.is_active:
        raise InactiveUserException()

    access_token = create_access_token(user.id)
    id_refresh_token, refresh_token, expire_date_token = create_refresh_token(user.id)
    
    sessions = UserSession(
        user_id = user.id,
        refresh_token_jti = id_refresh_token,
        refresh_token_hash = hash_refresh_token(refresh_token),
        expires_at = expire_date_token

    )

    try:
         await repositories_user_sessions.create_session(sessions)
    except IntegrityError as exc:
        raise UserSessionIntegrityException() from exc


    token_response = {
        "access_token": access_token,
        "id_refresh_token": id_refresh_token,
        "refresh_token": refresh_token,
        "expire_date_token": expire_date_token
    }


    return token_response