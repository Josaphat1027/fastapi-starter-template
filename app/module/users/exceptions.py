from typing import Any
from app.core.exception import AppException

class UserAlreadyExistsException(AppException):
    def __init__(
        self,
        message: str = "An account with this email already exists",
        *,
        code: str = "USER_ALREADY_EXISTS",
        status_code: int = 409,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status_code,
            details=details,
        )



class UserNotFoundException(AppException):
    def __init__(
        self,
        message: str = "User not found",
        *,
        code: str = "USER_NOT_FOUND",
        status_code: int = 404,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status_code,
            details=details,
        )


class InactiveUserException(AppException):
    def __init__(
        self,
        message: str = "User account is inactive",
        *,
        code: str = "USER_INACTIVE",
        status_code: int = 403,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status_code,
            details=details,
        )