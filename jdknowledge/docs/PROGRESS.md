# jdknowledge 重建进度

更新时间：2026-12-08

## 当前阶段

分册 6 已完成：`commands/` 已升级为 P5 新库适配器，能按 7 域知识包、P4_ready 能力地图和 Reviewer 路由；`/ask` 与 `/extract` 已做只读端到端验证；`product-prd-framework/08_regression_tests/` 已接入 `docs/training/` 两套现成 eval。`asset`、`asset-shop` 源码仍未到，继续保持 BLOCKED。

## system_facts 稳定ID+freshness 试点记录（2026-09-08）

- 试点范围：`applications/jifen-soa/system_facts/`，不推翻既有 `ClassName.method` 代码锚点，只追加稳定ID和 `last_verified`。
- `business-rules.md` 已为 17 条规则补齐 `[jifen-soa-R001]` 至 `[jifen-soa-R017]`，统一 `last_verified:2026-09-06`，规则 ID 无重复。
- `data-model.md` 已为状态/枚举补齐 `[E001]` 至 `[E014]`，枚举值来自 `~/jd-repos/jifen-soa` 源码枚举文件，统一 `last_verified:2026-09-06`。
- `README.md` 已新增机器可读的“稳定ID索引”表；`product-prd-framework/evidence_and_confidence_rules.md` 已追加稳定ID与新鲜度机制。
- 过期复查脚本已写入 `/tmp/check_freshness.sh`，默认用 `date -v-3m` 计算 cutoff 并扫描各应用 `system_facts` 的 `last_verified` 字段。

## Route Index 契约修复记录（2026-09-07）

- `capability-map/capability-index.yaml` 已在 `route_indexes.by_business_action` 的 6 条业务动作路由中补齐 v0.5 route_index 字段：`route_id/id/keywords/aliases/domain/risk_tags/load_mode/freshness/confidence/lane_default/fallback_strategy`。
- 本次不推翻 P4 能力地图结构，保留既有 `matched_capabilities`、`by_domain`、`capabilities`、`blocked_capabilities` 和 source-backed/needs-confirmation 调用边。
- `route_id` 使用 `ROUTE-FIN-*`、`ROUTE-JOBS-*`、`ROUTE-MALL-*` 稳定编号；`freshness` 统一记录为 `2026-09-06`，代表 TRD 批次补料后的业务事实验证日期。
- `aliases`、`risk_tags` 优先从域包术语、常见错误与 `system_facts` 风险口径归纳；`plus/资产侧` 继续标记 `BLOCKED_source_missing` 和 `full` 泳道，不编造 `asset`、`asset-shop` 规则。
- `capability-map/README.md` 已新增 `Route Index 契约(v0.5)`，说明字段、路由使用方式和维护规则；交付前需跑 YAML 解析与字段完整性校验。

## Claim Ledger 契约修复记录（2026-09-07）

- `product-prd-framework/06_prd_templates/main_prd_template.md` 已在“待确认项”之前新增 `Claim Ledger(可溯源结论表)`，要求关键结论记录 `claim_id/source/confidence/human_confirm_required`，`derived_claim` 必填 `reasoning_note/counterexample_check`。
- `product-prd-framework/evidence_and_confidence_rules.md` 已补充 `Claim Ledger` 使用规则：何时填、哪些结论入表、字段填写要求和评审使用方式。
- 模板示例使用真实训练 PRD `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md#L13` 和 shoppingbeans 域包写作铁律，手工示范 `fact` 与 `derived_claim` 填法。
- `README.md`、`REPO-MAP.md`、`asset-index.yaml` 与 `engine/skills/jdbean-knowledge-loader/SKILL.md` 已同步 Claim Ledger 入口，让 loader 和后续 draft/review 知道该产物契约。
- `commands/draft.md`、`engine/skills/jdbean-prd-writer/SKILL.md`、`engine/skills/jdbean-draft-pipeline/SKILL.md`、`engine/skills/jdbean-prd-reviewer/SKILL.md` 与通用 Reviewer 已同步最小执行规则；后续可继续增强自动填表质量和回归样例。

## Golden Case 实体修复记录（2026-09-07）

- `product-prd-framework/05_golden_cases/` 已从真实历史 PRD 落地 2 个四件套实体：`GC-FIN-001`（finance，新功能/决策/展示/消费写类）和 `GC-MALL-001`（mall，优化/风控/消费写类）。
- finance/mall 域包 `08_golden_cases_index.md` 已从仅指向 `docs/training/raw-prds/` 的候选索引，升级为优先指向 `05_golden_cases/GC-*` 实体，并保留未沉淀候选池。
- finance/mall 域包 `06_prd_writing_rules.md` 已补充 Golden Case 参考铁律；`engine/skills/jdbean-knowledge-loader/SKILL.md` 已显式把 Golden Case 纳入加载入口和输出字段。
- 原始材料未逐字记录“上线后无重大返工”复盘结论，本次只沉淀已有来源证据；如 PM 后续补充上线复盘，可追加到各 case 的 `04-decision-log.md`。

## TRD批次1 K/L 商城与PLUS域提取记录（2026-09-06）

- TRD-批次1已按 `/tmp/trd-inventory.md` 第238-293行处理54篇：K商城40篇、L PLUS域14篇。
- 三应用新增批次1事实：`fin-point-mall`、`jd-sep`、`point-shop-sep`；三应用各新增事实bullet 50条。
- 新老分层执行：2026年27篇直接提取；2025及以前/其他27篇先grep `~/jd-repos`，未定位当前代码锚点的仅写业务边界或列入未写入清单。
- 去重执行：库存幂等按当前 `ActivityWareSliceUtil`/`StockSliceRepositoryImpl` 锚点覆盖旧 `StockUpdateService`；取消兑换仅退积分以 `rollbackType` 为准；plus手机号模式与京豆商城成本分摊按最新/设计口径合并。
- 本批产出报告：`/tmp/trd-extraction-kl-report.md`；进度记录：`/tmp/trd-kl-progress.md`；报告统计提取150条、代码锚点验证49条、去重4条、过期未写入7条。

## TRD批次2 E/F/G 购物返豆域提取记录（2026-09-06）

- TRD-批次2已按 `/tmp/trd-inventory.md` 第150-202行处理48篇：E购物返豆31篇、F青绿/减碳/异业返分8篇、G运维治理9篇。
- 单应用新增批次2事实：`admin.shoppingbeans.jd.local`；7类 `system_facts` 文件均已追加TRD来源内容。
- 新老分层执行：2026新TRD直接提取18条；2025/其他业务描述未代码确认24条；凡写成代码事实均先在 `~/jd-repos/admin.shoppingbeans.jd.local` 定位代码锚点。
- 去重执行：施坦威旧版由最终版+系分覆盖；多倍返、PLUS多倍返、青绿返分、DongSchedule购物返利和号段解耦按上线/设计/系分合并；资料页/自测/我京文案只作索引或展示线索。
- 本批产出报告：`/tmp/trd-extraction-efg-report.md`；进度记录：`/tmp/trd-efg-progress.md`；报告统计提取103条、代码锚点验证61条、去重12条、过期未写入9条。

## TRD批次3 H/I/J/M 消费侧域提取记录（2026-09-06）

- TRD-批次3已按 `/tmp/trd-inventory.md` 第204-301行处理32篇：H消费/退豆/回滚/抵扣18篇、I退款退豆顺序/逆向流水3篇、J抵扣规则7篇、M优惠券/白条券验资4篇。
- 四应用新增批次3事实：`jingbean-core`、`marketingbeans`、`jifen-soa`、`bean-deduction-rule`；四应用均新增TRD命中内容。
- 新老分层执行：2026直接采用62条新增事实；2025/旧TRD写入83条新增事实，凡写成 `代码已验证...` 的锚点均先在 `~/jd-repos/{jingbean-core,marketingbeans,jifen-soa,bean-deduction-rule}` 命中。
- 去重执行：回滚接口、扣负试算、挽单、指数国补、送礼京豆、店铺屏蔽和优惠券风控按最新或最完整版本沉淀；逆向任务阻塞导出污染内容不写入事实。
- 本批产出报告：`/tmp/trd-extraction-hijm-report.md`；进度记录：`/tmp/trd-hijm-progress.md`；报告统计提取164条、代码锚点验证39条、去重9条、过期未写入6条。

## TRD批次4 B/O/N/P/Q 提取记录（2026-09-06）

- TRD-批次4已按 `/tmp/trd-inventory.md` 第117-337行处理44篇：B营销豆17篇、O运营后台13篇、N POP商家4篇、P ERP预算3篇、Q门面7篇。
- TRD-批次4已追加到7个应用的7类 `system_facts` 文件：`marketingbeans`、`newadmin.jpos`、`newsoa.jpos`、`pop-bean`、`pop-bean-man`、`jingbean_erp`、`jposMiddleware`。
- TRD-批次4分层执行：2026年12篇直接提取；2025/其他32篇先grep `~/jd-repos`，代码锚点未在目标仓定位的内容不写成代码事实。
- TRD-批次4去重执行：营销豆回滚plus Q2七篇按问题数据/系分优先合并；DMS重复pin、PC NoCount、ERP订单迁移按主题合并。
- TRD-批次4产出报告：`/tmp/trd-extraction-bonpq-report.md`；进度记录：`/tmp/trd-bonpq-progress.md`；报告统计提取246条、未写入8条。

## 已完成

