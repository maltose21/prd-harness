---
name: no-code-in-prd
enabled: true
event: file
pattern: docs/prd/.*/(extract|draft)/v[0-9]+\.md|docs/prd/.*/deliver/final\.md
---

PRD 是产品交付物，全文必须使用业务语言。以下内容**绝对不允许**出现在 PRD 输出中：

**禁止项：**
- Java 类名/对象名（如 `PointExchangeService`、`RedeemOrderService`、`ExchangeOrderDTO`、`CouponFacadeProvider`、`StockAppendTask`、`RuleManager`）
- 方法名（如 `queryBalance`、`exchange`、`redeem`）
- 接口协议细节（如 `String pin`、`BigDecimal amount`、`int pointNum`）
- HTTP 状态码（如 200、404、500）
- 数据库表名（如 `point_account`、`exchange_order`、`stock_append_task`）
- 代码实现映射（如 "复用 xxx 模型"、"走 xxx RPC/JSF/SOA 通道"、"查 Redis/Tair/MySQL/ElasticSearch"）

**允许的写法：**
- "调积分核心系统记录积分变动"（业务语言级的系统调用）✅
- "入参：用户标识 + 积分数量 + 业务来源"（业务含义的入参描述）✅
- "返回当前可用积分余额"（业务含义的出参描述）✅

发现违反时，将技术术语替换为业务语言后再写入。
