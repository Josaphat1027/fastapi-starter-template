from enum import StrEnum
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

class TokenType(StrEnum):
    ACCESS = "access"
    REFRESH = "refresh"

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class DefaultRole(StrEnum):
    ROLE = "user"
class UserLogin(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.lower()