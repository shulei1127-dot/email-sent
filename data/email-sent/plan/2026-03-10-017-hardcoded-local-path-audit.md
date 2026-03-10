# 任务记录：本机绝对路径排查与清理

## 基本信息
- 任务编号：017
- 任务名称：本机绝对路径排查与清理
- 日期：2026-03-10
- 执行人：Codex

## 本轮目标
- 全项目排查是否存在写死的本机绝对路径（重点：`/Users/shulei`、`/Downloads/codex/test`、其他本机专属路径）。
- 如确认写死在项目文件内容中，则改为相对路径、环境变量或项目通用路径。
- 不扩展新功能，仅完成路径排查与必要修复。

## 排查范围
- 代码文件：`backend/`、`frontend/`、`scripts/`、`infra/`
- 配置文件：`.env.example`、`backend/.env.example`、`docker-compose.yml`、`backend/alembic.ini`
- 文档：`README.md`
- 计划记录：`data/email-sent/plan/`（仅用于区分任务记录文本与业务代码）
- 说明：排查时额外识别并区分构建产物目录（如 `frontend/.next/`）

## 发现结果
- 在源码/配置/README/shell/docker-compose/.env.example 中，未发现写死本机绝对路径（如 `/Users/shulei`、`/Downloads/codex/test`）。
- 发现本机绝对路径出现在 `frontend/.next/` 构建产物中（Next.js 产物内嵌本机路径，属于生成文件）。
- 发现本轮任务记录文件中包含关键词 `/Users/shulei` 与 `/Downloads/codex/test`（用于记录排查目标文本，不属于业务代码写死路径）。

## 修复内容
- 无需修改业务代码或配置文件。
- 处理策略：
  - `frontend/.next/` 属于已被根 `.gitignore` 忽略的构建产物，不作为需修复的源码问题。
  - 任务记录中的关键词仅为任务描述文本，按规则不做代码改动。

## 验证与结论
- 结论：未发现需要修复的“写死本机绝对路径”问题（针对项目源码与配置）。
- 项目当前路径配置方式符合通用性要求：以相对路径、环境变量或运行时配置为主。

## 下一步建议
1. 保持路径配置通过环境变量或项目相对路径管理。
