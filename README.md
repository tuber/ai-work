# AI Workspace Skill

面向 Codex/OpenAI 的项目级 AI 上下文模板，又称**交付上下文账本**（Delivery Context Ledger）：
规格锚定过程，代码与验证锚定事实。其 SDD 定位限定为 **spec-first**——规格先行、锚定过程，
但不是 spec-as-source：记录不会被编译成产品，故代码与验证仍是「现状」的事实权威。它在每个
目标项目中维护唯一的 `.ai/` 目录，让 AI 能够跨会话恢复需求、模块边界、决策、实施状态、
测试证据和发布状态。

它不是代码仓库、任务系统或 CI/CD 的替代品：原始日志、构建产物和业务源码仍留在原有工具中；
`.ai/` 只保存人和 AI 都需要恢复工作的简明、可追溯上下文。

## 能做什么

- `init-aiwork`：初始化一个空的、支持模块分层的 `.ai/` 工作区。
- `load-ai-context`：按当前任务恢复最小必要上下文，避免把整个项目塞进会话。
- `validate-aiwork`：校验目录、基础元数据和记录 ID 的一致性。
- 在明确请求下，维护需求、决策、实施计划、测试证据、发布就绪状态和运行记录。

## 工作区结构

```text
.ai/
├── project.md              # 背景、范围、干系人、项目级约束
├── current.md              # 唯一的当前阶段、进度、阻塞和下一步
├── roadmap.md              # 阶段、里程碑和依赖
├── requirements/           # 项目级或跨模块需求
├── decisions/              # 项目级架构与关键决策
├── integrations/           # 模块间接口、协议和数据契约
├── plans/ designs/ test/   # 项目级计划、设计、验证资料
├── releases/ operations/   # 发布、部署、运行和复盘
├── modules/
│   └── <module>/
│       ├── module.md       # 职责、边界、依赖、状态、风险
│       ├── requirements/ designs/ plans/ test/ operations/
│       └── attachments/
└── archive/
```

模块是可独立交付和验证的能力，例如设备固件、云平台、移动端、算法模型或生产测试工装；
它不等同于任意一个源码目录。跨模块接口始终放在 `integrations/`，不归属任一模块。

## 使用

将该仓库作为 `ai-workspace` skill 安装后，可直接请求：

```text
Use $ai-workspace to initialize AI context for this repository.
Use $ai-workspace to create the device-firmware module.
Use $ai-workspace to load the current project's release context.
```

也可直接调用脚本：

```powershell
python <skill-root>\scripts\init_aiwork.py D:\work\my-project
python <skill-root>\scripts\validate_aiwork.py D:\work\my-project
```

初始化不会覆盖既有 `.ai/`。模块目录在确认交付边界后按本文档结构逐步添加，不根据源码目录自动推断。

## 交付阶段

工作区用以下阶段表达当前交付位置：

```text
intake → discovery → confirmed → planned → implementing → verifying
→ ready_to_release → released → operating
```

每个阶段都必须有相应的记录和验证证据，具体准入/退出条件见
[workspace schema](references/workspace-schema.md)。`current.md` 是阶段和实时状态的唯一来源；
`issues.md` 是问题编号及状态的唯一来源。

## 模块与记录规则

- 只影响一个模块的需求、设计、计划和测试资料放进该模块。
- 跨模块目标放项目级 `requirements/`；接口、协议和数据模型放 `integrations/`，并由它作为该
  共享边界的事实权威（单方实现偏离即缺陷，契约只经该记录变更）。
- 规格（需求、决策、契约）是过程锚，代码与验证是事实锚：描述性事实以代码与验证为准，
  规范性意图以已确认记录为准；冲突时先区分记录过时（`superseded`）还是实现缺陷（`issues.md`）。
- 范围内需求（`approved`）必须具备**可测验收标准**：每条写清可观测结果与核验方式（命令、阈值
  或可比对现象），使 `done` 可客观判定；「工作良好」「已改进」等不可测表述不构成验收标准。
- 记录进入完成态（需求 `done`、测试 `passed`、决策 `accepted`）前必须挂可复算证据（哈希、
  命令与退出码、commit、报告），不得只写「已验证」；完成不等于发布批准。
- 每个阶段收口时用实际产物反向核对全部 `active` 记录：过时或已取代的标 `superseded`，
  实现偏离规范性意图的登记 `issues.md`。
- 使用稳定 ID 关联需求、计划、接口、测试、发布和问题，例如
  `REQ-device-001 → INT-telemetry-001 → TST-cloud-004`。
- 软件、硬件和混合模块遵循同一套流程；硬件模块在 `module.md` 补充 BOM、样机、采购、生产测试、
  认证或合规等适用约束。
- AI 可以起草和维护记录；范围承诺、架构接受、生产发布、采购及安全/合规风险接受必须保留人工确认。

## 开发与自检

```powershell
python -m py_compile scripts\init_aiwork.py scripts\inspect_ai_context.py scripts\validate_aiwork.py
python scripts\validate_aiwork.py <project-root>
```

本仓库仅维护 Codex/OpenAI 使用方式，不再维护 Claude 的安装、命令或兼容层。
