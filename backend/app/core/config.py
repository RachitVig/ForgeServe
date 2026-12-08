
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "ForgeServe API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # Cloud model inference server
    INFERENCE_BASE_URL: str = ""
    INFERENCE_API_KEY: str = ""
    INFERENCE_MODEL: str = "forgeserve"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
