from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime, timedelta
from typing import List

from app.schemas.prediction import (
    PredictionCreate, Prediction, PredictionResponse,
    PredictionBatchRequest, PredictionBatchResponse
)
from app.models.prediction import Prediction as PredictionModel
from app.models.model_config import ModelConfig
from app.api.auth import get_current_user
from app.schemas.user import User
from app.main import get_db
from app.services.prediction_service import PredictionService

router = APIRouter()
prediction_service = PredictionService()


@router.post("/", response_model=PredictionResponse)
async def create_prediction(
    prediction: PredictionCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """创建能耗预测"""
    # 获取当前活跃的模型
    result = await db.execute(
        select(ModelConfig).where(ModelConfig.is_active == 1)
    )
    model_config = result.scalars().first()
    
    if not model_config:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No active model found"
        )
    
    # 生成预测
    predicted_value, confidence = await prediction_service.predict(
        user_id=current_user.id,
        prediction_date=prediction.prediction_date,
        prediction_type=prediction.prediction_type
    )
    
    # 保存预测结果
    db_prediction = PredictionModel(
        user_id=current_user.id,
        model_id=model_config.id,
        prediction_date=prediction.prediction_date,
        predicted_value=predicted_value,
        confidence=confidence,
        prediction_type=prediction.prediction_type
    )
    db.add(db_prediction)
    await db.commit()
    await db.refresh(db_prediction)
    
    # 生成节能建议
    recommendation = prediction_service.get_energy_saving_tips(predicted_value)
    
    return PredictionResponse(
        prediction_date=prediction.prediction_date,
        predicted_value=predicted_value,
        confidence=confidence,
        recommendation=recommendation
    )


@router.post("/batch", response_model=PredictionBatchResponse)
async def batch_prediction(
    request: PredictionBatchRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """批量创建能耗预测"""
    # 获取当前活跃的模型
    result = await db.execute(
        select(ModelConfig).where(ModelConfig.is_active == 1)
    )
    model_config = result.scalars().first()
    
    if not model_config:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No active model found"
        )
    
    # 生成批量预测
    predictions = []
    total_consumption = 0
    
    current_date = request.start_date
    while current_date <= request.end_date:
        predicted_value, confidence = await prediction_service.predict(
            user_id=current_user.id,
            prediction_date=current_date,
            prediction_type=request.prediction_type
        )
        
        recommendation = prediction_service.get_energy_saving_tips(predicted_value)
        
        predictions.append(PredictionResponse(
            prediction_date=current_date,
            predicted_value=predicted_value,
            confidence=confidence,
            recommendation=recommendation
        ))
        
        total_consumption += predicted_value
        
        # 根据预测类型递增日期
        if request.prediction_type == "hour":
            current_date += timedelta(hours=1)
        elif request.prediction_type == "day":
            current_date += timedelta(days=1)
        elif request.prediction_type == "week":
            current_date += timedelta(weeks=1)
        elif request.prediction_type == "month":
            # 简化处理，每月按30天计算
            current_date += timedelta(days=30)
    
    return PredictionBatchResponse(
        predictions=predictions,
        total_predicted_consumption=total_consumption
    )


@router.get("/history", response_model=List[Prediction])
async def get_prediction_history(
    limit: int = 100,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """获取预测历史"""
    query = select(PredictionModel).where(
        PredictionModel.user_id == current_user.id
    ).order_by(
        PredictionModel.prediction_time.desc()
    ).limit(limit)
    
    result = await db.execute(query)
    predictions = result.scalars().all()
    return predictions
