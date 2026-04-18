from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    APP_NAME: str = "Ninx Hub"
    APP_VERSION: str = "0.1.0"
    API_PREFIX: str = "/api/v1"

    POSTGRES_DSN: str = "postgresql+psycopg2://ninx:ninx@postgres:5432/ninx"
    REDIS_URL: str = "redis://redis:6379/0"
    JWT_SECRET: str = "replace-in-prod"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRES_MINUTES: int = 60

    STORAGE_ENDPOINT: str = "http://minio:9000"
    STORAGE_ACCESS_KEY: str = "minio"
    STORAGE_SECRET_KEY: str = "miniopassword"
    STORAGE_BUCKET: str = "ninx"

    CORS_ORIGINS: list[str] = ["http://localhost:3000"]


settings = Settings()
