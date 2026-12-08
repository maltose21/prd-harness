---
prd_id: PRD-2026-010
title: 指数3.0升级buybox — 京豆返豆流水skuid适配
type: 上游联动/逆向改造型
domain: shoppingbeans
online_target: 双11前第一版（跟随主项目1期）
status: draft
owner: 崔兆明
---

# PRD-2026-010：指数3.0升级buybox — 京豆返豆流水skuid适配（草稿）

> 本文为草稿态，带 Claim Ledger 全套溯源脚手架，供内部质检与过 hook 校验。交付版见 `deliver/final.md`（剥离脚手架）。

## 1. 背景与目标

### 上游需求（业务方：指数交易团队，肖飞技术架构）

指数交易升级 buybox，核心是把 C端/交易架构从"指数套装结构"改为"普通单品订单结构 + 指数品扩展节点"。订单主节点从"指数品"变为"跟卖品（销售品）"，"一次交易只会有一个跟卖品，不再有多跟卖品拆单"；指数品的主站价、渠道价下单也要拆单（详见 Claim Ledger C001）。

主PRD在"订单结构改造对其他系统的影响"表中，把京豆列为改造方，原文一行：**"京豆：取 ocs 使用跟卖品，展示返豆流水用指数品 skuid"**（详见 Claim Ledger C002）。

### 本次目标

京豆购物返豆链路适配指数订单去套装化：**返豆计算/发豆记账取跟卖品（销售品）skuid，对用户展示的返豆流水回填指数品 skuid**，两处口径分离且一致；保证去套装（切一段单）后返豆不错记、不漏发、历史单不错乱。

## 2. 需求范围与不做范围

### 需求范围

- 返豆计算/发豆记账的 skuid 取数逻辑，适配去套装后的新订单结构（详见 Claim Ledger C003、C004）
- 取数改造覆盖的返豆业务线：大盘返豆、Plus 返豆、黔货出山、青绿/酒类积分——各线均有独立计算分支，去套装后取数 skuid 来源统一改（详见 Claim Ledger C012）
- 返豆流水对用户展示回填指数品 skuid 的口径（详见 Claim Ledger C005）
- 去套装后返豆发放/退款逆向的 skuid 匹配、SN 幂等键跨版本兼容（详见 Claim Ledger C006、C007）
- 取数失败的降级/兜底策略（详见 Claim Ledger C008）

### 不做

- **京豆抵扣在新交易结构下的入参可用性改造**——属 jingbean-core 底层抵扣改造，本次不纳入（用户 2026-09-15 确认，详见 Claim Ledger C009）
- **促券/返豆下沉到销售品维度**（主PRD 3.8）——属指数运营侧促券中台改造
- **E卡/超市卡、红包在指数场景可用性**——非京豆资产（owner=窦健雄/田宏莹）
- **指数国补下线（wareCanGov 决策标下线）京豆侧适配**——京豆是否读该决策标做抵扣决策，代码无锚点，挂 §10 待确认，待研发确认后再定是否需京豆改（详见 Claim Ledger C010）

## 3. 业务场景

### 场景A：指数主站价订单返豆（跟卖品主站价托管）

用户购买 buybox 下的跟卖品，跟卖品接主站价托管。去套装后订单主节点是跟卖品，返豆按跟卖品计算发放，实付金额取主站价并扣减 OCS 236调价资产，流水对用户展示指数品 skuid（详见 Claim Ledger C003、C005、C013）。

### 场景B：指数渠道价订单返豆（跟卖品渠道价报价）

用户购买 buybox 下的跟卖品，跟卖品走渠道价报价。同样去套装为普通单品单，返豆按跟卖品计算，实付金额取渠道价并扣减 OCS 236调价资产，展示回填指数品 skuid。主站价单与渠道价单会拆成不同订单，返豆分别计算发放（详见 Claim Ledger C001、C006、C013）。

### 场景C：历史套装结构订单

改造上线前的历史套装订单，返豆流水已按旧结构（OCS `type=509` 扩展节点）记录。新老结构订单的流水展示需兼容不错乱（详见 Claim Ledger C007）。

## 4. 规则设计

