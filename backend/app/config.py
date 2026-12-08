import os

class Settings:
    APP_NAME: str = "SentinelCore Threat Detection & Alert Platform"
    JWT_SECRET: str = os.getenv("JWT_SECRET", "dev-only-change-in-production-secret-key")
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 480
    POSTGRES_DSN: str = os.getenv(
        "POSTGRES_DSN", "postgresql://sentinel:sentinel_password@localhost:5432/sentinelcore"
    )
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    MONGO_DB: str = os.getenv("MONGO_DB", "sentinelcore")
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    RUST_BINARY_PATH: str = os.getenv(
        "RUST_BINARY_PATH", "../rust_engine/target/release/sentinel_rust_engine"
    )

settings = Settings()