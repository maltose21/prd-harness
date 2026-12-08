---
name: jdbean-kb-contradiction-putong-expire
description: 普通豆/营销豆过期与退款有效期的代码真相（已审计核实并修正 Core）
metadata: 
  node_type: memory
  type: project
  originSessionId: 1016fd01-30eb-4d7a-87d6-7b32a86d4b05
---

# 普通豆过期 & 退款有效期（代码真相，已核实修正）

> 2026-06-22 PM 触发审计，读 ~/jd-repos 真实源码逐行核实，已修正全部 Core/glossary/modules。

## 普通豆过期（代码真相）
- 普通豆**发放时即被设 end_time = 发放次年最后一刻**（IncomeServiceImpl 普通豆豆池分支 `endTime=DateUtil.getNextYear(date)`，getNextYear=明年12-31 23:59:59）。**不是"无有效期"**。
- 过期靠**年度 FIFO 聚合**批量任务：`今年底应过期 = 截止上年末累计收入 − 截止当前累计消费`（JposExpireCalculateServiceByAccountImpl:1070）。上年结余在次年底过期，当年新发不当年过期。
- 业务视角=**发放后可用到次年年底**。

## 营销豆过期（对比）
- 发放日 + 豆池配置的有效天数（addDayLastSecond），按到期日分桶 calcYearIndex=过期年%5。

## 退款/逆向退豆有效期（2026-01-01 改造，PM确认+代码验证）
- **旧规则**：重算有效期，新发一笔 **90 天**营销豆。
- **新规则**：按**原营销豆批次原有效期**不重算（继承 oldBeanDetail.endTime，已过期不退）。动机=反刷单逃避过期。实证#10。
- **降级**（开关开/找不到原流水兜底）：发 **180 天**（addDayLastSecond(now,180)，SingleRefundTaskNewServiceImpl:113/327 等）。
- 代码现状已**无 90 天逻辑**（grep 不到）——90天是已废的旧规则。
- 普通豆退款同样转营销豆并适用此口径。

## 关键教训
glossary/modules 此前写"普通豆无有效期""退款转90天"=**PM 2026-06-05 口述的旧口径快照**，与改造后代码不符。已全部修正并标注新旧。

相关：[[jdbean-core-extraction-audit]]、[[jdbean-no-core-edit-rule]]
