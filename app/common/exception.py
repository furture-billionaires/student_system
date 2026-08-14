"""业务异常 + 全局异常处理器，对应 Java 版的 BusinessException / GlobalExceptionHandler"""
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.common.response import error


class BizException(Exception):
    """业务异常：Service 层抛出，由全局处理器统一转成 {code, message, data} 响应"""

    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(BizException)
    async def biz_exception_handler(request: Request, exc: BizException):
        # HTTP 状态码与业务 code 保持一致（400/401/404 等），前端拦截器按 code 判断
        status = exc.code if 100 <= exc.code < 600 else 200
        return JSONResponse(status_code=status, content=error(exc.code, exc.message))

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        # Pydantic 参数校验失败（缺字段、类型错误等）统一返回 400
        first = exc.errors()[0] if exc.errors() else {}
        field = ".".join(str(x) for x in first.get("loc", [])[1:])
        msg = f"参数校验失败: {field} {first.get('msg', '')}".strip()
        return JSONResponse(status_code=400, content=error(400, msg))
