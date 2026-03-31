from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "CodePathway"
    app_env: str = "development"
    app_secret_key: str = "change-me"
    app_jwt_secret: str = "change-me"

    database_url: str = "postgresql+asyncpg://codepathway:codepathway_dev@localhost:5432/codepathway"

    redis_url: str = "redis://localhost:6379/0"

    meilisearch_url: str = "http://localhost:7700"
    meilisearch_api_key: str = "codepathway_meili_dev_key"

    content_dir: str = "/app/content"
    max_upload_size_mb: int = 10

    # JWT
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30
    jwt_refresh_token_expire_days: int = 7

    # Gamification
    xp_lesson_complete: int = 10
    xp_quiz_pass: int = 20
    xp_sandbox_complete: int = 15
    xp_daily_bonus: int = 5
    xp_path_complete: int = 100
    streak_reset_hour: int = 0

    model_config = {"env_file": ".env", "extra": "ignore"}


@lru_cache
def get_settings() -> Settings:
    return Settings()
