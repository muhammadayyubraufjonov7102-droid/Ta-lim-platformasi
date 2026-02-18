from pydantic_settings import BaseSettings




class Settings(BaseSettings):
    DB_URL: str = "postgresql+asyncpg://username:password@localhost:5432/erp"
    
    JWT_SECRET_KEY: str = "mysuppersecret"
    JWT_ALGO: str = "HS256"

    class Config:
        env_file = ".env" 
    
settings = Settings()