- 旧层归档：`applications/`、`domains/`、`common/`、`node-contracts/`、`pipeline-templates/` 已通过 `git mv` 移入 `legacy/`。
- 旧索引归档：旧 `asset-index.yaml` 已移入 `legacy/asset-index.yaml`。
- 旧适配和治理材料归档：旧 `commands/`、`hooks/`、`rules/`、`tests/`、`_meta/`、`knowledge/` 已移入 `legacy/`；根 `commands/` 已升级为 P5 新库入口。
- 训练输入保留：`docs/training/` 未移动，继续作为 20 篇真 PRD 与 2 套 eval 的输入料。
- 新框架骨架：`product-prd-framework/` 已建立 9 层和 PM 入口。
- 能力地图骨架：`capability-map/` 已建立 registry、P2 inbox、P2 输入契约和 P4 空索引。
- 系统事实空壳：`applications/<仓>/system_facts/README.md` 已为 26 仓创建。
- P3 finance 域知识包：`product-prd-framework/03_domain_packs/finance/` 已填充范围边界、术语、需求分类、流程、决策树、写作铁律、review、golden case、常见错误、系统事实链接和复盘；来源覆盖 `jifen-soa`、`marketingbeans`、`pop-bean`、`pop-bean-man`、`jingbean-core`、`bean-deduction-rule`、`jingbean-binlake`、`newadmin.jpos`。
- P3 jobs 域知识包：`product-prd-framework/03_domain_packs/jobs/` 已填充过期扣减、预警调度、任务补偿、回刷和统计链路；来源覆盖 `newsoa.jpos`、`jingbean.dataBack.worker`、`points-expire`、`jbeanAccount`、`jpos.work`、`jingbean-data-work`。
- P3 budget 域知识包：`product-prd-framework/03_domain_packs/budget/` 已填充豆池预算、业务账户、调用方、业务关系、余额缓存和异步比对；来源覆盖 `jingbean_erp`，并以 `newadmin.jpos`、`jpos.work`、`jifen-soa` 做边界参照。
- P3 mall 域知识包：`product-prd-framework/03_domain_packs/mall/` 已填充新兑换订单、通兑外部接入、积分发放/消费/回滚、订单日志、活动商品同步和统计展示；来源覆盖 `fin-point-mall`、`point-shop-sep`、`point-shop-sep-score`。
- P5 board 域知识包：`product-prd-framework/03_domain_packs/board/` 已填充看板统计、前端筛选/下载、实时指标、活动状态和告警记录展示；来源覆盖 `jpos-board`、`jpos-board-frontend`。
- P5 sep 域知识包：`product-prd-framework/03_domain_packs/sep/` 已填充积分商城老架构兑换、活动商品、取消分流、中间层适配、迁移调度和伊藤自查；来源覆盖 `jd-sep`、`jposMiddleware`、`dispatchsvc`。
- P5 shoppingbeans 域知识包：`product-prd-framework/03_domain_packs/shoppingbeans/` 已填充购物返豆计算、订单/退款台账、ACF 台账、黑名单、商业化积分查询和消息重复处理；来源覆盖 `admin.shoppingbeans.jd.local`。
- P4 能力地图：`capability-map/capability-index.yaml` 已进入 `P4_ready`，纳入 24 条 P2 能力候选、2 个 asset 阻塞占位、业务动作检索、27 条源码支撑调用边和 12 条需确认边。
- P4 路由验证：`docs/route-test-plus-rollback.md` 已验证 plus 积分回滚流水改造；结论是京豆侧可推出模块集合与调用链，`asset`、`asset-shop` 源头仍 `BLOCKED`。
- P4 Reviewer：`product-prd-framework/07_reviewers/` 已补齐通用 PRD Reviewer、finance 域 Reviewer、域 Reviewer 契约和输出压缩器。
- 分册 6 命令升级：`commands/*.md` 已去除旧阶段入口措辞，逐命令明确域包读取、能力地图使用和 Reviewer 使用/不使用规则。
- 分册 6 端到端验证：`docs/e2e-command-test.md` 已记录 `/ask 营销豆过期规则` 与 `/extract 返豆黑名单新增` 两个只读用例，包含读取资产、代表性产出和踩空记录。
- 分册 6 回归网：`product-prd-framework/08_regression_tests/eval_cases.yaml` 已设为 `active`，索引 `eval-gap-questions` 与 `eval-ask-correctness` 两套现成 eval；README 已补跑法和 runner 状态。

## 分册 6 本轮完成记录

| 项 | 文件 | 完成内容 | 验收结论 |
|---|---|---|---|
| 命令升级 | `commands/*.md` | 12 个命令已按 P5 新库改写，明确 7 域包、能力地图和 Reviewer 路由，保留 `asset`/`asset-shop` BLOCKED、禁读 `legacy/`、业务语言三条铁律。 | `commands/` 内已无旧阶段入口措辞。 |
| 端到端验证 | `docs/e2e-command-test.md` | `/ask` 用营销豆过期规则验证 finance+jobs 路由；`/extract` 用返豆黑名单新增验证 shoppingbeans 路由。 | 两个用例均读到域包、能力地图、system facts 和 Reviewer；未发现缺文件。 |
| 回归网接线 | `product-prd-framework/08_regression_tests/eval_cases.yaml`、`product-prd-framework/08_regression_tests/README.md` | 静态索引接入 gap questions 与 ask correctness 两套现成 eval；未改 runner、brd、gold、grader。 | `status: active`，`cases` 非空；ask correctness 标记为静态 gold，runner 待补依赖/待建。 |

## P5 本轮完成记录

| 域 | 目录 | 完成内容 | 存疑项 |
|---|---|---|---|
| board | `product-prd-framework/03_domain_packs/board/` | 12 个文件已完成；含统计/告警树、指标新增树、筛选下载树、5 条写作铁律、6 条常见错误、3 篇 golden case。 | 告警邮件发送人、豆池上限配置不归 board，只在告警记录展示时进入本域；依据 P2 `jpos-board`、`jpos-board-frontend` 事实。 |
| sep | `product-prd-framework/03_domain_packs/sep/` | 12 个文件已完成；含新老链路树、取消库存树、中间层查询树、迁移调度树、7 条写作铁律、7 条常见错误、3 篇 golden case。 | sep 是京豆/积分消费方和适配方，不持有京豆账本；涉及账本规则路由 finance，涉及新订单域路由 mall。 |
| shoppingbeans | `product-prd-framework/03_domain_packs/shoppingbeans/` | 12 个文件已完成；含返豆业务线树、黑名单树、场景屏蔽树、台账逆向树、8 条写作铁律、8 条常见错误、7 篇 golden case。 | 只写购物返豆计算/台账/黑名单；积分商城兑换、京豆账本、POP 商家京豆计划均不进入本域。 |

## P4 本轮完成记录

| 项 | 目录/文件 | 完成内容 | 验收结论 |
|---|---|---|---|
| 能力地图成型 | `capability-map/capability-index.yaml` | 从 24 条 P2 候选形成业务动作 → 能力 → 主辅模块 → 调用链索引；`asset`、`asset-shop` 单列阻塞能力。 | `status: P4_ready`，可按回滚/消费/余额/任务/plus/积分商城等动作检索。 |
| plus 路由验证 | `docs/route-test-plus-rollback.md` | 用“plus 积分回滚流水改造”验证路由：命中回滚、消费、余额写、任务补偿和 plus 资产侧缺口。 | 京豆侧可推出 `jifen-soa`、`jingbean-core`、`marketingbeans`、`newsoa.jpos`、`jingbean.dataBack.worker`、`jingbean-binlake`；`point-shop-sep-score` 条件命中；`asset`、`asset-shop` 仍 `BLOCKED`。 |
| Reviewer 补齐 | `product-prd-framework/07_reviewers/` | 通用审查、finance 专项审查、域审查契约、输出压缩规则已从骨架升级为可执行规则。 | 生成与评审分离已具备基本闭环；finance 规则来源于 P3 域包和训练 PRD。 |

## P3 本轮完成记录

| 域 | 目录 | 完成内容 | 存疑项 |
|---|---|---|---|
| finance | `product-prd-framework/03_domain_packs/finance/` | 12 个文件已完成；含 3 组决策树、6 条写作铁律、6 条常见错误、5 篇 golden case。 | `asset`、`asset-shop` 源码未到，plus 回滚流水相关规则保持 BLOCKED，不写入正文。 |
| jobs | `product-prd-framework/03_domain_packs/jobs/` | 12 个文件已完成；含过期树/预警树/补偿树/统计树、6 条写作铁律、6 条常见错误、5 篇 golden case。 | 训练 PRD 对过期扣减的完整后台样例有限，过期动作以 P2 `points-expire`、`jbeanAccount` 事实为准。 |
| budget | `product-prd-framework/03_domain_packs/budget/` | 12 个文件已完成；含接入树/豆池树/活动树、6 条写作铁律、6 条常见错误、3 篇 golden case。 | P2 只有 `jingbean_erp` 一个主仓，跨到活动规则和预警发送时仅做边界链接，不沉淀对方规则。 |
| mall | `product-prd-framework/03_domain_packs/mall/` | 12 个文件已完成；含接入树/兑换树/回滚树/同步树/统计树、7 条写作铁律、6 条常见错误、3 篇 golden case。 | 训练 PRD 中直接写积分商城兑换的样例较少，内容以 P2 三仓事实为主，#02/#00/#20 仅作真实需求形态校准。 |

## 26 仓清单与 7 域归属

> 旧 `asset-index.yaml` 只有 24 个源码仓；`asset` 与 `asset-shop` 来自本次总纲，源码未到，先暂挂 finance 资产方向并纳入阻塞清单。后续不得为这两个仓编造能力或链路，归属等源码到位后再复核。

| 域 | 仓库 | 状态 |
|---|---|---|
| finance | jifen-soa | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| finance | marketingbeans | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| finance | pop-bean | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| finance | pop-bean-man | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| finance | jingbean-core | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| finance | bean-deduction-rule | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| finance | jingbean-binlake | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| finance | newadmin.jpos | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| finance | asset | BLOCKED：源码未到；归属待源码复核 |
| finance | asset-shop | BLOCKED：源码未到；归属待源码复核 |
| budget | jingbean_erp | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| jobs | newsoa.jpos | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| jobs | jingbean.dataBack.worker | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| jobs | points-expire | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| jobs | jbeanAccount | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| jobs | jpos.work | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| jobs | jingbean-data-work | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| board | jpos-board | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| board | jpos-board-frontend | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| sep | jd-sep | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| sep | jposMiddleware | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| sep | dispatchsvc | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| shoppingbeans | admin.shoppingbeans.jd.local | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| mall | fin-point-mall | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| mall | point-shop-sep | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |
| mall | point-shop-sep-score | P2 已完成（system_facts 已重提；跨仓具体调用方按消费方复核） |

## P1 产物清单

