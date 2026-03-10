# 最新状态

## 更新时间
2026-03-10

## 当前阶段
第十六阶段：仓库清理与部署准备（已完成）

## 已完成
1. 创建根目录 `AGENTS.md` 并固化执行规则与技术边界。
2. 创建计划目录与基础文档：
   - `README.md`
   - `TEMPLATE.md`
   - `latest-status.md`
3. 创建首份任务记录（初始化项目骨架）。
4. 完成 `frontend` / `backend` / `infra` / `docker-compose.yml` 初始化骨架。
5. 完成骨架自检与整理（任务 002）：
   - 配置一致性检查完成
   - 前后端启动级验证完成
   - 修复 `docker-compose.yml` 过时字段与前端 `start` 脚本
6. 完成数据模型与迁移初始化（任务 003）：
   - 设计并落地 5 张核心表（users/customers/devices/inspectors/reports）
   - 完成 SQLAlchemy 模型、Pydantic Schema、基础 Repository
   - 接入 Alembic 并生成首个迁移 `20260309_0001`
   - 完成迁移命令级验证（`alembic heads` / `alembic upgrade head --sql`）
7. 完成真实迁移验证（任务 004）：
   - 启动 PostgreSQL 并确认容器健康
   - 成功执行 `alembic upgrade head -> alembic downgrade -1 -> alembic upgrade head`
   - 验证核心表 `users/customers/devices/inspectors/reports` 均已创建
8. 完成 reports 元数据最小后端闭环（任务 005）：
   - `POST /api/v1/reports`：创建入库
   - `GET /api/v1/reports`：列表查询
   - `GET /api/v1/reports/{report_id}`：详情查询
   - 创建/列表/详情联调验证通过（201/200/200）
9. 完成 reports 最小自动化回归测试（任务 006）：
   - 新增 `test_reports_api.py` 覆盖创建/列表/详情
   - 新增最小测试基础设施（`conftest.py`、`pytest.ini`、`requirements-dev.txt`）
   - 测试执行通过：`3 passed`
10. 完成 reports POST 异常用例补充（任务 007）：
   - 覆盖 `report_no` 重复（`409`）异常
   - 覆盖 `customer_id/device_id/inspector_id` 不存在（`400`）异常
   - 测试执行通过：`7 passed`
11. 完成前端接通 reports 真实接口（任务 008）：
   - 列表页接通 `GET /api/v1/reports`
   - 详情页接通 `GET /api/v1/reports/{id}`
   - 新建页接通 `POST /api/v1/reports`
   - 页面联调验证通过（列表/详情/创建可用）
12. 完成最小登录闭环（任务 009）：
   - 后端登录接口接通 `POST /api/v1/auth/login`
   - 最小认证机制：签名 Token + HttpOnly Cookie
   - 前端登录页与提交路由完成，登录成功跳转 `/reports`
   - `/reports/:path*` 最小访问保护生效（未登录重定向登录页）
   - 测试用户脚本可用（`python scripts/seed_test_user.py`）
13. 完成整体联调与最小可演示链路确认（任务 010）：
   - 迁移、测试用户初始化、前后端启动均通过
   - 完成登录 -> 访问 `/reports` -> 前端创建报告 -> 列表/详情可见
   - 增加最小登出能力（清理 `auth_token` 并恢复未登录拦截）
   - README 补充“最小可运行步骤（本地联调）”
14. 完成最小主链路自动化回归补齐（任务 012）：
   - 回归脚本覆盖 6 条主链路断言（登录、未登录拦截、登出后拦截、创建、列表、详情）
   - 回归执行通过：`./scripts/run_min_demo_regression.sh`
   - 最小修复：脚本去除硬编码日期、优化清理逻辑避免干扰性终止输出
   - README 补充“最小自动化回归测试（主链路）”执行说明
15. 完成错误密码登录失败路径回归（任务 013）：
   - 回归脚本新增错误密码失败断言（失败重定向、无有效登录态、失败后仍拦截 `/reports`）
   - 回归执行通过：`./scripts/run_min_demo_regression.sh`
   - 登录实现未改动，仅补充最小自动化验证
   - README 覆盖链路补充失败路径说明
16. 完成空用户名/空密码登录失败路径回归（任务 014）：
   - 回归脚本新增空用户名、空密码失败断言（失败重定向、无有效登录态、失败后仍拦截 `/reports`）
   - 回归执行通过：`./scripts/run_min_demo_regression.sh`
   - 登录实现未改动，仅补充最小自动化验证
   - README 覆盖链路补充空用户名/空密码失败路径说明
17. 完成 AI 审核占位链路（任务 015）：
   - 新增接口：`POST /api/v1/ai-review/reports/{report_id}/submit`
   - reports 新增占位字段：`ai_review_status`（默认 `pending`）、`ai_review_result`（可空）
   - 报告详情页新增“提交 AI 审核”入口并展示审核状态/结果
   - mock 提交后状态变为 `reviewed`，结果写入 `mocked` 占位文本
   - 联调验证通过：`./scripts/run_min_demo_regression.sh`
   - 后端回归通过：`cd backend && source .venv/bin/activate && pytest -q`（`8 passed`）
18. 完成邮件发送占位链路（任务 016）：
   - 新增接口：`POST /api/v1/email/reports/{report_id}/send`
   - reports 新增占位字段：`email_send_status`（默认 `pending`）、`email_send_result`（可空）
   - 报告详情页新增“发送邮件”入口并展示邮件状态/结果
   - mock 触发后状态变为 `sent`，结果写入 `mocked` 占位文本
   - 联调验证通过：`./scripts/run_min_demo_regression.sh`
   - 后端回归通过：`cd backend && source .venv/bin/activate && pytest -q`（`9 passed`）
19. 完成本机绝对路径排查（任务 017）：
   - 已按代码/配置/README/shell/docker-compose/.env.example 范围排查
   - 源码与配置中未发现写死 `/Users/shulei`、`/Downloads/codex/test` 等本机绝对路径
   - 绝对路径仅出现在 `frontend/.next/` 构建产物（`.gitignore` 已忽略）及任务记录文本
   - 本轮无需代码修复，保持现状
20. 完成第一版最终验收整理（任务 018）：
   - README 启动指引、回归说明、能力边界说明完成统一整理
   - `docker-compose.yml` 与 `.env.example` 完成第一版一致性核对（无需改动）
   - 完成最终 smoke：`./scripts/run_min_demo_regression.sh` 全链路通过
   - 第一版边界明确：核心链路可演示，AI/邮件为 mock，占位能力可验证
21. 完成仓库清理与部署准备（任务 019）：
   - 完成提交/忽略项排查（`.venv`、`node_modules`、`.next`、`.env`、日志、缓存、构建产物）
   - `.gitignore` 完善日志/缓存/构建产物规则，并修正 `!**/.env.example` 保留策略
   - README 新增“首次服务器部署最小步骤（Docker Compose）”与“服务器部署准备清单”
   - 当前结论：仓库提交边界明确，部署文档可用于新服务器最小落地

## 进行中
- 无

## 下一步
1. 在后续版本继续保持提交前仓库清理检查（忽略规则与产物目录同步维护）。
2. 基于当前部署清单推进首个服务器环境的实际落地验证。
