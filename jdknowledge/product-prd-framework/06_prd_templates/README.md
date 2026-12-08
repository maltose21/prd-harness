# 06 PRD 模板

本层是通用 PRD 模板骨架。域特有模板和写作铁律由 P3 基于 `03_domain_packs/<域>/` 补齐。

## 产物存档规范

- `prd_artifact_layout.md`：PRD 产物分阶段存档规范——任何路径产 PRD 都须把**独立初版正文**（`draft/v1.md`）与**独立终版正文**（`deliver/final.md`）分开存，禁止只留扁平单文件，供后续自动评分比对初版→终版演进。

## Claim Ledger 契约

- `main_prd_template.md` 已内置 `Claim Ledger(可溯源结论表)`，位于“待确认项”之前。
- PRD 中影响方案设计、技术实现、风险判断或验收口径的关键结论必须进入 `Claim Ledger`，并通过 `claim_id` 关联正文。
- 待确认项是 `Claim Ledger` 中 `confidence=to_confirm`、`review_status=needs_confirmation` 或 `human_confirm_required=true` 的子集，不再维护游离问题清单。
- 模板示例取自真实训练 PRD `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`，用于说明 `fact` 与 `derived_claim` 的填表方式；实际生成时必须替换为本 PRD 的真实来源。
