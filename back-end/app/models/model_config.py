from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.models.base import Base


class ModelConfig(Base):
    """模型配置模型"""
    __tablename__ = "model_config"
    
    id = Column(Integer, primary_key=True, index=True)
    model_name = Column(String(100), unique=True, nullable=False)
    model_type = Column(String(50), nullable=False)  # 模型类型：XGBoost, LightGBM, TensorFlow等
    params = Column(String(1000), nullable=False)  # 模型参数（JSON格式）
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    is_active = Column(Integer, default=1)  # 是否为当前活跃模型
