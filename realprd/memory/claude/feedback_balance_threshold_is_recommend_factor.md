---
name: balance-threshold-is-recommend-factor
description: "商详可再享/推卡的\"余额展示标准阈值\"(各卡种≥0.5/1/10)就是代码已固化的可再享楼层余额下限配置(推卡候选过滤因子)，不要当展示门槛追问"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 402f9950-f8f0-4dca-8e50-8cd61561026d
---

商详可再享 / 推卡场景中，BRD 给的"余额展示标准表"（品牌卡≥0.5 / 超市卡≥0.5 / 家装卡≥10 / 图书卡≥1 / 健康卡≥1）**不是一道独立的"展示入口门槛"，而是代码已固化的「可再享楼层余额下限配置」——一个推卡候选过滤因子**。

**Why**：PM 在 PRD-2026-010 纠正——我把这张阈值表当成"展示 vs 候选过滤"两义追问 PM。PM 回："你看一下代码或者知识库，这个应该是一个推卡的因子。" 卡中台代码 `CardMixRecommendForPDPStrategy` 可再享楼层选卡第一步就是：过滤候选卡 = 目标卡类型 + SKU可用 + **余额 > balanceFloorLimitMapForCardType 配置下限**（key=卡subTypeId，value=最低余额）。BRD 这张表就是各卡种的这个下限值。代码已答的事，不该追问 PM。

**How to apply**：
- 遇到"各卡种不同的余额阈值/最低金额表" → 先认定它是**推卡候选的余额下限因子**（balanceFloorLimitMapForCardType），不是新的展示规则。
- 接入新卡种 = 往这个配置 Map 里加一项（如超市卡 1081 → 0.5），属配置接入，不是新功能逻辑。
- 这再次印证 [[feedback_dont_ask_what_code_already_answers]]：追问前必须先穷尽 Core 层代码，代码已固化的过滤因子/阈值机制不许问 PM。
- 关联 [[project_requirement_type_routing]] 展示聚合类/决策类的候选过滤因子。
