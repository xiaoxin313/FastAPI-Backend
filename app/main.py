from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
  database_url: str = "sqlite:///./test.db"
  debug: bool = True
  api_prefix: str = "/api"
  cors_origins: str = "http://localhost:3000,http://localhost:3001"
  model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

  class Config:
    env_file = ".env"

@lru_cache()
def get_settings():
  return Settings()