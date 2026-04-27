from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


class PowerConsumptionBase(BaseModel):
    """能耗数据基础模型"""
    power_value: float
    voltage: Optional[float] = None
    current: Optional[float] = None
    power_factor: Optional[float] = None
    device_type: Optional[str] = None
    room: Optional[str] = None


class PowerConsumptionCreate(PowerConsumptionBase):
    """能耗数据创建模型"""
    pass


class PowerConsumption(PowerConsumptionBase):
    """能耗数据响应模型"""
    id: int
    user_id: int
    timestamp: datetime
    
    class Config:
        from_attributes = True


class PowerConsumptionQuery(BaseModel):
    """能耗数据查询模型"""
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    device_type: Optional[str] = None
    room: Optional[str] = None
    limit: Optional[int] = 100


class DataStatistics(BaseModel):
    """数据统计模型"""
    total_consumption: float
    average_consumption: float
    max_consumption: float
    min_consumption: float
    consumption_trend: List[dict]
