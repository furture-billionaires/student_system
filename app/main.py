"""FastAPI 应用入口

启动：uvicorn app.main:app --port 8080 --reload
文档：http://localhost:8080/docs
"""
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.common.exception import register_exception_handlers
from app.common.response import ok
from app.routers import auth,clazz

app = FastAPI(title="学生管理系统 - 登录流程 Demo")

# 1. 跨域：允许前端（Vite 默认 5173 端口）直接访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. 全局异常处理（BizException / 参数校验异常 → 统一响应）
register_exception_handlers(app)

# 3. 注册路由（后续每个模块一个 router，在这里追加 include_router 即可）
app.include_router(auth.router)
app.include_router(clazz.router)

# 4. 静态目录：头像等上传文件通过 /uploads/xxx 访问
os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


@app.get("/")
def health():
    """健康检查：浏览器访问 http://localhost:8080/ 验证服务已启动"""
    return ok("student server is running")
