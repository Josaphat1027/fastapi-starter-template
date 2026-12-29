from sqlalchemy.ext.asyncio import AsyncSession
from app.module.authentication.schema.authentication import UserLogin
from app.core.config import settings
from app.module.users.exceptions import UserNotFoundException, InactiveUserException
from app.module.authentication.exceptions import UserSessionIntegrityException, UnauthorizedException
from app.module.users.repositories import repositories_user
from app.core.token import create_access_token, create_refresh_token, renew_access_token
from app.module.authentication.models.users_sessions import UserSession
from app.core.security import hash_refresh_token
from app.module.authentication.repositories import repositories_user_sessions
from sqlalchemy.exc import IntegrityError
from app.module.users.models.users import User
from app.core.token import decode_jwt
from app.module.authentication.schema.authentication import TokenType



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
         await repositories_user_sessions.create_session(sessions, db)
    except IntegrityError as exc:
        raise UserSessionIntegrityException() from exc


    token_response = {
        "access_token": access_token,
        "id_refresh_token": id_refresh_token,
        "refresh_token": refresh_token,
        "expire_date_token": expire_date_token
    }


    return token_response


async def logout(user: User, token: str, db: AsyncSession):
    user_id, token_id = decode_jwt(token,TokenType.REFRESH)

    await repositories_user_sessions.revoke_session(user_id, token_id, db)


    
async def renew_token(token: str, db: AsyncSession) -> str:
    if not token:
        raise UnauthorizedException()
    token = await renew_access_token(token,db)
    return token