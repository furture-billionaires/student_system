from decimal import Decimal

from pydantic import BaseModel, Field


class CourseCreate(BaseModel):
    """新增課程"""

    name: str = Field(..., min_length=1, description="課程名稱")
    credit: Decimal = Field(..., gt=0, description="學分")
    teacher_id: int = Field(..., description="教師 ID")


class CourseUpdate(BaseModel):
    """修改課程"""

    name: str | None = Field(None, min_length=1, description="課程名稱")
    credit: Decimal | None = Field(None, gt=0, description="學分")
    teacher_id: int | None = Field(None, description="教師 ID")


class CourseOut(BaseModel):
    """課程資料"""

    id: int
    name: str
    credit: Decimal
    teacher_id: int