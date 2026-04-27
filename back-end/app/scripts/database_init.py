import asyncio
from app.utils.database import init_db


async def main():
    """主函数"""
    print("Initializing database...")
    await init_db()
    print("Database initialized successfully!")


if __name__ == "__main__":
    asyncio.run(main())
