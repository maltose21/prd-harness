# marketingbeans 职责边界（营销京豆台账）

> 单应用真实系统事实层。来源：core/global.md 模块地图 + core/balance.md 定位段 + architecture.md SoT。
> 保留代码级标识符（类名/服务名/表名）。

## 一句话定位

营销京豆台账：**普通豆 + 营销豆同库的统一用户台账**，承载两类豆的发放、消费扣减、过期、退款回补（非"仅营销豆专项台账"）。jifen-soa 经 JSF 直调写账。[AI提取，core/global.md]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 营销京豆余额 | marketingbeans | architecture.md |
| 交易明细 | marketingbeans | architecture.md |

## 做什么（职责清单）

- **统一台账存储**：普通豆+营销豆同库记账（UserAccounts / marketing_bean / marketing_bean_detail / TransactionDetail），承载两类豆的余额/明细/过期管理。jifen-soa 和 marketingbeans 共用同一套数据库，通过 JSF 直接调用（非 MQ 同步）。[BR-BAL-004]
- **余额计算与分桶**：可见余额计算（Balance + 当年营销豆桶 + 下年营销豆桶）、营销豆按"过期年份 % 5"5 桶分桶（marketingBalance0-4）、余额缓存层。[BR-BAL-001/007/008/009/015]
- **发放台账事务**（发放主体编排在 jifen-soa，落库在此）：豆池超发缓存校验、营销豆条数上限切换、有效期设定、交易号防重、主表/明细插入、负账户抵扣任务、余额分桶累加、豆池扣减任务、DB 升级补偿。[BR-INC-006/007/008/012, BR-BAL-014]
- **实际消费扣减**：普通消费 ConsumeServiceImpl（黑名单/幂等/余额校验/批次扣减）、强制消费 EnforceConsumeServiceImpl（无校验/允许扣负/自动建负账户）、批次扣减排序、消费分摊计算 ConsumeCalcService。[BR-CSM-002/007/008/016/017/019]
- **回滚/冲销/逆向退豆落账（CN5 三逆向语义）**：回滚 Rollback（新增流水还原批次）、冲销 chargeBack（追撤已消费批次）、逆向退豆 reverseChargeback（按 dayData 逐笔新发补偿，异步两阶段 worker）。[BR-CSM-003/009~014/018, BR-BAL-006]
- **过期处理落账**：按日期过期事务（分桶扣减乐观锁、批次置过期、过期流水）、前置余额校验、即将过期查询与预警 MQ、idSet 分支。[BR-BAL-003/005/010/011/012/013]
- **逆向过期查询底层**：MarketingResourceJsf.reverseMarketingExpiresBeansDetail（jifen-soa 逆向查询门面的底层）。[BR-CSM-015]

## 不做什么（边界）

- 不做对外 SOA 引擎编排与扩展点（归 jifen-soa）
- 不做活动规则/风控/前置业务校验（归 jifen-soa 扩展点）
- 不做 POP 商家账户/计划/发放（归 pop-bean）

## 在组织中的位置

- **上游（调用方）**：jifen-soa（经 JSF 直调台账操作；发放/消费/回滚/过期/逆向查询）
- **下游/消费方**："我的京东"（余额/明细/过期展示）、结算页（可用京豆数）、财务系统（对账）；内部定时任务（过期扫描+处理）

## 关联知识

- 接口契约 → api.md ｜ 事件契约 → events.md ｜ 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md ｜ 业务规则（权威）→ business-rules.md ｜ 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
