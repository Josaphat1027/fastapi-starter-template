from typing import Any
from app.core.exception import AppException


class InvalidPasswordException(AppException):
    def __init__(
        self,
        message: str = "Invalid password",
        *,
        code: str = "INVALID_PASSWORD",
        status_code: int = 401,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status_code,
            details=details,
        )


class InvalidTokenException(AppException):
    def __init__(
        self,
        message: str = "Invalid or expired token",
        *,
        code: str = "INVALID_TOKEN",
        status_code: int = 401,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status_code,
            details=details,
        )



class UserSessionIntegrityException(AppException):
    def __init__(
        self,
        message: str = "User session integrity constraint violated",
        *,
        code: str = "USER_SESSION_INTEGRITY_ERROR",
        status_code: int = 409,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status_code,
            details=details,
        )

class UnauthorizedException(AppException):
    def __init__(
        self,
        message: str = "Unauthorized",
        *,
        code: str = "UNAUTHORIZED",
        status_code: int =401,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message, code=code, status_code=status_code, details=details)



class ForbiddenException(AppException):
    def __init__(
        self,
        message: str = "Forbidden",
        *,
        code: str = "FORBIDDEN",
        status_code: int = 403,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status_code,
            details=details,
        )