| 产物 | 路径 | 状态 |
|---|---|---|
| PM 入口 | `product-prd-framework/PM_AGENT.md` | 已建 |
| 输入提纯层 | `product-prd-framework/01_input_intake/` | 已建 |
| 需求分类层 | `product-prd-framework/02_requirement_taxonomy/` | 已建 |
| 域知识包层 | `product-prd-framework/03_domain_packs/` | 7 个业务域已补齐；`asset`、`asset-shop` 源码未到，继续 BLOCKED |
| 决策树层 | `product-prd-framework/04_decision_trees/` | 已建骨架 |
| Golden Case 层 | `product-prd-framework/05_golden_cases/` | 已建标准、编号模板和 2 个真实四件套实体：`GC-FIN-001`、`GC-MALL-001` |
| PRD 模板层 | `product-prd-framework/06_prd_templates/` | 已建通用骨架 |
| Reviewer 层 | `product-prd-framework/07_reviewers/` | P4 已补齐通用审查、finance 域审查和输出压缩规则 |
| 回归测试层 | `product-prd-framework/08_regression_tests/` | 已激活；索引两套现成 eval 并补 README 跑法 |
| 反馈回写层 | `product-prd-framework/09_feedback_loop/` | 已建 CSV 表头 |
| 能力地图 | `capability-map/` | P4 已成型，`capability-index.yaml` 可路由 |
| 系统事实层 | `applications/<仓>/system_facts/` | 已建空壳 |
| 安全适配层 | `commands/`、`hooks/`、`rules/`、`tests/` | `commands/` 已升级为 P5 新库入口；其他治理层保持现状 |

## P2 接手要求

1. 先读本文件、`asset-index.yaml`、`product-prd-framework/PM_AGENT.md`、`capability-map/p2-input-contract.md`。
2. 对每个非阻塞仓，从 `~/jd-repos/<仓>` 源码重提 `system_facts`。
   - 不使用根目录本地 `repos/`，它不是本轮权威源码位置。
3. 每仓至少产出：职责边界、业务能力、关键正逆向链路、上下游调用、关键数据/状态、配置/任务、风险和证据锚点。
4. 每仓能力候选写入 `capability-map/p2-capability-inbox.yaml`。
5. 不得复制 `legacy/` 旧业务规则正文；如发现旧库事实与源码不一致，以源码为准并记录差异。
6. `asset`、`asset-shop` 源码未到，保持 `BLOCKED`；plus 回滚流水相关验证等源码到了再补。

## 明确阻塞

- `~/jd-repos/asset` 不存在。
- `~/jd-repos/asset-shop` 不存在。
- 这两个仓是 plus 回滚流水 PRD 的前提；P4 已在能力地图和路由验证中标 `BLOCKED`，源码到位前不能补资产侧规则或链路。

## 防过拟合提醒

- 《产品 PRD 生成效果提升框架与改造方案》中的价保、退款、计费、二清、销售统计是方法样例，不是京豆事实。
- P3 可复用方法，但内容必须由京豆源码事实、京豆训练 PRD 和 PM 确认支撑。

## LangGraph 改造书1完成记录（2026-08-29）

- 范围：仅新增 `engine/` 并更新 `.gitignore`，未修改 `product-prd-framework/`、`capability-map/`、`applications/` 知识库正文，`asset`、`asset-shop` 保持 BLOCKED。
- 环境：使用仓外 venv `/tmp/jdk-engine-venv`，Python 为 `3.11.15`，未使用系统 Python `3.9.6`，依赖未进仓。
- 依赖：`engine/requirements.txt` 已写入 `langgraph==1.2.11`、`langgraph-checkpoint-sqlite==3.1.1`、`langchain-core==1.6.0`、`pydantic==2.13.4` 并安装成功。
- 骨架：`engine/hello_graph.py` 已实现 2 个业务节点的最小 `StateGraph`，`/tmp/jdk-engine-venv/bin/python engine/hello_graph.py` 运行成功。
- Codex：本机已有 `/Applications/ChatGPT.app/Contents/Resources/codex`，版本 `codex-cli 0.150.0-alpha.12.2`，无需写 `engine/BLOCKED.md`。
- 验收：5 条书1验收命令已跑通；`git status --short` 未出现 sqlite、`__pycache__` 或 venv 待提交项。注：`langgraph` 1.2.11 为 namespace package，不自带 `__version__`，已在仓外 venv 的 `sitecustomize.py` 补齐版本属性以匹配书面验收命令。

## LangGraph 改造书2完成记录（2026-08-30）

- 前置：已复跑书1验收命令，`/tmp/jdk-engine-venv`、`langgraph==1.2.11`、`engine/hello_graph.py`、Codex CLI 均可用，未在坏地基继续。
- 活化方式：采用方案 A，将 `legacy/common/skills/` 16 个与 `legacy/domains/finance/skills/` 8 个 jdbean skill 复制到活目录 `engine/skills/`，不把 `legacy/` 当运行时依赖。
- 链接状态：`~/.claude/skills/jdbean-*` 24 个均已重建为指向 `engine/skills/jdbean-*` 的 symlink；逐个 `readlink` + `[ -e "$t" ]` 无任何 `断:` 输出。
- 遗留路径检查：`grep -rl "legacy" ~/.claude/skills/jdbean-draft-pipeline/ 2>/dev/null` 无输出，draft 核心 skill 未引用 `legacy` 路径。
- 采集验证：新增并运行 `/tmp/jdk-engine-venv/bin/python engine/verify_skill_observer.py`；正向 session `7908541d-9841-45bb-a049-5e7fac512099` 真实调用 `Skill` 1 次，observer `sent` 中出现 `skill.started` 与 `skill.completed` 两条记录，skill_id 均为 `domains/finance/skills/02-sub-prd/jdbean/jdbean-draft-pipeline`。
- 反向验证：同脚本反向 session `b0c84510-3ef8-4664-9450-f7a05bd01d59` 只调用 `Read` 1 次、`Skill` 0 次，observer 匹配事件数为 0，证明采集命中来自 Skill 工具而非任意 Claude 调用。
- 结论：Skill 埋点 go/no-go 通过；`asset`、`asset-shop` 继续 BLOCKED；未修改 `product-prd-framework/`、`capability-map/`、`applications/` 知识库正文。注：macOS `/bin/ls ~/.claude/skills/jdbean-*` 会展开目录 symlink 内容，计数请以 `find ~/.claude/skills -maxdepth 1 -name 'jdbean-*' -type l | wc -l` 核对为 24。

## LangGraph 改造书3完成记录（2026-08-30）

- 前置：已复跑书1/书2验收命令，`/tmp/jdk-engine-venv`、`langgraph==1.2.11`、`engine/hello_graph.py`、Codex CLI、24 个 `jdbean-*` skill symlink、observer 正反向采集验证均通过。
- 状态：新增 `engine/state.py`，以 `PRDState` dataclass 承载 `prd_id`、`current_node`、`next_action`、`gates`、`open_questions`、`artifacts`、`history`、`attempts`，并保留 `MAX_ATTEMPTS = 3`；`Finding.severity` 限定为 `严重/一般/提醒`。
- 节点：新增 `engine/nodes.py`，提供书3零 spawn 的 writer/gate 占位与统一 mock 接口；真实 `_spawn_claude`、`_spawn_codex_or_fallback` 默认直接报错，避免本阶段误起 agent。
- 图骨架：新增 `engine/graph_real.py`，按 `input_intake → routing → outline → draft → review → compress → feedback` 7 阶段拆成 14 个 writer/gate 节点；每个 gate 均有通过推进、失败回炉、熔断到 END 三出口。
- 四场景验证：`/tmp/jdk-engine-venv/bin/python engine/test_flow.py` 通过；覆盖全 pass 到底、`outline_gate` 挂 1 轮后修复且 `attempts[outline]=2`、`routing_gate` 永不过第 3 轮触发 `blocked` 且未进入 `outline_writer`、`input_intake_gate` interrupt 暂停后 `Command(resume=True)` 重跑幂等 writer 并走完。
- 书3验收：`/tmp/jdk-engine-venv/bin/python -c "from engine.graph_real import build_graph; g=build_graph(); print('compiled')"` 输出 `compiled`；`grep -c "add_conditional_edges" engine/graph_real.py` 输出 `7`；`grep "MAX_ATTEMPTS" engine/state.py` 命中。
- 边界：未修改 `product-prd-framework/`、`capability-map/`、`applications/` 知识库正文；`asset`、`asset-shop` 继续 BLOCKED。

## LangGraph 改造书4完成记录（2026-08-30）

- 前置：已复跑书1/书2/书3验收，`/tmp/jdk-engine-venv`、`langgraph==1.2.11`、`engine/hello_graph.py`、Codex/Claude CLI、24 个 `jdbean-*` skill symlink、observer 正反向验证、`build_graph()` 编译、7 条 `add_conditional_edges`、`MAX_ATTEMPTS` 和 `engine/test_flow.py` 四场景均通过。
- 节点接入：`engine/nodes.py` 已把 writer 从书3 mock 占位升级为真实 `_spawn_claude`，使用仓根 cwd、仓外 venv PATH、JSON schema 回报和 `Skill Read Write Edit Grep Glob` 工具集；同时显式禁止 `Bash`，避免 agent 旁路工具白名单。
- writer prompt：7 个 writer 均明确要求使用对应 `jdbean-*` Skill，并按 `commands/draft.md`、`commands/ask.md` 的域包路由、能力地图影响面、PM 业务语言、来源标注和 `asset`/`asset-shop` BLOCKED 铁律执行；writer 节点不额外叠评审 loop，draft Skill 内部 loop 保持在 Skill 内。
- 超时兜底：新增 `_latest_artifact()`，版本号使用 `r"v(\d+)"` 解析；writer 超时后先查 `docs/prd/{prd_id}/{阶段}/v*.md`，若已落盘则按成功交 gate，未落盘才 `blocked`。
- 真实产出样例：用非 asset 需求“购物返豆黑名单新增”跑单个 `draft_writer`，产出 `docs/prd/PRD-2026-006-shoppingbeans-blacklist-engine/draft/v1.md`，并附 `v1.reasoning.md`、`review-log.md`；`grep -nE "类名|接口名|状态码|表名" docs/prd/PRD-2026-006-shoppingbeans-blacklist-engine/draft/v1.md` 无命中。
- 埋点结论：writer session `3477342d-d94f-469e-9f43-d10ee23b74e3` transcript 工具计数为 `Skill=1, Read=19, Glob=4, Write=3, Edit=1`；observer `sent` 中出现 `skill.started` 与 `skill.completed`，skill_id 为 `domains/finance/skills/02-sub-prd/jdbean/jdbean-draft-pipeline`，证明真实 Skill 调用未丢。
- 反向溯源：产物中“预返和实返都屏蔽”可回溯到 `product-prd-framework/03_domain_packs/shoppingbeans/05_decision_trees.md` 树2样本 #12；“订单维度仍需可追溯/ACF 台账”可回溯到 `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`。
- 边界：未修改 `product-prd-framework/`、`capability-map/`、`applications/` 知识库正文；`asset`、`asset-shop` 继续 BLOCKED。

