from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Visual Accessibility Engine API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    DEFAULT_RENDER_DPI: int = 150
    MAX_FILE_SIZE_MB: int = 25

    class Config:
        env_file = ".env"

settings = Settings()