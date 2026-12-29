from datetime import datetime, timedelta, timezone
from uuid import uuid4, UUID
import jwt
from jwt.exceptions import InvalidTokenError
from app.core.config import settings
from app.module.authentication.exceptions import InvalidTokenException, UnauthorizedException
from app.module.authentication.schema.authentication import TokenType
from app.module.authentication.repositories import repositories_user_sessions
from sqlalchemy.ext.asyncio import AsyncSession

def _create_token(user_id: UUID, token_type: TokenType, expires_delta: timedelta) -> str|tuple:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": str(user_id),
        "type": token_type,
        "jti": str(uuid4()),
        "iat": now,
        "exp": now + expires_delta,
    }
    if token_type == TokenType.ACCESS:
     return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    if token_type == TokenType.REFRESH:
     return payload["jti"], jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM), payload["exp"]


def create_access_token(user_id: UUID) -> str:
    return _create_token(
        user_id=user_id,
        token_type=TokenType.ACCESS,
        expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
    )


def create_refresh_token(user_id: UUID) -> tuple:
    return _create_token(
        user_id=user_id,
        token_type=TokenType.REFRESH,
        expires_delta=timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
    )
def decode_jwt(
    token: str,
    type: TokenType
) -> UUID:
    try:
        payload = jwt.decode(
            token,
            key=settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )
    except InvalidTokenError as exc:
        raise InvalidTokenException() from exc

    if payload["type"]!= type:
        raise InvalidTokenException(message="Invalid token type", code="INVALID_TOKEN_TYPE")
    
    if not( payload["sub"] or isinstance(payload["sub"], str)):
        raise InvalidTokenException(message="Invalid token sub", code="INVALID_TOKEN_SUB")
    user_id = UUID(payload["sub"])
    
    if type == TokenType.ACCESS:
      return user_id
    if not payload["jit"] :
        raise InvalidTokenException(message="Invalid token id", code="INVALID_TOKEN_ID")
    token_id = UUID(payload["jit"])
    return user_id, token_id
    

async def renew_access_token(refresh_token: str, db: AsyncSession) -> str:
    
    user_id, token_id = decode_jwt(refresh_token, TokenType.REFRESH )
    resultat = await repositories_user_sessions.verify_session(user_id,token_id, db)
    if resultat:
      return create_access_token(user_id)
    else:
       raise UnauthorizedException()