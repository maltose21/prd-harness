---
name: prd-draft-deliver-two-phase
description: "PRD生成必分草稿→交付两阶段;草稿带全溯源(Claim Ledger/验收/风险,过hook和Reviewer),交付版必须瘦身剥掉这些脚手架;轻量需求尤其别把满配草稿当终版交"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 5a92d29f-bf86-4f1c-bf9e-db11aac82e0f
  modified: 2026-09-14T08:39:32.774Z
---

# PRD 生成分"草稿→交付"两阶段,交付版要瘦身

**规则**:生成 PRD 不是"写完一版就交"。必须分两阶段——
1. **草稿阶段**:带全套溯源脚手架(Claim Ledger 全表、验收标准、风险异常节、上下游影响、引用依据)。这套是给**机器校验和 Reviewer 查漏**用的(hook 强制校验来源、Reviewer 靠 Claim Ledger 反查),草稿阶段一条不能少。
2. **交付阶段**:走 deliver-pipeline / completeness-checker,**剥掉溯源脚手架**,只留 PM 要读的业务内容。交付版的读者是 PM/评审,不是校验器。

**Why**:2026-09-14 PRD-2026-009(多币种返豆屏蔽)。我把带 22 条 Claim Ledger + 验收表 + 风险表 + 上下游节的**草稿直接当终版交**给 PM。PM 手动砍到 148 行(删了近百行):Claim Ledger 整表、验收标准、引用依据、风险异常、ROI收益、上下游节全删,§3 三个详细场景压成两句,§4 规则要点表+反直觉例外删掉。PM 反馈"这是终版"——即他要的交付物比我给的瘦得多。根因:我跳过了交付裁剪环节,拿草稿冒充终版。

**How to apply**:
1. PRD 写完草稿、过完 hook + Reviewer 后,**不要直接交**。再走一遍交付裁剪:问"PM 读这份要的是什么",把只服务校验/查漏的脚手架(Claim Ledger 表、逐条溯源标注、验收/风险大表)剥掉或折叠。溯源查的是内容真伪(草稿阶段已核过),交付版不必背着这套给 PM 看。
2. **轻量需求尤其克制**(单个新屏蔽维度/后台CRUD/单点配置):草稿都不该堆满配。别对轻量需求套重型颗粒度(22条claim/详细场景链路/反直觉例外/一致性保障段)——命中记忆 [[prd-product-layer-truncation]] 和 writer skill 的"体量自适应"规则,但我这次没执行到位。
3. 交付版业务场景**能一句说清就别铺三段**。PM 把我的"用户切港澳→进商详→调预返接口→解析dongcontext→整单不返→提示→下单→实返不发"整条链路压成"dongcontext为非人民币屏蔽预返"。产品要点清楚即可,不需要把调用链路当叙事写满。
4. 背景陈述**先给业务铁律,别自己绕**。我写"形成无效资产悬空/自相矛盾"绕圈子,PM 一句"京豆的要求是发豆和用豆需要同时支持或者同时屏蔽"点破本质。背景要一句戳中,不堆铺垫。

**已落地为流程强制(2026-09-14 PRD-009 退款不退货)**:光有记忆不够(这次又把满配草稿当终版交了)。已把裁剪规则固化到文件:
- `product-prd-framework/06_prd_templates/delivery_prd_template.md`——交付版骨架(A上游联动型/B功能feature型)+ 裁剪清单(删Claim Ledger整节/详见C0xx引用/依据列/风险应对列/源码公式/工程契约;待确认只留卡上线的)。
- `commands/deliver.md`——补裁剪清单和待确认砂门,明确草稿溯源"不删只转"(留draft供hook校验和harvest,交付版剥离)。
- `product-prd-framework/output_style_rules.md`——草稿态vs交付态对照表。
- `engine/skills/jdbean-deliver-pipeline/SKILL.md`——旧legacy模板路径(common/templates/、domains/finance/)已改指新库delivery_prd_template.md。
写/交 PRD 时**直接按 delivery_prd_template.md 的裁剪清单执行**,不要再靠临时判断。这次新学:C025(退款件数怎么填/接口硬校验)这种我"挖出来当亮点"的点,PM 判定是研发实现细节直接删——命中 [[prd-product-layer-truncation]],挖得深≠该进PM版。

关联 [[prd-product-layer-truncation]] 产品层截断、[[prd-must-be-solution-not-flow]] 方案非流水账、[[knowledge-no-prd-content]]、[[feedback-lead-with-core-answer]] 先给核心。
