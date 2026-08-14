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


# =========================
# 查询所有课程
# GET /courses
# =========================
@router.get("")
def list_courses(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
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


# =========================
# 查询单个课程
# GET /courses/1
# =========================
@router.get("/{course_id}")
def get_course(
    course_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    course = course_service.get_course(db, course_id)

    return ok({
        "id": course.id,
        "name": course.name,
        "credit": course.credit,
        "teacher_id": course.teacher_id,
    })


# =========================
# 课程详情
# GET /courses/1/detail
# =========================
@router.get("/{course_id}/detail")
def get_course_detail(
    course_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    data = course_service.get_course_detail(
        db,
        course_id
    )

    return ok(data)


# =========================
# 课程统计
# GET /courses/1/statistics
# =========================
@router.get("/{course_id}/statistics")
def get_course_statistics(
    course_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    data = course_service.get_course_statistics(
        db,
        course_id
    )

    return ok(data)


# =========================
# 新增课程
# POST /courses
# =========================
@router.post("")
def create_course(
    body: CourseCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    course = course_service.create_course(db, body)

    return ok({
        "id": course.id,
        "name": course.name,
        "credit": course.credit,
        "teacher_id": course.teacher_id,
    })


# =========================
# 修改课程
# PUT /courses/1
# =========================
@router.put("/{course_id}")
def update_course(
    course_id: int,
    body: CourseUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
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


# =========================
# 删除课程
# DELETE /courses/1
# =========================
@router.delete("/{course_id}")
def delete_course(
    course_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    course_service.delete_course(db, course_id)

    return ok(None)