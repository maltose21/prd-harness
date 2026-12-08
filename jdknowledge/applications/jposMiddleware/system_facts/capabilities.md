# jposMiddleware capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jposMiddleware` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆规则与过期中间层适配

- 业务说明：为上层系统统一查询抵扣渠道/规则、普通豆过期数和订单逆向可退豆量。
- upstream：
- 积分商城/老 JPOS 调用方
- downstream：
- bean-deduction-rule
- points-expire
- jifen-soa


## 能力地图候选

- capability_name：JPOS 中间层京豆/积分适配
- primary_repo：`jposMiddleware`
- domain：`sep`
- source_facts：`applications/jposMiddleware/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次4-jposMiddleware]

- TRD-2025-Q2-32能力：对外门面需支持不查总条数的流水明细查询，降低PC分页场景count压力。
- TRD-2025-Q3-12能力：京豆流水隐藏需求要求门面侧具备按规则过滤/不展示特定流水的承接能力。
- TRD-2025-Q3-余额汇总能力：BeanQueryJsfFacade提供queryUserBeanSummary接口用于用户余额汇总信息查询。
- TRD-2025-其他-PC前后端分离能力：PC页面通过门面查询余额、明细、评论订单数和过期积分，前端不得直接拼底层服务。
- TRD-2026-H1-6能力：加油站登录态验签治理提供color网关pin获取和非color新JSF校验两条合规路径。
