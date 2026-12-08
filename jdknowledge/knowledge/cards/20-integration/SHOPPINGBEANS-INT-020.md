---
schema_version: 1
id: SHOPPINGBEANS-INT-020
type: integration
title: admin.shoppingbeans.jd.local · re…（4）
domain: shoppingbeans
tags:
- responsibilities
- TRD-批次2-购物返豆
- shoppingbeans
- admin.shoppingbeans.jd.local:responsibilities#TRD-批次2-购物返豆
summary: '[TRD-批次2-购物返豆] - 负责购物返豆正向计算work：识别订单类型、sendpay、配送、发票、商品标、黑名单等条件后生成发豆任务；多倍返只复用公共校验，不复用大盘全部过滤规则。（来源:TRD-2025-Q2-12-返豆规则+TRD-2025-Q2-16-多倍返上线,代码已验证OrderTaskWorkSe…'
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md#TRD-批次2-购物返豆
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:responsibilities#TRD-批次2-购物返豆
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md
  legacy_line: 23
  legacy_end_line: 37
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  upstream: admin.shoppingbeans.jd.local
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · re…（4）

## 定义
[TRD-批次2-购物返豆] - 负责购物返豆正向计算work：识别订单类型、sendpay、配送、发票、商品标、黑名单等条件后生成发豆任务；多倍返只复用公共校验，不复用大盘全部过滤规则。（来源:TRD-2025-Q2-12-返豆规则+TRD-2025-Q2-16-多倍返上线,代码已验证OrderTaskWorkSe…

## 结构
#### [TRD-批次2-购物返豆]

- 负责购物返豆正向计算work：识别订单类型、sendpay、配送、发票、商品标、黑名单等条件后生成发豆任务；多倍返只复用公共校验，不复用大盘全部过滤规则。（来源:TRD-2025-Q2-12-返豆规则+TRD-2025-Q2-16-多倍返上线,代码已验证OrderTaskWorkServiceImpl.handleTaskV2）
- 负责购物返豆发放后的台账与计费消息衔接：发豆成功后进入写账、ACF台账和计费消息链路，特殊不计费场景通过DUCC配置过滤。（来源:TRD-2025-Q2-10-施坦威计费最终版,代码已验证OrderAccountTaskWorkServiceImpl.sendAwardMqMessage/BillingServiceImpl.billing）
- 负责退款逆向扣回：退款完成后按订单/商品维度查询既有发豆流水，能匹配发放流水时插入扣回任务，避免未发豆时误扣。（来源:TRD-2025-Q2-33-手动领豆退款漏洞+TRD-2025-Q1-14-超13月退款,代码已验证RefundAccountTaskWorkServiceImpl/RefundGreenTaskWorkServiceImpl）
- 负责多倍返活动后台与商家接口：活动创建、编辑、列表、详情、业务ID导入、SKU生效查询和活动文件处理均归本应用，而不是京豆核心账本。（来源:TRD-2025-Q2-26-多倍返商家后台接口,代码已验证ShoppingBeansRebateServiceImpl/RebateActivityFileProcessWorkServiceImpl）
- 负责多倍返预返计算：预返接口需要把大盘、品牌、PLUS、类目和京豆多倍返扩展结果合并后返回，并保留多倍返来源信息供展示侧使用。（来源:TRD-2025-Q2-16-多倍返上线+TRD-2025-Q2-34-plus多倍返需求设计,代码已验证ShoppingBeansRpcServiceImpl.queryPredictPoints/RebatePredictPointsHandler.calcPoints）
- 负责PLUS多倍返人群判断：活动规则中维护人群属性，商家端老请求缺失人群属性时按全部用户兼容；计算时按用户身份命中对应人群。（来源:TRD-2025-Q2-34-plus多倍返需求设计,代码已验证ShoppingBeansRebateServiceImpl.addRebateActivityRule/RebatePredictPointsHandler.calcPoints）
- 负责PIN待领取与订单批量查询：为展示入口提供PIN待领取京豆总数、订单号批量查询京豆数量和领取状态能力，但不负责上游展示位编排。（来源:TRD-2025-Q2-23-PIN待领取豆+TRD-2025-Q2-30-批量订单查京豆,代码已验证ShoppingBeansManualCollectServiceImpl/ShoppingBeansRpcServiceImpl.queryOrderSendBeansList）
- 负责七鲜/买菜购物送豆落地：本应用在计算与发放链路承接指定豆池、订单文案memo和发豆监控；七鲜前台和买菜订单源系统不归本应用。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）
- 负责青绿减碳发放与退款扣回：本应用承接青绿商品识别、无礼盒美妆订单发积分、青绿发分、青绿退款扣分和青绿HBase防重/明细。（来源:TRD-2025-Q2-2-青绿减碳三期+TRD-2025-Q3-13-青绿返分设计,代码已验证OrderGreenCalcTaskServiceImpl/OrderGreenJpeasTaskWorkServiceImpl/RefundGreenTaskWorkServiceImpl/HbaseWorkService）
- 负责不返豆原因和消息防重历史治理：本应用通过DongSchedule执行购物不返豆原因表、订单完成防重表和退款完成防重表历史数据清理，控制保留期与批量删除节奏。（来源:TRD-2025-Q4-不返豆历史删除系分+TRD-2026-H2-13-购物返利worker积压上线,代码已验证CalcFilterReasonLogCleanupJob/DuccWorkerConfig）
- 负责购物返利worker积压扫描治理：本应用只新增线上待处理数据扫描与跨分片SQL规避，不改变原订单/退款业务语义。（来源:TRD-2026-H2-13-购物返利worker积压上线+TRD-2026-H2-13-购物返利worker积压系分）
- 负责承接商品号段解耦对预返接口的影响：预返入参可透传商品标 `flbusimodel`，本应用按商品标进行自营/POP判断，不应在购物车预返接口内额外兜底查商品标。（来源:TRD-2026-H2-9-购物车预返豆批量查询接口+TRD-2026-H2-9-商品号段解耦系分）
- 不负责纯上线文案、卡中台/京东卡卡品关系、虚拟卡JSF能力、卡中台订单推卡等错页或跨域内容；这些材料已在本批报告中标记为未写入正文。（来源:TRD-2025-Q2-12-订单完成push概要设计+TRD-2026-H1-32-评价退货扣豆重复上线方案,业务描述未代码确认）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md#TRD-批次2-购物返豆` |
