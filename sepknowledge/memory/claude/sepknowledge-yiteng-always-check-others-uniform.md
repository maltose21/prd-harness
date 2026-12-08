---
name: sepknowledge-yiteng-always-check-others-uniform
description: "积分商城需求的业务线处理铁律——除伊藤外所有业务线一视同仁沿用现状不单开问题；伊藤(GIFT)有外部库存系统对接特殊逻辑,每个涉库存/活动商品/兑换的需求必主动自查是否影响伊藤"
metadata: 
  node_type: memory
  type: project
  originSessionId: d7d68f6d-17d3-483a-a739-535a6c4b0abf
  modified: 2026-07-24T07:39:18.801Z
---

# 业务线处理铁律：其他一视同仁,唯伊藤必查

2026-07-24 PM 明确（PRD-2026-005 批量追加库存任务时）：

## 铁律
- **除伊藤外所有业务线（青绿/茅台/七鲜/华冠/兑鸥/商羚/新百货等）一视同仁**：各业务线现状有差异是既定事实,顺着现状走,**不为单一业务线单开问题、不进待确认表**。除非需求明确点名要改某业务线。
- **伊藤是唯一例外,每个涉及库存/活动商品/兑换的需求都要主动自查"会不会影响伊藤业务"**。

## 为什么伊藤特殊（代码核实 jd-sep release）
伊藤(GIFT类,businessGroup=YiTengBusinessGroup)有大量独立逻辑:
- 父子店库存为0特殊处理（伊藤外部系统不支持库存为0,添加活动商品时不调伊藤库存预占,`ActivityWareServiceImpl:1107`）
- 独立库存预占/归还/同步链路:`PreYtWareStockHandler`/`ReturnYtWareStockHandler`/`SyncYtNecStockWorker`（伊藤外部库存系统对接）
- 活动商品更新走独立 handler、跳过成本分摊校验（`SepShopActivityWareServiceImpl:193`）
- 伊藤业务组活动商品更新用入参业务类型定位活动（其他业务组用上下文业务类型）

**风险模式**：新功能（尤其库存写入）容易绕过伊藤特有的外部同步逻辑,导致伊藤那边库存对不上。所以伊藤的影响=外部系统对接约束,查出真影响是**该问研发的真问题**（非自己能拍）。

**Why:** PM 两点合一——①别对单个业务线的既有差异过度敏感（我犯了:把青绿当归类方向单独问,青绿只是普通业务线）;②但伊藤因外部系统对接确实要每次盯。

**How to apply:** 做积分商城任何涉库存/活动商品/兑换的 /extract /design /draft,收尾必自查一句"影响伊藤吗"——查证无影响写"已自查不影响伊藤",查出影响进[研发]待确认。其余业务线不单列。已固化进 CLAUDE.md 自决闸第5关 + 伊藤例外常驻块。见 [[feedback-ask-only-business-not-product-design]]。
