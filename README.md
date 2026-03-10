# 安全设备巡检报告审核与邮件发送系统

本仓库当前已完成第一版最小可演示能力，业务能力以占位链路为主。

## 技术栈
- Frontend: Next.js
- Backend: FastAPI
- Database: PostgreSQL
- Cache/Queue: Redis
- Async Tasks: Celery
- Container: Docker Compose

## 目录说明
- `frontend/`: Next.js 前端项目
- `backend/`: FastAPI + Celery 后端项目
- `infra/`: 基础设施辅助文件
- `data/email-sent/plan/`: 计划、状态与任务记录

## 第一版当前能力说明
- 已实现
  - 数据库模型与迁移（含 reports 基础元数据）
  - 最小登录 / 登出与 `/reports` 路由访问保护
  - 报告创建、列表、详情页面与后端 API
  - 一键最小回归脚本（覆盖登录、创建、列表、详情、AI 占位、邮件占位、登出）
- 仅占位 / Mock
  - AI 审核：`POST /api/v1/ai-review/reports/{report_id}/submit`（同步 mock，状态与结果占位）
  - 邮件发送：`POST /api/v1/email/reports/{report_id}/send`（同步 mock，状态与结果占位）
  - 报告上传仅占位返回（未接对象存储）
- 尚未实现
  - 真实 AI 模型接入与审核策略
  - 真实邮件网关接入与模板编排
  - 生产级权限体系与细粒度鉴权
  - 复杂异步编排与任务可视化管理

## 快速开始（Docker Compose）
1. 复制环境变量
   - `cp .env.example .env`
2. 启动全部服务
   - `docker compose up -d --build`
3. 查看服务
   - Frontend: `http://localhost:3000`
   - Backend API: `http://localhost:8000`
   - API Docs: `http://localhost:8000/docs`

## 首次服务器部署最小步骤（Docker Compose）
1. 安装基础环境
   - Git
   - Docker Engine
   - Docker Compose Plugin（`docker compose` 可用）
2. 拉取代码
   - `git clone <your-repo-url> inspection-system && cd inspection-system`
3. 准备环境变量
   - `cp .env.example .env`
   - 按服务器实际情况修改 `.env`（尤其端口、密码、密钥）
4. 启动基础依赖
   - `docker compose up -d postgres redis`
5. 执行数据库迁移
   - `docker compose run --rm backend alembic upgrade head`
6. 初始化最小演示数据
   - `docker compose run --rm backend python scripts/seed_test_user.py`
   - `docker compose run --rm backend python scripts/seed_demo_refs.py`
7. 启动应用服务
   - `docker compose up -d backend frontend`
   - 可选：`docker compose up -d worker`
8. 最小验证
   - 健康检查：`curl http://127.0.0.1:8000/api/v1/health`（应返回 `{\"status\":\"ok\"}`）
   - 浏览器访问：`http://<server-ip>:3000/login`
   - 使用 `admin / admin123456` 登录，验证报告创建、AI/邮件占位、登出链路

## 服务器部署准备清单
- 基础环境：Git、Docker、Docker Compose Plugin
- 代码拉取：`git clone <your-repo-url>`
- 环境变量：基于 `.env.example` 生成 `.env` 并填入服务器值
- 数据库迁移：`docker compose run --rm backend alembic upgrade head`
- 测试用户/演示数据：`seed_test_user.py`、`seed_demo_refs.py`
- 启动命令：`docker compose up -d postgres redis backend frontend`（worker 可选）
- 最小验证：健康检查 + 登录 + 报告创建/列表/详情 + AI/邮件占位 + 登出

## 最小可运行步骤（本地联调）
1. 环境准备
   - 根目录：`cp .env.example .env`
   - 后端：`cd backend && cp .env.example .env && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`
   - 前端：`cd ../frontend && cp .env.example .env.local && npm install`
2. 启动 PostgreSQL
   - 根目录执行：`docker compose up -d postgres`
3. 执行数据库迁移
   - `cd backend && source .venv/bin/activate && alembic upgrade head`
4. 初始化最小测试数据
   - 创建测试用户：`python scripts/seed_test_user.py`
   - 创建演示关联数据（客户/设备/巡检员）：`python scripts/seed_demo_refs.py`