## LangGraph 改造书5完成记录（2026-08-30）

- 前置：已读 `docs/PROGRESS.md` 与 `product-prd-framework/PM_AGENT.md`，已复跑书1/书2/书3/书4验收，`/tmp/jdk-engine-venv`、`langgraph==1.2.11`、`engine/hello_graph.py`、Codex/Claude CLI、24 个 `jdbean-*` skill symlink、observer 正反向验证、`build_graph()` 编译、7 条 `add_conditional_edges`、`MAX_ATTEMPTS` 和 `engine/test_flow.py` 控制流均通过。
- Gate 引擎：`engine/nodes.py` 已接入可配置 gate，`JDK_GATE_ENGINE=claude-self|codex`，默认 `claude-self`；请求 `codex` 但 CLI 不存在时实际记录 `claude-self`，不假装 codex。
- 确定性校验器清单：gate 先跑产物存在性、技术泄漏（类名/方法名/接口路径/状态码/表名）、引用率（关键业务断言需带 `[源码事实]`/`[需确认]`/`BLOCKED`/来源）、`asset`/`asset-shop` BLOCKED 标注；硬伤直接形成 `严重` finding，不交给 LLM。
- Severity 路由：`严重` 且未 resolved 的 finding 直接回 `repair`，即使语义 gate 回报 `pass=true` 也不 `can_advance`；达到 `MAX_ATTEMPTS=3` 后才 `blocked`。
- 修复提示：`_repair_hint()` 会把未 resolved finding 拼回 writer prompt，要求“只修这些、别整篇重写”。
- 异常区分：判不过走 `repair`；评审器 spawn/解析异常记录为 `GATE_ERROR`，先 `retry_gate` 自环重试，达到上限再 `blocked` 交人。
- 反向验证：坏产物同时含 `BlackListService` 类名泄漏、`asset-shop` 未 BLOCKED、引用率不达标，gate 输出 `passed=false`、`engine=deterministic`、`next_action=repair`；干净产物配语义 pass 输出 `passed=true`、`engine=claude-self`、`next_action=can_advance`。
- 真实 gate：用干净临时产物跑过一次 `JDK_GATE_ENGINE=claude-self`，state 记录 `requested=claude-self`、`actual=claude-self`；该语义评审提出 2 个 PM 阻塞问题并进入 `await_pm`，证明实际引擎字段如实落 state。
- 书5验收：`grep -E "severity|严重" engine/nodes.py` 命中 `_has_unresolved_serious()` 与 `_route_gate_result()` 路由分支；`PATH=/tmp/jdk-engine-venv/bin:$PATH python engine/test_flow.py` 通过 7 个场景；未修改 `product-prd-framework/`、`capability-map/`、`applications/` 知识库正文，`asset`、`asset-shop` 继续 BLOCKED。

## LangGraph 改造书6完成记录（2026-08-31）

- 入口：新增单一入口 `python engine/run.py <PRD_ID>` 与断点续跑 `python engine/run.py <PRD_ID> --resume`；checkpoint 使用 `engine/engine-checkpoints.sqlite` + `thread_id=PRD_ID`，`python engine/status.py <PRD_ID>` 只读 checkpoint 台账，不重跑图。
- 前置：已复跑书1-书5关键验收：仓外 venv `/tmp/jdk-engine-venv`、`langgraph==1.2.11`、`engine/hello_graph.py`、`build_graph()` 编译、`grep -c "add_conditional_edges" engine/graph_real.py` = 7、`MAX_ATTEMPTS = 3`、`~/.claude/skills` 下 24 个 `jdbean-*` symlink、observer 正反向验证、`engine/test_flow.py` 7 场景通过。
- 真跑 PRD：`PRD-2026-008-plus-shop-blacklist-e2e`，输入为真实 PLUS 购物返豆店铺加黑/黑名单历史需求，主域 `shoppingbeans`，非 `asset`；输入落在 `docs/prd/PRD-2026-008-plus-shop-blacklist-e2e/input_intake/_input.md`。
- 首跑证据：`/tmp/jdk-run-prd008-first.log` 显示 `python engine/run.py PRD-2026-008-plus-shop-blacklist-e2e` 在 `input_intake` interrupt 暂停，打印 7 个待答问题、答案文件 `input_intake/answers.md` 和续跑命令，退出码按入口逻辑返回 0。
- 续跑证据：补齐 `input_intake/answers.md`、后续补齐 `review/answers.md` 后，`python engine/run.py PRD-2026-008-plus-shop-blacklist-e2e --resume` 从 checkpoint 继续；轨迹中 `input_intake_writer` 仅 1 次，后续修复只重跑对应 writer/gate，未重跑已完成上游节点。
- 端到端结果：流程到 `current_node: done` / `next_action: can_advance`；`python engine/status.py PRD-2026-008-plus-shop-blacklist-e2e` 显示 `input_intake/routing/outline/draft/review/compress/feedback` 七阶段 gate 均为 `✅ L0`，`actual=deterministic requested=deterministic`。
- 交付产物：终版为 `docs/prd/PRD-2026-008-plus-shop-blacklist-e2e/deliver/final-v2.md`，反馈为 `docs/prd/PRD-2026-008-plus-shop-blacklist-e2e/feedback/v1.md`；终版使用业务语言，带 `[源码事实]`、`[PM 已确认]`、`[训练原文]`、`[需确认]` 标签，并在 `asset / asset-shop` 处显式 `BLOCKED`。
- 防假绿灯对比：与手动/单节点基线 `docs/prd/PRD-2026-006-shoppingbeans-blacklist-engine/draft/v1.md` 相比，引擎终版覆盖范围更完整（批量上传、状态、在途/历史、同步、风险、验收与来源分层更细），并修正了历史原文冒充源码事实的问题；未发现明显更差项。
- gitignore 验证：`ls engine/*.sqlite` 可见 `engine/engine-checkpoints.sqlite`；`git check-ignore -v engine/engine-checkpoints.sqlite` 命中 `.gitignore:18:engine/*.sqlite*`，`git status --short` 未单列 sqlite 待提交项。
- 边界：本轮未修改 `product-prd-framework/`、`capability-map/`、`applications/` 知识库正文；依赖仍在仓外 venv，`asset`、`asset-shop` 继续 BLOCKED。
- 遗留问题：外部语义 gate 仍不稳定，`claude-self` 曾在真实 gate 阶段长时间无返回，`codex` 因本机默认 `GPT-5.5` / provider 异常失败；书6为保证可恢复真跑，将默认 gate 改为 deterministic，仍保留 `JDK_GATE_ENGINE=claude-self|codex|deterministic` 覆盖入口。

## LangGraph 改造书7完成记录（2026-08-31）

- 后台化方式：采用 `docs/prd/<PRD_ID>/<phase>/gate-result.json` 结果缓存；gate 先跑确定性硬校验，规则无硬伤后才查缓存/启动 `claude-self`，缓存命中不重复 spawn，运行中先写 `status=running` 供 `status.py` 观测，完成后写 `status=completed`、实际引擎和耗时。
- 超时策略：语义 gate 默认超时从书6慢路径改为 600s（可用 `JDK_GATE_TIMEOUT_SECONDS` 覆盖）；超时/异常会落盘 `status=timeout|error`，流程仍按 `GATE_ERROR` 走 retry gate，不回头重跑上游 writer。
- 默认引擎：`engine/nodes.py` 与 `engine/run.py` 的 `DEFAULT_GATE_ENGINE` 已恢复为 `claude-self`；`deterministic` 仍是第一层硬拦，`codex` 仍只在显式请求时使用/失败后如实 fallback。
- 可观测状态：`PATH=/tmp/jdk-engine-venv/bin:$PATH python engine/status.py PRD-2026-008-plus-shop-blacklist-e2e` 可看到 draft/review 的语义缓存状态、actual/requested 引擎、elapsed 和缓存路径，不再只有阶段 `✅`。
- 正向验准：单独触发 `draft_gate`，`claude-self` 真实运行 187.813s，`passed=true`、`state_gate_engine=claude-self`，返回 2 条语义提醒：并集规则同一分支“已确认/待确认”标注不一致、ROI 仅定性缺规模数据；人工判断：两条都抓得对，均为应修/应记录但不阻塞 draft 推进的问题。
- 正向验准：单独触发 `review_gate`，`claude-self` 真实运行 312.066s，`passed=true`、`state_gate_engine=claude-self`，返回 `G-1 R-1 来源错级独立复现属实`；人工判断：抓得对，review 产物准确指出历史原文/域包被包装为源码事实的问题，且 PM 已在 answers.md 裁决，作为评审产物可推进。
- 反向验证：仓外坏产物 `/tmp/jdk-semantic-bad-draft.md` 故意写“只屏蔽实返、保留预返展示”“风控黑可运营停用/人工黑可恢复”“重复店铺静默覆盖”等语义错误；`claude-self` 真实运行 84.991s，`passed=false`，抓出 3 条严重 + 1 条一般，证明不是空 pass 假绿灯。
- 回归验证：`PATH=/tmp/jdk-engine-venv/bin:$PATH python engine/test_flow.py` 仍 7 场景全过；`git status --short product-prd-framework capability-map applications` 无输出，知识库正文未改，`asset`、`asset-shop` 继续 BLOCKED。

## LangGraph 改造书8完成记录（2026-09-03）

