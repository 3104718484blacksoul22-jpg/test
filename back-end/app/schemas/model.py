from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict


class ModelConfigBase(BaseModel):
    """模型配置基础模型"""
    model_name: str
    model_type: str
    params: Dict


class ModelConfigCreate(ModelConfigBase):
    """模型配置创建模型"""
    pass


class ModelConfigUpdate(BaseModel):
    """模型配置更新模型"""
    model_name: Optional[str] = None
    model_type: Optional[str] = None
    params: Optional[Dict] = None
    is_active: Optional[int] = None


class ModelConfig(ModelConfigBase):
    """模型配置响应模型"""
    id: int
    created_at: datetime
    updated_at: datetime
    is_active: int
    
    class Config:
        from_attributes = True


class ModelTrainingRequest(BaseModel):
    """模型训练请求模型"""
    model_name: str
    model_type: str
    params: Dict
    training_data_path: str


class ModelTrainingResponse(BaseModel):
    """模型训练响应模型"""
    model_id: int
    model_name: str
    status: str
    message: str
