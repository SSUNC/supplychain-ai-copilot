from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "SupplyChain AI Copilot"
    app_version: str = "0.1.0"
    debug: bool = True
    api_prefix: str = "/api/v1"
    database_url: str


    class Config:
        env_file = ".env"


settings = Settings()