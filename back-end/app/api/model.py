from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from app.schemas.model import (
    ModelConfigCreate, ModelConfig, ModelConfigUpdate,
    ModelTrainingRequest, ModelTrainingResponse
)
from app.models.model_config import ModelConfig as ModelConfigModel
from app.api.auth import get_current_user
from app.schemas.user import User
from app.main import get_db
from app.services.model_service import ModelService

router = APIRouter()
model_service = ModelService()


@router.post("/config", response_model=ModelConfig)
async def create_model_config(
    config: ModelConfigCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """创建模型配置"""
    # 检查模型名是否已存在
    result = await db.execute(
        select(ModelConfigModel).where(ModelConfigModel.model_name == config.model_name)
    )
    if result.scalars().first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Model name already exists"
        )
    
    # 创建模型配置
    db_config = ModelConfigModel(
        model_name=config.model_name,
        model_type=config.model_type,
        params=str(config.params)
    )
    db.add(db_config)
    await db.commit()
    await db.refresh(db_config)
    return db_config


@router.get("/config", response_model=List[ModelConfig])
async def get_model_configs(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """获取所有模型配置"""
    result = await db.execute(select(ModelConfigModel))
    configs = result.scalars().all()
    return configs


@router.put("/config/{config_id}", response_model=ModelConfig)
async def update_model_config(
    config_id: int,
    config: ModelConfigUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """更新模型配置"""
    result = await db.execute(
        select(ModelConfigModel).where(ModelConfigModel.id == config_id)
    )
    db_config = result.scalars().first()
    
    if not db_config:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Model config not found"
        )
    
    # 更新配置
    if config.model_name:
        db_config.model_name = config.model_name
    if config.model_type:
        db_config.model_type = config.model_type
    if config.params:
        db_config.params = str(config.params)
    if config.is_active is not None:
        # 如果设置为活跃，将其他模型设置为非活跃
        if config.is_active == 1:
            await db.execute(
                ModelConfigModel.__table__.update().values(is_active=0)
            )
        db_config.is_active = config.is_active
    
    await db.commit()
    await db.refresh(db_config)
    return db_config


@router.delete("/config/{config_id}")
async def delete_model_config(
    config_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """删除模型配置"""
    result = await db.execute(
        select(ModelConfigModel).where(ModelConfigModel.id == config_id)
    )
    db_config = result.scalars().first()
    
    if not db_config:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Model config not found"
        )
    
    await db.delete(db_config)
    await db.commit()
    return {"message": "Model config deleted successfully"}


@router.post("/train", response_model=ModelTrainingResponse)
async def train_model(
    request: ModelTrainingRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """训练模型"""
    try:
        # 执行模型训练
        model_id = await model_service.train_model(
            model_name=request.model_name,
            model_type=request.model_type,
            params=request.params,
            training_data_path=request.training_data_path
        )
        
        return ModelTrainingResponse(
            model_id=model_id,
            model_name=request.model_name,
            status="success",
            message="Model trained successfully"
        )
    except Exception as e:
        return ModelTrainingResponse(
            model_id=0,
            model_name=request.model_name,
            status="error",
            message=str(e)
        )