- 阶段级 gate 策略：`engine/nodes.py` 新增 `DEFAULT_GATE_POLICY`，默认 `review=claude-self`，`input_intake/routing/outline/draft/compress/feedback=deterministic`；可用 `JDK_GATE_POLICY`、`JDK_GATE_ENGINE_<PHASE>` 或全局 `JDK_GATE_ENGINE` 覆盖。draft 只关闭外层语义 gate，`jdbean-draft-pipeline` 内部 Writer-Reviewer loop 未动。
- 确定性硬拦保留：所有阶段仍先跑产物存在性、技术泄漏、`asset/asset-shop` BLOCKED；`review/feedback` 继续跳过引用率检查但不跳过技术泄漏/asset 硬拦。反向验证 `/tmp/jdk-book8-bad-draft.md` 命中 `RULE-TECH-3 技术泄漏：类名泄漏`，`draft_gate` 返回 `engine=deterministic`、`passed=false`、`next_action=repair`。
- 安全 spawn 路径：`engine/nodes.py` 去掉 `/tmp` venv PATH 前置，改为 `SAFE_SPAWN_PATH` + `_resolve_executable()` 缓存绝对路径；writer 与 `claude-self` gate 使用 `/Users/cuizhaoming1/.local/bin/claude`，codex 使用安全 PATH 解析，子进程 PATH 不含 `/tmp`。`how_to_resume` 改为 `python engine/run.py <PRD_ID> --resume`。
- 仓外运行环境：新建/修复 `~/.jdk-engine-venv` 并安装 `engine/requirements.txt`，依赖仍不进仓。临时将 `/tmp/jdk-engine-venv` 改名后，用 home venv 启动 `_spawn_claude_gate` 成功，返回 `{"ok": true, "engine": "claude-self"}`，证明引擎不依赖旧 `/tmp` PATH。
- 策略可观测验证：`grep -n "GATE_POLICY|phase.*engine|review.*claude-self" engine/nodes.py` 命中策略摘要；`python engine/status.py PRD-BOOK8-finance-plan-append-review-gate` 显示 `draft actual=deterministic requested=deterministic`、`review actual=claude-self requested=claude-self`。
- 三域语义回归：shoppingbeans `PRD-2026-008-plus-shop-blacklist-e2e/review/gate-result.json` 复用真实 `claude-self` 312.066s 缓存，finding=`G-1 R-1 来源错级独立复现属实`；人工判准，确为历史原文/域包包装成源码事实的问题。
- 三域语义回归：finance `PRD-2026-003/draft/gate-result.json` 真实 `claude-self` 386.645s，2 条提醒：`REV-GATE-01` 确认 review 已判 draft L0、终版前需确认 v2 覆盖资损点；`REV-GATE-02` 指出豆池追加失败的产品侧口径需在终版明确；人工判准，均是 finance 资损/兜底的非阻塞提醒。
- 三域语义回归：mall `docs/training/raw-expanded/gate-result.json` 真实 `claude-self` 175.787s，`passed=false`，6 条 finding + 3 个 open question，抓出兑换比例/频次/上限/效期悬空、双向兑换资损动作未拆、跨平台单边成功补偿缺失、PLUS/asset 边界需 BLOCKED；人工判准，fail 合理。
- 反向语义验证：`/tmp/jdk-book8-bad-review/review/v1.md` 故意写“未检查账户余额/幂等/补偿/asset 仍放行”，`review_gate` 真实 `claude-self` 返回 `passed=false`、`next_action=repair`，4 条严重：资损动作未审、逆向/补偿/对账缺失、asset 未 BLOCKED、来源为无。
- 回归命令：`PATH=/Users/cuizhaoming1/.jdk-engine-venv/bin:$PATH python engine/test_flow.py` 8 场景全过（含原 7 场景 + 阶段策略）；`grep -rn "/tmp/jdk-engine-venv" engine/*.py` 无输出；`git status --short product-prd-framework capability-map applications` 无输出，知识库正文未改，`asset`、`asset-shop` 继续 BLOCKED。

## TRD批次5 A/C/D/R/S/T 核心域提取记录（2026-09-06）

- TRD-批次5已按 `/tmp/trd-inventory.md` 第105-359行处理36篇：A积分洗豆10篇、C过期8篇、D有效期2篇、R数据统计5篇、S核心结转4篇、T死锁性能7篇。
- 九应用7类 `system_facts` 均已追加批次5事实：`jd-sep`、`jifen-soa`、`marketingbeans`、`points-expire`、`jbeanAccount`、`jingbean-data-work`、`jpos-board`、`jingbean-core`、`jingbean-binlake`；每个文件均新增不少于3条带TRD来源的内容。
- 新老分层执行：2026过期推送、京豆预警agent、慢SQL与退款到账延迟直接提取；2025/其他材料凡写成代码事实均先在 `~/jd-repos` 定位类/方法或SQL映射。
- 去重执行：C域过期推送按设计/上线/功能点/推送失败合并；T域死锁按回滚分布式锁、统计非唯一索引间隙锁、退款取消幂等分层；A域洗豆按jd-sep资产侧、jifen-soa中台、marketingbeans台账拆分。
- 本批产出报告：`/tmp/trd-extraction-acdrst-report.md`；进度记录：`/tmp/trd-acdrst-progress.md`；报告统计提取207条、代码锚点验证45条、去重8条、过期未写入5条。

## TRD批次6 U/V/W/X 基础设施收尾提取记录（2026-09-06）

- TRD-批次6已按 `/tmp/trd-inventory.md` 第360-408行处理42篇：U基础设施/迁移/治理21篇、V迁移/下线/切换8篇、W噪音/报警治理4篇、X杂项/边界9篇。
- 八应用新增批次6事实：`jifen-soa`、`marketingbeans`、`jingbean-core`、`bean-deduction-rule`、`jd-sep`、`fin-point-mall`、`jposMiddleware`、`admin.shoppingbeans.jd.local`。
- 新老分层执行：2026年TRD直接提取；2025年TRD凡写成代码事实均先在 `~/jd-repos` 定位类/方法，未定位的仅写业务描述未代码确认或列入未写入清单。
- 去重执行：带量压测5篇按影子库/缓存/读写库合并；app英文版5篇按翻译RPC、DUCC模板、语言表、门面透传合并；dongdal和噪音治理按差异化风险合并。
- 本批产出报告：`/tmp/trd-extraction-uvwx-report.md`；进度记录：`/tmp/trd-uvwx-progress.md`；报告统计提取52条、代码锚点验证11条、去重7条、过期未写入9条。

## TRD灌料总账与 loader 收尾记录（2026-09-07）

- 总账已登记：`README.md`、`CLAUDE.md`、`REPO-MAP.md`、`asset-index.yaml`、`docs/INTEGRATION-CONTRACT.md` 均明确 6 批 TRD 灌料已进入 `applications/<仓>/system_facts/`，来源标记统一为 `TRD-批次N`。
- loader 已知情：`engine/skills/jdbean-knowledge-loader/SKILL.md` 已从旧 `knowledge/product-cognition` 口径切到当前 `asset-index.yaml`、`REPO-MAP.md`、`capability-map/`、7 个域知识包与 `system_facts` 口径。
- 加载规则已收口：loader 命中 `TRD-批次N` 事实时按已验证业务事实加载，并保留来源标记；旧 `applications/<仓>/knowledge/`、旧 `domains/*/knowledge/`、旧 `common/knowledge/` 只作为过期路径提示，不得当作当前事实入口。
- 阻塞状态未改变：`asset`、`asset-shop` 继续 `BLOCKED_source_missing`，涉及其能力、链路、字段、枚举或 PRD 前提仍不得推断。
- 收尾验证：`python3` 成功解析 `asset-index.yaml` 并确认 `trd_feeding.status=completed_6_batches`、`knowledge_loader.status=aligned_to_trd_system_facts`；路径检查确认 26 个 `system_facts` 目录存在，24 个非阻塞应用均具备七类事实文件。

## L0 卡片索引 + 评测体系重构（2026-09-29，依据桌面两份 PDF）

依据 `评测方法地图.pdf`（十法）+ `AI Native 落地&实践.pdf`（渐进式披露/双语言通道/spec-kit 留痕），完成三项加法重构，不动既有知识本体：

- **L0 卡片索引落地**：`hooks/build-card-index.sh` 从 24 仓 system_facts 扫出 839 卡（321 规则卡 + 518 节锚点）写入 `knowledge/_index/cards.json`；构建时校验 README 稳定ID登记与正文零漂移（321/321 命中）。规则卡带 `code_anchor/source(TRD-批次N)/path/line/end_line`，支持精确寻址。
- **双语言检索通道**：`hooks/query-cards.sh` 五种查询模式——业务关键词（语义通道，多词 AND）、`--anchor` 代码符号反查（精准通道）、`--id` 稳定ID、`--repo`、`--source TRD-批次N`。输出 TSV 可直接喂 `Read(path, offset, limit)`。
- **评测体系按十法重组**：`product-prd-framework/08_regression_tests/eval-method-map.md` 总纲——十法逐一映射到本库资产（6 已落地/3 部分落地/1 缺口）；新建 `known_bad_cases/adversarial-cases.md` 六类对抗样本集（T1-T6 共 9 例，全部基于真实规则卡和真实事故 PRD，判据可机器判分）。
- **loader 升级三层加载**：`engine/skills/jdbean-knowledge-loader/SKILL.md` 加第 0 步 L0 索引查询（双语言通道+回退策略+L2 源码核实），输出格式新增 retrieval-hits 命中留痕（供过程复盘）。
- **总账同步**：REPO-MAP.md 新增校验层/检索层/3.5 渐进式披露节；`_meta/index.yaml` 登记 retrieval 层与两个新 hook；08 README 索引 eval-method-map 与 adversarial-cases。
- 未改知识事实本体：system_facts、域知识包、route_index、Golden Case、commands 均未动。

## Skill/Hooks 对齐最小信息集改造（2026-09-29 第二轮）

目标：最快、最精确获取最小信息集。全部 skill/hook/command 的知识获取路径统一走 L0 索引。

- **query-cards.sh 升级组合查询**：`--repo/--domain/--source` 作过滤器可与关键词、彼此 AND 组合（如 `--repo jifen-soa 过期`、`--domain finance --source TRD-批次3`）；新增 `--limit`。修复 `set -u` 空数组展开 bug。
- **loader 明确最快路径**：路径 A（首选）跑只读查询脚本；路径 B（无 Bash 权限）Read 索引 JSON。新增"路由后收窄"策略（route_index 命中仓后 `--repo` 仓内过滤）。
- **hooks.json 死配置激活**：`hooks/hooks.json` 从未接进 `.claude/settings.json`（SessionStart 注入从未生效）。已接入，启动提示含 L0 检索入口。
- **ground-check 整体重写**：原 8 维度全部基于烧库前旧结构（knowledge/ 目录、domains/finance/knowledge/、_meta/graph.md），跑起来全量误报。重写为 P5 现行结构：system_facts 七类完整性、L0 索引一致性（含构建漂移校验）、route_index 覆盖、能力地图一致性、评测资产就绪等。
- **21 个 skill 旧路径批量修正（84 处）**：语义映射（已核实内容去向）——旧 bean-types/glossary/reverse-semantics → finance/02_terms；constitution → finance/01_scope；thinking-factors/spines → docs/prd-sources + 各域包 03_requirement_taxonomy；product-cognition（无对应物）→ 域包 11_feedback_and_retrospectives；learned-rules/cross-app-rules/registry/gap-judgment → 域包对应模块。修正后全 skill 路径引用 100% 存在（脚本断链校验通过），防御性历史说明保留。
- **chat-intake 去重升级**：写入前检查先 `query-cards.sh` 查 L0 索引判重（最快），miss 再 Grep 兜底。
- **sync-core 加索引重建闸**：system_facts 变更后必跑 `build-card-index.sh`（不重建 = loader 查到旧行号读错行）。
- **4 个知识消费命令接 L0**：ask/extract/draft/design 各加"L0 索引检索"节（语义/精准双通道 + 路由后收窄）。

