from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func
from datetime import datetime, timedelta
from typing import List, Optional

from app.models.power_consumption import PowerConsumption as PowerConsumptionModel


class DataService:
    """数据服务类"""
    
    @staticmethod
    async def get_consumption_data(
        db: AsyncSession,
        user_id: int,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        device_type: Optional[str] = None,
        room: Optional[str] = None,
        limit: int = 100
    ):
        """获取能耗数据"""
        query = select(PowerConsumptionModel).where(
            PowerConsumptionModel.user_id == user_id
        )
        
        if start_time:
            query = query.where(PowerConsumptionModel.timestamp >= start_time)
        if end_time:
            query = query.where(PowerConsumptionModel.timestamp <= end_time)
        if device_type:
            query = query.where(PowerConsumptionModel.device_type == device_type)
        if room:
            query = query.where(PowerConsumptionModel.room == room)
        
        query = query.order_by(PowerConsumptionModel.timestamp.desc()).limit(limit)
        
        result = await db.execute(query)
        return result.scalars().all()
    
    @staticmethod
    async def get_consumption_statistics(
        db: AsyncSession,
        user_id: int,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None
    ):
        """获取能耗统计信息"""
        # 设置默认时间范围为过去7天
        if not start_time:
            start_time = datetime.utcnow() - timedelta(days=7)
        if not end_time:
            end_time = datetime.utcnow()
        
        # 查询总能耗、平均能耗、最大能耗、最小能耗
        result = await db.execute(
            select(
                func.sum(PowerConsumptionModel.power_value).label("total"),
                func.avg(PowerConsumptionModel.power_value).label("average"),
                func.max(PowerConsumptionModel.power_value).label("max"),
                func.min(PowerConsumptionModel.power_value).label("min")
            ).where(
                PowerConsumptionModel.user_id == user_id,
                PowerConsumptionModel.timestamp >= start_time,
                PowerConsumptionModel.timestamp <= end_time
            )
        )
        
        stats = result.first()
        
        # 查询能耗趋势（按天）
        trend_result = await db.execute(
            select(
                func.date(PowerConsumptionModel.timestamp).label("date"),
                func.sum(PowerConsumptionModel.power_value).label("daily_total")
            ).where(
                PowerConsumptionModel.user_id == user_id,
                PowerConsumptionModel.timestamp >= start_time,
                PowerConsumptionModel.timestamp <= end_time
            ).group_by(
                func.date(PowerConsumptionModel.timestamp)
            ).order_by(
                func.date(PowerConsumptionModel.timestamp)
            )
        )
        
        trend = [
            {"date": str(item.date), "consumption": item.daily_total}
            for item in trend_result.all()
        ]
        
        return {
            "total_consumption": stats.total or 0,
            "average_consumption": stats.average or 0,
            "max_consumption": stats.max or 0,
            "min_consumption": stats.min or 0,
            "consumption_trend": trend
        }
    
    @staticmethod
    async def create_consumption_data(
        db: AsyncSession,
        user_id: int,
        power_value: float,
        voltage: Optional[float] = None,
        current: Optional[float] = None,
        power_factor: Optional[float] = None,
        device_type: Optional[str] = None,
        room: Optional[str] = None
    ):
        """创建能耗数据"""
        db_data = PowerConsumptionModel(
            user_id=user_id,
            power_value=power_value,
            voltage=voltage,
            current=current,
            power_factor=power_factor,
            device_type=device_type,
            room=room
        )
        db.add(db_data)
        await db.commit()
        await db.refresh(db_data)
        return db_data
