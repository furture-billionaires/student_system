from pydantic import BaseModel, Field


class LoginIn(BaseModel):
    """登录请求体，对应 Java 版 LoginDTO"""

    username: str = Field(..., min_length=1, description="登录账号")
    password: str = Field(..., min_length=1, description="密码")


class LoginOut(BaseModel):
    """登录响应 data 部分"""

    token: str
    id: int
    username: str
    avatar: str | None = None


class UserInfoOut(BaseModel):
    """GET /auth/me 响应 data 部分"""

    id: int
    username: str
    avatar: str | None = None
