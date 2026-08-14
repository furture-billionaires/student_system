
"""老师路由，对应 Java 版的 TeacherController"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.common.response import ok
from app.database import get_db
from app.services import teacher_service

router = APIRouter(prefix="/teachers", tags=["老师"])


@router.get("")
def teacher_list(db: Session = Depends(get_db)):
    """查询老师列表"""
    data = teacher_service.list_teachers(db)
    return ok([t.model_dump() for t in data])