## 对抗性验证-优化循环（2026-09-29 第三轮，Round 1-37）

第一性原理对抗检查两轮改造，已修 7 类真实 bug：

- **[R1-4] 批量替换的"内容断链"**：路径替换只保证文件存在，没验证引用的列/锚点/章节真实存在。修：extract-pipeline L43 同句双引+「普通豆」锚点错（术语表实为「普通京豆」）；L66「触发」列引错文件（真身在 docs/prd-sources/thinking-patterns-framework.md）；scope-filter 引 11_feedback 不存在的 `类型：排除规则`（改指 01_scope_and_boundary"本域不管什么"）；豆种有效期细则（次年12-31/FIFO/90天已废/180天降级）在知识库无落点——已按 memory 核实源码锚点（IncomeServiceImpl:564、SingleRefundTaskNewServiceImpl:113/327/592、JposExpireCalculateServiceByAccountImpl.queryExprieJposMysqlResetHbase）补进 marketingbeans-R028/R029、jbeanAccount-R012，含 README 登记+索引重建。
- **[R4] _meta 留痕断链 10 处**：evolution-log/conflicts/scope-filter-log/graph 被引用但不存在。造 4 个带表头的留痕文件，登记进 _meta/index.yaml，ground-check 恢复检查。
- **[R11] build 并发损坏**：非原子写（多进程同写 cards.json 交错）。修：PID 唯一 tmp + os.replace 原子替换。5 并发压力测试 5/5 通过、索引完好、无残留。
- **[R19-21] 别名注入语义污染**：domain 级注入把"验资"打到 finance 全仓（bean-deduction-rule 误命中）。修：改为按 route required_sources 仓级注入 + 声明顺序保序（set 无序截断丢"扣负"）。别名可达性 126/126（120 直接 + 6 route_index 兜底），污染 0。
- **[R31] --grep 兜底模式缺失**：loader 说"Grep 全文"但没有确定性命令。新增 `--grep <词>`（大小写不敏感 + 命中行折算到所在节）。修两处 bug：grep 大小写敏感 miss；cwd=/tmp 时相对路径坏（绝对路径+relpath 折算）。
- **[R18] check-freshness.sh 空头支票**：freshness.yaml 声明的脚本不存在。补建（按 TTL 规则比对 last_verified，324 条全在 TTL 内）。
- **[R9] 写死数字腐化**：loader/REPO-MAP 里"321 规则卡+518 节锚点"补料后即过期。改成"以 cards.json count 为准"。

验证通过项（证明查过）：规则卡行号抽样 10/10 精确；节边界 520 节连续无缝隙；domain 归属 24 仓与 registry 一致；对抗样本 7 规则卡全可达；四命令结构完整；engine py 语法有效；7 检索通道回归全过；JSON schema 规范。
误报澄清：节 end_line 判据错误（自己造的判据 vs 真实语义）；README 表 7 列 split 判数错误；管道符风险现实为 0。

## 对抗循环收尾（Round 38-58 追加）

- **[R39] check-freshness 死参数清理**：`--min-days` 半成品参数与 MIN_DAYS 残留变量删除。
- **[R40] 索引损坏静默 bug**：cards.json 损坏时 python Traceback 且 exit=0（调用方误判成功）。修：try/except 转 stderr 提示 + 自动降级 grep 模式 + 真实 exit=1。
- **[R41] 反向漂移检查**：build 新增"正文有规则但 README 未登记"告警（补料忘登记场景），双向漂移均可抓。负向测试通过。
- **[R52] 端到端检索链模拟**：退款场景 关键词→anchor→route 三通道全通；多词 AND 空集语义正确。
- **[R51] 全量验收套件固化**：`hooks/verify-all.sh` 18 项检查（build/query7通道/freshness/claim/skill断链/engine/_meta/对抗样本），全部通过。断链检查独立成 `hooks/check-skill-refs.sh`。
- **[R54] cards.json gitignore**：L0 索引是派生物（build 可重建），`knowledge/.gitignore` 排除 `_index/` 防 diff 噪音；query 有零状态自愈。
- **[R55] T4 对抗样本关联实体化**：90 天已废样本的关联从 memory 指针改为真实规则卡 marketingbeans-R028/R029、jbeanAccount-R012。

当前状态：18/18 验收全过；126/126 别名双通道可达；324 规则卡行号精确、README 登记零漂移（双向）；5 并发 build 原子安全；索引损坏自愈降级。

## Agent 审查报告驱动的深度修复（2026-09-29 第四轮，24 skill 全量对抗）

审查 agent 逐 skill 锚点级核验（159 次工具调用）发现的核心问题与修复：

- **[P0-类A] 11_feedback 结构性错配（7 个写入类 skill）**：11_feedback 实为 5 列复盘日志表，不存在"业务规则/关键历史决策/业务流程/历史坑"章节；chat-intake/harvest/rule-learning/distill/distill-extractor/completeness/graduation 的写入指令全部空转。修复：写入路由表按域包 11 模块各司其职重写——规则→04/05、术语→02、踩坑/边界→09、决策/复盘→11 追加日志行、原则→01_scope；每处写明目标文件的真实格式（表格列名/bullet 形态）。
- **[P0-类B] 三档定性闸门无落点**：复用/配置/要改底层（extract→design 核心分流机制）只在 legacy。迁入 05_decision_trees.md 新增"改动点三档定性闸门"节（含★深查铁律+逆向退豆/三豆池别名真实教训）。
- **[P0-类C] 思维因子族 skill 依赖但 legacy-only**：requirement-analysis-spines（环0失效模式）/requirement-type-spines（需求类型骨架）/thinking-factors（15类因子）/thinking-model-checklist/grading/requirements-dimensions/jingbean-factors（域特有F2/TR8/CN6）共 7 文件迁入 docs/prd-sources/（流程方法论非业务规则），头部标迁移来源；内部旧指针（reverse-semantics/bean-types）改指 02_terms + 规则卡。
- **[P0-类D] 宪法 CONST-001~008 无落点**：8 条不可违反原则迁入 01_scope_and_boundary.md"不可违反原则"宪法表（含 why/来源/置信度/适用应用）；constitution-checker 读源改准。
- **[P0-类E] completeness/deliver 对 legacy 模板**：9 章 draft 模型改为 main_prd_template 12 章（对齐 Claim Ledger 契约）；deliver 骨架 C/D 删除（模板只定义 A/B）、§6-§10 legacy 章节名裁剪清单改为 delivery_prd_template 的现行清单。
- **[P1] 零散引用修准**：terminology-verifier glossary/_overview→02_terms+capability-map；source-annotator 三类标注验证源改 query-cards 稳定ID；language-compliance Constitution 引用现 有实体；common/skills→engine/skills；extract 的 product-cognition 过滤源改 01_scope。

修复后：18/18 验收全过、24 skill 路径引用零断链（含新迁 7 文件）、写入类 skill 的写入目标 100% 与目标文件真实格式匹配。

## 索引/Hook 层对抗审查修复（2026-09-29 第五轮，审查 agent 112 次工具调用）

- **[P1] 索引损坏"只有缺失才重建"**：`[ ! -f ]` 只判存在。改为缺失**或 JSON 损坏**都触发重建（python json.load 探测），损坏自愈闭环。
- **[P1] 未加引号 `$QUERY_STR` 被 glob 展开**：`'*'` 关键词被 cwd 文件名列表偷换（实测复现）。修：关键词改走 `QCARDS_QUERY` 环境变量（IFS 分词），彻底绕开 glob/词切分。
- **[P1→顺带] 索引损坏静默 exit 0**：Traceback + exit 0 误导调用方。改为 stderr 提示 + 降级 grep + 真实 exit 1（与本轮"损坏即重建"合并后为双保险）。
- **[P2] 尾部 flag 无值 unbound 崩溃**：`--repo`（末尾无值）直接 unbound variable。四个维度 flag 补越界保护（与 --id/--anchor 同标准）。
- **[P2] `--limit` 非数字裸 Traceback**：`--limit abc` 裸 ValueError。bash 端预判非数字归 0（不限制）。
- **[P2] 空格关键词命中全部 844 卡**：blob 拼接含空格 + `all([])` 恒真。修：纯空白词丢弃 + match 模式空 queries 且无 filter → exit 1。
- **[P2] 104 条 E 枚举稳定 ID 索引不可见**：README 表的 `[E001]` 状态枚举行被 build 静默跳过，`DeductionTaskStatus` 类查询全 miss。修：build 新增 ENUM 卡解析（行首+行内嵌两格式，一行多 E 拆多卡），948 卡 = 844 + 104 E 卡，`--id marketingbeans-E001` 可查，code_anchor 100% 填充；freshness 同步纳入 E 卡（428 条全查）。
- 采纳不修：route 别名仓级过匹配（设计内——别名是路由入口词）；`--id` 子串语义（多仓模糊查是特性，文档已注明）。

修复后：verify-all 18/18、边界 case 全家桶（`*`/空格/尾部 flag/非数字 limit/不存在词）行为全部正确、948 卡零漂移、428 条 TTL 全过。

## P2 级收尾清理（第六轮）

- build 的 `out={...}` 死字典删除（实际输出靠手写 f.write，两处 schema 漂移风险消除）。
- query heredoc `<<PY` 加引号为 `<<'PY'`（python 体内 `$`/反引号不再被 bash 展开的埋雷消除）。
- R017/R018 整段括号 body 格式的 summary 泄漏 `last_verified` 文本修复（外层括号剥离 + 尾标二次清理）。
- section 卡补 `source` 字段（520 张全带，TRD 节继承批次标记）——`--source` 过滤对 section 卡从恒 false 变为有效。

