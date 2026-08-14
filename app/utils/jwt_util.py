"""JWT 工具，对应 Java 版的 JwtUtil"""
from datetime import datetime, timedelta, timezone

import jwt

from app.common.exception import BizException
from app.config import settings

ALGORITHM = "HS256"


def create_token(user_id: int, username: str) -> str:
    """登录成功后签发 Token"""
    payload = {
        "uid": user_id,
        "username": username,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=settings.JWT_EXPIRE_MINUTES),
    }
    return jwt.encode(payload, settings.JWT_SECRET, algorithm=ALGORITHM)


def parse_token(token: str) -> dict:
    """解析 Token；过期或非法统一抛 401"""
    try:
        return jwt.decode(token, settings.JWT_SECRET, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise BizException(401, "登录已过期，请重新登录")
    except jwt.InvalidTokenError:
        raise BizException(401, "Token 无效，请重新登录")
