# 任务记录：最小登录闭环

## 基本信息
- 任务编号：009
- 任务名称：最小登录闭环
- 日期：2026-03-10
- 执行人：Codex

## 本轮目标
- 基于现有 `users` 表完成最小登录闭环：
  - 后端登录接口
  - 最小认证机制
  - 前端登录页与登录后跳转 `/reports`
  - reports 页面最小访问保护
- 提供最小可用测试用户准备方案。
- 不扩展 AI、邮件、复杂权限、注册找回密码等能力。

## 执行记录
1. 新增或修改的后端文件
   - 新增：
     - `backend/app/core/security.py`
     - `backend/app/schemas/auth.py`
     - `backend/app/services/auth_service.py`
     - `backend/scripts/seed_test_user.py`
   - 修改：
     - `backend/app/api/v1/endpoints/auth.py`

2. 新增或修改的前端文件
   - 新增：
     - `frontend/lib/auth.ts`
     - `frontend/middleware.ts`
     - `frontend/app/login/submit/route.ts`
   - 修改：
     - `frontend/app/login/page.tsx`

3. 认证方案
   - 方案：最小 Token 登录（后端签发 HMAC 签名访问令牌，前端写入 HttpOnly Cookie）。
   - 登录链路：
     1. 前端登录表单提交到 `/login/submit`
     2. 前端路由调用后端 `POST /api/v1/auth/login`
     3. 成功后写入 `auth_token` Cookie 并 `303` 跳转 `/reports`
   - 访问保护：
     - 通过 `frontend/middleware.ts` 保护 `/reports/:path*`，未登录重定向 `/login?next=...`

4. 测试用户如何创建或使用
   - 创建方式：`cd backend && source .venv/bin/activate && python scripts/seed_test_user.py`
   - 默认账号：
     - 用户名：`admin`
     - 密码：`admin123456`
   - 说明：脚本会在用户存在时更新密码，不存在时创建用户。

5. 验证方式与结果
   - 编译/构建：
     - `python -m compileall app scripts` 通过
     - `cd frontend && npm run build` 通过
   - 链路验证：
     - 未登录访问 `/reports` -> `307`，跳转 `/login?next=%2Freports`
     - 登录提交 `/login/submit` -> `303`，跳转 `/reports`
     - 后端登录接口 `/api/v1/auth/login` -> `200`
     - 登录后携带 Cookie 访问 `/reports` -> `200`
   - 结果：最小登录闭环验证成功。

6. 最小修复
   - 修复 `seed_test_user.py` 直接执行导入路径问题（加入项目根路径到 `sys.path`）。
   - 未扩展业务权限模型，未改 AI/邮件/复杂功能。

## 当前结论
- 最小登录闭环已完成：
  - 可用测试用户登录
  - 登录后可访问 `/reports`
  - 未登录无法直接访问受保护页面
- 链路清晰且实现范围受控，符合“最小可用”目标。

## 下一步建议
1. 在不扩展复杂权限前提下补一个最小登出入口（清理 Cookie）。
2. 为登录流程补充最小自动化回归（成功/失败/未登录拦截）。
3. 后续若需要接口级保护，再增量将 Token 校验下沉到后端受保护接口。
