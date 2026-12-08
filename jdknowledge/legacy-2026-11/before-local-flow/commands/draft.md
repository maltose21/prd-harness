---
description: P5 PRD 草稿入口 — 域包构稿、能力地图定影响、Reviewer 攻击
argument-hint: 需求或问题文本
allowed-tools: ["Read", "Grep", "Bash"]
---

# /draft — P5 新库 PRD 草稿入口

## 调用 skill（先于一切文档阅读）

1. 调用 `jdbean-prd-writer` skill（`skills/jdbean-prd-writer/`）撰写 PRD 正文。
2. 调用 `jdbean-prd-reviewer` skill（`skills/jdbean-prd-reviewer/`）独立反向验证。
3. Writer-Reviewer loop：写 → 审 → 改 → 再审，写最多 3 轮、独立评审最多 2 轮；达上限走诊断闸，区分不可降级阻塞项与可降级确认项。禁止跳过 skill 直接手写。


## 聚焦正文契约（写作/修订/审核均适用）

先读 `product-prd-framework/prd-writing-contract.md`。本节优先于下文旧的“每功能点逐槽展开/章节齐全即完整”写法；事实核验、来源、类型因子、原型和确认流程照常执行。
- 同一功能的目标、输入、处理、输出及异常集中在一个正文位置；不再按“用户场景/功能简述/输入/规则/边界/异常/输出/补充说明”分别复述。用一张适用的规则/状态表承载，必要差异就地补。
- 总览只导航，验收只增加可执行的条件与预期。因子检查、拆分依据、溯源和审核记录按现有reasoning/process/Claim Ledger契约保存，不复述进业务正文。
- 类型/架构/人群不同先判断是否真的存在独立目标或交付差异；相同规则用共用规则+差异，不因不同调用方、字段或生命周期阶段就复制整段。
- 审核按关键规则覆盖与可测性判完整：一个表格可同时满足输入、结果、边界、异常检查。没有独立小标题不算遗漏；正文已有结论不要求换个标题再写。语义重复应指出两处原文、保留位置与须保留差异，修复后复核。
- 交付前实际运行 `python3 hooks/check_prd_focus.py "<正文路径>"` 并复核候选；零候选不等于无同义复述，Reviewer仍须人工语义核对。
- 去重后逐条对账原需求、用户回答、上游产物：对象、条件、数值、先后顺序、否定和失败结果均保留。不得借“精简”删掉资金/权益约束、补偿/兼容或项目要求的验收/原型。


> 当前按 P5 新库执行：用 7 域知识包和 PRD 模板生成产品级草稿，用能力地图定系统影响，用 Reviewer 做结构、来源和资损风险反查。`legacy/` 只作历史归档，不得作为新结论来源。

## 写正文前的前置条件（不满足会被硬拦）

`docs/prd/<prd_id>/process/source-lookup-record.md` 必须已存在、且第 1 部分有真实数据行。这份清单由 `/extract` 阶段边查知识库边产出，模板在 `product-prd-framework/06_prd_templates/source_lookup_record_template.md`。

缺它或只有模板占位，`draft/v{N}.md` 和 `deliver/final.md` 的写入会被 BLOCK。**正确做法是回到 `/extract` 把查找记录补全，不是绕过门禁或临时补一份凑数**——标「查到」的文件必须在读取账本里有访问记录，倒着填会被挡住。

自检：`python3 hooks/check_source_lookup.py docs/prd/<prd_id>/draft/v1.md`

## 必读

1. `docs/PROGRESS.md`：确认当前阶段和阻塞仓库。
2. `product-prd-framework/PM_AGENT.md`：读取 PM 入口原则；若阶段描述与 `docs/PROGRESS.md` 冲突，以 `docs/PROGRESS.md` 和本命令为准。
3. `product-prd-framework/06_prd_templates/main_prd_template.md` 和 `context_pack_template.yaml`。
4. `product-prd-framework/02_requirement_taxonomy/requirement_types.md`、`product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`、`product-prd-framework/02_requirement_taxonomy/filling_modes.md`。
5. `capability-map/capability-index.yaml`。
6. 命中的 `product-prd-framework/03_domain_packs/<域>/README.md`、`product-prd-framework/03_domain_packs/<域>/03_requirement_taxonomy.md`、`product-prd-framework/03_domain_packs/<域>/04_process_and_flows.md`、`product-prd-framework/03_domain_packs/<域>/05_decision_trees.md`、`product-prd-framework/03_domain_packs/<域>/06_prd_writing_rules.md`、`product-prd-framework/03_domain_packs/<域>/10_system_fact_links.md`。

## 域包路由

- finance：京豆核心资产、余额、流水、发放、扣减、营销豆。
- jobs：过期、定时任务、批处理、预警、迁移、回刷。
- budget：预算、额度、预算账户、预算占用与释放。
- mall：积分商城兑换、商品、库存、订单履约消费。
- board：数据看板、统计报表、前端展示口径。
- sep：商业化积分、SEP 下游消费方、渠道积分。
- shoppingbeans：购物返豆、返豆黑名单、Plus/大盘返豆、订单返豆台账。

## L0 索引检索（规则级精确获取）

回答/分析涉及具体业务规则时，先查 L0 索引再读原文，不整文件加载：

```bash
bash hooks/query-cards.sh <业务关键词>              # 语义通道：多词 AND
bash hooks/query-cards.sh --anchor <代码符号>          # 精准通道：反查规则卡
bash hooks/query-cards.sh --repo <仓> <关键词>        # 路由命中仓后收窄
```

输出 `path<TAB>line<TAB>end_line<TAB>id<TAB>title`，按 `Read(path, offset=line, limit=end_line-line+1)` 精确读。索引 miss 再 Grep system_facts 兜底。

## 能力地图使用

- 草稿中的影响范围、系统职责、上下游关系必须先查 `capability-map/capability-index.yaml`。
- 写账、逆向、任务、配置、展示类需求都要把能力地图结果回填到“影响范围”和“风险”。
- 命中 `asset` 或 `asset-shop` 时只写 `BLOCKED` 和缺源码原因，不补资产侧规则。

## Reviewer 使用

- 草稿完成后必须跑 `product-prd-framework/07_reviewers/common_prd_reviewer.md`。
- 命中域逐一使用域包 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md`；finance 主域追加 `product-prd-framework/07_reviewers/domain_reviewers/finance_prd_reviewer.md`。
- 评审摘要按 `product-prd-framework/07_reviewers/output_compressor.md` 输出人类评审版。

## 输出规则

- 只写产品级 PRD，不写研发方案、类名、接口名、表名或状态码。
- 关键规则必须带来源：域包、能力地图、`applications/<仓>/system_facts/`、训练 PRD 或 PM 已确认材料。
- 必须按 `product-prd-framework/06_prd_templates/main_prd_template.md` 输出 `Claim Ledger(可溯源结论表)`；正文关键结论引用 `claim_id`，待确认项只能来自 `Claim Ledger` 中需人工确认的 claim。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
