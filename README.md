# 登录流程 Demo（FastAPI 最小骨架）

> 📌 这是学员 A 的 **A2（骨架）+ A4（JWT）+ A5（登录）** 三个任务的参考实现，是整个项目的"地基"。
> 学生/班级/课程/AI 等模块都在这个骨架上按同样的分层方式追加，**不要另起结构**。

## 已实现接口

| 方法 | 路径 | 说明 | 需要 Token |
|---|---|---|---|
| GET | `/` | 健康检查 | 否 |
| POST | `/auth/login` | 登录，返回 JWT | 否 |
| GET | `/auth/me` | 获取当前登录用户 | ✅ |

## 目录结构与分层

```
login-demo/
├── app/
│   ├── main.py              # 入口：CORS、异常处理、注册路由、静态目录
│   ├── config.py            # 配置：读 .env（数据库、JWT密钥）
│   ├── database.py          # SQLAlchemy 引擎 + get_db 依赖
│   ├── models/user.py       # ORM 模型（对应 sys_user 表）—— 对应 Java 的 entity
│   ├── schemas/auth.py      # Pydantic 请求/响应模型 —— 对应 Java 的 DTO/VO
│   ├── common/
│   │   ├── response.py      # 统一响应 ok()/error() —— 对应 Java 的 Result
│   │   ├── exception.py     # BizException + 全局异常处理器 —— 对应 GlobalExceptionHandler
│   │   └── deps.py          # get_current_user 鉴权依赖 —— 对应 LoginInterceptor
│   ├── routers/auth.py      # 路由层：收参数、调 Service、返回 —— 对应 Controller
│   ├── services/auth_service.py  # 业务层：查库、校验、签 Token —— 对应 ServiceImpl
│   └── utils/jwt_util.py    # JWT 签发/解析 —— 对应 JwtUtil
├── sql/init.sql             # 建库 + sys_user 表 + admin/123456 测试账号
├── requirements.txt
├── .env.example             # 复制为 .env 后填自己的配置
└── .gitignore
```

**一次登录请求的数据流**（背下来，所有模块都是这个套路）：

```
POST /auth/login {"username":"admin","password":"123456"}
  → routers/auth.py::login()          收参数（Pydantic 自动校验）
  → services/auth_service.py::login() 查库比对密码、调 jwt_util 签发 Token
  → common/response.py::ok()          包成 {code:200, message, data}
任何环节 raise BizException(400/401/...)
  → common/exception.py 全局处理器    包成 {code:4xx, message, data:null}
```

## 启动步骤

> ⚠️ **本机（老师电脑）注意**：`student_db` 已有完整数据，**不要执行 `sql/init.sql`**（它会 DROP 重建 sys_user，清空现有数据）。直接跳到第 2 步，`.env` 已配好本机 MySQL。
> 学生在自己电脑上则从第 1 步开始，或直接使用完整项目的建库脚本。

```bash
# 1. 初始化数据库（仅全新环境执行！建库、建表、插入 admin/123456）
mysql -u root -p < sql/init.sql

# 2. 创建虚拟环境并安装依赖（本机已装好，激活即可：venv\Scripts\activate）
python -m venv venv
venv\Scripts\activate          # Windows PowerShell
pip install -r requirements.txt

# 3. 配置：复制 .env.example 为 .env，填 MySQL 密码和 JWT 密钥（本机已有 .env）
copy .env.example .env

# 4. 启动（端口 8080，与前端约定一致）
uvicorn app.main:app --port 8080 --reload
```

## 验证

1. 浏览器打开 `http://localhost:8080/docs`（Swagger 自动文档）
2. 调 `POST /auth/login`，请求体 `{"username":"admin","password":"123456"}` → 拿到 `data.token`
3. 点 `/docs` 页面右上角 **Authorize**，粘贴 Token（或手动加请求头 `Authorization: Bearer <token>`）
4. 调 `GET /auth/me` → 返回当前用户信息
5. 不带 Token 调 `/auth/me` → 返回 `{"code":401,"message":"未登录，请先登录"}`

## 在此基础上扩展新模块（以"老师模块"为例）

1. `models/teacher.py` 新建 ORM 模型
2. `schemas/teacher.py` 新建请求/响应模型
3. `services/teacher_service.py` 写业务（查库逻辑）
4. `routers/teacher.py` 写路由，需要登录的接口加 `user = Depends(get_current_user)`
5. `main.py` 里追加 `app.include_router(teacher.router)`

每一步都有登录模块的现成代码可以对照着写。
