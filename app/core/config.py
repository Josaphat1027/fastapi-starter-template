from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    REFRESH_TOKEN_EXPIRE_DAYS: int
    SECRET_KEY : str


    model_config = SettingsConfigDict(
        env_file= ".env",
        env_file_encoding="utf-8",
        extra= "ignore"
    )


@lru_cache
def get_settings() -> Settings:
        return Settings()

settings = get_settings()