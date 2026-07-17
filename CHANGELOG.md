# Changelog

本文件记录项目的所有重要修改。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)。

---

## [0.1.1] — 2026-07-17

### Added
- 添加 `CHANGELOG.md` 记录项目修改历史

### Fixed
- **`agents/base.py`**: 修复 `SEAgent` 使用裸 `AsyncOpenAI` 作为 MAF client 的问题，改用 `OpenAIChatCompletionClient`（`agent-framework` 要求 client 实现 `BaseChatClient` 接口，原始 `AsyncOpenAI` 没有 `get_response` 方法）
- **`agents/base.py`**: 将 `OpenAIChatClient`（Responses API）替换为 `OpenAIChatCompletionClient`（Chat Completions API），解决 DeepSeek 404 错误（DeepSeek 不支持 OpenAI Responses API）
- **`agents/base.py`**: 修复 `chat()` 方法调用不存在的 `AgentSession.send()` → 改用 `agent.run(message, session=self._session)`
- **`agents/base.py`**: 清理 `_extract_response()` 中不存在的 `AgentResponse.content` / `AgentResponse.messages` 分支 → 仅保留 `text` 和 `value`
- **`agents/base.py`**: 修复 temperature 配置未生效的问题 → `agent.run()` 时传入 `options={"temperature": self.temperature}`
- **`agents/base.py`**: 修复 `_build_azure_openai_client()` 计算了正确的 `base_url` 变量却写死 `"https://api.openai.com/v1"` 的合并冲突遗留 bug
- **`.env`**: 注释掉占位 Azure OpenAI / OpenAI 配置，避免 `get_llm_config()` 优先级误判跳过 DeepSeek
- **`config/team_config.py`**: 修复 `get_llm_config()` 只检查 `AZURE_OPENAI_ENDPOINT` 是否存在（占位符也算 True），导致 DeepSeek 永远无法被选中

### Changed
- **`agents/base.py`**: 重构 `_build_client()` 拆分为 `_build_openai_client()` / `_build_azure_openai_client()` / `_build_deepseek_client()` 三个独立方法
- **`agents/base.py`**: 移除不再需要的 `from openai import AsyncAzureOpenAI, AsyncOpenAI` 导入

---

## [0.1.0] — 2026-07-14

### Added
- 初始提交：多智能体软件工程团队项目
- 6 个 AI 角色：Product Owner、Architect、Developer、Code Reviewer、QA Engineer、DevOps Engineer
- 3 种工作流模式：Sequential、Handoff、Group Chat
- 5 个命名工作流：full_cycle、design_sprint、code_review_cycle、testing_sprint、deployment_pipeline
- CLI 入口（Typer + Rich）：run / chat / review / team / workflows / version 命令
- 共享工具集（tools/）：文件读写、代码搜索、测试运行、项目结构分析
- 中英文双语 README
