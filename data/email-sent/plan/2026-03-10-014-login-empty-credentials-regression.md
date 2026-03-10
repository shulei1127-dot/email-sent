# 任务记录：登录失败路径回归（空用户名 / 空密码）

## 基本信息
- 任务编号：014
- 任务名称：登录失败路径回归（空用户名 / 空密码）
- 日期：2026-03-10
- 执行人：Codex

## 本轮目标
- 在当前最小自动化回归基础上，补充“空用户名登录失败、空密码登录失败”两条失败路径。
- 验证失败结果合理、不会写入有效登录态、失败后访问 `/reports` 仍会被拦截。
- 保持轻量方式，不引入重型测试框架。

## 新增或修改的测试内容
- 修改：`scripts/run_min_demo_regression.sh`
  - 抽取失败登录通用校验函数 `verify_login_failure_case`。
  - 新增“空用户名登录失败”断言。
  - 新增“空密码登录失败”断言。
  - 两条新断言均覆盖：失败重定向、无有效登录态、失败后 `/reports` 仍被拦截。

## 覆盖的失败场景
- 场景 1：空用户名（`username=''`，`password='admin123456'`）登录失败。
- 场景 2：空密码（`username='admin'`，`password=''`）登录失败。
- 两个场景均验证：
  - 返回合理失败结果（`303` 跳转 `/login` 且含 `error` 参数）
  - 不写入有效登录态（无 `auth_token` Cookie）
  - 失败后访问 `/reports` 仍被拦截（`307 -> /login`）

## 执行方式与结果
- 执行命令：`./scripts/run_min_demo_regression.sh`
- 执行日期：2026-03-10
- 执行结果：通过
- 关键输出：
  - `[STEP] Verify login failure: empty-username`
  - `[STEP] Verify login failure: empty-password`
  - `[PASS] minimal demo regression passed`

## 最小修复
- 无（本轮仅补充失败路径自动化断言，登录实现未改动）。

## 当前结论
- 空用户名/空密码两条登录失败路径已接入并验证通过。
- 方案沿用现有轻量 Bash 回归脚本，未引入新测试框架。

## 下一步建议
1. 如需继续增强登录失败边界，可补充“超长输入”或“特殊字符输入”失败断言（仍保持轻量脚本方式）。
