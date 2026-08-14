"""老师业务层，对应 Java 版的 TeacherServiceImpl"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.teacher import Teacher
from app.schemas.teacher import TeacherOut, TeacherIn


def list_teachers(db: Session) -> list[TeacherOut]:
    """查询全部老师，按 id 升序"""
    teachers = db.scalars(select(Teacher).order_by(Teacher.id)).all()
    return [TeacherOut(id=t.id, name=t.name, title=t.title, phone=t.phone) for t in teachers]


def save_teacher(db: Session, data:TeacherIn):
    """新增老师"""
    teacher = Teacher(
        name=data.name,
        title=data.title,
        phone=data.phone,
    )

    db.add(teacher)
    db.commit()