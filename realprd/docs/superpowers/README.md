# Superpowers 文档边界说明

`docs/superpowers/` 存放历史设计 spec 和落地 plan，用于追溯 RealPRD 能力演进、设计取舍和已做/未做方案。它不是当前业务事实源，也不是当前执行指令源。

## 使用边界

- **只读参考**：这里的 spec/plan 可能已被实现、部分实现、改写或废弃；使用前必须回到当前代码、命令、skill、hook 和知识库核验。
- **不当操作指令**：旧计划中的命令、路径、文件行号或 `git` 步骤只代表当时语境，不得不经核验直接执行。
- **事实来源**：业务事实仍以 `knowledge/core/`、`knowledge/modules/`、`knowledge/domain/` 和 `knowledge/judgment-cards/` 为准。
- **变更路由**：若从历史设计中发现可恢复或可沉淀的改进，只输出候选和证据；落地必须经用户确认后走对应 owning command。

## 冲突处理

若本目录内容与当前 `commands/`、`skills/`、`hooks/`、`rules/`、`knowledge/` 或 `AGENTS.md` 冲突，以当前工程事实为准，并把冲突记录为待确认事项。
