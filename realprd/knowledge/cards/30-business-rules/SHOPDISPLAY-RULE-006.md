---
schema_version: 1
id: SHOPDISPLAY-RULE-006
type: business-rule
title: shop-display · 6. 明细查询逻辑（queryTra…
domain: shop-display
tags:
- '6.'
- 明细查询逻辑
- queryTransactionRecordsById
- shop-display
- shop-display:6. 明细查询逻辑（queryTransactionRecordsById）
summary: 6. 明细查询逻辑（queryTransactionRecordsById） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryTransactionRecordsById/719-769]
  1. 查询项须含 TRANSACTION，否则返回空成功 2. 按…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#6. 明细查询逻辑（queryTransactionRecordsById）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:6. 明细查询逻辑（queryTransactionRecordsById）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 171
  legacy_end_line: 182
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 6. 明细查询逻辑（queryTransactionRecordsById）
  conclusion: 6. 明细查询逻辑（queryTransactionRecordsById） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryTransactionRecordsById/719-769]
    1. 查询项须含 TRANSACTION，否则返回空成功 2. 按…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 6. 明细查询逻辑（queryTra…

## 定义
6. 明细查询逻辑（queryTransactionRecordsById） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryTransactionRecordsById/719-769] 1. 查询项须含 TRANSACTION，否则返回空成功 2. 按…

## 结构
#### 6. 明细查询逻辑（queryTransactionRecordsById）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryTransactionRecordsById/719-769]
1. 查询项须含 TRANSACTION，否则返回空成功
2. 按 fundsTypeList 分别查：
   - 含 1(本金) → `queryCardDetailById` 查本金明细，带分页游标(prePage/nextPage/totalCount)
   - 含 2(赠金) → `queryHongBaoDetailById`(TRANSACTION) 查红包流水
3. **本/赠金混排**：当 mixTransactionWithIndex=true 且 fundsTypeList>1 时，合并后按 transactionTime 倒序（null 置最后），limit 为 pageSize；并生成本金游标(bjIndex)/赠金游标(zjIndex) `PageIndexVo` 用于翻页 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryTransactionRecordsById/757-764, getPageIndexVo/771-789]
4. 红包流水转换：交易类型经 `TransactionTypeEnum.getByBonusSendOperateType` 映射；红包过期时间 `fillExtInfoToHongBaoDetail` 反查 getUsableHongBaoList 后回填到明细 extMap [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java convertHongBaoRecordDTO2TransactionRecordDTO/876-921, fillExtInfoToHongBaoDetail/833-864]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#6. 明细查询逻辑（queryTransactionRecordsById）` |
