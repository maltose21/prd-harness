# fin-point-mall 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：arch-analysis §6 降级开关 + §4 业务规则边界 + 源码核验。
> 历史决策背景/坑的 PM 侧补充标 ⚠️ 待沉淀。

## 关键历史决策

- **SEP 同源重构**：本仓为 SEP 积分兑换平台的新版重构（DDD 分层 + Saga），代码大量引用 SEP（SepDataSyncListener 同步老数据、se_idempotent_record.sql、checkSep 渠道过滤、old_exchange_id 兼容老库）。[arch-analysis §10] ⚠️ 待PM补充重构时间线与新老切换策略。
- **京豆消费侧定位**：本仓通过积分中台京豆 JSF（PointGateway→JingBeanJsfFacade.consumeBeans/rollbackeBeans/balanceBeans）消费京豆，不自管京豆台账；京豆只是多积分供应商之一（pointsType 多租户，日志可见"青绿积分"）。[PointGatewayImpl.java] ⚠️ 待PM确认本仓覆盖哪些积分类型/租户。

## 已知风险点（来自业务规则与降级开关）

- **大量 DUCC 降级开关（50+），降级语义需关注**（arch-analysis §6）：
  - 幂等校验降级 isDegradeIdempotent → 降级时默认放行（BR-FPM-06），降级期间重复提交防护仅靠 DB 唯一键兜底。
  - 库存校验降级 isValidateStockDegrade、区域限购校验降级 isDegradeAreaLimitCheck → 降级可能放过超卖/超限。
  - 各权益取消/风控降级（券包/白条券/优惠券风控/RCS/ERP 下单/PLUS 异业）→ 降级期间相应校验跳过。
- **京豆扣减结果不确定需反查**：补偿时若扣减结果为空(异常/超时/宕机)，必须反查确认成功才回滚，否则可能误回滚或漏回滚（BR-FPM-09）。🟡 京豆消费侧关键。
- **"仅回滚积分"白名单依赖 DUCC**：rollbackType=1 必须命中 DUCC 店铺×商品类型白名单，白名单配置错误会导致正常取消被拒（BR-FPM-12）。🟡
- **ERP 退款 PLUS 有效期中断不退积分**：PLUS 业务组且 PLUS 有效期中断时置"无需回滚"，用户退款后京豆不返还（BR-FPM-14）。🟡 ⚠️ 待PM确认此口径是否符合产品预期。
- **京豆类商品不可取消**：JING_BEAN=18 兑换后不可取消（CANNOT_CANCEL），兑换京豆为不可逆操作（BR-FPM-39）。🟡
- **权益补偿达上限视为成功**：发放补偿达最大重试次数后视为成功停止重试，存在权益实际未发但标记成功的风险窗口（BR-FPM-28）。
- **不支持 0 元单**：ERP 非零元单应付≤0 抛错（BR-FPM-26），纯积分 0 现金的实物单需注意此约束。
- **库存缓存先行 vs DB 最终一致**：提交只扣缓存，SyncStockJob 异步落库（120 秒锁），缓存与 DB 存在短时不一致窗口（BR-FPM-03/32/33）。

## 影响面（消费侧接缝）

修改积分扣减/回滚链路（PointService / PointGateway）影响：
- 下游：积分中台京豆 JSF（consumeBeans/rollbackeBeans/balanceBeans），多租户 by pointsType。
- 上游 Saga：提交 Saga 第④步扣积分、取消 Saga 第③步回滚积分、ERP 退款回滚特殊链路。
- 京豆台账侧（jifen-soa/marketingbeans）：本仓扣减/回滚最终落账在京豆主域，本仓不感知其分桶/有效期。

## 历史坑与已排除方案

- [待PM补充] ⚠️ 待沉淀（SEP 新老切换踩坑、京豆多租户接入坑、库存缓存一致性事故等待 PM/研发回溯）。
