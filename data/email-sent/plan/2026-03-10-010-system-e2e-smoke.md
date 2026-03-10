# 任务记录：整体联调与最小可演示链路确认

## 基本信息
- 任务编号：010
- 任务名称：整体联调与最小可演示链路确认
- 日期：2026-03-10
- 执行人：Codex

## 本轮目标
- 对当前系统进行一次整体联调，确认最小可演示链路可跑通：
  - 数据库迁移
  - 测试用户初始化
  - 后端启动
  - 前端启动
  - 登录
  - 登录后访问 `/reports`
  - 前端新建报告
  - 列表可见新建报告
  - 详情可打开新建报告
- 增加最小登出能力（清理 `auth_token` Cookie 并验证拦截恢复）。
- 更新 README 的最小可运行步骤。

## 执行记录
1. 实际联调步骤
   - 启动数据库：`docker compose up -d postgres`
   - 执行迁移：`cd backend && source .venv/bin/activate && alembic upgrade head`
   - 初始化测试用户：`python scripts/seed_test_user.py`
   - 初始化最小关联数据：`python scripts/seed_demo_refs.py`
   - 启动后端：`uvicorn app.main:app --host 127.0.0.1 --port 8000`
   - 启动前端：`cd frontend && npm run start`

2. 是否补了登出
   - 已补充最小登出能力：
     - 新增 `frontend/app/logout/route.ts`
     - 行为：清理 `auth_token` Cookie，`303` 跳转 `/login`
   - 在导航增加 `登出` 入口：`frontend/components/layout/Header.tsx`

3. 验证通过的链路
   - 数据库迁移可执行：通过
   - 测试用户可初始化：通过
   - 后端可启动：通过
   - 前端可启动：通过
   - 未登录访问 `/reports`：`307` 重定向 `/login?next=%2Freports`
   - 登录成功：`/login/submit` 返回 `303` 跳转 `/reports`
   - 登录后访问 `/reports`：`200`
   - 通过前端创建报告：`/reports/create` 返回 `303`，跳转 `/reports/{id}`
   - 列表可见新建报告：通过
   - 详情可打开新建报告：通过
   - 登出后访问 `/reports`：再次 `307` 重定向登录页

4. 最小修复
   - 修复前端重定向主机不一致问题：
     - 修改 `frontend/app/login/submit/route.ts`
     - 修改 `frontend/app/reports/create/route.ts`
     - 修改 `frontend/app/logout/route.ts`
   - 原因：重定向到 `0.0.0.0` 会导致 Cookie 域不一致，影响联调链路稳定。
   - 处理：改为基于请求 `host` 头生成重定向 URL，确保同域跳转。

5. README 更新了什么
   - 新增“最小可运行步骤（本地联调）”章节，明确：
     - 环境准备
     - 数据库迁移
     - 测试用户初始化
     - 演示关联数据初始化
     - 前后端启动
     - 登录与创建/列表/详情验证
     - 登出后拦截验证

## 当前结论
- 已完成整体联调，最小可演示链路可跑通。
- 系统具备“迁移 -> 初始化 -> 登录 -> 报告创建/列表/详情 -> 登出拦截恢复”的闭环能力。

## 下一步建议
1. 增加最小登录/登出自动化回归，固定主链路质量。
2. 在不扩展复杂功能前提下，补充少量前端交互提示（成功/失败反馈）。
3. 继续保持“先联调可跑通，再增量扩展”的迭代方式。
