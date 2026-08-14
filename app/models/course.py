from decimal import Decimal

from sqlalchemy import BigInteger, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Course(Base):
    """课程表 ORM 模型"""

    __tablename__ = "course"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    credit: Mapped[Decimal] = mapped_column(
        Numeric(3, 1),
        nullable=False
    )

    teacher_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False
    )

