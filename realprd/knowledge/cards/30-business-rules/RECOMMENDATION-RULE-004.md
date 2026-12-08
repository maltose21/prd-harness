---
schema_version: 1
id: RECOMMENDATION-RULE-004
type: business-rule
title: recommendation · 新人标获取方式
domain: recommendation
tags:
- 新人标获取方式
- recommendation
- recommendation:新人标获取方式
summary: 新人标获取方式 - 调用方 ：卡中台自行调用，非结算传入 - 接口 ： UserResourceRpc.batchValidUser → NewUserTagsExport.batchValidUser （京东用户营销标签系统）
  - 参数映射 （ SubPropertyTypeNewUserParamEnum ）：…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#新人标获取方式
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:新人标获取方式
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 51
  legacy_end_line: 70
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 新人标获取方式
  conclusion: 新人标获取方式 - 调用方 ：卡中台自行调用，非结算传入 - 接口 ： UserResourceRpc.batchValidUser → NewUserTagsExport.batchValidUser （京东用户营销标签系统）
    - 参数映射 （ SubPropertyTypeNewUserParamEnum ）：…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 新人标获取方式

## 定义
新人标获取方式 - 调用方 ：卡中台自行调用，非结算传入 - 接口 ： UserResourceRpc.batchValidUser → NewUserTagsExport.batchValidUser （京东用户营销标签系统） - 参数映射 （ SubPropertyTypeNewUserParamEnum ）：…

## 结构
#### 新人标获取方式

- **调用方**：卡中台自行调用，非结算传入
- **接口**：`UserResourceRpc.batchValidUser` → `NewUserTagsExport.batchValidUser`（京东用户营销标签系统）
- **参数映射**（`SubPropertyTypeNewUserParamEnum`）：
  - E卡: newUserParam="ecard", midSpecified=false
  - 超市卡: "1"
  - 时尚卡(品牌购物卡): "2", midSpecified=true
  - 健康卡: "3"
  - 家装卡: "4"
  - 图书卡: "5"
  - 健康品牌卡: "6", midSpecified=true
- **触发条件差异**：
  - `ShoppingCardRechargeInfoSimpleStrategy/CardRightRechargeInfoStrategy`: E卡存在直接触发
  - `ShoppingCardRechargeInfoStrategy`: 通过 doDecideCalMode 命中试金石实验时触发（2026-11 起改为按活动独立配置，是否触发新人标查询可配，见 doDecideCalMode 章节）
  - `QueryAndRecommendStrategy/StrictSelectStrategy`: 没有新人标逻辑
- **E卡按历史单数分层查询（2026-11 新增）**：E卡即买即用场景生成新人校验入参时，除基础条（historyOrderNo=0 判 isNew）外**固定追加 historyOrderNo=1/2/3/4 四条查询**（ECARD_JMJY_HISTORY_ORDER_NOS={1,2,3,4}，4=『4单及以上』哨兵），NewUserValidDTO/UserMarketingValidResultDTO 新增 historyOrderNo、marketingId 字段；结果转换由『拆 resultMap key 反推』改为『按入参 marketingId 回查』，historyOrderNo≠null 时写入 bizConfigs[user_marketing]。marketingId 拼法：礼品卡=subTypeId_historyOrderNo，非礼品卡=subTypeId_mid_historyOrderNo。营销标签系统需按 (subType, mid, historyOrderNo) 三元组打标。V20 用 historyOrderHitMap（1/2/3/4→validNew）做 crowd 三元组历史单数交集匹配，0/1/2/3 全未命中时兜底置 4=true [core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:3833-3930, UserResourceConvert.java:227-300, NewUserValidDTO.java:17-28, EcardJmjyV20Service.java:557-590]

[core:代码分析 UserResourceRpcImpl.java 第201-225行, SubPropertyTypeNewUserParamEnum.java]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#新人标获取方式` |
