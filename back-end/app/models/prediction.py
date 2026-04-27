from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey, String
from sqlalchemy.sql import func
from app.models.base import Base


class Prediction(Base):
    """预测结果模型"""
    __tablename__ = "predictions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    model_id = Column(Integer, ForeignKey("model_config.id"), nullable=False)
    prediction_time = Column(DateTime(timezone=True), server_default=func.now())
    prediction_date = Column(DateTime(timezone=True), nullable=False)  # 预测的日期
    predicted_value = Column(Float, nullable=False)  # 预测的能耗值
    actual_value = Column(Float, nullable=True)  # 实际的能耗值
    error = Column(Float, nullable=True)  # 预测误差
    confidence = Column(Float, nullable=True)  # 预测置信度
    prediction_type = Column(String(50), nullable=False)  # 预测类型：小时、天、周、月