| 规则 | 内容 | 依据 |
|---|---|---|
| R1 现状取数机制 | 现状京豆通过 OCS 扩展节点 `type=509`（指数SKU）拿到"真实sku(跟卖品)↔指数sku"对应关系：计算发豆用真实sku（跟卖品）、发豆 memo 把真实sku替换回指数sku展示。**指数交易切成一段单后，该扩展节点通过 ocs 拿不到了** | C002、C003 |
| R2 取数改造 | 去套装后，返豆计算/发豆记账的 skuid 取跟卖品（销售品）skuid；取数来源从"OCS `type=509` 扩展节点"改为上游 ofc/ocs 去套装后的新结构（依赖上游新xml定稿） | C003、C004 |
| R3 展示回填 | 对用户展示的返豆流水回填指数品 skuid（沿用现状 memo 替换 + extInfo 存 indexSku 的机制，取数来源改为新扩展节点） | C005 |
| R4 记账/展示口径分离 | 记账用跟卖品 skuid、展示用指数品 skuid，两处口径分离且一致；同一笔流水两个 skuid 的落地方式（同笔存两字段 / 取数时转换）待 PM 定 | C005、待确认Q1 |
| R5 逆向匹配 | 去套装后返豆按跟卖品 skuid 发放，退款退货逆向扣回按跟卖品 skuid 匹配原发放流水；主站价单/渠道价单拆单后分别退款，扣回粒度与发放对齐 | C006 |
| R6 SN幂等跨版本 | 返豆发豆/退款 SN 幂等键若含 skuId，改跟卖品后改造上线前后同订单 skuId 不同→SN 不同，需处理跨版本防重（版本标/双键兼容），避免重复发/漏发 | C007、待确认Q研发2 |
| R7 取数失败降级 | 去套装后若取跟卖品 skuid 失败/取空（订单结构异常、扩展节点缺失），沿用现状 work 重试机制（异常跳过、稍后重试，对齐 R23 动态限流）；是否静默降级为不返待 PM 定 | C008 |
| R8 业务线覆盖 | 取数改造覆盖大盘返豆、Plus 返豆、黔货出山、青绿/酒类积分——各线均为独立计算分支，去套装后取数 skuid 来源统一改；各线在指数场景是否全部适用需 PM 确认（易漏黔货出山/青绿） | C012 |
| R9 实付口径 | 返豆实付金额：主站价单取主站价、渠道价单取渠道价，均扣减 OCS 236调价资产（负向）；支付完成页预返扣减、订单前预返（商详/购物车/结算页）不扣 | C013 |

## 5. 正向/逆向流程

### 正向（发放）

```
订单完成MQ
  → OrderTaskWorkServiceImpl.handleTaskV2（公共校验：订单类型/sendpay=1090/配送/发票）
  → 取数[改造]：从新指数品扩展节点取 跟卖品skuid（计算用）+ 指数品skuid（展示用）
     现状：OcsServiceImpl.parseAmountExpand 解析 type=509 → 去套装后此节点拿不到，改新结构
  → 返豆计算（跟卖品skuid，含OCS 236调价/补贴金实付扣减）
  → 发豆记账（OrderAccountTaskWorkServiceImpl.saveOrderSendAccount，跟卖品skuid维度台账）
  → 发豆memo[改造]：indexTransFlag=true 时把memo真实sku替换为指数sku展示（沿用现状机制）
```

### 逆向（退款扣回）

```
退款MQ
  → RefundAccountTaskWorkServiceImpl（退款扣豆，SN幂等防重）
  → 按跟卖品skuid匹配原发放流水[改造：匹配键适配]
  → 写退款台账 + ACF台账（RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore）
  → 计费消息（sendDeductMqMessage，过不计费过滤）
```

## 6. 上下游影响

| 系统 | 影响 | 依赖 |
|---|---|---|
| 上游 ofc/结算页（李雪芳/芦逸蓝） | 京豆取数依赖其去套装后的新订单xml结构定稿（主PRD 3.20.4 标"改造"待定） | C004、C011 |
| 京豆返豆计算/发豆work（admin.shoppingbeans） | 取数skuid来源改造、发豆台账、memo展示回填 | C003、C005 |
| 京豆退款扣豆链路 | 逆向匹配键适配、SN幂等跨版本兼容 | C006、C007 |
| jingbean-core 抵扣（国补相关） | 国补下线是否影响京豆抵扣，待研发确认（不在本次实做范围） | C010 |

