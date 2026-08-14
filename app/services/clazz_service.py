"""班级业务层，对应 Java 版的 ClazzServiceImpl"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.clazz import Clazz
from app.schemas.clazz import ClazzOut

def list_clazzs(db: Session) -> list[ClazzOut]:
    """查询全部班级，按 id 升序"""
    # 1. 从数据库查询获取 ORM 对象列表
    clazzs = db.scalars(select(Clazz).order_by(Clazz.id)).all()

    # 2. 借助 Pydantic 的 model_validate 自动做映射转换，避免手动拼装报错
    return [ClazzOut.model_validate(t) for t in clazzs]