"""认证路由，对应 Java 版的 UserController"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.common.deps import get_current_user
from app.common.response import ok
from app.database import get_db
from app.models.user import SysUser
from app.schemas.auth import LoginIn, UserInfoOut
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["认证"])


@router.post("/login")
def login(body: LoginIn, db: Session = Depends(get_db)):
    """登录：验证账号密码，返回 JWT Token"""
    data = auth_service.login(db, body.username, body.password)
    return ok(data.model_dump())


@router.get("/me")
def me(user: SysUser = Depends(get_current_user)):
    """获取当前登录用户信息（需携带 Token）"""
    data = UserInfoOut(id=user.id, username=user.username, avatar=user.avatar)
    return ok(data.model_dump())