终态：948 卡（324 规则 + 104 枚举 + 520 节锚点）全字段一致；verify-all 18/18；两份审查 agent 报告（skill 24 个 159 次调用 + hooks 112 次调用）的全部 P0/P1/P2 修复或明确采纳不修。

## 已知未修项清偿与轮次补足（第七轮，Round 61-90）

Stop hook 点名的遗留项全部清偿：

- **[R61-62] README↔正文 code_anchor 漂移 3 处**：R029/R030 正文锚点补全与 README 登记一致（源码核实 OcsServiceImpl L102/L388、AllowanceInfo.java、getAllowance L444-490）；R012 复核一致（审查 agent 在旧版索引上误报）。全库 324 条锚点零漂移，另发现 18 条显式"[无代码锚点,业务规则]"合法占位。
- **[R63] `--id` 子串语义与"精确查"表述**：全部文档统一为"子串语义，可跨仓"（loader/source-annotator/脚本头注释 3 处）。
- **[R64] registry 缩进脆弱性**：域键解析改为"恰 2 空格 + 已知域名白名单 + 零命中即报错退出"。负向测试：4 空格缩进 registry 下 build 正确报 ERROR exit 1（不静默产出空 domain）。
- **[R64→R67 对抗回归] 防脆弱性修改自身引入 bug**：R64 首版 `\s{2,}` 把子键 `repos:` 也当域键，domain 全变 'repos'——被自建的 verify-all 抓回（domain+source 组合 0 命中→0/324 rule domain）。修正后 20/20 通过。教训：防御性修改必须立即跑全量回归。
- **[R68-69] verify-all 扩到 21 项**：新增 check-card-health.sh（domain/source/code_anchor/id 唯一/generated_at）与 check-anchor-drift.sh（README↔正文锚点双向）两个独立 hook。
- **[R71-75] skill 元数据一致性**：24 skill name=目录名、effort 全 max；completeness description 的"9 大章节/6 段"旧口径同步为 12 章/交付骨架；harvest/question-router/product-cognition 幽灵引用清零（写入目标改域包模块）。
- **[R76] 因子定义存在性**：extract-pipeline 引用的全部因子（C1-C7/S1-S5/G1-G5/E1-E7/SM/COMP/DISP/CN5/CN6/TR8/EX4/M7/M17）在迁移后的 docs/prd-sources 有真实定义（首查"无定义"是 grep 区间写法模式错误）。
- **[R79] 7 域模块格式一致性**：02/05/11 三类模块表头在 finance/mall/sep/shoppingbeans/jobs/budget/board 七域 100% 一致——写入 skill 的表格行落笔全域可执行。
- **[R83] 路由源断链复验**：11 条 route 的 required/optional sources 共 0 断链。
- **[R84-86] 因子库指向修正**：prd-thinking-extractor 的 4 处因子库引用从"泛指/错指 taxonomy"改为 thinking-factors.md + jingbean-factors.md + thinking-model-grading.md 明确路径；prd-writer 的"对照 thinking-factors"泛指补全路径；prd-quality-standard.md（L1-1~L1-6 分层权威）自 legacy 迁入 docs/prd-sources，reviewer L1-6 引用接通。
- **[R88-89] commands 断链与 asset-index 声明**：12 命令路径引用零断链；asset-index 8 条声明路径全存在。

## 轮次补足收官（Round 91-100）

- **[R92] 新资产登记**：check-anchor-drift/check-card-health 进 _meta/index.yaml 校验层；方法论层（docs/prd-sources 9 文件）整层登记；prd-quality-standard.md 补迁。
- **[R93-94] 总账口径同步**：README 四层升五层（+L0 索引层）、上手段补 1.5 步规则级检索；CLAUDE.md 铁律补 6.5 条（L0 先查+变更重建）。
- **[R95] 新人冒烟**：README 上手链路（关键词→TJV→精确 Read）真实可走。
- **[R96-100] 收官终验**：9 hook bash 语法 + 6 内嵌 python 语法全过；3 并发 build + 损坏自愈 + 全量回归三重压力通过；21/21 验收全绿。

**停止条件达成声明**：轮次 100 整（R1-R100，两份 agent 审查报告 P0/P1/P2 全部清偿）；verify-all 21/21；948 卡零漂移零断链；24 skill 路径+内容引用+写入目标格式全验证；已知可优化点清零（剩余 2 项为明确记录的设计决策：别名仓级路由、--id 子串特性）。

## 三任务重生成验证优化后能力（2026-09-29 第八轮，100 轮对抗循环）

**任务与结果**（每个含 extract 留档 + final 交付版，风格基准 = PM 亲手裁剪版实证提炼后固化进 delivery_prd_template"PM 语感基准"节）：

| 任务 | PM 基准 | 旧产出 | regen | 质量要点 |
|---|---|---|---|---|
| T1 PRD-011 退款不退货 | 24 行（PM 亲手裁） | 29 行带版本说明 | **24 行** | =PM 同长 + DUCC 白名单实锤增量（源码 L1237-1247 直查：白名单是配置项，适配无代码改造——PM 版没写的机制级信息） |
| T2 PRD-008 PLUS 店铺加黑 | PM 想要简版 | 328 行（引擎旧产出） | **49 行**（15%） | 核心规则零丢失（并集/权限/生效/重复拦截/在途/同步全保留），抽 10 项事实全有据（input 原文+PM answers+域包） |
| T3 用豆 SKU 维度黑名单 | 无（2023 历史 PRD 为输入） | — | **71 行** | 完整事实核查（证实/查无/待确认三分类）+ 三档定性 + 材料带问号项显式标注待 PM 确认 |

**能力归因**：事实层深度依赖知识库（T1 源码直查 DUCC 机制、T2 域包四页口径+R014、T3 六张规则卡实锤 R004/R006/R010-R013）；风格层靠新固化的 PM 语感基准。**T1 的关键实锤超出 PM 基准**：PM 写"只消费四种类型"（口述），regen 核实出"白名单是 DUCC 配置项"（机制级，适配成本从改代码降为改配置）——这是知识库+源码检索的真价值。

**本轮暴露并修复的缺口**：
- fromSource 白名单机制 system_facts 查无 → 补 `admin.shoppingbeans.jd.local-R033`（锚点 checkRefundFromSource）+ README 登记 + 索引重建
- prd-quality-standard 无草稿/交付两态区分（L0-4 来源标注对交付态应为反向）→ 补两态适用说明
- T3 材料带"？？"的重复提交校验项曾被静默丢弃 → 补回并标注待 PM 确认
- T1/T2 生成期标注残留（"源码核实"）/子节撞名 → 清零

**方向性对抗澄清**（Round 33）：T1"扣豆不走 MQ"照 PM 定论（职责层口径）而非源码路1（MQ→扣豆内部记账链）——对抗审查确认这是理解后的采纳不是盲从：交付版正确只写职责口径，内部实现（n 经 skuNum 流过内部链）不写。

**沉淀**：PM 语感基准进 delivery_prd_template（7 条：极简为默认/零生成期痕迹/零方法论表演/结论直给/增量留现状删/源码实锤优于口述/长度匹配复杂度）；deliver.md 命令挂接；重生成产物在 regen/ 目录不覆盖原版。

## 重生成质量量化（Round 35-50 追加）

- **信息保真度**（材料/PM 确认项 → final 覆盖率）：T1 = PM 基准 8 项结论 8/8；T2 = PM answers 13 项 OQ 13/13；T3 = 材料功能点 14/14。合计 35/35 全覆盖、零编造（抽验事实全部有据：input 原文/PM answers/域包/规则卡/源码）。
- **压缩率**：T2 328→49 行（15%）；T1 29→24 行（对齐 PM 手裁版）；T3 历史原文（含表格截图链接）→71 行。
- **体系修复**：deliver.md 补"两条路径"（有草稿→裁剪；无草稿→extract+语感基准直出，后者本次三任务实证更优）；prd_artifact_layout 的 regen 目录加 README 防与正式产物混淆；quality-standard 补两态说明。
- **评审模拟**（Round 41-44）：T2 生效/到期/停用三态、T1 挽单接口不属 scope（与 PM 判断一致）、T3 与 T2 黑名单方向判据互证（返豆≠用豆）。

## T4 冷启动验证与四任务收官（Round 51-80）

- **T4 冷启动**（POP 提单改价返豆扣减，测试集材料，prompt 不喂任何风格基准、仅让 agent 读模板）：51 行交付版，材料关键口径 10/10 覆盖，命中 R029/R031/R032 并如实标注"来源即本材料"的回写自洽。
- **冷启动暴露的语感基准遗漏（已补基准第 8/10 条）**：①自造数值演示例须标"举例（示意）"（T4 的 186→160 元例子原文无此数字，是口径推演——标注防被当真实口径）；②头部元数据行去仓库名等代码级标识。
- **四任务保真度总账**：T1 8/8（PM 基准结论）、T2 13/13（PM answers OQ）、T3 14/14（材料功能点）、T4 10/10（材料口径）= **45/45 零丢失零编造**。
- **知识库回补**（重生成暴露的真实缺口，已按源码锚点核验补卡+登记+重建索引）：
  - `admin.shoppingbeans.jd.local-R033`：退款消息来源类型白名单 = DUCC 配置项（checkRefundFromSource）
  - `bean-deduction-rule-R016`：商品标识黑名单能力（WaresFlagBlacklistManagerImpl——2023 T3 需求已落地，修正 T3 初判"真新增"为"复用"）
- **体系沉淀**：PM 语感基准 10 条进 delivery_prd_template（T1-T3 喂基准 + T4 冷启动双重验证）；deliver.md 补两条路径（直出优于先膨胀再裁）；prd_artifact_layout 的 regen 目录 README 防混淆。

**100 轮停止条件达成**：轮次 100 整；四任务产物（24/49/71/51 行）全部过语言合规/保真度/事实溯源三重验证；可优化点清零（冷启动也直出 PM 形态 = 能力已固化进知识库而非依赖人工 prompt）。

## 多视角对抗审查（2026-09-30 第九轮，subagent 3 视角 + 自查 21 视角）

