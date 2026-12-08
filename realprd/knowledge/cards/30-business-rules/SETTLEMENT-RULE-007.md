---
schema_version: 1
id: SETTLEMENT-RULE-007
type: business-rule
title: settlement · 6. 回滚/冲正流程
domain: settlement
tags:
- '6.'
- 回滚
- 冲正流程
- settlement
- settlement:6. 回滚/冲正流程
summary: 6. 回滚/冲正流程 6.1 批量回滚（BatchRollbackGiftCardStrategy） 组装 BatchParamOrder (逐 order 的 MixOrderParam，rfId 同核销) → 调 giftCardOrderServiceRpc.unDoBatchSubmitOrder
  → isF…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#6. 回滚/冲正流程
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:6. 回滚/冲正流程
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 179
  legacy_end_line: 212
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 6. 回滚/冲正流程
  conclusion: 6. 回滚/冲正流程 6.1 批量回滚（BatchRollbackGiftCardStrategy） 组装 BatchParamOrder (逐 order 的 MixOrderParam，rfId 同核销) → 调
    giftCardOrderServiceRpc.unDoBatchSubmitOrder → isF…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 6. 回滚/冲正流程

## 定义
6. 回滚/冲正流程 6.1 批量回滚（BatchRollbackGiftCardStrategy） 组装 BatchParamOrder (逐 order 的 MixOrderParam，rfId 同核销) → 调 giftCardOrderServiceRpc.unDoBatchSubmitOrder → isF…

## 结构
#### 6. 回滚/冲正流程

##### 6.1 批量回滚（BatchRollbackGiftCardStrategy）
组装 `BatchParamOrder`(逐 order 的 MixOrderParam，rfId 同核销) → 调 `giftCardOrderServiceRpc.unDoBatchSubmitOrder` → isFlag 判定成败 → 异常向上抛。逻辑结构与批量核销对称。[core:代码分析 BatchRollbackGiftCardStrategy.java doBusiness L55-86]

##### 6.2 单卡回滚真实落地（RollbackCardGCAServiceImpl，赠金冲正核心）
**先按请求级 `extMap grayTag` 分流（2026-12 新增）**：`grayTag=1` 时优先进入五路并行回滚，不再先按 originId 走旧 YHD/非 YHD 分流；其他值仍进入抽出的 `doLegacyRollback` 旧逻辑。静态代码只证明路径存在，不证明灰度已在运行配置中开启。[core:代码分析 2026-12 ExpKeyConstants.java:354、Constants.java:44、RollbackCardGCAServiceImpl.java:125-140,240-272，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

灰度五路会先全部提交，再逐路 `future.get`（单路最长 1000ms）聚合：①礼品卡订单 `unDoSubmit`；②红包交易按订单 `rollbackForOrder`；③月卡资产 `accReverse`；④促销 token 回滚；⑤红包发放按订单 `rollbackForOrder`。任一空结果、失败、异常或超时都把整体 `flag=false`。[core:代码分析 2026-12 RollbackCardGCAServiceImpl.java:240-309，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

**非灰度旧路径**按本金/赠金组合走不同回滚路径，以下既有事实保留：[core:代码分析 RollbackCardGCAServiceImpl.java doLegacyRollback]

| 组合 | 回滚动作 |
|------|---------|
| 本金 且（赠金 或 含E卡赠卡促销 `hasGiveCardPromotion`） | **异步并行回滚** `asyncRollbackCardAndSubAsset` |
| 仅本金 | `giftCardOrderServiceRpc.unDoSubmit` |
| 仅赠金 | `rollbackSubAsset` → `hongBaoTradeService.rollbackHongBao` |
| 无本金无赠金 | 异常场景，直接 `flag=false` |
| 即买即用冻结红包发放 | 额外 `hongBaoSendService.batchRollbackHongBao` 回滚发放 |

> 触发条件 = `containsCard && (containsSubAsset || hasGiveCardPromotion)`，即**本金 且（赠金 或 含E卡赠卡促销）**。`hasGiveCardPromotion` = giftCardList 为空或存在 memberId 以 `"E-"`(`ECARD_MEMBERID_START`) 开头的卡。「本金+无赠金但有E卡赠卡促销」也走异步并行路径、不走仅本金同步路径。[core:代码分析 RollbackCardGCAServiceImpl.java doBusiness L164]

**异步并行回滚（asyncRollbackCardAndSubAsset）**并行执行 4 路：卡本金 `unDoSubmit`、赠金 `rollbackHongBao`、月卡资产 `accReverse`、礼品卡促销 `rollbackPromotionToken`。任一失败 `flag=false`。[core L309-393]

##### 6.3 最终一致性设计（关键）
回滚接口调用**不强求部分成功部分失败的处理**——注释明确："接口调用只是为了更快地回退资产，**接口结果不影响数据的最终一致性，结算页最后还是会发回滚 MQ**"。即：同步回滚接口是**加速手段**，兜底由结算页 MQ 保证。[core:代码分析 RollbackCardGCAServiceImpl.java L320 注释]

##### 6.4 回滚可回滚性判定
- 赠金回滚只处理合法资产类型(`SubAssetTypeEnum.isValidCode`)；**冻结红包(state=5)不进普通回滚列表**，单独走发放回滚(`rollbackHongBaoSend`)。[core:代码分析 RollbackCardGCAServiceImpl.java buildSubAssetVoList L505-545]
- 红包列表为空时 `rollbackHongbao` 直接返回成功（无可回滚）。[core L403-413]
- 礼品卡促销回滚 operateType=`ECARD_OPERATYPE_ROLLBACKORDERID`，仅当含 E卡赠卡(memberId 以 `ECARD_MEMBERID_START` 开头)时触发。[core L414-439]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#6. 回滚/冲正流程` |