## 7. 数据/配置/状态

- 返豆发豆台账：跟卖品 skuid 维度（现状订单维度台账 saveOrderSendAccount）
- 流水展示字段：indexSku（现状 OrderAmount.indexSku 字段、extInfo/expandInfo 存 indexSku）
- SN 幂等键：组成待研发深查确认（是否含 skuId）
- 豆种：购物返豆走营销豆（2026后新发唯一类型），本次不改豆种规则

## 8. 风险与异常

| 风险 | 说明 | 应对 |
|---|---|---|
| SN幂等跨版本失效 | 改造上线前后同订单 skuId 不同→SN 不同，可能重复发/漏发 | 版本标或双键兼容（R6，待研发） |
| 取数依赖上游未定稿 | 京豆取数细节依赖 ofc/ocs 新xml，上游标"改造"待定 | 等上游定稿再定京豆取数细节（C011） |
| 历史单流水错乱 | 新老结构订单展示口径不一致 | 兼容策略待 PM 定（C007） |
| 取数失败资损/漏返 | 去套装后取跟卖品skuid失败 | 沿用work重试；降级策略待定（R7） |

## 9. Claim Ledger(可溯源结论表)

| claim_id | prd_section | claim_text | claim_type | source | source_access_status | source_quote | confidence | risk_tag | human_confirm_required | reasoning_note | counterexample_check | review_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C001 | 背景 | 指数订单去套装为普通单品结构，一次交易只有一个跟卖品，主站价/渠道价单分别拆单 | fact | `~/Downloads/【主PRD】指数3.0 升级buybox.pdf`（3.20.4 ofc拆分行） | remote_snapshot | "一次交易只会有一个跟卖品，不会有多个跟卖品的情况了；指数品的渠道价和主站价下单，也要拆单" | high | 历史兼容/跨系统 | false | - | - | pass |
| C002 | 背景 | 京豆改造点：取ocs使用跟卖品，展示返豆流水用指数品skuid | fact | `~/Downloads/【主PRD】指数3.0 升级buybox.pdf`（3.20.4 影响表·京豆行） | remote_snapshot | "京豆：取ocs使用跟卖品，展示返豆流水用指数品skuid（改造，崔兆明）" | high | 计算口径 | false | - | - | pass |
| C003 | 规则设计 | 现状京豆通过OCS扩展节点type=509拿"真实sku(跟卖品)↔指数sku"对应，计算用真实sku、memo展示替换回指数sku；切一段单后该节点通过ocs拿不到 | fact | `~/jd-repos/admin.shoppingbeans.jd.local/.../OcsServiceImpl.java`（parseAmountExpand, INDEX_SKU_TYPE=509） | local_verified | "处理指数sku，orderAmountExpend type=509时为真实sku，skuId为指数sku；指数交易切成一段单之后，通过ocs拿不到了" | high | 计算口径 | false | - | - | pass |
| C004 | 规则设计 | 去套装后返豆计算/记账取跟卖品skuid，取数来源从OCS type=509扩展节点改为上游新结构 | derived_claim | 推导自 C002 + C003 | local_verified | 见C002/C003 | high | 计算口径 | true | C002主PRD要求"取ocs用跟卖品"，C003证明现状靠type=509节点拿跟卖品且切段单后拿不到，故取数来源必须改 | 若上游新结构仍保留等价的跟卖品↔指数品映射节点且字段不变，则京豆仅需改节点解析、不改取数主逻辑——需上游xml定稿确认 | needs_confirmation |
| C005 | 规则设计 | 返豆流水对用户展示回填指数品skuid，沿用现状memo替换+extInfo存indexSku机制 | fact | `~/jd-repos/admin.shoppingbeans.jd.local/.../OrderTaskWorkServiceImpl.java:2057-2058,2084` | local_verified | "indexTransFlag=true && indexSku!=null 时 memo.replace(skuId→indexSku)；extInfo.put(indexSku,...)" | high | 计算口径 | false | - | - | pass |
| C006 | 规则设计 | 去套装后返豆按跟卖品skuid发放，退款逆向按跟卖品skuid匹配原流水；主站价/渠道价单分别退款扣回粒度对齐发放 | derived_claim | 推导自 C001 + `admin.shoppingbeans-R005/R009`（退款写ACF台账+计费消息） | local_verified | R005"退款也需写ACF台账"；R009"退款扣豆计费消息过不计费过滤" | medium | 逆向/资损 | true | C001拆单后订单粒度变，退款需按新粒度和跟卖品skuid匹配原发放，否则逆向错配 | 若逆向按订单号+批次匹配而非skuid，则skuid来源变不影响匹配——需深查退款匹配键 | needs_confirmation |
| C007 | 规则设计 | 返豆SN幂等键若含skuId，改跟卖品后跨版本同订单SN不同，需版本兼容防重复发/漏发 | assumption | `admin.shoppingbeans-R008/R009`（发豆/退款计费消息防重） | local_verified | R008"订单发豆完成后计费消息需先过计费过滤" | to_confirm | 幂等性/资损 | true | 现状发豆/退款有SN防重，若SN含skuId则改跟卖品后跨版本SN变 | 若SN幂等键用orderId+jbeansType不含skuId，则skuid来源变不影响幂等——需研发深查SN组成 | needs_confirmation |
| C008 | 规则设计 | 取跟卖品skuid失败沿用现状work重试（异常跳过稍后重试） | fact | `~/jd-repos/admin.shoppingbeans.jd.local/.../OcsServiceImpl.java`（parseAmountExpand后异常注释）+ `admin.shoppingbeans-R023`动态限流 | local_verified | "抛出异常，跳过这条任务，稍后重试即可"；R023"计算work处理订单前获取动态限流令牌" | high | 跨系统 | false | - | - | pass |
| C009 | 不做范围 | 京豆抵扣在新交易结构下的入参可用性改造本次不做 | fact | [PM确认,用户对话2026-09-15] | manual_summary | 用户2026-09-15确认：范围只做返豆skuid适配+国补下线 | high | - | false | - | - | pass |
| C010 | 不做范围/待确认 | 指数国补决策标wareCanGov下线，京豆抵扣是否需适配无代码锚点，待研发确认 | assumption | `~/Downloads/【主PRD】...pdf`（需求描述红字）+ `jingbean-core-R011/R012`（指数国补抵扣拆分） | remote_snapshot | 主PRD"决策综合标识wareCanGov=1本次下线...按主站通用逻辑支持国补即可"；R011"指数国补依赖规则计算+拆分链路" | to_confirm | 跨系统/资损 | true | 主PRD国补下线在决策/交易侧，未在京豆行点名；R011证明京豆核心承接过指数国补抵扣拆分，但与wareCanGov决策标关系无锚点 | 若京豆抵扣计算不读wareCanGov标（该标只用于交易/决策侧比价），则国补下线京豆无感知、无需改 | needs_confirmation |
| C011 | 上下游影响 | 京豆取数细节依赖上游ofc/ocs去套装后新订单xml定稿 | fact | `~/Downloads/【主PRD】...pdf`（3.20.4 ofc拆分行/结算页中台行标"改造"） | remote_snapshot | "结算页中台：指数订单结构调整，给出新xml，在订单商品维度cartxml标记主站价和渠道价（改造）" | high | 跨系统 | false | - | - | pass |
| C012 | 需求范围/规则设计 | 取数改造覆盖大盘/Plus/黔货出山/青绿各返豆线，各线独立计算分支；是否全部适用指数场景需PM确认 | derived_claim | `admin.shoppingbeans-R001`(Plus calcPointsPlusScore)+`R002`(黔货出山 calcPointsQianHuoChuShanScore)+`R024`(青绿 calcPointsForMzsp) | local_verified | R001"Plus会员订单返豆有专门计算逻辑"；R002"黔货出山订单返豆与Plus分开计算"；R024"青绿美妆按新发放类型计算，与Plus黔货出山分开" | high | 计算口径 | true | 各返豆线是独立计算分支各自取skuid，去套装后取数来源统一变，故都需改；不能只改大盘漏其他线（09常见坑"业务线拆分漏线"） | 若某返豆线在指数buybox场景不适用（如黔货出山/青绿不参与指数交易），则该线无需改——需PM确认各线在指数场景适用性 | needs_confirmation |
| C013 | 场景/规则设计 | 返豆实付金额主站价单取主站价、渠道价单取渠道价，均扣减OCS 236调价资产；支付完成页预返扣、订单前预返不扣 | fact | `admin.shoppingbeans-R031/R032`（236调价实返扣减/预返分层） | local_verified | R031"购物返豆实返需扣减236-调价优惠（负向资产），拆到商品行"；R032"支付完成页预返扣减236，订单前预返不涉及扣减" | high | 计算口径/资损 | false | - | - | pass |

