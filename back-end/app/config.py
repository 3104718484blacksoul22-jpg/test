from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置类"""
    # 环境配置
    ENVIRONMENT: str = "development"
    
    # API配置
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Smart Home Energy Prediction System"
    
    # 数据库配置
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = "root123"
    DB_NAME: str = "household_energy_consumption"
    
    # JWT配置
    SECRET_KEY: str = "your-secret-key-here"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # 日志配置
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"
    
    # ML模型配置
    MODEL_DIR: str = "models/"
    MODEL_NAME: str = "energy_prediction_model"
    
    @property
    def DATABASE_URL(self) -> str:
        """根据环境返回数据库URL"""
        if self.ENVIRONMENT == "production":
            # 生产环境使用MySQL
            return f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        else:
            # 开发环境使用SQLite
            return "sqlite:///./test.db"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
