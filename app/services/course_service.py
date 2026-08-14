from sqlalchemy import select
from sqlalchemy.orm import Session

from app.common.exception import BizException
from app.models.course import Course
from app.schemas.course import CourseCreate, CourseUpdate


def list_courses(db: Session):
    """查詢所有課程"""
    return list(db.scalars(select(Course)).all())


def get_course(db: Session, course_id: int):
    """查詢單一課程"""

    course = db.get(Course, course_id)

    if course is None:
        raise BizException(404, "課程不存在")

    return course


def create_course(db: Session, data: CourseCreate):
    """新增課程"""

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
):
    """修改課程"""

    course = get_course(db, course_id)

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(course, key, value)

    db.commit()
    db.refresh(course)

    return course

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.common.exception import BizException
from app.models.course import Course


def delete_course(db: Session, course_id: int):
    """删除课程"""

    # 1. 先检查课程是否存在
    course = db.get(Course, course_id)

    if course is None:
        raise BizException(404, "课程不存在")

    # 2. 检查是否已经有学生选修这门课程
    result = db.execute(
        text("""
            SELECT COUNT(*)
            FROM student_course
            WHERE course_id = :course_id
        """),
        {"course_id": course_id}
    )

    count = result.scalar()

    if count and count > 0:
        raise BizException(
            400,
            "该课程已有学生选修，不能删除"
        )

    # 3. 没有人选修，才允许删除
    db.delete(course)
    db.commit()

    return True