---
schema_version: 1
id: GLOBAL-RULE-010
type: business-rule
title: global · 2026-12 横切机制补充（明细归 settl…
domain: global
tags:
- 2026-12
- 横切机制补充
- 明细归
- settlement
- global
- global:2026-12 横切机制补充（明细归 settlement）
summary: 2026-12 横切机制补充（明细归 settlement） - 单卡回滚灰度/非灰度双路径 ： RollBackVirtualCardParameter.extMap grayTag=1 时优先并行提交五路——礼品卡订单 unDoSubmit、红包交易按订单回滚、月卡资产
  accReverse、促销 token 回…
confidence: tentative
source_refs:
- knowledge/core/global.md#2026-12 横切机制补充（明细归 settlement）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:2026-12 横切机制补充（明细归 settlement）
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 345
  legacy_end_line: 349
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2026-12 横切机制补充（明细归 settlement）
  conclusion: 2026-12 横切机制补充（明细归 settlement） - 单卡回滚灰度/非灰度双路径 ： RollBackVirtualCardParameter.extMap grayTag=1 时优先并行提交五路——礼品卡订单
    unDoSubmit、红包交易按订单回滚、月卡资产 accReverse、促销 token 回…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 2026-12 横切机制补充（明细归 settl…

## 定义
2026-12 横切机制补充（明细归 settlement） - 单卡回滚灰度/非灰度双路径 ： RollBackVirtualCardParameter.extMap grayTag=1 时优先并行提交五路——礼品卡订单 unDoSubmit、红包交易按订单回滚、月卡资产 accReverse、促销 token 回…

## 结构
#### 2026-12 横切机制补充（明细归 settlement）

- **单卡回滚灰度/非灰度双路径**：`RollBackVirtualCardParameter.extMap grayTag=1` 时优先并行提交五路——礼品卡订单 unDoSubmit、红包交易按订单回滚、月卡资产 accReverse、促销 token 回滚、红包发放按订单回滚；逐路 future.get 最长 1000ms，任一空结果/失败/异常/超时使整体 flag=false。grayTag 非1仍走 doLegacyRollback 旧 YHD/非 YHD 与组合路径，旧四路不删除。静态代码不证明灰度已开启。[core:代码分析 2026-12 ExpKeyConstants.java:354、Constants.java:44、RollbackCardGCAServiceImpl.java:125-140,240-309，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **灰度协议与幂等字段**：礼品卡订单回滚 giftCardAmount 固定 BigDecimal.ONE，不是入参金额或真实回滚本金；rfType=301、rfId=301_订单号保持稳定。授权账户仅复制 authPin，不复制 authCode；红包交易内部 DTO uuid 虽填订单号，但 RPC 下游请求只写 pin/orderId，未读取 uuid。[core:代码分析 2026-12 Constants.java:44-50、RollbackCardGCAServiceImpl.java:312-357、HongBaoTradeServiceRpcImpl.java:131-150，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **红包按订单回滚成功口径**：交易侧新增 `rollbackForOrder→rollbackHongBaoForUseFail`，success=true 或 resultCode=318 成功；318 是 final List 固定值而非当前可执行 DUCC 配置，其下游业务含义待证。发放侧新增 `rollbackForOrder→batchRollbackHongBaoForUseFail`，rollbackType=0，仅 success=true 成功。两路空/非成功为 FAIL，异常为 SYSTEM_EXCEPTION；接口注释和发放日志中的 DUCC 白名单不能覆盖实现。[core:代码分析 2026-12 IHongBaoTradeServiceRpc.java:19-27、HongBaoTradeServiceRpcImpl.java:68-80,131-150、IHongBaoSendServiceRpc.java:29-36、HongBaoSendRpcImplRpc.java:45-54,124-147，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#2026-12 横切机制补充（明细归 settlement）` |
