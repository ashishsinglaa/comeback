from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    
    database_url: str
    jwt_token_secret: str
    jwt_token_algo: str
    
@lru_cache
def get_settings() -> Settings:
    return Settings()