## 10. 待确认项

| claim_id | 待确认问题 | 影响 | 建议确认人/材料 | 截止时间 |
|---|---|---|---|---|
| C010 | 指数国补下线（wareCanGov决策标下线）京豆抵扣侧是否需改造？京豆抵扣计算是否读该决策标？ | 决定本PRD是否新增"国补下线"需求2；决定京豆是否卡主项目上线 | 研发肖飞/李娜（决策服务）+ jingbean-core 研发 | 主项目1期评审前 |
| C004 | 上游ofc/ocs去套装后的新订单xml结构（跟卖品↔指数品映射节点）——京豆按什么字段取跟卖品/指数品skuid？ | 决定京豆取数改造的具体边界（改节点解析 vs 改取数主逻辑） | 上游 李雪芳(ofc)/芦逸蓝(结算页)，等新xml定稿 | 上游xml定稿后 |
| R4/Q1 | 返豆双skuid落地方式：同笔流水存跟卖品+指数品两字段，还是记账存跟卖品、展示时转换？ | 决定流水表结构改造方式、历史单兼容成本 | PM + 研发评审 | 详设前 |
| C007/Q研发2 | 返豆发豆/退款SN幂等键是否含skuId？跨版本（上线前后）同订单SN一致性如何保证？ | 决定是否需版本标/双键兼容，防重复发/漏发（资损） | admin.shoppingbeans 研发深查 | 详设前 |
| C007 | 历史套装结构订单流水是否刷数/双读兼容？还是只对上线后新单生效？ | 决定历史单展示口径、刷数工作量 | PM + 研发 | 详设前 |
| C008 | 去套装后取跟卖品skuid失败/取空，返豆静默降级为不返还是拦截？流水展示回填指数品skuid取不到时展示什么？ | 决定异常口径、用户体验、防资损 | PM | 详设前 |

