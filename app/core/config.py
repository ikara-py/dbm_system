
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    postgres_db: str
    postgres_user: str
    postgres_password: SecretStr

    # Gemini configuration
    gemini_api_key: SecretStr
    gemini_model: str = "gemini-2.5-flash"
    gemini_temperature: float = 0.3
    gemini_top_p: float = 0.8
    gemini_max_tokens: int = 1024
    
    model_config = SettingsConfigDict(env_file=".env",
                                      env_file_encoding="utf-8", )

    jwt_secret_key: SecretStr
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7

settings = Settings()
