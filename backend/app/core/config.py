from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str | None = None
    jwt_secret: str
    jwt_expire_minutes: int


    model_config = SettingsConfigDict(
        env_file=".env",  # Loaded relative to where you run uvicorn (backend/)
        env_file_encoding="utf-8",
        extra="ignore",
    )


# Single shared instance imported across the entire app
settings = Settings()