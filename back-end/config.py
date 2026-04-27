"""
后端配置文件
读取环境变量配置
"""
import os
from dotenv import load_dotenv

# 加载.env文件
load_dotenv()

class Settings:
    """应用配置类"""
    
    # 数据库配置 - 使用SQLite（无需安装MySQL）
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./smart_home_v2.db")
    
    # 应用配置
    SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-here")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30

settings = Settings()