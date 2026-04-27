from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


class PredictionBase(BaseModel):
    """预测基础模型"""
    prediction_date: datetime
    prediction_type: str


class PredictionCreate(PredictionBase):
    """预测创建模型"""
    pass


class Prediction(PredictionBase):
    """预测响应模型"""
    id: int
    user_id: int
    model_id: int
    prediction_time: datetime
    predicted_value: float
    actual_value: Optional[float] = None
    error: Optional[float] = None
    confidence: Optional[float] = None
    
    class Config:
        from_attributes = True


class PredictionResponse(BaseModel):
    """预测结果响应模型"""
    prediction_date: datetime
    predicted_value: float
    confidence: Optional[float] = None
    recommendation: Optional[str] = None


class PredictionBatchRequest(BaseModel):
    """批量预测请求模型"""
    start_date: datetime
    end_date: datetime
    prediction_type: str


class PredictionBatchResponse(BaseModel):
    """批量预测响应模型"""
    predictions: List[PredictionResponse]
    total_predicted_consumption: float
