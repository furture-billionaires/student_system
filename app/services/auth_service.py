"""认证业务层，对应 Java 版的 UserServiceImpl"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.common.exception import BizException
from app.models.user import SysUser
from app.schemas.auth import LoginOut
from app.utils import jwt_util


def login(db: Session, username: str, password: str) -> LoginOut:
    # 1. 按用户名查用户
    user = db.scalar(select(SysUser).where(SysUser.username == username))
    if user is None:
        raise BizException(400, "用户名或密码错误")

    # 2. 校验密码（教学用明文比对，生产环境用 bcrypt 校验哈希）
    if user.password != password:
        raise BizException(400, "用户名或密码错误")

    if user.status != 1:
        raise BizException(403, "账号已被禁用")

    # 3. 签发 JWT
    token = jwt_util.create_token(user.id, user.username)
    return LoginOut(token=token, id=user.id, username=user.username, avatar=user.avatar)
