from pydantic_settings import BaseSettings
from typing import Literal
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings"""
    FAST_ENV: Literal['local', 'deploy'] = 'local'
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    def is_local(self):
        return self.FAST_ENV == 'local'

@lru_cache
def get_settings() -> Settings:
    return Settings()
