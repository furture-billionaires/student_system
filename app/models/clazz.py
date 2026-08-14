from datetime import datetime
from sqlalchemy import BigInteger, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base

class Clazz(Base):
    """班级表 ORM 模型，对应数据库中的 Clazz 表"""
    __tablename__ = "clazz"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    grade: Mapped[str] = mapped_column(String(20), nullable=False)
    teacher_id: Mapped[int] = mapped_column(BigInteger)
    create_time: Mapped[datetime | None] = mapped_column(DateTime, default=datetime.now)