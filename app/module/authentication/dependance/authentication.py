
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.dependance import get_db
from fastapi import Depends
from app.core.token import decode_jwt
from app.module.authentication.schema.authentication import TokenType
from app.module.users.repositories import repositories_user
from app.module.authentication.exceptions import UnauthorizedException

bearer_scheme = HTTPBearer(auto_error=False)

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme), db: AsyncSession = Depends(get_db)):
    if not credentials:
        raise UnauthorizedException()
    if credentials.scheme.lower() != "bearer":
        raise UnauthorizedException()
    if not credentials:
        raise UnauthorizedException()
    token = credentials.credentials
    if not token :
        raise UnauthorizedException()
    user_id = decode_jwt(token, TokenType.ACCESS)
    user = await repositories_user.get_user_by_id(user_id, db)
    if not user :
        raise UnauthorizedException()
    return user