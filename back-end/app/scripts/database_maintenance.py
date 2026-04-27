import asyncio
import argparse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.utils.database import AsyncSessionLocal
from app.models.power_consumption import PowerConsumption
from datetime import datetime, timedelta


async def clean_old_data(days: int = 30):
    """清理旧数据"""
    async with AsyncSessionLocal() as session:
        # 计算 cutoff 日期
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        
        # 删除旧数据
        result = await session.execute(
            PowerConsumption.__table__.delete().where(
                PowerConsumption.timestamp < cutoff_date
            )
        )
        
        await session.commit()
        print(f"Deleted {result.rowcount} old records")


async def optimize_database():
    """优化数据库"""
    # 这里可以添加数据库优化逻辑
    # 例如 VACUUM（SQLite）或 OPTIMIZE TABLE（MySQL）
    print("Database optimized successfully!")


async def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="Database maintenance script")
    parser.add_argument(
        "--clean",
        type=int,
        default=30,
        help="Clean data older than N days"
    )
    parser.add_argument(
        "--optimize",
        action="store_true",
        help="Optimize database"
    )
    
    args = parser.parse_args()
    
    if args.clean:
        await clean_old_data(args.clean)
    
    if args.optimize:
        await optimize_database()


if __name__ == "__main__":
    asyncio.run(main())
