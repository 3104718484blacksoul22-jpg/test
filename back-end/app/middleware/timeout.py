from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
import asyncio


class TimeoutMiddleware(BaseHTTPMiddleware):
    """超时中间件"""
    
    def __init__(self, app, timeout_seconds: int = 30):
        super().__init__(app)
        self.timeout_seconds = timeout_seconds
    
    async def dispatch(self, request: Request, call_next):
        """处理请求"""
        try:
            # 设置超时
            response = await asyncio.wait_for(
                call_next(request),
                timeout=self.timeout_seconds
            )
            return response
        except asyncio.TimeoutError:
            # 超时处理
            return Response(
                content="Request timed out",
                status_code=408
            )
