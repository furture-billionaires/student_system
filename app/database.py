from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import settings

# 数据库引擎（连接池由 SQLAlchemy 自动管理）
engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)

# 会话工厂：每次请求创建一个 Session
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    """所有 ORM 模型的基类"""
    pass


def get_db():
    """FastAPI 依赖：每个请求注入一个数据库会话，用完自动关闭"""
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()
