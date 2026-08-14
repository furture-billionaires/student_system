"""老师业务层，对应 Java 版的 TeacherServiceImpl"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.common.exception import BizException
from app.models.teacher import Teacher
from app.schemas.teacher import TeacherOut, TeacherIn
from sqlalchemy import text


def list_teachers(db: Session) -> list[TeacherOut]:
    """查询全部老师，按 id 升序"""
    teachers = db.scalars(select(Teacher).order_by(Teacher.id)).all()
    return [TeacherOut(id=t.id, name=t.name, title=t.title, phone=t.phone) for t in teachers]


def save_teacher(db: Session, data:TeacherIn)->bool:
    """新增老师"""
    teacher = Teacher(
        name=data.name,
        title=data.title,
        phone=data.phone,
    )

    db.add(teacher)
    db.commit()
    return True


def remove_teacher(db: Session, teacher_id:int)->bool:
    """删除老师"""

    # 1. 先检查课程是否存在
    teacher = db.get(Teacher, teacher_id)

    if teacher is None:
        raise BizException(404, "老师不存在")

    # 2. 检查是否已经有学生选修这门课程
    result = db.execute(
        text("""
             SELECT COUNT(*)
             FROM course
             WHERE teacher_id = :teacher_id
             """),
        {"teacher_id": teacher_id}
    )

    count = result.scalar()

    if count and count > 0:
        raise BizException(
            400,
            "该老师已有课程关联，不能删除"
        )

    # 3. 没有人关联，才允许删除
    db.delete(teacher)
    db.commit()

    return True