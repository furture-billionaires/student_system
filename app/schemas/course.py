from decimal import Decimal

from pydantic import BaseModel, Field


class CourseCreate(BaseModel):
    """创建课程请求体"""

    name: str = Field(
        ...,
        min_length=1,
        description="课程名称"
    )

    credit: Decimal = Field(
        ...,
        gt=0,
        description="课程学分"
    )

    teacher_id: int = Field(
        ...,
        description="教师 ID"
    )


class CourseUpdate(BaseModel):
    """修改课程请求体"""

    name: str | None = Field(
        default=None,
        min_length=1,
        description="课程名称"
    )

    credit: Decimal | None = Field(
        default=None,
        gt=0,
        description="课程学分"
    )

    teacher_id: int | None = Field(
        default=None,
        description="教师 ID"
    )


class CourseOut(BaseModel):
    """课程响应"""

    id: int
    name: str
    credit: Decimal
    teacher_id: int