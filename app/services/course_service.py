"""课程业务层，对应 Java 版的 CourseServiceImpl"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.common.exception import BizException
from app.models.course import Course
from app.schemas.course import CourseCreate, CourseUpdate


def list_courses(db: Session) -> list[Course]:
    """查询所有课程"""
    return list(db.scalars(select(Course)).all())


def get_course(db: Session, course_id: int) -> Course:
    """根据 ID 查询课程"""

    course = db.get(Course, course_id)

    if course is None:
        raise BizException(404, "课程不存在")

    return course


def create_course(db: Session, data: CourseCreate) -> Course:
    """创建课程"""

    course = Course(
        name=data.name,
        credit=data.credit,
        teacher_id=data.teacher_id,
    )

    db.add(course)
    db.commit()
    db.refresh(course)

    return course


def update_course(
    db: Session,
    course_id: int,
    data: CourseUpdate
) -> Course:
    """修改课程"""

    course = get_course(db, course_id)

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(course, key, value)

    db.commit()
    db.refresh(course)

    return course


def delete_course(db: Session, course_id: int) -> None:
    """删除课程"""

    course = get_course(db, course_id)

    db.delete(course)
    db.commit()