## 11. 验收标准

1. 指数主站价单、指数渠道价单去套装后，返豆按跟卖品 skuid 正确计算发放，金额口径与新交易结构一致（含 OCS 236调价/补贴金实付扣减）。
2. 返豆流水对用户展示回填指数品 skuid，与记账的跟卖品 skuid 口径分离且一致。
3. 退款退货时逆向扣回按跟卖品 skuid 匹配原发放流水，主站价/渠道价单分别退款扣回粒度对齐。
4. 改造上线前后同订单 SN 幂等不重复发、不漏发（跨版本兼容）。
5. 历史套装结构订单流水展示不错乱。
6. 取跟卖品 skuid 失败时按约定降级/重试，不产生错记账或资损。

## 12. 引用依据

- 主PRD：`~/Downloads/【主PRD】指数3.0 升级buybox.pdf`（52页，3.20 订单/售后、3.20.4 影响表、需求描述红字）
- 源码事实：`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`（R003/R005/R008/R009/R022/R023/R029/R030）
- 源码深查：`~/jd-repos/admin.shoppingbeans.jd.local` — `OcsServiceImpl.parseAmountExpand`（type=509/indexSku）、`OrderTaskWorkServiceImpl`（indexSku memo替换 2057-2058、extInfo 2084）、`OrderAccountTaskWorkServiceImpl.saveOrderSendAccount`
- 国补相关：`applications/jingbean-core/system_facts/business-rules.md`（R011/R012 指数国补抵扣拆分）
- 域知识：`product-prd-framework/03_domain_packs/shoppingbeans/`（05决策树 树5改价返豆、09常见坑）
- 前序：`docs/prd/PRD-2026-005-buybox-jingbean/extract/v1.md`（39页旧版提取，含抵扣入参分析，历史归档）
