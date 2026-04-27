from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.models.base import Base


class PowerConsumption(Base):
    """能耗数据模型"""
    __tablename__ = "power_consumption"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    power_value = Column(Float, nullable=False)  # 能耗值（单位：kWh）
    voltage = Column(Float, nullable=True)  # 电压（单位：V）
    current = Column(Float, nullable=True)  # 电流（单位：A）
    power_factor = Column(Float, nullable=True)  # 功率因数
    device_type = Column(String(50), nullable=True)  # 设备类型
    room = Column(String(50), nullable=True)  # 房间
