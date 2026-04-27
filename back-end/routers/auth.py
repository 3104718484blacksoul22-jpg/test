"""
认证相关路由
包含用户注册、登录接口
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import or_
import bcrypt
import re
import secrets

from database import get_db
from models import User
from schemas import (
    UserRegisterRequest, UserRegisterResponse, 
    UserLoginRequest, UserLoginResponse,
    ErrorResponse
)

router = APIRouter(prefix="/api", tags=["认证"])


def hash_password(password: str) -> str:
    """使用bcrypt对密码进行哈希"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')


def verify_password(password: str, password_hash: str) -> bool:
    """验证密码"""
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))


def verify_password_strength(password: str) -> bool:
    """验证密码强度：至少8位，且包含字母和数字"""
    pattern = r'^(?=.*[a-zA-Z])(?=.*\d).{8,}$'
    return bool(re.match(pattern, password))


def is_email(text: str) -> bool:
    """检查是否为邮箱格式"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, text))


@router.post(
    "/register",
    response_model=UserRegisterResponse,
    responses={
        409: {"model": ErrorResponse, "description": "用户名或邮箱已存在"},
        422: {"model": ErrorResponse, "description": "请求参数验证失败"}
    }
)
def register(user_data: UserRegisterRequest, db: Session = Depends(get_db)):
    """
    用户注册接口
    
    - **username**: 用户名（3-20位）
    - **email**: 邮箱
    - **password**: 密码（至少8位，包含字母和数字）
    
    返回:
    - 注册成功: {"message": "注册成功"}
    - 用户名或邮箱已存在: 409 错误
    - 密码强度不足: 422 错误
    """
    
    # 防御性编程：后端再次校验密码强度
    if not verify_password_strength(user_data.password):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="密码强度不足（至少8位，且包含字母和数字）"
        )
    
    # 检查用户名是否已存在
    existing_user = db.query(User).filter(User.username == user_data.username).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="用户名已被注册"
        )
    
    # 检查邮箱是否已存在
    existing_email = db.query(User).filter(User.email == user_data.email).first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="邮箱已被注册"
        )
    
    # 创建新用户
    try:
        # 对密码进行哈希处理
        password_hash = hash_password(user_data.password)
        
        # 创建用户记录
        new_user = User(
            username=user_data.username,
            email=user_data.email,
            password_hash=password_hash
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        return UserRegisterResponse(message="注册成功")
        
    except IntegrityError:
        # 处理并发情况下的唯一约束冲突
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="用户名或邮箱已被注册"
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"注册失败：{str(e)}"
        )


@router.post(
    "/login",
    response_model=UserLoginResponse,
    responses={
        401: {"model": ErrorResponse, "description": "账号或密码错误"},
        422: {"model": ErrorResponse, "description": "请求参数验证失败"},
        500: {"model": ErrorResponse, "description": "服务器内部错误"}
    }
)
def login(user_data: UserLoginRequest, db: Session = Depends(get_db)):
    """
    用户登录接口 - 支持用户名或邮箱登录
    
    - **account**: 用户名或邮箱
    - **password**: 密码
    
    返回:
    - 登录成功: {"message": "登录成功", "token": "...", "user": {...}}
    - 账号或密码错误: 401 错误
    """
    
    try:
        # 根据输入判断是用户名还是邮箱
        if is_email(user_data.account):
            # 邮箱登录
            user = db.query(User).filter(User.email == user_data.account).first()
        else:
            # 用户名登录
            user = db.query(User).filter(User.username == user_data.account).first()
        
        # 验证用户存在且密码正确
        if not user or not verify_password(user_data.password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="账号或密码错误"
            )
        
        # 生成简单token（生产环境应使用JWT）
        token = secrets.token_urlsafe(32)
        
        return UserLoginResponse(
            message="登录成功",
            token=token,
            user={
                "id": user.id,
                "username": user.username,
                "email": user.email
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        print(f"登录错误: {str(e)}")
        print(traceback.format_exc())
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"服务器内部错误: {str(e)}"
        )
