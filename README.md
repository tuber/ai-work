# AI Workspace Skill

一个与具体项目无关的 Agent Skill，用统一的 `.ai/` 目录保存可由 Claude Code、OpenAI
Codex 和其他编程 Agent 共享的项目上下文。

当前提供三个操作：

- `init-aiwork`：创建 `.ai/` 空白骨架，不覆盖已有目录。
- `load-ai-context`：只读恢复当前目标、进度、卡点、下一步和验证状态。
- `validate-aiwork`：校验目录结构与文档元数据。

仓库本身就是完整 skill 目录。Codex 可将它放入 `.agents/skills/ai-workspace/`，Claude
Code 可将它放入 `.claude/skills/ai-workspace/`。两者使用相同的 `SKILL.md`。

初始化只创建目录，不分析代码、不迁移旧资料。项目分析、更新和旧工作目录迁移将在后续
操作中扩展。

