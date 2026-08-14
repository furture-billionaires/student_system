from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class SysUser(Base):
    """用户表 ORM 模型，对应 schema.sql 中的 sys_user"""

    __tablename__ = "sys_user"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    # 教学用明文密码，生产环境必须加密（如 bcrypt）
    password: Mapped[str] = mapped_column(String(100), nullable=False)
    real_name: Mapped[str | None] = mapped_column(String(50))
    avatar: Mapped[str | None] = mapped_column(String(500))
    role: Mapped[str] = mapped_column(String(20), default="TEACHER")
    status: Mapped[int] = mapped_column(Integer, default=1)  # 0禁用 1启用
    create_time: Mapped[datetime | None] = mapped_column(DateTime, default=datetime.now)
