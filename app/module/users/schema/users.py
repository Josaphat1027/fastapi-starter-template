import re
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator
from app.module.authentication.exceptions import InvalidPasswordException
from datetime import datetime
from uuid import UUID

class UserCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    email: EmailStr
    password: str = Field(min_length= 8, max_length=128)

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.lower()

    @field_validator("password")
    @classmethod
    def validate_password_strength(cls, value: str) -> str:
        missing: list[str] = []

        if len(value) < 8:
            missing.append("min_length_8")
        if not re.search(r"[A-Z]", value):
            missing.append("uppercase")
        if not re.search(r"[a-z]", value):
            missing.append("lowercase")
        if not re.search(r"\d", value):
            missing.append("digit")
        if not re.search(r"[^\w\s]", value):
            missing.append("special_char")

        if missing:
            raise InvalidPasswordException(
                "Password does not meet security requirements",
                code="WEAK_PASSWORD",
                status_code=400,
                details={"missing": missing},
            )

        return value



class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    email: EmailStr
    is_active: bool
    created_at: datetime
    updated_at: datetime|None