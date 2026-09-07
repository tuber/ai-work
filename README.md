# AI Workspace Skill

一个基于开放 Agent Skills 结构的通用 skill，用项目根目录下唯一的 `.ai/` 保存跨会话、
跨 AI 工具共享的项目上下文。仓库不保存任何具体项目资料。

它适用于 OpenAI Codex、ChatGPT 桌面端的 skills，以及 Claude Code。各工具使用同一份
`SKILL.md`、模板和 Python 脚本；只有安装目录和显式调用语法不同。

## 能做什么

- `init-aiwork`：创建空白 `.ai/` 骨架，不覆盖已有目录。
- `load-ai-context`：只读恢复当前目标、进度、卡点、下一步和验证状态。
- `validate-aiwork`：只读校验目录结构和文档元数据。

这个 skill 不负责分析代码、更新项目事实、实现功能或迁移 `.aiWork`、`aiGptWork` 等旧
目录。上述操作需要用户另行明确授权。初始化也不会自动修改项目已有的 `AGENTS.md` 或
`CLAUDE.md`。

## 环境要求

- Python 3.9 或更高版本。
- 初始化时需要目标项目的写权限。
- 加载和校验只需要读权限。
- 无第三方 Python 依赖。

## 安装

安装后的目录名必须是 `ai-workspace`。Claude Code 的显式命令名来自目录名；如果直接以
仓库名 `ai-workspace-skill` 安装，命令会变成 `/ai-workspace-skill`。

### Windows：一份仓库同时供 Codex 和 Claude 使用

以下示例通过目录联接让两个工具共享当前仓库，后续只需在这里更新一次：

```powershell
$SkillRepo = "D:\000zhw\GITLAB\ai-workspace-skill"
New-Item -ItemType Directory -Force "$HOME\.agents\skills", "$HOME\.claude\skills"
New-Item -ItemType Junction -Path "$HOME\.agents\skills\ai-workspace" -Target $SkillRepo
New-Item -ItemType Junction -Path "$HOME\.claude\skills\ai-workspace" -Target $SkillRepo
```

目标路径已存在时不要直接覆盖；先确认它是旧副本、联接还是包含未提交修改的目录。

### macOS / Linux

```bash
mkdir -p ~/.agents/skills ~/.claude/skills
ln -s /absolute/path/to/ai-workspace-skill ~/.agents/skills/ai-workspace
ln -s /absolute/path/to/ai-workspace-skill ~/.claude/skills/ai-workspace
```

也可以复制整个仓库内容：

- Codex 个人级：`~/.agents/skills/ai-workspace/`
- Codex 项目级：`<project>/.agents/skills/ai-workspace/`
- Claude Code 个人级：`~/.claude/skills/ai-workspace/`
- Claude Code 项目级：`<project>/.claude/skills/ai-workspace/`

Codex 与 Claude Code 都会发现符合结构的 `SKILL.md`；`agents/openai.yaml` 只是 OpenAI
界面元数据，Claude Code 会忽略它，不影响共用。

## 使用

自然语言请求匹配 `SKILL.md` 的 `description` 时，两个工具都可以自动选择该 skill。也可
显式调用：

```text
# Codex
$ai-workspace init-aiwork for D:\work\my-project
$ai-workspace load-ai-context for the current repository
$ai-workspace validate-aiwork for the current repository

# Claude Code
/ai-workspace init-aiwork D:\work\my-project
/ai-workspace load-ai-context
/ai-workspace validate-aiwork
```

也可以不经过 Agent，直接执行脚本：

```powershell
python D:\000zhw\GITLAB\ai-workspace-skill\scripts\init_aiwork.py D:\work\my-project
python D:\000zhw\GITLAB\ai-workspace-skill\scripts\inspect_ai_context.py D:\work\my-project
python D:\000zhw\GITLAB\ai-workspace-skill\scripts\validate_aiwork.py D:\work\my-project
```

脚本路径可以是任意绝对路径，不要求当前目录位于 skill 仓库。

## 让项目后续会话自动感知 `.ai/`

skill 负责操作流程，但不会让所有新会话无条件加载 `.ai/`。建议在项目根目录维护一份
公共入口 `AGENTS.md`：

```markdown
# AI 项目上下文

- `.ai/` 是本项目唯一的 AI 上下文目录。
- 开始恢复工作时依次完整读取 `.ai/manifest.yaml`、`.ai/current.md`、`.ai/issues.md`。
- 再读取 `current.md` 关联的活跃需求、已接受决策、稳定概念和必要草稿。
- `.ai/archive/` 只用于历史追溯，不得覆盖活跃状态。
- 当前进度与下一步只以 `.ai/current.md` 为准，问题状态只以 `.ai/issues.md` 为准。
```

Claude Code 项目再增加一个最小的 `CLAUDE.md`：

```markdown
@AGENTS.md
```

这样 Codex 直接读取 `AGENTS.md`，Claude Code 导入同一文件；项目规则只有一个维护点。
如果某个工具不支持这两个入口文件，仍可显式调用 skill 或让它读取 `.ai/README.md`。

## `.ai/` 目录

```text
.ai/
├── README.md
├── manifest.yaml
├── current.md
├── issues.md
├── requirements/
├── decisions/
├── concepts/
├── drafts/
├── attachments/
└── archive/
```

详细字段和状态约束见 [workspace schema](references/workspace-schema.md)。

## 安全边界

- 初始化发现 `.ai/` 已存在时返回错误，不合并、不覆盖。
- 加载与校验不修改项目内容。
- 初始化不读取或迁移旧工作目录。
- `current.md` 是目标、进度、卡点、下一步和验证的唯一来源。
- `issues.md` 是问题 ID 与生命周期状态的唯一来源。
- `archive/` 默认不参与恢复工作。

## 开发与自检

在本仓库根目录执行：

```powershell
python -m py_compile scripts\init_aiwork.py scripts\inspect_ai_context.py scripts\validate_aiwork.py
python scripts\validate_aiwork.py <project-root>
python scripts\inspect_ai_context.py <project-root>
```

新建一个临时空目录运行 `init_aiwork.py`，再运行 `validate_aiwork.py`；重复初始化应拒绝
覆盖。修改 `SKILL.md` 后还应使用 Codex `skill-creator` 提供的 `quick_validate.py` 校验。

## 兼容性说明

本仓库的 front matter 只使用两端当前共同接受的 `name` 和 `description`，正文也没有
使用 Claude 专属的动态命令注入，因此同一份 skill 可以被两端读取。环境要求放在正文
而不是产品扩展字段中。工具发现路径仍由各产品决定，不能把“格式兼容”理解成“克隆到
任意目录后自动安装”。

- [OpenAI：Build skills](https://developers.openai.com/codex/skills/)
- [Claude Code：Extend Claude with skills](https://code.claude.com/docs/en/slash-commands)

## 当前限制

- 校验器是轻量结构校验，不是完整 YAML Schema 校验器。
- `inspect_ai_context.py` 输出元数据索引，不会替 Agent 总结正文。
- 尚未提供旧目录迁移和项目上下文写回操作。
- 仓库目前没有开源许可证；对外发布前应选择并加入明确的 `LICENSE`。
