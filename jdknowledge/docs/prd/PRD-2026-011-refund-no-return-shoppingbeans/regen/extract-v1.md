# PRD-2026-011 重生成 · 提取与事实核查（2026-09-29）

## L0 检索命中
- admin.shoppingbeans.jd.local-R007/R008/R009（正向与逆向计费前均执行不计费过滤/计费消息发送）
- events.md：RefundFinishMqRepeatController 为退款 MQ 重复处理入口；TRD-批次2 退款完成 MQ 进退款逆向链路
- grep 兜底：fromSource 在 system_facts 无记录（上游字段，符合预期——非京豆现状）

## 源码实锤（~/jd-repos/admin.shoppingbeans.jd.local，OrderTaskWorkServiceImpl）
- `checkRefundFromSource`（L1237-1247）：DUCC 配置 `duccWorkerConfig.getRefundFromSource()` 逗号分隔白名单，`contains(fromSource)` 判定——"只消费 1/2/18/19"是配置值非硬编码
- L1138：`!checkRefundFromSource(...) || refundBillDTO.getRefundStatus() != 13` → continue——同时要求退款状态 13（退款完成）
- L1146-1148：`skuNumTotal = getSkuNum()`、`skuNumRefund = getWareNumber()`，任一为 0 跳过；L1153 `setSkuNum(total - refund)` 件数累减

## 定性（PM memory + 源码）
- MQ 只推计费不扣豆（shoppingbeans-mq-billing-not-deduct，PM 09-22 定正）；扣豆=聚宝盆调 queryTotalAwardJingBeans 驱动
- 待确认项：无（PM 已清零：skuNum 承载、仅新增 31 一种、B 商场不适配）

## 与 PM 基准版（deliver/final.md 24 行）的差异
- 保留 PM 全部结论，补三处源码实锤细节：①白名单是 DUCC 配置项（适配方式=配置加值，非代码枚举改造）②退款状态=13 的前置校验 ③件数累减机制复用
- 这三处是"研发能直接开工"的增量，PM 版因不知道 DUCC 机制而没写
