---
schema_version: 1
id: MYCARDS-RULE-003
type: business-rule
title: my-cards · 三、汇总策略 QueryGiftCardBa…
domain: my-cards
tags:
- 三
- 汇总策略
- QueryGiftCardBaseInfoStrategy
- type=3
- 购物卡汇总
- my-cards
- my-cards:三、汇总策略 QueryGiftCardBaseInfoStrategy（type=3 购物卡汇总）
summary: 三、汇总策略 QueryGiftCardBaseInfoStrategy（type=3 购物卡汇总） 3.1 总开关与降级 degradation() = !metaData.isQueryShoppingCardSwitch()
  （汇总总开关关闭则整体降级）。[core:代码分析 QueryGiftCardBase…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#三、汇总策略 QueryGiftCardBaseInfoStrategy（type=3 购物卡汇总）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:三、汇总策略 QueryGiftCardBaseInfoStrategy（type=3 购物卡汇总）
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 74
  legacy_end_line: 122
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三、汇总策略 QueryGiftCardBaseInfoStrategy（type=3 购物卡汇总）
  conclusion: 三、汇总策略 QueryGiftCardBaseInfoStrategy（type=3 购物卡汇总） 3.1 总开关与降级 degradation() = !metaData.isQueryShoppingCardSwitch()
    （汇总总开关关闭则整体降级）。[core:代码分析 QueryGiftCardBase…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 三、汇总策略 QueryGiftCardBa…

## 定义
三、汇总策略 QueryGiftCardBaseInfoStrategy（type=3 购物卡汇总） 3.1 总开关与降级 degradation() = !metaData.isQueryShoppingCardSwitch() （汇总总开关关闭则整体降级）。[core:代码分析 QueryGiftCardBase…

## 结构
#### 三、汇总策略 QueryGiftCardBaseInfoStrategy（type=3 购物卡汇总）

##### 3.1 总开关与降级

`degradation()` = `!metaData.isQueryShoppingCardSwitch()`（汇总总开关关闭则整体降级）。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 369-371]

##### 3.2 三源并行查询（线程池 jsfTaskExecutor，超时 1000ms）

`queryShoppingCardInfo` 提交三个 Future，各自 `get(1000, MILLISECONDS)`：[core:代码分析 QueryGiftCardBaseInfoStrategy.java 127-155]

> 线程池 `jsfTaskExecutor`（汇总/列表/详情并行查询共用）参数：core=32、max=256、queue=0、keepAlive=300s、拒绝策略 **CallerRunsPolicy**（队列 0，满则交主线程执行、不丢任务——高并发下并行退化为串行而非报错，是降级行为的隐藏前提）。[core:代码分析 spring-config-thread.xml · jsfTaskExecutor]

| 来源 | 查询方法 | RPC 调用 | 子开关 | 溯源 |
|------|------|------|------|------|
| 礼品卡数量金额 | getListResultDTO | myGiftCardServiceRpc.queryCardCountAndAmount | isQueryShoppingCardGiftSwitch | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 195-207] |
| 红包余额（超市赠金为主） | queryHongbaoBalance | myHongBaoBalanceServiceRpc.getUsableBalance | isQueryShoppingCardHongbaoSwitch | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 333-341] |
| 膨胀金数量金额 | queryExpansionCountAndAmount | myExpansionMoneyServiceRpc.queryExpansionMoneyAmountAndCount | isQueryShoppingCardExpansionSwitch | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 343-353] |

子开关关闭时对应来源返回 `SYSTEM_DEGRADATION`（不真正调用 RPC）。膨胀金还需 `checkPzjQuery(param)==true` 才查，否则返回 SUCCESS 空。红包入参固定 `setBlockMonthlyCardHongBao(true)`（屏蔽月卡红包）。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 321-327, 347-348]

##### 3.3 汇总数量/金额合并规则（buildPropertyWithResults）

[core:代码分析 QueryGiftCardBaseInfoStrategy.java 216-265]

- **礼品卡**：`amount` 累加各 CardCountAndAmountDTO.amount；`count` 累加 count；若卡类型 == 1081（超市卡）则标记 `isHaveSuperMarketCard=true`；每个卡类型生成一条 `PropertyGroupBySubTypeVo(cardType, amount)`。
- **红包**：若**无**超市卡，`count + 1`（红包整体算一张）；`amount` 累加红包总额；按 org 维度把红包余额加到对应 subType 的 PropertyGroupBySubTypeVo.balance 上。
- **膨胀金**：`count + availWalNum`；`amount + (payAmount + freeAmount)`；生成 `EXPANSION_CASH` 子类型条目。
- 方法注释明确：「有礼品卡有红包数量算 1，余额累加；有其中一个数量算 1，没有则数量为 0」。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 120-126]

##### 3.4 聚合卡合并（mergePropertyForGroup）

按 `needGroupCardTypeList` 把底层子类型的 balance 合并到聚合卡类型下（`metaData.getCardTypeGroupMap()` 反查归属），删除被合并的子项，最后还原入参 subType。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 165-192]

##### 3.5 关键常量

| 常量 | 值 | 含义 | 溯源 |
|------|------|------|------|
| SHOPPING_CARD_TYPE | 3 | 购物卡类型 | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 74] |
| GITF_CARD_TYPE_FOR_SUPERMARKET | "1081" | 超市卡（红包体系 JD_CHAO_SHI） | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 68, 71] |
| GITF_CARD_TYPE_FOR_FASHION | "1082" | 时尚卡（Fashion_Card） | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 69, 72] |
| GITF_CARD_TYPE_FOR_MEAL | "1084" | 外卖/饭卡（Takeout_Card） | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 70, 73] |
| QUERY_ITEM_GIFT_CARD | 2 | 查询项=礼品卡 | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 75] |
| EXPANSION_SOURCE_CODE | "BENEFITCENTER" | 膨胀金来源=权益中心 | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 76] |
| THREAD_TIMEOUT | 1000 | 并行查询超时(ms) | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 78] |

> 2026-11 Constants 新增常量中与查询/展示相关的主归属 shop-display（如 OPEN_XCARD_FLOOR 商详 XCard 独立楼层标）与推荐/充值域（UP_PRICE_TYPE 上浮档位类型、CROWD_POOL_* 人群平台常量等），详见对应域 Core 文档，本域查询链路无新增常量。[core:代码分析 2026-11 Constants.java 256-302, 355-361 快照d64d594a]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#三、汇总策略 QueryGiftCardBaseInfoStrategy（type=3 购物卡汇总）` |