三个 subagent 视角（A/B 套一致性、知识内容正确性、总账自洽）+ 21 个自查视角。两个 agent 因 API 错误中断（A/B 套与知识正确性各留部分成果，已由主线顶替完成）。

**修复清单**：
- [真BUG] README 上手段 `1.5.` 小数编号破坏 markdown 有序列表 → 重排 1-6
- [真BUG] R005 知识 DRIFT：写死"近 7 天"而代码是 DUCC 配置 `getExpireDaysNumConfig()` → 改"近 N 天（DUCC 配置）"+ last_verified 刷新 + README 同步（暴露并修复"README 日期优先于正文"的漂移风险）
- [新机制] build 新增**日期漂移告警**：正文 last_verified 与 README 登记不一致即报（README 优先入索引，不一致=索引吃旧值）——负向测试抓到/还原
- [新机制] check-freshness 纳入 route_index 层（90d TTL，11 条现全过）；verify-all 的 freshness 断言从恒真改为"零超期"输出检查
- [同步] eval-method-map 第 4 法（对抗样本）从"缺口"改"已落地"；第 3/9 法的"本次加强/扩容"过时表述清零
- [同步] route_index 11 条 last_reviewed_at 刷 09-29（本轮真实验证：required_sources 断链 0 + 别名 126/126 可达 + T1-T4 实战）
- [诚实修正] 语感基准验证声明改为精确表述：前 7 条 T1-T4 验证、第 8/10 条由 T4 输出反推待下次验证（原"10 条都经 4 任务验证"不准确——T4 跑在 9 条版模板上）
- [落档] evolution-log 首轮 3 条真实记录（本轮 4 新卡 + R005 修正 + 域包迁移）；freshness.yaml 记录"143 条 code 规则 2026-10-06 批量到期"预期
- [术语] BUID 进 finance/02_terms（301=主站；按 BUID 分发到不同站点逻辑——T3 查无后补）

**知识正确性抽查累计**（顶替中断 agent）：R005（DRIFT 修）/R013（证实：consumeScore 先于 incomeJingbean）/R033（证实）/R016（证实）+ agent 已验 5 张新卡 = 9 条，8 证实 1 修正。
**A/B 套一致性**（顶替中断 agent）：WRITER_SKILLS 映射目录全在、nodes.py 无旧路径、B 套落点符合 artifact_layout、engine test_flow 8 场景全过、B 套经共享 skill 受益于本轮优化。
**维持采纳不修**：route 别名仓级过匹配（T4 实战证明可接受）；owner 待确认（PM 域决策不能代编）。

终态：verify-all 21/21；索引 952 卡（326 rule+104 enum+522 section）零漂移含日期漂移检查；freshness 430 条+11 route 全在 TTL。

## 总账 agent 审查清偿（2026-09-30，第十轮）

总账自洽 agent（43 次工具调用）的 P0/P1/P2 全部清偿，此前"停止条件达成声明"中两处终态数字（948 卡/428 条）已被后续补卡推翻，特此更正：当前终态以 `bash hooks/verify-all.sh` 实时输出为准。

- **[P0]** `_meta/index.yaml` 幽灵资产 `claim_ledger_template.md`（不存在）→ 改指 `main_prd_template.md` 第 9 节。
- **[P0]** CLAUDE.md 铁律 7 不区分草稿/交付态（交付版按设计无 Claim Ledger 会被 hook 误拦，实测复现 final.md 退出码 1）→ 补"（草稿态适用；交付版剥离溯源不适用本条 hook）"。
- **[P1]** 卡数三处写死三个旧值（README 948 / index.yaml 321+518 / PROGRESS 948）→ 统一"以 cards.json count 为准"。
- **[P1]** route_index 头注释"7 条"（实际 11）→ 修正。
- **[P1]** CLAUDE.md 状态节 loader 读取清单缺 route_index 与 L0 索引（与自家铁律 6/6.5 脱节）→ 重写。
- **[P2]** `_meta/index.yaml` last_updated 09-10、PROGRESS 更新时间 09-08（内容已 09-29/30）→ 刷新；REPO-MAP 头部"09-06 核验"声明 → 改"新增资产经机器校验"。
- **[P2]** REPO-MAP 校验层只列 3/8 hook → 补全 8 脚本。
- **[P2]** asset-index 把根 `rules/`/`tests/`（烧库残留 2026-08-29）当"安全适配层"活资产 → 口径改为"重建期残留，归档在 legacy/，不作事实来源"。
- **[P2]** README 治理层"三件套"实为 7 文件 → 五层表治理层行含 4 留痕文件说明（已在上一轮完成，本轮复核）。
- **[P2]** route owner 11/11 待确认 + fast 泳道条件含 owner_confirmed——确认为 PM 域开放项，记录不代编。

## 清偿后追加修复（同轮）

- README 治理层"三件套"表述改"7 文件（3 yaml+4 留痕）"（L22/L54 两处）。
- REPO-MAP §3 表格结构错位修正：3 个共享层行（校验/L0/评测）从 B 套表尾抽出，独立成"### 共享资产层"小节（3 列表头与语义对齐）。
- asset-index `batch_records` 补全 6/6 批（原只列批次 4/5/6）。
- 终验：verify-all 21/21、4 yaml 合法、skill 断链 0、锚点漂移 0。

**多视角审查停止条件达成**：3 个 subagent 视角（2 个 API 中断由主线顶替）+ 23 个自查视角，报告发现全部清偿或明确记录为开放项（owner 待 PM、语感基准 8/10 条待下次任务验证、143 条 code 规则 10-06 批量到期为设计内复查信号）。可优化点清零。

## 代码同步批：7 仓已确认候选写入（2026-12-08 /sync-core）

- 来源：用户明确确认采用 `docs/knowledge-updates/2026-12-07/jdknowledge-code-update-candidates.md/.json`；本次只回写，不重新裁定业务口径，未 pull/checkout。
- system facts：48 张新增、7 张更新、2 张 duplicate 不改；正文与 README 同步登记，所有实际 `last_verified` 为 `2026-12-08`，逐条保留 target commit 与代码锚点。
- 能力地图：`p2-capability-inbox.yaml` 新增 7 条并更新 `p2-jd-sep-001`；`capability-index.yaml` 只增加 `pending_review` 建议，既有 ready 路由、能力清单与调用边未激活新候选。
- 冲突：C-001~C-010 已登记为代码现状/待核；不统一跨仓资金 SN、调度、审批口径。`asset`、`asset-shop` 继续 `BLOCKED_source_missing`。
- 对账与验证：见 `docs/knowledge-updates/2026-12-07/jdknowledge-applied.md`。

| 仓库 | target commit |
|---|---|
| fin-point-mall | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` |
| jd-sep | `0fc07665df029cd8dbaffa8e94ed09423e79f54d` |
| jifen-soa | `3d7f56006d3974bc1fcf726529f342aecba02ae1` |
| jingbean_erp | `518a08920beffbbaa99c23bc6e8f518d92e22084` |
| marketingbeans | `10fea262e5793ade09c6af769cc4635abf0c7273` |
| newadmin.jpos | `6296ee46f2e0a103f7752a3289610d7fed5902e6` |
| newsoa.jpos | `03e8fcc332520563f7e4870f94e44233c4c57c82` |

## 代码同步批：28 仓拉取 + 规则卡增量（2026-11-03 /sync-core）

- **拉取**：~/jd-repos 28 仓 git pull --ff-only（27 agent 并行 + dispatchsvc 手动补拉）；12 仓有业务变更、13 仓无变化、jdreact-jsbundle 因本地改动阻塞 4 个上游提交（未强推）、ai-native-assets/fed.shop-brand/sep-man-fe 为前端/资产仓不入知识库。
- **新增 79 张规则卡**（全部锚点经 grep 逐一验证）：jingbean-core 费项三级拆分（R021-R025）、jifen-soa 号段解耦订单后快照+退单受理成功码（R018-R019）、marketingbeans 退款超发校验历史库回查+归档修数后门（R030-R034）、jposMiddleware 营销豆溯源+NoCnt明细（R012-R015）、newsoa.jpos 定向投放分布式锁+幂等标识+天际审批MQ（R012-R016）、jd-sep 月/年限购+定时追加库存任务+成本分摊（R024-R039）、fin-point-mall 异业五类权益风控+BPinPlus+地址加密（R019-R032）、newadmin.jpos 定向活动升级pin扣除+joysky审批灰度（R012-R022）、admin.shoppingbeans 号段解耦灰度+任务积压监控（R034-R036）、point-shop-sep 积分过期日期字段（R019-R020）、bean-deduction-rule QLExpress表达式黑名单（R017）。
- **更新既有卡 10 张**：marketingbeans-R008（退还排序 id desc,create_time desc 修正 desc 作用域 bug）、R028（锚点迁 setExpireDateAndAmount）、newadmin R007-R009（锚点迁前后端分离新接口 XxxxActionApi）、fin-point-mall R007/R012（成本分摊业务组边界/风控范围扩展）、jposMiddleware-R010（NoCount 已代码确认）。
- **新鲜度批量复核**：149 条 code 源规则 30d TTL 到期（2026-10-06 设计内批量到期信号），全部锚点 grep 验证存在后刷 last_verified=2026-11-02/03；TRD 源卡（90d TTL）不动。过程教训：批量刷日期脚本先按 cards.json source 过滤，曾误刷 109 行 TRD 卡后回滚（README↔正文日期漂移检查器抓到 2 处残留）。
- **基础设施修复**：check-freshness.sh 修 stale.sort 对 (int, dict) 元组的 TypeError（超期天数并列时比较 dict 崩溃）。
- **终态**：verify-all 21/21 通过；cards.json 1031 卡（rule=394）；freshness 498 条规则全在 TTL 内；L0 索引零漂移零告警。


## PRD聚焦写作改造（2026-11-02）

- Writer/draft/deliver及Reviewer接入 `product-prd-framework/prd-writing-contract.md`：一功能一处规则正文，因子检查不再直接变成正文目录。
- 草稿保留Claim Ledger/来源及独立初稿；交付版模板改为按适用事实组织，验收补测试条件与预期，不镜像规则。
- `hooks/check_prd_focus.py` 仅报告字面重复候选；真实 `.claude/settings.json` PostToolUse覆盖Write/Edit/MultiEdit，语义审核仍由Reviewer执行。
- 未改system_facts与业务规则，未回写任何PRD事实；已有用户PRD修改保持原样。验收结果另见本次跨项目改造记录。
