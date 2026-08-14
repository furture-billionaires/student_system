"""统一响应格式，对应 Java 版的 Result 工具类

所有接口返回：{"code": 200, "message": "success", "data": ...}
"""


def ok(data=None, message: str = "success") -> dict:
    return {"code": 200, "message": message, "data": data}


def error(code: int, message: str) -> dict:
    return {"code": code, "message": message, "data": None}
