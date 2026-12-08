# 积分商城 PRD

在本项目会话中提供需求原文并提出“帮我写 PRD”。主流程保存原文和编号清单，逐项查项目知识库，关键口径无法确定时主动询问，按类型写草稿，并交给独立 reviewer。

- [生成与续跑](docs/prd-flow.md)
- [需求清单入口](common/skills/sep-extract-pipeline/SKILL.md)
- [项目规则](AGENTS.md)

文档保存在 `docs/prd/<需求ID>/`。初稿和评审意见在 draft/，证据在 process/，已审交付在 deliver/。积分商城生成 Markdown 和 Word 两份。

运行 `bash tests/run-prd.sh` 验证当前生成流程。此前的维护说明保存在 [历史资料](legacy-2026-11/before-local-flow/AGENTS.md)。
