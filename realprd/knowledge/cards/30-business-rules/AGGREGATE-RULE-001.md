---
schema_version: 1
id: AGGREGATE-RULE-001
type: business-rule
title: call-chains · 1. 业务链路全景（按域）
domain: aggregate
tags:
- '1.'
- 业务链路全景
- 按域
- aggregate
- call-chains:1. 业务链路全景（按域）
summary: 1. 业务链路全景（按域） 链路格式：入口（对外接口/MQ触发）→ 委托链（编排 Service → Strategy）→ 下游（RPC/MQ）→ 外部系统。 商详展示域 / 我的卡域（shop-display / my-cards）
  - 资产汇总查询 ：查各卡类型数量+总余额 → 并行三源（礼品卡数量金额 + 红包…
confidence: tentative
source_refs:
- knowledge/core/_aggregate/call-chains.md#1. 业务链路全景（按域）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: call-chains:1. 业务链路全景（按域）
  legacy_type: section
  legacy_path: core/_aggregate/call-chains.md
  legacy_line: 10
  legacy_end_line: 49
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 1. 业务链路全景（按域）
  conclusion: 1. 业务链路全景（按域） 链路格式：入口（对外接口/MQ触发）→ 委托链（编排 Service → Strategy）→ 下游（RPC/MQ）→ 外部系统。 商详展示域 / 我的卡域（shop-display /
    my-cards） - 资产汇总查询 ：查各卡类型数量+总余额 → 并行三源（礼品卡数量金额 + 红包…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# call-chains · 1. 业务链路全景（按域）

## 定义
1. 业务链路全景（按域） 链路格式：入口（对外接口/MQ触发）→ 委托链（编排 Service → Strategy）→ 下游（RPC/MQ）→ 外部系统。 商详展示域 / 我的卡域（shop-display / my-cards） - 资产汇总查询 ：查各卡类型数量+总余额 → 并行三源（礼品卡数量金额 + 红包…

## 结构
#### 1. 业务链路全景（按域）

> 链路格式：入口（对外接口/MQ触发）→ 委托链（编排 Service → Strategy）→ 下游（RPC/MQ）→ 外部系统。

##### 商详展示域 / 我的卡域（shop-display / my-cards）
- **资产汇总查询**：查各卡类型数量+总余额 → 并行三源（礼品卡数量金额 + 红包可用余额 + 膨胀金数量金额，各 1s 超时）→ 按规则合并 [core:shop-display.md §13] [core:my-cards.md §三]
- **按卡查详情**：查单卡余额+明细+扩展 → 单卡串行（本金→余额组成→赠金→聚合）或批量异步并行 [core:shop-display.md §3]
- **充值档位信息入口**：按卡类型路由（购物卡→激励系统 / 月卡→饭卡系统 / E卡→礼品卡促销），本域只做入口路由，推档细节在推荐域 [core:shop-display.md §10]
- **[2026-07新增] 按商家ID批量查余额**：查商家下卡品牌 → 并行查本金+赠金（各 1s 超时）→ 按商家维度聚合。**卡品牌查询只取第 1 页（pageSize 200）、无翻页循环，单次 vendor 数或品牌数 >200 静默截断**（PRD 边界风险）[core:shop-display.md §17.2]
- **[2026-07新增] 按商家ID批量查充值活动**：查卡品牌（推荐模式做入会过滤）→ 查充值活动 → 风控抹赠金 → 推荐选优（力度比最大者）[core:shop-display.md §17.3-17.4]
- **[2026-07新增] 按SKU查适用卡**：给定商品 SKU + pin → 并行查两路（适用卡 queryAllCardsBySkus + 实名校验）→ 赠金按 mid 合并 → doFilter 屏蔽信用充/月卡信用的品牌饭卡(1089)。以 SKU 维度匹配适用卡，区别于按卡ID/按商家/资产汇总 [core:shop-display.md §18]

##### 推荐域（recommendation）
- **即买即用推档位主链路**：按业务场景码路由策略 → 查 SKU 可用卡 → 试金石实验分流（固定/贴边/算法档位）→ 查档位 → 档位计算（版本分发）→ 验资（E卡查促销 token / 购物卡查红包规则）[core:recommendation.md]
- **风控抹赠金**：从老购物卡充值查询策略抽出为共用 helper，**老链路与新 vendor 链路共用**（详见 shop-display §17.4）[core:recommendation.md 风控节]

