"""
Pydantic 请求/响应模型
"""
from pydantic import BaseModel, Field, field_validator
import re


class UserRegisterRequest(BaseModel):
    """用户注册请求模型"""
    username: str = Field(..., min_length=3, max_length=20, description="用户名")
    email: str = Field(..., description="邮箱")
    password: str = Field(..., min_length=8, description="密码")
    
    @field_validator('password')
    @classmethod
    def validate_password_strength(cls, v: str) -> str:
        """验证密码强度：至少8位，且包含字母和数字"""
        pattern = r'^(?=.*[a-zA-Z])(?=.*\d).{8,}$'
        if not re.match(pattern, v):
            raise ValueError('密码强度不足（至少8位，且包含字母和数字）')
        return v


class UserRegisterResponse(BaseModel):
    """用户注册响应模型"""
    message: str = Field(..., description="响应消息")
    
    class Config:
        from_attributes = True


class UserLoginRequest(BaseModel):
    """用户登录请求模型 - 支持用户名或邮箱登录"""
    account: str = Field(..., min_length=3, max_length=100, description="用户名或邮箱")
    password: str = Field(..., min_length=8, description="密码")


class UserLoginResponse(BaseModel):
    """用户登录响应模型"""
    message: str = Field(..., description="响应消息")
    token: str = Field(..., description="访问令牌")
    user: dict = Field(..., description="用户信息")
    
    class Config:
        from_attributes = True


class ErrorResponse(BaseModel):
    """错误响应模型"""
    detail: str = Field(..., description="错误详情")