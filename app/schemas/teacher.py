from pydantic import BaseModel, Field

class TeacherIn(BaseModel):
    """老师信息，对应创建接口 data 中的表单请求体数据"""

    name: str = Field(description="姓名")
    title: str = Field(description="职称")
    phone: str = Field(description="电话")

class TeacherOut(BaseModel):
    """老师信息，对应列表接口 data 中的单条数据"""

    id: int
    name: str = Field(description="姓名")
    title: str = Field(description="职称")
    phone: str = Field(description="电话")