##### 充值域（recharge）——★ 跨模块共用管线
- **提交管线**（充值域与转赠域共用）：分布式锁 → 冻结膨胀金 → 预占激励库存 → 核销红包 → 提单 → 通知激励 → 取支付链接 → 异常补偿（取消预占/冲正红包/回滚本金/解冻）。按活动类型的"支持操作集"裁剪步骤 [core:recharge.md §5] [core:transfer-gift.md §6]
- **履约管线**（充值域与转赠域共用）：发收礼/退回 MQ 给礼品卡 → 等本金到账回调 → 红包转移 → 发完成 MQ。路由依据=履约活动类型集合；**本金到账回调由 `GiftCardRecharge.CallBack.topic`→MqGiftCardRechargeCallBackMsgHandler 驱动履约阶段二** [core:recharge.md §6, §13.1] [core:transfer-gift.md §7]
- **异步重试兜底**：定时任务扫描待重试/停留超时订单，重试上限后置终态 [core:recharge.md §11]

##### 转赠域（transfer-gift）——两条独立链路
- **链路A 膨胀金升级转礼品卡**：主动调用入口 → 查膨胀金→查映射→查活动→落库 → 异步走**提交管线** → **银行对账成功 MQ（`giftcard.recharge.topic`→MqRechargeMsgHandler）驱动支付闭环：条件解冻膨胀金（活动类型∈膨胀金转集合才解冻）→ payComplete/unfreezeSuccess**。注：提交管线 step8 doUnfreeze 虽列解冻步骤，链路 A 线上解冻实由本对账消费者独立触发 [core:transfer-gift.md §2, §9.1]
- **链路B 外卖卡/品牌饭卡转赠**：送礼系统 MQ（收礼/退回）触发 → **提交管线**（仅核销红包+提单+回滚+冲正）→ 礼品卡本金到账回调 → **履约管线**（红包转移+发完成 MQ）。**两阶段异步，中间靠本金到账回调 MQ 串联** [core:transfer-gift.md §6-7]

##### 结算核销域（settlement）
- **批量核销**：组装参数 → 礼品卡一次下发混合核销 [core:settlement.md §3]
- **单卡核销**：并行 5 路（红包核销 + 促销 token 预占 + 本金核销 + 月卡资产消费 + 即买即用红包发放，各 1s 超时），全部成功才成功 [core:settlement.md §4]
- **回滚**：先按请求 `extMap grayTag` 分流。`grayTag=1` 优先并行提交五路（礼品卡订单/红包交易按订单/月卡资产/促销 token/红包发放按订单），逐路最长 1000ms，任一空结果/失败/异常/超时使整体失败；非1保留旧 YHD/非 YHD 与组合分支，其中原并行四路（本金/赠金/月卡/促销）不删除。最终一致由结算页 MQ 兜底；静态路径不证明灰度已开启 [core:settlement.md §6]

##### 认款域（claim-fund）
- **创建→审批→核款**：创建落库（幂等）→ 定时任务补建 XBP 单（可选 AI 预审）→ XBP 审批回调（**线上入口是 HTTP `GET /api/xbp/callback`，非纯 JSF**）→ 通过发 MQ 通知备查 / 驳回记录 → 回执 → 终态 [core:claim-fund.md §2-6]
- **三个扫描 Job（类名与职责倒挂，以 biz 方法为准）**：`ClaimFundRetryCountJob`(60s)=补建 XBP 申请单（processExceptionForXbp 扫 XBP_WAITING）；`ClaimFundFlowRetryJob`(60s)=超 5 分钟积压报警（仅 log.error）；`ClaimFundXbpAgentAskJob`(120s，默认关)=扫待 AI 预审单调 Agent [core:claim-fund.md §4]
- **回执乱序补偿**：备查回执（send）可能先于 KA 审核结果到达，此时抛异常等 MQ 重试，依赖 KA 流程先落地（buildReverseProcess）[core:claim-fund.md §6.3]

##### 外卖卡/月卡域（meal-card）
- **月卡推档位**：并行（激励系统查普通档位 + 饭卡系统查月卡券包 + 资产账户查月卡次数）→ 档位计算 → 验资 → 模拟勾选试算 [core:meal-card.md §3-4]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/_aggregate/call-chains.md#1. 业务链路全景（按域）` |
