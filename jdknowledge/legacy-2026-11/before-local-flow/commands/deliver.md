---
description: P5 交付版入口 — 压缩草稿、保留来源、Reviewer 复核
argument-hint: PRD 草稿或需求文本
allowed-tools: ["Read", "Grep", "Bash"]
---

# /deliver — P5 新库交付版入口

## 调用 skill（先于一切文档阅读）

调用 `jdbean-deliver-pipeline` skill（`skills/jdbean-deliver-pipeline/`），由 skill 指引裁剪交付版；禁止跳过 skill 直接手写。


## 聚焦正文契约（写作/修订/审核均适用）

先读 `product-prd-framework/prd-writing-contract.md`。本节优先于下文旧的“每功能点逐槽展开/章节齐全即完整”写法；事实核验、来源、类型因子、原型和确认流程照常执行。
- 同一功能的目标、输入、处理、输出及异常集中在一个正文位置；不再按“用户场景/功能简述/输入/规则/边界/异常/输出/补充说明”分别复述。用一张适用的规则/状态表承载，必要差异就地补。
- 总览只导航，验收只增加可执行的条件与预期。因子检查、拆分依据、溯源和审核记录按现有reasoning/process/Claim Ledger契约保存，不复述进业务正文。
- 类型/架构/人群不同先判断是否真的存在独立目标或交付差异；相同规则用共用规则+差异，不因不同调用方、字段或生命周期阶段就复制整段。
- 审核按关键规则覆盖与可测性判完整：一个表格可同时满足输入、结果、边界、异常检查。没有独立小标题不算遗漏；正文已有结论不要求换个标题再写。语义重复应指出两处原文、保留位置与须保留差异，修复后复核。
- 交付前实际运行 `python3 hooks/check_prd_focus.py "<正文路径>"` 并复核候选；零候选不等于无同义复述，Reviewer仍须人工语义核对。
- 去重后逐条对账原需求、用户回答、上游产物：对象、条件、数值、先后顺序、否定和失败结果均保留。不得借“精简”删掉资金/权益约束、补偿/兼容或项目要求的验收/原型。


> 当前按 P5 新库执行：基于已路由的域包和能力地图，把草稿压缩成产品交付版，并用 Reviewer 确认来源、边界和业务语言。`legacy/` 只作历史归档，不得作为新结论来源。
>
> **两条路径**（2026-09-29 实战校准）：① 有草稿 → 从 draft 裁剪（本命令主流程）；② 有需求材料无草稿 → **从 extract 结果 + PM 语感基准直出交付版**（跳过膨胀的中间稿）。路径 ② 已在 PRD-011（24 行）/008（49 行）/SKU 黑名单（47 行）验证：直出比"先生成 328 行再裁"更接近 PM 想要的形态。

> **PM 语感基准（2026-09-29 实战校准）**：`product-prd-framework/06_prd_templates/delivery_prd_template.md` 新增"PM 语感基准"节——极简为默认（简单联动两章、配置类 50 行内、复杂多链路 100-200 行）、零生成期标注、零方法论表演、结论直给、一件事只讲一次、源码实锤优于口述。已按 PRD-011（24 行）/008（49 行）/SKU黑名单（47 行）三个实战任务验证。

## 必读

1. `docs/PROGRESS.md`：确认当前阶段和阻塞仓库。
2. `product-prd-framework/PM_AGENT.md`：读取输出标注和禁用事项；若阶段描述与 `docs/PROGRESS.md` 冲突，以 `docs/PROGRESS.md` 和本命令为准。
3. `product-prd-framework/output_style_rules.md`（草稿态 vs 交付态区分）。
4. `product-prd-framework/06_prd_templates/delivery_prd_template.md`（交付版骨架 + 裁剪清单）和 `review_summary_template.md`。
5. `product-prd-framework/07_reviewers/common_prd_reviewer.md` 和 `product-prd-framework/07_reviewers/output_compressor.md`。
6. 草稿命中的 `product-prd-framework/03_domain_packs/<域>/06_prd_writing_rules.md`、`product-prd-framework/03_domain_packs/<域>/07_review_checklist.md`、`product-prd-framework/03_domain_packs/<域>/10_system_fact_links.md`。

## 交付版裁剪（草稿 → 交付定稿）

交付版是 PM 直接发出去的定稿，按 `delivery_prd_template.md` 从草稿裁剪。核心：**剥离全部生成期脚手架，只留业务结论**。

去掉：整个 `Claim Ledger` 章节、正文 `详见 C0xx` 引用、规则/影响表的"依据/来源"列、风险表的"应对"列、源码公式（能"同现状"就不铺）、研发能自查的工程契约（入参/接口校验/幂等键选型）。

保留：背景目标、范围、场景（结论直给）、规则本身、流程图、上下游影响、风险说明、`BLOCKED` 项。

**待确认项收敛**：草稿的全集只留"真正卡上线、PM/上游必须拍板"的（如上游新增枚举、跨系统字段契约）；研发能自决的、评审会顺带过的、已查证有结论的一律砍掉。

> 草稿的 Claim Ledger、依据列、源码锚点**不删只转**：留在 `docs/prd/{prd_id}/draft/`（内部质检 + 过 `hooks/validate-prd-source-coverage.sh`），交付版落 `deliver/final.md`。/harvest 知识采集必须用带标注的 draft 版，不是去标注的 final。

## 域包路由

- 若输入已明确主域，沿用草稿的主辅域并只补读对应域包。
- 若输入未明确主域，按 `product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md` 在 finance、jobs、budget、mall、board、sep、shoppingbeans 七域中重判。
- 涉及 finance 主域时追加 `product-prd-framework/07_reviewers/domain_reviewers/finance_prd_reviewer.md`。

## 能力地图使用

- 交付版不重新扩写链路；只核对草稿中的影响范围是否能在 `capability-map/capability-index.yaml` 找到依据。
- 如果草稿写了能力、系统或上下游但能力地图无证据，标为“需补证据”或 `BLOCKED`，不得压成已确认。
- 命中 `asset` 或 `asset-shop` 时保留 `BLOCKED`，不得删除阻塞项。

## Reviewer 使用

- 必须使用 `product-prd-framework/07_reviewers/common_prd_reviewer.md` 检查来源、业务语言、确认点和交付完整性。
- 必须使用命中域包 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md`；finance 主域追加专项 Reviewer。
- 最终用 `product-prd-framework/07_reviewers/output_compressor.md` 合并重复风险，不删除关键来源和阻塞项。

## 输出规则

- 先给交付结论，再给本期做/不做、关键规则、影响范围、风险和确认点。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。
