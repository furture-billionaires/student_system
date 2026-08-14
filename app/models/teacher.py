from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Teacher(Base):
    """老师表 ORM 模型，对应 schema.sql 中的 teacher"""

    __tablename__ = "teacher"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    title: Mapped[str] = mapped_column(String(20), nullable=False)
    phone: Mapped[str] = mapped_column(String(20))
    create_time: Mapped[datetime | None] = mapped_column(DateTime, default=datetime.now)
