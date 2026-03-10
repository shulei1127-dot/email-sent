# 任务记录：仓库清理与部署准备

## 基本信息
- 任务编号：019
- 任务名称：仓库清理与部署准备
- 日期：2026-03-10
- 执行人：Codex

## 本轮目标
- 明确哪些文件适合提交到 GitHub，哪些应忽略。
- 完善 `.gitignore`，确保仓库可迁移、可部署。
- 在 README 中补充“首次服务器部署最小步骤”与部署准备清单。
- 如有阻碍提交/部署的小问题，做最小范围修复。

## 检查项
- 已检查可提交/应忽略项（重点）：
  - Python 虚拟环境：`backend/.venv/`
  - Node 依赖：`frontend/node_modules/`
  - 本地缓存与编译产物：`frontend/.next/`、`__pycache__/`、`.pytest_cache/`
  - 环境变量文件：根目录 `.env`（不应提交）
  - 日志文件：`*.log`、`logs/`
  - 构建产物：`dist/`、`build/`、`out/`
  - 本机相关临时文件：`.DS_Store`、`Thumbs.db`、`*.pid`
- 额外核对：
  - `docker-compose.yml` 与第一版能力一致（postgres/redis/backend/frontend/worker）
  - `.env.example` 覆盖最小必需变量（数据库、Redis、后端、前端）

## .gitignore 调整
- 新增/完善忽略规则：
  - `Thumbs.db`
  - `.mypy_cache/`、`.ruff_cache/`、`.coverage`、`htmlcov/`
  - `dist/`、`build/`
  - `*.log`、`logs/`、`*.pid`
- 修正规则：
  - 保留多级示例环境文件：`!**/.env.example`

## README 部署说明整理
- 新增“首次服务器部署最小步骤（Docker Compose）”章节，覆盖：
  - 基础环境安装
  - 代码拉取
  - 环境变量准备
  - 迁移与初始化
  - 服务启动
  - 最小验证
- 新增“服务器部署准备清单”章节，统一列出部署前后关键动作。

## 服务器部署准备清单
- 需要安装的基础环境：Git、Docker Engine、Docker Compose Plugin
- 代码拉取方式：`git clone <your-repo-url> inspection-system`
- 环境变量准备：`cp .env.example .env` 后按服务器实际修改
- 数据库迁移：`docker compose run --rm backend alembic upgrade head`
- 测试用户/演示数据初始化：
  - `docker compose run --rm backend python scripts/seed_test_user.py`
  - `docker compose run --rm backend python scripts/seed_demo_refs.py`
- 启动命令：
  - `docker compose up -d postgres redis`
  - `docker compose up -d backend frontend`
  - 可选：`docker compose up -d worker`
- 最小验证方式：
  - `curl http://127.0.0.1:8000/api/v1/health`
  - 浏览器登录并验证报告创建/列表/详情、AI 占位、邮件占位、登出

## 最小修复
- 修复 1：`.gitignore` 增补日志/缓存/构建产物规则，减少误提交风险。
- 修复 2：`.gitignore` 增加 `!**/.env.example`，避免子目录示例环境文件被误忽略。
- 修复 3：README 补全服务器首次部署最小步骤与部署清单。

## 当前结论
- 仓库提交边界已明确，`.gitignore` 已完善到当前第一版最小可迁移要求。
- README 已具备服务器首次部署的最小可执行说明。
- 当前不存在阻碍 GitHub 提交或服务器部署的明显问题。

## 下一步建议
1. 在后续版本保持“新增本地产物目录即同步 `.gitignore`”的提交规范。
