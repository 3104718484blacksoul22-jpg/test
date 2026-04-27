from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from app.config import settings
from app.api import auth, data, prediction, model, settings as api_settings, logs
from app.models.base import Base


# 数据库配置
engine = create_async_engine(
    settings.DATABASE_URL.replace("sqlite://", "sqlite+aiosqlite://"),
    echo=False
)
AsyncSessionLocal = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)


async def get_db():
    """获取数据库会话"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时创建数据库表
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # 关闭时清理资源
    await engine.dispose()


# 创建FastAPI应用实例
app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="智能家居能耗预测系统",
    lifespan=lifespan
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应该设置具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["认证"])
app.include_router(data.router, prefix=f"{settings.API_V1_STR}/data", tags=["数据管理"])
app.include_router(prediction.router, prefix=f"{settings.API_V1_STR}/prediction", tags=["能耗预测"])
app.include_router(model.router, prefix=f"{settings.API_V1_STR}/model", tags=["模型管理"])
app.include_router(api_settings.router, prefix=f"{settings.API_V1_STR}/settings", tags=["系统设置"])
app.include_router(logs.router, prefix=f"{settings.API_V1_STR}/logs", tags=["日志管理"])


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "Welcome to Smart Home Energy Prediction System",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}
