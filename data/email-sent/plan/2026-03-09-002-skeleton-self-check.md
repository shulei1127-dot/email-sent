# 任务记录：项目骨架自检与整理

## 基本信息
- 任务编号：002
- 任务名称：项目骨架自检与整理
- 日期：2026-03-09
- 执行人：Codex

## 目标
- 在不新增业务功能前提下，完成项目骨架一致性检查、启动验证与文档整理。

## 范围
- 包含：
  - `README.md` / `docker-compose.yml` / `.env.example` 一致性检查
  - `frontend` / `backend` 启动级验证
  - 计划文档更新
  - 明显不一致修复
- 不包含：
  - 新业务接口或功能开发
  - 数据模型与业务流程扩展

## 实施内容
1. 执行 Compose 配置检查并修复过时字段（移除 `docker-compose.yml` 的 `version`）。
2. 修复前端脚本不一致：`output: standalone` 场景下 `start` 改为 `node .next/standalone/server.js`。
3. 执行运行级验证：
   - 前端 `npm run build` 成功，`npm run dev` 可启动；
   - 后端 `uvicorn` 可启动，`/`、`/api/v1/health`、`/api/v1/reports`、`/api/v1/reports/{id}` 返回 200；
   - Celery 配置可加载（`celery report`）。
4. 补齐根目录 `.env.example` 中后端 `APP_NAME/APP_ENV/API_PREFIX`，与后端示例配置对齐。

## 输出物
- 骨架自检结论
- 已修复的一致性项
- 更新后的状态文档

## 风险与阻塞
- 当前环境存在网络与端口权限限制，依赖安装和端口绑定需提权执行。
- Celery worker 与 Redis 的联动未在本次任务内做长时间运行验证。

## 验证结果
- 已通过代码级与运行级最小验证，项目骨架处于“可启动、可演示占位接口”状态。

## 下一步
1. 增加 `healthcheck` 与最小自动化 smoke test（仅检查服务存活，不扩展业务）。
2. 进入下一阶段：数据库模型与迁移脚手架（Alembic）。
