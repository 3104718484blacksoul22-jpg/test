from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
import os

from app.api.auth import get_current_user
from app.schemas.user import User
from app.config import settings

router = APIRouter()


class LogEntry(BaseModel):
    """日志条目模型"""
    timestamp: datetime
    level: str
    message: str


class LogQuery(BaseModel):
    """日志查询模型"""
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    level: Optional[str] = None
    limit: Optional[int] = 100


@router.get("/", response_model=List[LogEntry])
async def get_logs(
    level: Optional[str] = None,
    limit: int = 100,
    current_user: User = Depends(get_current_user)
):
    """获取日志"""
    log_file = settings.LOG_FILE
    
    if not os.path.exists(log_file):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Log file not found"
        )
    
    logs = []
    try:
        with open(log_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
            # 倒序读取日志，获取最新的记录
            for line in reversed(lines):
                if len(logs) >= limit:
                    break
                
                # 简单解析日志格式，实际应用中可能需要更复杂的解析
                # 假设日志格式为：2024-01-01 12:00:00,000 - INFO - message
                parts = line.strip().split(" - ")
                if len(parts) >= 3:
                    timestamp_str = parts[0]
                    log_level = parts[1]
                    message = " - ".join(parts[2:])
                    
                    # 过滤日志级别
                    if level and log_level != level:
                        continue
                    
                    try:
                        timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S,%f")
                        logs.append(LogEntry(
                            timestamp=timestamp,
                            level=log_level,
                            message=message
                        ))
                    except ValueError:
                        # 跳过格式不正确的日志行
                        continue
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error reading log file: {str(e)}"
        )
    
    return logs


@router.delete("/")
async def clear_logs(
    current_user: User = Depends(get_current_user)
):
    """清空日志"""
    log_file = settings.LOG_FILE
    
    if not os.path.exists(log_file):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Log file not found"
        )
    
    try:
        with open(log_file, "w", encoding="utf-8") as f:
            f.write("")
        return {"message": "Logs cleared successfully"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error clearing log file: {str(e)}"
        )
