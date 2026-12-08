# point-shop-sep-score 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：docs/training/arch-analysis/24-point_shop_sep_score.md §6/§9 + 各 BR 边界。
> 历史坑/PM 决策背景多为 ⚠️ 待沉淀（本仓暂无 PM 一手访谈记录）。

## 关键历史决策

- **店铺积分与京豆是两套独立积分体系**（⚠️ 待 PM/产研确认归属边界）：本仓管理对象是 SEP 店铺积分（shop score），余额持有/加减委托下游 sep-shop；与京豆只发生「查月限额 / 查·编辑京豆抵扣规则」交互（jpos-jingbean）。BeanDeductRule 系列接口涉及的是「京豆在 SEP 积分兑换中的抵扣规则配置」，**不是京豆余额操作**。是否纳入京豆知识库「抵扣/兑换」边界建议 PM 拍板。[arch-analysis §10；BR-SEPSCORE-09/35/36]
- **余额不在本仓（设计决策）**：本仓只落流水/冻结/统计/风控，余额本身由下游店铺积分系统持有。⚠️ [需PM/产研补充该委托式记账的决策背景与日期]
- **多租户垂直扩展隔离**：标准业务（京兑 Jingdui）走水平扩展默认行为，伊藤 YT / 兑欧 DuiOu 各有垂直扩展模块覆盖差异（如独立黑名单），新业务方接入不改核心编排。⚠️ [需PM补充各租户差异化诉求背景]

## 已知风险点（来自代码事实 / 配置开关）

- **风控可改写发放数额且可置 0**：发放命中风控后实发以 deliverScore 为准；deliverScore≤0 时只记 0 积分流水做兑换门槛校验、不调下游。用户侧可能"发起发放却实际到账 0"。[BR-SEPSCORE-03]
- **三逆向语义易混淆**：发放回滚(3)/冻结积分回收(8)/消费回滚(4) 三者并存，发放回滚是否走"冻结回收"取决于是否带冻结记录，记账方向不同；调用方传错渠道/参数会落错语义。[BR-SEPSCORE-10/12/13]
- **黑名单命中"静默放行"**：通用黑名单 + 伊藤 YT 黑名单命中后不报错、返回空操作/BLACK_USER 错误码被上层视为放行；对账时"无流水"既可能是黑名单拦截也可能是真未发放，需结合日志区分。[BR-SEPSCORE-06/31]
- **流水异步落库存在可见性延迟**：流水经 MQ 异步落 se_score_change，主链路返回成功后流水库/统计表非实时一致（按 id 去重幂等）。[BR-SEPSCORE-33]
- **解冻为定时轮询非实时**：冻结到期由 Worker 分布式锁分页扫描触发，非事件驱动；单条解冻失败仅记日志不阻塞其余，存在到账延迟与个别遗漏需补扫的可能。[BR-SEPSCORE-24]
- **京豆中台交互为休眠接线**：京豆查询能力（MonthlyQuotaUtil，查月限额/抵扣规则）与京豆编辑能力（抵扣规则编辑接口）均已字段注入，但全仓无活跃调用方——查询能力的唯一注入点（私有积分查询入口 ScorePrivateQueryInfoHandler）未调用它；编辑接口注入于私有积分更新 Manager 但无任何方法调用。即京豆查询/编辑当前仅为 consumer 声明 + 字段注入，未被业务链路行使。未来若启用，需补完整调用链与降级（与下一条"查询失败抛 RuntimeException 无降级"风险呼应）。[BR-SEPSCORE-36；MonthlyQuotaUtil.java:32 仅注入；ScorePrivateQueryInfoHandler.java:32 / ScorePrivateManagerImpl.java:28 注入未调用]
- **京豆抵扣规则查询失败抛运行时异常**：MonthlyQuotaUtil 查月限额/抵扣规则失败直接 throw RuntimeException，无降级兜底；京豆中台不可用会中断依赖该规则的链路（注：当前该链路休眠未行使，见上条）。[BR-SEPSCORE-36；MonthlyQuotaUtil.java:49-52,80-83]
- **京豆抵扣规则查询存在待补参数**：queryBeanDeductRuleDetailList 源码含 `// todo qirui 参数待补充`，当前固定 channelId=-1/ruleType=0/status=1，参数语义未完全确定（置信度 medium）。[MonthlyQuotaUtil.java:68-71]
- **旧表 se_score_user 待删**：是否写旧表由开关 isSepScoreUseSeUserScoreTable 灰度控制，迁移期存在新旧表口径不一致风险。[SepScoreConfig.java:198；ScoreChangeConsumerHandler.java:92]
- **流水查询双源切换**：流水/统计按开关 scoreChangeFromEsSwitch 走 ES 或 DB，ES 与 DB 数据延迟/不一致时查询结果可能不同。[SepScoreConfig.java:109-111；ScoreChangeServiceImpl.java:53]

## 配置开关 / 降级（DUCC）

| 开关 | 作用 | file:line |
|------|------|-----------|
| scoreChangeFromEsSwitch | 流水查询/统计走 ES 还是 DB（读源切换降级） | SepScoreConfig.java:109-111 |
| ytBlackUserPinList | 伊藤黑名单 PIN 列表（命中空操作放行） | SepScoreConfig.java:96-103 |
| datawalletBusinessTypeList | 指定业务走 DataWallet 专用冻结/回滚路径 | SepScoreConfig.java:156-161 |
| scoreFrozenBusinessGroup | 指定业务组启用积分冻结 | SepScoreConfig.java:167-173 |
| isSepScoreUseSeUserScoreTable | 是否写 se_score_user 旧表（待删，灰度关闭） | SepScoreConfig.java:198 |
| 解冻 Worker 分布式锁 | UNFREEZE_SCORE_WORKER_KEY 锁 3 分钟，防多实例并发解冻 | UnfreezeScoreWorker.java:50 |

## 影响面（修改高风险点）

- **改 income 编排（IncomeScoreDomainServiceImpl）**：影响全部租户发放链路（标准 Jingdui + 伊藤 YT + 兑欧 DuiOu 垂直扩展），及冻结/限额/风控/补偿全部能力点。
- **改下游委托契约（SepShopScoreOperateService 调用）**：影响发放/消费/发放回滚/消费回滚四类操作的实际记账，需与 sep-shop 联调。
- **改京豆抵扣规则查询（MonthlyQuotaUtil）**：影响依赖月限额/抵扣规则的兑换链路，需与京豆中台 jpos-jingbean 对齐参数。

## 历史坑与已排除方案

- [待PM补充]

## 覆盖度自报（继承 arch-analysis §9）

- **跳过**：paas-ext（SPI 接口定义层）、paas-horz-defaultImpl（默认空实现）、paas-vert-duiou（兑欧垂直扩展，与 YT 同构）、联盟积分/私有积分/积分池/场景配置/统计 Worker（仅扫到入口）、MyBatis mapper XML（未找到独立目录）、奖励规则的"选取/计算"算法细节（deliverScore 如何由消费金额算出，委托 infra-impl 未展开）。
- **置信度**：整体 high；BR-SEPSCORE-36（参数语义含 todo）、BR-SEPSCORE-38（仅读 income 一个 by-plan-name handler 样本）标 medium。
