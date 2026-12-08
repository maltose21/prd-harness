# jifen-soa capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jifen-soa` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆发扣退查门面

- 业务说明：为业务方提供京豆发放、扣减、强扣、回滚、余额与过期查询能力。
- upstream：
- 外部 JSF/RPC 调用方（具体系统需在消费方仓反查）
- JPOS 任务/运营链路
- downstream：
- jingbean-core 账本/余额能力
- marketingbeans 营销豆处理
- points-expire 过期查询
- bean-deduction-rule 抵扣规则

### C2. 京豆逆向和过期查询

- 业务说明：围绕订单逆向、过期普通豆/营销豆查询与提醒提供服务。
- upstream：
- 退款/售后/过期提醒业务调用方
- downstream：
- points-expire
- marketingbeans
- JMQ/Redis/HBase/MySQL


## 能力地图候选

- capability_name：京豆基础账户与通用发扣退查服务
- primary_repo：`jifen-soa`
- domain：`finance`
- source_facts：`applications/jifen-soa/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md
## [TRD-批次3-jifen-soa]

- TRD-2025-Q1-18-B商场闭店扣豆补充B商场闭店扣豆能力：接收带签名、账户组、扣豆点数、BU和租户信息的扣豆请求。
- TRD-2025-Q2-14-B商场退款扣豆补充B商场退款扣豆协同能力：退款扣豆接口需处理锁等待和主动释放，避免固定等待拖慢链路。
- TRD-2025-Q2-14-B商场退款扣豆需求明确早期“豌豆计算流程修改”方案未采用，当前事实只保留锁应急优化和退款扣豆接口边界。
- TRD-2025-Q1-18-B商场闭店扣豆补充用户可见文案能力：请求报文含`userVisible=1`和`userVisibleInfo.zh_CN=闭店扣豆`。
- TRD-2025-Q2-14-B商场退款扣豆上线方案补充接口治理能力：查询类能力应具备限流、监控和业务异常日志告警。
- TRD-2025-Q2-14-B商场退款扣豆不引入MQ/Worker，能力边界集中在同步接口、锁控制和回滚兼容。

## [TRD-批次5-jifen-soa]

- TRD-2025-Q1-10洗豆中台能力包括兑换发起、兑换状态查询、兑换明细分页和兑换积分/京豆汇总查询四类接口。
- TRD-2025-Q1-10应急预案要求jifen-soa能支撑失败兑换定位，后续由核心/台账执行状态修正或资金回滚。
- TRD-2026-H2-4预警agent要求京豆对外服务补充活动信息查询能力，输出活动、豆池、关注人和日消耗统计给工作流卡片。
