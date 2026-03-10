# 任务记录：邮件发送占位链路（最小实现）

## 基本信息
- 任务编号：016
- 任务名称：邮件发送占位链路（最小实现）
- 日期：2026-03-10
- 执行人：Codex

## 本轮目标
- 基于现有 reports 体系实现邮件发送占位链路（仅 mock，不接真实邮件网关）。
- 提供“发送邮件”后端接口与最小发送状态/结果保存。
- 在报告详情页提供“发送邮件”入口并展示邮件占位状态/结果。
- 验证触发可用、状态变化可见、详情页展示可见。

## 新增或修改的接口/页面/字段
- 后端接口
  - 新增：`POST /api/v1/email/reports/{report_id}/send`
- 后端字段
  - `reports.email_send_status`（`String(32)`，默认 `pending`）
  - `reports.email_send_result`（`Text`，可空）
- 后端迁移
  - 新增 Alembic：`backend/alembic/versions/20260310_0003_add_email_send_placeholder_to_reports.py`
- 后端实现
  - 修改：`backend/app/services/email_service.py`
  - 修改：`backend/app/repositories/report_repository.py`
  - 修改：`backend/app/schemas/report.py`
  - 修改：`backend/app/models/report.py`
- 前端页面与路由
  - 修改详情页：`frontend/app/reports/[id]/page.tsx`（新增“发送邮件”入口 + 状态/结果展示）
  - 新增提交路由：`frontend/app/reports/[id]/send-email/route.ts`
- 类型与服务
  - 修改：`frontend/types/report.ts`
  - 修改：`frontend/services/reports.ts`
- 回归与测试
  - 修改：`backend/tests/test_reports_api.py`
  - 修改：`scripts/run_min_demo_regression.sh`

## 邮件占位状态设计
- 状态字段：`email_send_status`
  - 初始值：`pending`
  - 触发 mock 发送后：`sent`
- 结果字段：`email_send_result`
  - 初始值：`null`
  - 触发 mock 发送后：`mocked: no real email gateway connected, recipient=...`
- 说明
  - 本轮仅占位，不接真实 SMTP/第三方邮件网关。

## 是否使用了 Celery 占位任务
- 否。本轮采用同步 mock 实现，避免引入额外复杂度。

## 验证方式与结果
- 后端单测：
  - 命令：`cd backend && source .venv/bin/activate && pytest -q`
  - 结果：`9 passed`
  - 覆盖：`/api/v1/email/reports/{id}/send` 触发后状态与结果变化
- 端到端最小回归：
  - 命令：`./scripts/run_min_demo_regression.sh`
  - 结果：通过
  - 覆盖：创建报告 -> 触发邮件发送占位 -> `email_send_status` 从 `pending` 变为 `sent` -> 详情页可见 `mocked` 结果

## 最小修复
- 无额外功能修复；本轮仅按最小范围新增邮件占位链路与对应断言。

## 当前结论
- 邮件发送占位链路已打通并验证成功。
- 报告详情页可触发发送并展示状态/结果。
- 满足“仅占位、不接真实邮件服务”的边界约束。

## 下一步建议
1. 在保持轻量前提下，可补充“重复触发发送”的最小幂等策略（如已 sent 时给出提示）。
2. 后续阶段再按计划接入真实邮件网关与异步任务编排。
