from pydantic_settings import BaseSettings
from typing import Optional
from functools import lru_cache


class Settings(BaseSettings):
    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = False
    log_level: str = "INFO"
    
    # Database Configuration
    database_url: str
    redis_url: str
    
    # LLM Services
    openai_api_key: str
    openai_model: str = "gpt-4"
    embedding_model: str = "text-embedding-ada-002"
    
    # Alternative LLM Services (Optional)
    anthropic_api_key: Optional[str] = None
    anthropic_model: Optional[str] = "claude-3-opus-20240229"
    
    # Vector Database
    chroma_host: str = "localhost"
    chroma_port: int = 8001
    chroma_persist_directory: str = "./data/chroma_db"
    
    # Security
    secret_key: str
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60
    
    # Rate Limiting
    rate_limit_per_minute: int = 60
    rate_limit_per_hour: int = 1000
    
    # Caching
    cache_ttl_seconds: int = 3600
    cache_enabled: bool = True
    
    # File Storage
    upload_dir: str = "./data/uploads"
    max_upload_size: int = 10485760  # 10MB
    
    # Monitoring
    prometheus_enabled: bool = True
    sentry_dsn: Optional[str] = None
    
    # External APIs (Optional)
    youtube_api_key: Optional[str] = None
    twitter_api_key: Optional[str] = None
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    return Settings()