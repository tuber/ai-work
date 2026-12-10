# AI 项目交付上下文

本目录保存由 Codex/OpenAI 辅助维护的项目交付上下文。它只保存跨会话需要恢复的简明、
可追溯记录；代码、构建产物、原始日志和任务系统仍以项目原有工具为准。

## 开始工作

1. 完整读取 `manifest.yaml`、`project.md`、`current.md` 和 `issues.md`。
2. 读取当前模块的 `module.md`，再按任务选择性读取直接关联的需求、接口、决策和验证资料。
3. 归档内容只用于历史追溯，不得覆盖活跃状态。
4. 仅要求加载上下文时保持只读，报告状态后停止。

## 记录归属

- `project.md`、`roadmap.md`、`current.md` 和 `issues.md` 是项目级状态记录。
- `requirements/`、`decisions/`、`plans/`、`designs/`、`test/`、`releases/` 和 `operations/`
  保存项目级或跨模块记录。
- `modules/<module>/module.md` 定义一个独立交付模块的职责、边界、依赖和风险；其下目录保存
  仅影响该模块的需求、设计、计划、测试和运行资料。
- `integrations/` 保存模块间接口、协议和数据契约，不归属任一实现模块。
- `attachments/` 只保存被记录引用的附件；`archive/` 保存被替代或已完成的历史材料。

模块按可独立交付和验证的能力划分，例如设备固件、云平台、移动端、算法模型或生产测试工装，
而不是简单照搬源码目录。

## 写回规则

- 有验收条件的目标写入 `requirements/`；已确认的重要取舍写入 `decisions/`。
- 计划、设计、测试证据、发布和运行记录分别写入对应目录。
- 使用稳定 ID 关联记录，如 `REQ-device-001 → INT-telemetry-001 → TST-cloud-004`。
- 缺陷、风险和待决事项写入 `issues.md`；当前进度、阻塞、下一步和验证摘要只写入 `current.md`。
- 不删除历史记录；使用 `superseded` 或归档保留其替代关系。

每次更新都应先更新业务记录和问题，再写入验证证据，最后更新 `current.md`。代码、配置和
成功验证优先于过期笔记。
