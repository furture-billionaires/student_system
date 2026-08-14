from pydantic import BaseModel, Field, ConfigDict


class ClazzOut(BaseModel):
    """班级信息输出模型，用于返回给前端"""

    # 允许从 SQLAlchemy ORM 对象直接读取数据
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str = Field(description="班级名称")
    grade: str = Field(description="年级")

    # validation_alias: 告诉 Pydantic 去数据库对象中找 teacher_id 字段的值赋给 teacherId
    teacherId: int = Field(validation_alias="teacher_id", description="班主任ID")