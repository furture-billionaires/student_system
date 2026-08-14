"""班级路由，对应 Java 版的 ClazzController"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.common.response import ok
from app.database import get_db
from app.services import clazz_service

# 前缀是 /clazzs，前端请求路径为 http://localhost:8080/clazzs
router = APIRouter(prefix="/clazzs", tags=["班级"])


@router.get("")
def clazz_list(db: Session = Depends(get_db)):
    """查询班级列表接口"""
    # data 的类型已经是 list[ClazzOut] 了
    data = clazz_service.list_clazzs(db)

    # 调用 model_dump() 转换为字典返回，此时 teacherId 会自动转为前端需要的驼峰格式
    return ok([t.model_dump() for t in data])