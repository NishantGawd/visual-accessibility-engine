from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Visual Accessibility Engine API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Environment Variables (Loaded from Render or local .env)
    GEMINI_API_KEY: str
    GROQ_API_KEY: str
    
    DEFAULT_RENDER_DPI: int = 150
    MAX_FILE_SIZE_MB: int = 25

    # Configuration for loading .env file locally
    model_config = SettingsConfigDict(env_file=".env")

# Global settings instance
settings = Settings() # type: ignore