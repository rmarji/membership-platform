from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Membership Platform"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    DATABASE_URL: str = "sqlite:///./membership.db"

    SECRET_KEY: str = "change-me-in-production-use-secure-random-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    STRIPE_SECRET_KEY: str = "sk_test_dummy"
    STRIPE_PUBLISHABLE_KEY: str = "pk_test_dummy"
    STRIPE_WEBHOOK_SECRET: str = "whsec_dummy"

    STRIPE_PRICE_ID_BLUEPRINT: str = "price_blueprint_dummy"
    STRIPE_PRICE_ID_BUILDER: str = "price_builder_dummy"
    STRIPE_PRICE_ID_ARCHITECT: str = "price_architect_dummy"

    CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    FRONTEND_URL: str = "http://localhost:3000"

    class Config:
        env_file = ".env"


settings = Settings()
