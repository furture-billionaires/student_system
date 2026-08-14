from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.common.deps import get_current_user
from app.common.response import ok
from app.database import get_db
from app.schemas.course import CourseCreate, CourseUpdate
from app.services import course_service


router = APIRouter(
    prefix="/courses",
    tags=["课程"]
)


@router.get("")
def list_courses(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    """查詢所有課程"""

    courses = course_service.list_courses(db)

    data = [
        {
            "id": course.id,
            "name": course.name,
            "credit": course.credit,
            "teacher_id": course.teacher_id,
        }
        for course in courses
    ]

    return ok(data)


@router.get("/{course_id}")
def get_course(
    course_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    """查詢單一課程"""

    course = course_service.get_course(db, course_id)

    return ok({
        "id": course.id,
        "name": course.name,
        "credit": course.credit,
        "teacher_id": course.teacher_id,
    })


@router.post("")
def create_course(
    body: CourseCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    """新增課程"""

    course = course_service.create_course(db, body)

    return ok({
        "id": course.id,
        "name": course.name,
        "credit": course.credit,
        "teacher_id": course.teacher_id,
    })


@router.put("/{course_id}")
def update_course(
    course_id: int,
    body: CourseUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    """修改課程"""

    course = course_service.update_course(
        db,
        course_id,
        body
    )

    return ok({
        "id": course.id,
        "name": course.name,
        "credit": course.credit,
        "teacher_id": course.teacher_id,
    })


@router.delete("/{course_id}")
def delete_course(
    course_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    """刪除課程"""

    course_service.delete_course(db, course_id)

    return ok(None)