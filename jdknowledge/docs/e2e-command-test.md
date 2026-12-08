# P5 命令端到端只读验证记录

验证日期：2026-08-29

| 用例 | 命令 | 代表需求 | 读到的新库资产 | 产出结论 | 踩空 |
|---|---|---|---|---|---|
| ASK-001 | `/ask` | 营销豆过期规则是什么？ | finance + jobs 域包；`p2-marketingbeans-001`；`p2-points-expire-001`；通用 Reviewer + finance Reviewer | 能区分营销豆过期处理、普通豆过期扣减/查询、异步任务、缓存清理、重试和对账 | 无缺文件；命令已处理 PM 入口阶段旧描述冲突 |
| EXTRACT-001 | `/extract` | 返豆黑名单新增 | shoppingbeans 域包；`p2-admin-shoppingbeans-jd-local-001`；通用 Reviewer；shoppingbeans 检查清单 | 能提取主域、复合需求类型、Plus/大盘分拆、黑名单状态、来源、操作人、生效和预返/实返影响 | 无缺文件；能力地图是粗粒度能力，细规则回落域包和 system facts |

## 执行方式

- 当前仓库的 slash command 是 `commands/*.md` 指令适配器，不是可直接 shell 执行的脚本。本次按命令文件的必读、域包路由、能力地图和 Reviewer 步骤逐项只读执行。
- 验证命令没有读取 `legacy/`；没有修改域包、system facts 或能力地图正文。
- 发现命令内个别 Reviewer/路由文件曾使用短相对名，已修成完整路径并并入命令升级提交，再继续验证。

## ASK-001：`/ask 营销豆过期规则是什么？`

### 读取路径

- 命令入口：`commands/ask.md`。
- 阶段与阻塞：`docs/PROGRESS.md` 显示 P5 已完成 7 域，`asset`、`asset-shop` 继续 `BLOCKED`。
- 路由依据：`product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md` 将营销豆、余额、流水归 finance，将过期、任务、补偿归 jobs。
- 域包：`product-prd-framework/03_domain_packs/finance/README.md`、`product-prd-framework/03_domain_packs/finance/01_scope_and_boundary.md`、`product-prd-framework/03_domain_packs/finance/10_system_fact_links.md`、`product-prd-framework/03_domain_packs/jobs/README.md`、`product-prd-framework/03_domain_packs/jobs/04_process_and_flows.md`。
- 能力地图：`capability-map/capability-index.yaml` 命中 `p2-marketingbeans-001`（营销豆消费回滚与过期处理）和 `p2-points-expire-001`（普通豆过期扣减与过期查询通知）。
- 系统事实：`applications/marketingbeans/system_facts/business-rules.md`、`applications/points-expire/system_facts/business-rules.md`。
- Reviewer：`product-prd-framework/07_reviewers/common_prd_reviewer.md`、`product-prd-framework/07_reviewers/domain_reviewers/finance_prd_reviewer.md`、`product-prd-framework/03_domain_packs/jobs/07_review_checklist.md`。

### 代表性产出

- 营销豆过期不能直接套普通京豆过期口径：营销豆侧有消费回滚、过期明细、余额更新和缓存清理；普通豆过期侧是批量扣减、年度余额更新、失败重试和余额比对。
- 产品回答必须拆清三层：营销豆自身过期处理、普通豆过期扣减/查询服务、用户可见余额/流水/提醒口径。
- 异步任务不能写成提交即同步完成；需要说明处理中、失败重试、最终一致性和对账。
- 逆向或回滚场景要保留原活动、原交易和过期后的处理口径，不能默认全额恢复为可用余额。

### 踩空记录

- 文件存在性：必读域包、能力地图、system facts、Reviewer 全部存在。
- 旧阶段文字：`product-prd-framework/PM_AGENT.md` 仍有旧阶段说明，但命令入口已明确阶段冲突以 `docs/PROGRESS.md` 和本命令为准；本次输出未被旧说明覆盖。

## EXTRACT-001：`/extract 返豆黑名单新增`

### 读取路径

- 命令入口：`commands/extract.md`。
- 输入提纯：`product-prd-framework/01_input_intake/brd_clarification_checklist.md`。
- 路由依据：`product-prd-framework/02_requirement_taxonomy/requirement_types.md`、`product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`。
- 域包：`product-prd-framework/03_domain_packs/shoppingbeans/README.md`、`product-prd-framework/03_domain_packs/shoppingbeans/01_scope_and_boundary.md`、`product-prd-framework/03_domain_packs/shoppingbeans/03_requirement_taxonomy.md`、`product-prd-framework/03_domain_packs/shoppingbeans/05_decision_trees.md`、`product-prd-framework/03_domain_packs/shoppingbeans/07_review_checklist.md`、`product-prd-framework/03_domain_packs/shoppingbeans/10_system_fact_links.md`。
- 能力地图：`capability-map/capability-index.yaml` 命中 `p2-admin-shoppingbeans-jd-local-001`（购物返豆/商业化积分后台与任务）。
- 系统事实：`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`、`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`。
- Reviewer：`product-prd-framework/07_reviewers/common_prd_reviewer.md` + shoppingbeans 域包检查清单。

### 代表性产出

- 主域：shoppingbeans；辅助域：暂无强制命中，若后续涉及发豆/扣回再接 finance。
- 需求类型：复合型，包含决策类（Plus/大盘/两者）、状态流转类（启用、停用、来源、生效）、消费写类（新增/批量上传/校验）、展示聚合类（列表、筛选、操作记录）。
- 改动点：新增或扩展返豆黑名单配置入口；需要写清黑名单对象、来源、操作人、重复校验、生效时间、停用限制、列表字段、预返和实返影响。
- 问题点：输入只说“返豆黑名单新增”，未说明 Plus 还是大盘、店铺还是 SKU、单条还是批量、是否含风控来源；默认先按“人工新增购物返豆黑名单，Plus 与大盘分开配置，不混成一条规则”继续，后续不对再改。

### 踩空记录

- 文件存在性：必读输入、路由、shoppingbeans 域包、能力地图、system facts、Reviewer 全部存在。
- 能力粒度：能力地图当前命中的是 `购物返豆/商业化积分后台与任务` 粗粒度能力，未单列“返豆黑名单新增”细能力；本次按命令规则回落 shoppingbeans 域包和 system facts，未编造能力 ID。
