from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    mistral_api_key: str
    mistral_model: str = "mistral-nemotron"

    mock_api_url: str = "http://mock-api:8001"

    class Config:
        env_file = ".env"


settings = Settings()