5. 启动服务
   - 后端：`cd backend && source .venv/bin/activate && uvicorn app.main:app --host 0.0.0.0 --port 8000`
   - 前端：`cd frontend && npm run start`（首次建议先 `npm run build`）
6. 登录与验证
   - 浏览器打开：`http://localhost:3000/login`
   - 使用账号：`admin / admin123456`
   - 登录后应跳转 `/reports`
   - 在 `/reports/new` 新建报告元数据，提交后应跳转到 `/reports/{id}`
   - 返回 `/reports` 应可看到新建报告，打开详情页可查看数据
   - 在详情页点击“提交 AI 审核”后，应看到 AI 审核状态变为 `reviewed`，审核结果显示 `mocked` 占位文本
   - 在详情页点击“发送邮件”后，应看到邮件发送状态变为 `sent`，发送结果显示 `mocked` 占位文本
7. 登出验证
   - 打开 `http://localhost:3000/logout`
   - 再访问 `/reports` 应被重定向到 `/login`

## 最小自动化回归测试（主链路）
1. 前置准备
   - 根目录：`cp .env.example .env`
   - 后端依赖已安装：`cd backend && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`
   - 前端依赖已安装：`cd ../frontend && npm install`
2. 执行测试
   - 根目录执行：`./scripts/run_min_demo_regression.sh`
3. 覆盖链路
   - 错误密码登录失败（返回失败重定向）
   - 空用户名登录失败（返回失败重定向）
   - 空密码登录失败（返回失败重定向）
   - 错误密码登录后不写入有效登录态
   - 空用户名/空密码登录后不写入有效登录态
   - 错误密码登录后访问 `/reports` 仍被拦截
   - 空用户名/空密码登录后访问 `/reports` 仍被拦截
   - 登录成功
   - 未登录访问 `/reports` 被拦截
   - 登出后再次访问 `/reports` 被拦截
   - 登录后可创建一条报告
   - 列表可看到新建报告
   - 详情可打开新建报告
   - 可在详情页提交 AI 审核占位流程
   - 提交后审核状态会从 `pending` 变为 `reviewed`
   - 详情页可看到 `mocked` 审核占位结果
   - 可在详情页触发邮件发送占位流程
   - 触发后邮件状态会从 `pending` 变为 `sent`
   - 详情页可看到 `mocked` 邮件发送占位结果
4. 通过判定
   - 输出包含：`[PASS] minimal demo regression passed`

## AI 审核占位接口（Mock）
- 提交审核：`POST /api/v1/ai-review/reports/{report_id}/submit`
- 当前行为：同步 mock，将报告 `ai_review_status` 更新为 `reviewed`，并写入 `ai_review_result=mocked...`
- 当前约束：本阶段不接入真实 AI 服务，仅用于占位与链路联调

## 邮件发送占位接口（Mock）
- 发送邮件：`POST /api/v1/email/reports/{report_id}/send`
- 当前行为：同步 mock，将报告 `email_send_status` 更新为 `sent`，并写入 `email_send_result=mocked...`
- 当前约束：本阶段不接入真实邮件网关，仅用于占位与链路联调

## 本地开发（不使用 Compose）
### 启动后端
1. `cd backend`
2. `python -m venv .venv && source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. `cp .env.example .env`
5. `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`

### 初始化测试用户（最小登录）
1. `cd backend`
2. `source .venv/bin/activate`
3. `python scripts/seed_test_user.py`
4. 默认账号：
   - 用户名：`admin`
   - 密码：`admin123456`

### 数据库迁移（Alembic）
1. `cd backend`
2. `source .venv/bin/activate`
3. 执行迁移：`alembic upgrade head`
4. 回退一步：`alembic downgrade -1`
5. 新建迁移：`alembic revision -m "your_migration_name"`

### 启动 Celery Worker
1. `cd backend`
2. `source .venv/bin/activate`
3. `celery -A app.tasks.celery_app.celery_app worker --loglevel=INFO`

### 启动前端
1. `cd frontend`
2. `cp .env.example .env.local`
3. `npm install`
4. `npm run dev`

### 前端生产模式（可选验证）
1. `cd frontend`
2. `npm run build`
3. `npm run start`

## 当前范围
已完成骨架与占位接口，业务逻辑将在后续任务逐步补齐。
