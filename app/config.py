from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """全局配置：优先读环境变量，其次读 .env 文件"""

    # 数据库
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = "root"
    DB_NAME: str = "student_db"

    # JWT（密钥至少 32 个字符，务必在 .env 中改成自己的随机串）
    JWT_SECRET: str = "demo-secret-key-please-change-me-32chars"
    JWT_EXPIRE_MINUTES: int = 60 * 12  # 12 小时

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}?charset=utf8mb4"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
