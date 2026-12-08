# Validation 记录边界说明

`docs/prd-sources/validation/` 存放历史方法论审计、对抗验证和阶段性判定记录。它用于追溯 RealPRD 思维框架如何演进，不是当前业务事实源，也不是当前执行指令源。

## 使用边界

- **不可直接执行**：本目录中的任务清单、修复建议、文件行号、agent/subagent 口径和旧平台术语只代表当时审计语境，不得绕过当前 `commands/`、`skills/`、`hooks/`、`knowledge/process/` 执行。
- **不可当事实源**：业务事实仍以 `knowledge/core/`、`knowledge/modules/`、`knowledge/domain/` 和 `knowledge/judgment-cards/` 为准；本目录只能作为研究证据或反例来源。
- **不可静默沉淀**：从验证记录发现可恢复规则时，只输出候选和证据；落地必须经用户确认后按证据来源走 `/ground-check` 分流，再由 `/distill`、`/learn`、`/intake`、`/sync-core` 或满足上线门槛后的 `/harvest` 执行。

## 冲突处理

若本目录内容与当前项目规则冲突，以当前 `AGENTS.md` / `CLAUDE.md`、`commands/`、`skills/`、`hooks/`、`knowledge/` 为准。
