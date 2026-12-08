---
name: no-code-in-prd
enabled: true
event: file
pattern: docs/prd/.*/output\.md
---

PRD 是产品交付物，全文必须使用业务语言。以下内容**绝对不允许**出现在 PRD 输出中：

**禁止项：**
- Java 类名（如 `BrandCardSumInfo`、`RechargeActivityTypeEnum`、`IGiftCardQueryService`）
- 方法名（如 `queryVirtualCard`、`selectVirtualCard`）
- 接口协议细节（如 `String venderId`、`BigDecimal amount`）
- HTTP 状态码（如 200、404、500）
- 数据库表名（如 `card_recharge_order`）
- 代码实现映射（如 "复用 xxx 模型"、"走 xxx RPC 通道"）

**允许的写法：**
- "调礼品卡系统查卡信息"（业务语言级的系统调用）✅
- "入参：商家ID + 用户标识"（业务含义的入参描述）✅
- "返回总余额和每卡明细"（业务含义的出参描述）✅

发现违反时，将技术术语替换为业务语言后再写入。
