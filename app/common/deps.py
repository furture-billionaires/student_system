"""FastAPI 依赖：JWT 鉴权，对应 Java 版的 LoginInterceptor

用法：在需要登录的接口参数里加  user: SysUser = Depends(get_current_user)
"""
from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.common.exception import BizException
from app.database import get_db
from app.models.user import SysUser
from app.utils import jwt_util

# 从请求头 Authorization: Bearer <token> 中取 token
security = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
    db: Session = Depends(get_db),
) -> SysUser:
    if credentials is None:
        raise BizException(401, "未登录，请先登录")

    payload = jwt_util.parse_token(credentials.credentials)

    user = db.get(SysUser, payload["uid"])
    if user is None or user.status != 1:
        raise BizException(401, "用户不存在或已禁用")
    return user
