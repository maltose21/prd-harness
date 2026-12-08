# Card PRD All-in-One 包边界说明

`card-prd-allinone/` 是历史便携式单包实验交付物，不是当前 RealPRD plugin 的运行入口，也不会通过 `.codex-plugin/plugin.json` / `.claude-plugin/plugin.json` 暴露为活跃 skill。

## 使用边界

- **不作为当前执行入口**：当前 RealPRD 仍以 `commands/` + `skills/card-*` + `hooks/` + `knowledge/` 的 skill-first 编排为准；PRD/知识任务必须先调用对应 owning skill。
- **不替代知识库**：该包内嵌的 `knowledge/` 是打包时快照，可能落后于仓库当前 `knowledge/`，不得作为当前业务事实源或 Core 真相源。
- **不绕过门禁**：该包不代表当前写入前/写入后/结束前 L0 安全网；需要重新产品化时，必须先按当前硬规则、知识写入确认、上线后 harvest 门槛和产品级 PRD 语言要求重新校准。

## 冲突处理

若本目录内容与当前 `AGENTS.md` / `CLAUDE.md`、`commands/`、`skills/`、`hooks/` 或 `knowledge/` 冲突，以当前 RealPRD plugin 为准。
