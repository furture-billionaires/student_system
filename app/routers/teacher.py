
"""老师路由，对应 Java 版的 TeacherController"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.common.response import ok
from app.database import get_db
from app.schemas.teacher import TeacherIn
from app.services import teacher_service

router = APIRouter(prefix="/teachers", tags=["老师"])


@router.get("")
def teacher_list(db: Session = Depends(get_db)):
    """查询老师列表"""
    data = teacher_service.list_teachers(db)
    return ok([t.model_dump() for t in data])


@router.post("")
def create_teacher(
        body: TeacherIn,
        db: Session = Depends(get_db)
):
    """新增老师"""
    teacher_service.save_teacher(db, body)
    return ok("新增老师成功")


@router.delete("/{teacher_id}")
def delete_course(
        teacher_id: int,
        db: Session = Depends(get_db)
):
    """刪除老师"""

    teacher_service.remove_teacher(db, teacher_id)

    return ok(None)