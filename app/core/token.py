from datetime import datetime, timedelta, timezone
from uuid import uuid4, UUID
import jwt
from jwt.exceptions import InvalidTokenError
from app.core.config import settings
from app.module.authentication.exceptions import InvalidTokenException
from app.module.authentication.schema.authentication import TokenType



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
     return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    if token_type == TokenType.REFRESH:
     return payload["jti"], jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.JWT_ALGORITHM), payload["exp"]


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


def renew_access_token(refresh_token: str) -> str:
    try:
        payload = jwt.decode(
            refresh_token,
            settings.SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
        )
    except InvalidTokenError as exc:
        raise InvalidTokenException() from exc

    if payload.get("type") != TokenType.REFRESH:
        raise InvalidTokenException(message="Invalid token type", code="INVALID_TOKEN_TYPE")

    user_id = payload.get("sub")
    if not user_id:
        raise InvalidTokenException(message="Invalid user id", code="INVALID_USER_ID")

    return create_access_token(user_id)