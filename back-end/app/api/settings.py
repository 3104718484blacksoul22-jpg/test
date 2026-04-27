from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import Optional

from app.api.auth import get_current_user
from app.schemas.user import User
from app.config import settings

router = APIRouter()


class SystemSettings(BaseModel):
    """系统设置模型"""
    environment: str
    project_name: str
    api_v1_str: str
    log_level: str


@router.get("/system", response_model=SystemSettings)
async def get_system_settings(
    current_user: User = Depends(get_current_user)
):
    """获取系统设置"""
    return SystemSettings(
        environment=settings.ENVIRONMENT,
        project_name=settings.PROJECT_NAME,
        api_v1_str=settings.API_V1_STR,
        log_level=settings.LOG_LEVEL
    )


class DatabaseSettings(BaseModel):
    """数据库设置模型"""
    database_url: str
    db_host: str
    db_port: int
    db_name: str


@router.get("/database", response_model=DatabaseSettings)
async def get_database_settings(
    current_user: User = Depends(get_current_user)
):
    """获取数据库设置"""
    return DatabaseSettings(
        database_url=settings.DATABASE_URL,
        db_host=settings.DB_HOST,
        db_port=settings.DB_PORT,
        db_name=settings.DB_NAME
    )


class MLModelSettings(BaseModel):
    """机器学习模型设置模型"""
    model_dir: str
    model_name: str


@router.get("/ml", response_model=MLModelSettings)
async def get_ml_model_settings(
    current_user: User = Depends(get_current_user)
):
    """获取机器学习模型设置"""
    return MLModelSettings(
        model_dir=settings.MODEL_DIR,
        model_name=settings.MODEL_NAME
    )
