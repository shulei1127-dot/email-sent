# AGENTS.md

## 项目名称
安全设备巡检报告审核与邮件发送系统

## 当前阶段目标
仅完成项目初始化与规范落地，不实现完整业务逻辑。

## 技术栈（固定）
- 前端：Next.js
- 后端：FastAPI
- 数据库：PostgreSQL
- 缓存/队列：Redis
- 异步任务：Celery
- 容器化：Docker Compose

## 第一版功能边界
1. 上传巡检报告（可占位）
2. 保存客户、设备、巡检人员、报告元数据（可占位）
3. 提供报告列表和详情页（可占位）
4. 预留 AI 审核接口
5. 预留邮件发送接口
6. 提供基础登录能力（可占位）

## 执行规则
1. 目录优先：优先保证分层清晰和后续可扩展，业务实现可延后。
2. 占位优先：允许接口、模块、页面、任务调度先留空并标注 `TODO`。
3. 文档同步：每次重要变更必须更新 `data/email-sent/plan/latest-status.md`。
4. 任务留痕：新增任务必须在 `data/email-sent/plan/` 记录独立任务文件。
5. 配置分离：所有环境配置使用 `.env` / `.env.example` 管理，禁止硬编码密钥。
6. API 分层：后端按 `api / service / repository / model / schema` 分层。
7. 前端分层：前端按 `app / components / lib / services / types` 分层。
8. 异步解耦：异步任务统一放到 Celery worker，不在 API 请求中执行重任务。
9. 可观测性预留：日志、健康检查、任务状态查询入口必须预留。
10. 变更可验证：初始化完成后需提供目录结构、端口、启动方式、下一步建议。

## 目录约定（目标）
- `frontend/`：Next.js 项目
- `backend/`：FastAPI + Celery 项目
- `infra/`：容器与基础设施配置
- `data/email-sent/plan/`：计划、状态、任务记录

## 非目标
- 本阶段不做完整业务实现
- 本阶段不做生产级权限系统细节
- 本阶段不做复杂审核算法与邮件模板编排
