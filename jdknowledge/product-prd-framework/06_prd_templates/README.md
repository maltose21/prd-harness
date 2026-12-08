# 06 PRD 模板

本层是通用 PRD 模板骨架。域特有模板和写作铁律由 P3 基于 `03_domain_packs/<域>/` 补齐。

## 产物存档规范

- `prd_artifact_layout.md`：PRD 产物分阶段存档规范——任何路径产 PRD 都须把**独立初版正文**（`draft/v1.md`）与**独立终版正文**（`deliver/final.md`）分开存，禁止只留扁平单文件，供后续自动评分比对初版→终版演进。

## Claim Ledger 与过程证据

- 现行正文使用 `prd-by-type.md`，不强制设置 Claim Ledger 或通过 `claim_id` 关联正文。
- 需要 Claim Ledger 的项目事实留在本需求 `process/` 的来源与决策记录中；独立 reviewer 按 `process/` 证据、原话和正文落点评审。
- `main_prd_template.md` 中的 Ledger 仅保留为历史格式示例，不是现行正文骨架；旧正文 Ledger 专项校验不再接入 `verify-all.sh`。
- 历史模板示例取自真实训练 PRD `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`，用于说明 `fact` 与 `derived_claim` 的填表方式；实际留证时必须替换为本 PRD 的真实来源。
