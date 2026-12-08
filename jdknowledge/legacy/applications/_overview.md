# 京豆系统跨应用总览（24 应用 / 7 域）

> **canonical repo-relationship map**：24 个 git 仓库（部门完整架构）跨应用调用关系、数据流与 Source of Truth 的权威地图，供 PRD 生成时理解系统全貌。
> 来源：①各 `applications/<app>/knowledge/responsibilities.md`（SoT + 上下游）与 `api.md`（跨系统接口）；②`docs/training/arch-analysis/NN-*.md` 每仓「跨系统调用」节（带 file:line 证据）；③`asset-index.yaml` domainsMap 与 consumerSide；④`_meta/source-registry.yaml`（24 仓登记，全 codegraph 索引 ~/jd-repos，2026-08-16 复核可用）。
> 技术名（类名/服务名/JSF 别名）仅作代码真相证据保留，PRD 输出不出现。单应用真实事实见各 `applications/<app>/knowledge/`。

---

## 1. 7 域 × 应用清单

| 域 | 应用 | 一句话定位 | 京豆消费方 |
|----|------|-----------|:--------:|
| **finance**（京豆核心，8） | jifen-soa | 京豆账务核心引擎：对外 JSF 门面 + 前置校验链 + 过期计算 + 多租户路由（本身不落账） | — |
| | marketingbeans | 营销豆+普通豆**统一台账**：发/扣/回滚/退豆/过期/负账户抵扣的实际记账方 | — |
| | jingbean-core | 京豆用户维度核心交易：统一支付 TCC 扣/回滚/退、抵扣计算+SKU 拆分、兑换 | — |
| | bean-deduction-rule | 京豆订单抵扣规则平台：规则配置后台 + 结算抵扣计算 SDK | — |
| | jingbean-binlake | 京豆回源应用：binlog→缓存/下游 MQ 搬运 + 交易/直播/退款逆向协调 | — |
| | newadmin.jpos | 京豆运营后台：活动/豆池全生命周期、OA 审批、RBAC、过期规则与推送策略 | — |
| | pop-bean | POP 商家京豆服务：账户/发放计划/发放/回收/服务费/清算 | — |
| | pop-bean-man | POP 运维后台：接入 OA 审批、接口授权与限流、划转/逆向、发豆失败补偿 | — |
| **budget**（1） | jingbean_erp | 京豆 ERP 预算管控：豆池创建/追加/调拨/审批/授权/余额缓存/阈值报警 | — |
| **jobs**（6） | newsoa.jpos | 京豆运营平台定时任务集（订单/评价/定向发放、过期提醒、收支统计） | — |
| | jingbean.dataBack.worker | 京豆交易明细冷数据归档迁移 worker（在线分库→历史归档库） | — |
| | points-expire | 普通豆**次年底过期+FIFO 聚合**任务 + 过期实时查询 SOA（过期口径真相源） | — |
| | jbeanAccount | 京豆收支明细统计 + 普通豆年度过期扣除引擎（HBase/MySQL 双维度） | — |
| | jpos.work | 京豆豆池同步任务 worker：豆池扣减落库、余额缓存比对、阈值预警、活动到期停止 | — |
| | jingbean-data-work | 用户日/月收支统计数据任务（无状态 MQ 消费 worker） | — |
| **board**（2） | jpos-board | 京豆数据看板后端：收发/活跃/持有量统计聚合 + 数据权限 + 报警落库 | — |
| | jpos-board-frontend | 京豆数据看板前端（纯展示 WAR，HTTP 调后端） | — |
| **sep**（商业化，3） | jd-sep | 积分兑换平台主仓：京豆为 6 积分渠道之一 + 京豆作可兑换商品 | ✅ |
| | jposMiddleware | 商业化对外服务 SOA 中间件门面（发/扣/查/退豆，委托台账落库） | 门面 |
| | dispatchsvc | 商业化豆池报警 job2：京采豆→积分中台数据同步与对账报警 | — |
| **shoppingbeans**（1 仓3应用） | admin.shoppingbeans.jd.local | 购物返京豆：返利计算/黑名单/PLUS 返豆/多倍返/手动领取（后台+中间件+worker） | 发放方 |
| **mall**（表外/下游，3） | fin-point-mall | 金融积分商城兑换订单服务（com.jd.fin，京豆为消费积分+可兑换商品） | ✅ |
| | point-shop-sep | 积分商城 SEP 通兑适配/积分市场（point-shop 组表外仓） | ✅ |
| | point-shop-sep-score | SEP 店铺积分操作中台（管店铺积分，调京豆抵扣规则接口） | ✅ |

> 「京豆消费方」= 不持有京豆余额/账户 SoT，通过网关/JSF 调京豆扣减/发放/查询的下游系统。

---

## 2. 系统定位与 Source of Truth

> 只列持有 SoT 的应用。**消费侧应用（sep/mall 域）不持有任何京豆 SoT**，仅消费——见 §6。

| 系统 | 定位 | Source of Truth（持有的真相） |
|------|------|------------------------------|
| jifen-soa | 京豆账务核心引擎 | 活动规则校验口径、过期计算口径、多租户路由；**对外余额/收支查询入口**（注：本身不落账，真实增减落 marketingbeans） |
| marketingbeans | 营销豆+普通豆统一台账 | **京豆余额（普通+营销）、营销豆分桶批次、交易流水明细、退豆/回滚/过期/负账户抵扣记账** |
| jingbean-core | 用户维度核心交易 | 统一支付 TCC 编排状态、抵扣计算执行结果+SKU 拆分、积分兑换京豆流水 |
| bean-deduction-rule | 抵扣规则平台 | 抵扣规则配置（站点兑换比率/抵扣比例/类型、黑名单、用户专属规则） |
| jingbean-binlake | 回源/逆向协调 | 缓存回源结果、退款逆向落库（不持账务真相，账务真相在 core/台账） |
| newadmin.jpos | 运营后台 | 活动/豆池运营配置、OA 审批状态、RBAC 权限、过期规则与推送人群策略 |
| pop-bean | POP 商家京豆 | 商家账户（主/副/冻结）、发放计划、发放/回收明细、接入备案（bean_* 12 表自有） |
| pop-bean-man | POP 运维后台 | 接入审批单、接口授权与限流配置（与 pop-bean **同库**写入划转/逆向/补偿） |
| jingbean_erp | 预算管控（budget） | 豆池（预算池）台账：余额/额度/调拨/审批/授权；积分类型、使用规则 |
| newsoa.jpos | 运营任务（jobs） | 发放/扣减任务表、运营侧分级台账（统计副本，**非余额真相**） |
| points-expire | 过期任务（jobs） | 过期计算中间表 user_year_balance、推送日志（**普通豆次年底过期+FIFO 口径真相源**） |
| jbeanAccount | 过期/统计（jobs） | 月度/年度收支 HBase 统计、过期账户表、扣除台账（不持余额，余额在台账） |
| jingbean.dataBack.worker | 归档（jobs） | 历史归档库（TransactiondetailBack 表族，12 库×200 表） |
| jpos.work | 豆池任务（jobs） | 无（桥接 task→豆池余额的同步/比对方，库真相归各属主域） |
| jingbean-data-work | 统计任务（jobs） | 无（无状态消费 worker，不持库） |
| jpos-board | 数据看板（board） | 看板统计聚合数据（实时累计/活动统计/用户分层，只读消费财务流水） |
| jposMiddleware | 商业化门面（sep） | 活动规则/抵扣规则（门面层口径）；积分增减委托 marketingbeans，不持账户真相 |
| dispatchsvc | 数据同步（sep） | activity_rule（京采豆迁移元数据）；京采豆/积分中台库均为表外读写 |
| admin.shoppingbeans | 购物返豆（shoppingbeans） | 返豆比率配置、发豆/扣豆台账、手动领取台账、黑名单（京豆账户真相在京豆运营平台） |

---

## 3. 核心调用关系图（以京豆账务核心为中心）

```
            ┌──────────────┐                       ┌──────────────┐
 POP 侧     │ pop-bean-man │── 审批/划转/补偿 ────▶│  pop-bean    │
            │ (运维后台)    │   (同库写)            │ (商家京豆)    │
            └──────────────┘                       └──────┬───────┘
                                                          │ JSF incomeBeans/consumeBeans
 用户交易   ┌──────────────┐   SPI prepare*     ┌─────────┴────────┐
 统一支付 ─▶│ jingbean-core│──────────────────▶│                  │
            │(TCC/抵扣/兑换)│   JSF 发/扣/回滚    │   jifen-soa      │
            └──────┬───────┘                    │ (账务核心引擎     │◀── newsoa.jpos / jbeanAccount
 抵扣规则   ┌──────┴───────┐  queryRule         │  门面/校验/路由   │     newadmin.jpos / shoppingbeans
 结算 ─SDK─│bean-deduction │◀─────────────────▶│  过期计算)        │     jd-sep / point-shop-sep …(消费侧)
            │   -rule      │                    └─────────┬────────┘
            └──────────────┘                              │ 真实增减（JSF 直调，共用同库）
                                                          ▼
 回源      ┌──────────────┐  binlog 监听   ┌──────────────────────────┐
 账户/营销 │jingbean-     │◀──────────────│   marketingbeans         │
 豆/明细 ─▶│  binlake     │  回滚/查流水 ─▶│ (普通豆+营销豆统一台账     │
            │(缓存/逆向)    │──────────────▶│  发/扣/回滚/退豆/过期/抵扣)│
            └──────────────┘                └──────────┬───────────────┘
                                                       │ 余额/明细/活动流水
 预算      ┌──────────────┐  豆池追加/调拨    ┌─────────┴────────┐  binlog/MQ
 运营 ────▶│ jingbean_erp │◀── jifen-soa ──  │  豆池/账户/流水库  │─────────────┐
            │ (豆池台账)    │                  └──────────────────┘             │
            └──────────────┘                                                    ▼
                                                                       ┌────────────────┐
 任务域 (jobs)                                                          │ 看板/任务 worker│
  points-expire(过期) jbeanAccount(过期/统计) jpos.work(豆池同步)        │ jpos-board ◀ MQ │
  jingbean-data-work(收支统计) jingbean.dataBack.worker(归档)            │   ▲ HTTP        │
  dispatchsvc(京采豆同步/报警)                                          │ jpos-board-     │
                                                                       │   frontend      │
                                                                       └────────────────┘
 消费侧 (sep/mall, 京豆下游): jd-sep · jposMiddleware(门面) · fin-point-mall ·
        point-shop-sep · point-shop-sep-score · admin.shoppingbeans
        ── 经网关/JSF 调京豆 发/扣/查/退/抵扣规则 ──▶ jifen-soa / marketingbeans
```

> ⚠️ **口径差异（保留供裁决）**：架构图曾将 jifen-soa → marketingbeans 标为「MQ 消息」，而 `applications/jifen-soa` 与 `marketingbeans` 代码真相为「JSF 直接调用（共用同库 TransactionResourceJsf，非 MQ 同步）」。Core 优先原则下倾向 **JSF 直调**。

---

## 4. 数据流（主场景跨应用流向）

| 场景 | 流向 | 说明 |
|------|------|------|
| 商家发放 | pop-bean-man →(审批) pop-bean → jifen-soa → marketingbeans | 商家计划发豆 → 核心校验 → 台账记账 |
| 活动发放 | 营销/运营系统 → jifen-soa → marketingbeans | 活动京豆发放（含营销豆建池/普通豆切量） |
| 任务发放 | newsoa.jpos（订单/评价/定向 task）→ jifen-soa → marketingbeans | 运营平台定时任务生成发放 + 写运营台账 |
| 购物返豆 | admin.shoppingbeans →(JSF) jifen-soa → marketingbeans | 订单完成按类目返豆，售后逆向扣回 |
| 用户消费 | 统一支付 →(SPI) jingbean-core → jifen-soa → marketingbeans | TCC 两阶段扣减（普通豆+营销豆按先过期先扣） |
| 抵扣计算 | 结算 →(SDK) bean-deduction-rule / jingbean-core → OCS 拆分 | 算可抵京豆上下限 + SKU 金额拆分（不落账） |
| 兑换发豆 | jd-sep/fin-point-mall →(JSF) jifen-soa → marketingbeans | 积分兑换京豆（京豆作商品发放） |
| 京豆消费 | jd-sep/point-shop-sep →(JSF/网关) jifen-soa → marketingbeans | 商城兑换扣京豆（消费侧，幂等码 0000/0004） |
| 普通豆过期 | points-expire / jbeanAccount →(JSF) marketingbeans | 次年底过期：台账流水聚合算过期数 → 强扣到 0 |
| 营销豆过期 | marketingbeans（批量任务，按到期日分桶） | 营销豆按发放日+配置天数到期，分桶清零 |
| 过期提醒 | newsoa.jpos / points-expire → APP-Push/短信/AI 外呼 | 过期前多渠道提醒（白天时段、去重） |
| 回滚 | jingbean-binlake/调用方 →(JSF) jingbean-core/jifen-soa → marketingbeans | 按 SN 回滚原交易（0008 已回滚视为成功） |
| 退豆/退款 | jingbean-binlake/marketingbeans work（按批次明细计算） | 售后退货退豆，过期不退部分降级，按豆池优先级分配 |
| 退豆（消费侧） | jd-sep/point-shop-sep →(JSF) jifen-soa → marketingbeans | 兑换取消两步法：先扣确认幂等 + 专用回滚二级业务编号 |
| 缓存回源 | marketingbeans/账户库 →(binlog) jingbean-binlake → 缓存/下游 MQ | 余额/营销豆 ZSet/明细回源刷缓存 |
| 豆池同步 | jpos.work（task→豆池余额扣减、缓存比对、阈值预警） | 桥接台账分库 ↔ 豆池余额库 ↔ 活动库 |
| 收支统计 | 交易流水 MQ → jingbean-data-work/jbeanAccount → 台账/HBase | 日/月收支统计（只统计普通豆，营销豆剔除） |
| 明细归档 | 在线账务分库 → jingbean.dataBack.worker → 历史归档库 | 13 个月前冷数据先写后验再删迁移 |
| 看板统计 | 财务京豆流水 MQ → jpos-board → jpos-board-frontend | 实时累计/活动监控/用户分层聚合展示 |
| 豆池预算 | newadmin.jpos →(JSF) jingbean_erp（创建/追加/调拨/授权） | 豆池预算全生命周期，jifen-soa 调 erp 追加/转移额度 |

---

## 5. 跨系统接口清单（按 调用方 → 被调方）

> 保留原 4 应用的精确接口；新增应用按各 `api.md` 与 `arch-analysis/NN-*.md` 跨系统调用节整理。技术名为证据。

### 5.1 finance 域核心链路

**pop-bean → jifen-soa**（原文保留 + 证据）
| 调用方(pop-bean) | 被调方(jifen-soa) | 场景 |
|-----------------|-----------------|------|
| BeanWriteServiceImpl | JingBeanCommonRpcServiceImpl → IncomeJfDomainService | 商家发放京豆入账 |
| BeanRecoverPlanWriteServiceImpl | EnforceConsumeJfDomainService | 异常京豆回收（强制消费） |
| BeanGatewayServiceImpl | JingBeanJsfFacade incomeBeans/consumeBeans/balanceBeans | 用户入账/回收/查余额（0000/0004 成功） |
| BeanManagerImpl | JingBeanPoolJsfFacade / JingBeanPopMarketingJsfFacade | 查豆池活动信息（风控）/营销豆建池 append |

**jifen-soa → marketingbeans**（原文保留）
| 调用方(jifen-soa) | 被调方(marketingbeans) | 方式 | 场景 |
|-----------------|---------------------|------|------|
| IncomeJfDomainServiceImpl | MarketingUpdateService（TransactionResourceJsf）| JSF/MQ⚠️ | 发放后台账记账 |
| ConsumeJfDomainServiceImpl | MarketingUpdateService | JSF/MQ⚠️ | 消费后台账记账 |
| ExpireJfDomainServiceImpl | MarketingBeansExpireSevice | JSF/MQ⚠️ | 过期台账记账 |
| RollbackJfDomainServiceImpl | RollBackService | JSF/MQ⚠️ | 回滚台账记账 |

（方式列见 §3 ⚠️ 口径差异说明：代码真相为 JSF 直调共用同库。）

**pop-bean-man → pop-bean**（原文保留）
| 调用方(pop-bean-man) | 被调方(pop-bean) | 场景 |
|--------------------|-----------------|------|
| BeanPlanService | BeanPlanWriteService | 计划管理 |
| BeanAccountService | BeanAccountWriteService / RetrieveService | 账户管理 |
| BeanInterfaceTestService | pop-bean 8 大核心 API | 接口在线测试调用 |

**外部 → jifen-soa**（原文保留）
| 调用方 | 入口 | 场景 |
|--------|------|------|
| 营销系统 | JingBeanGeneralServiceImpl | 活动京豆发放 |
| 订单系统 | JingBeanGeneralServiceImpl | 订单京豆消费/回滚 |
| 结算页 | JingBeanGeneralServiceImpl | 余额查询 |

**jifen-soa → 下游**
| 被调方 | 方式 | 场景 |
|--------|------|------|
| marketingbeans 财务核心台账 TransactionResourceJsf | JSF | 真实发/扣/回滚/余额/明细/过期（**唯一落账方**） |
| jingbean_erp JingbeanService | JSF | 豆池 appendJingbean（追加额度）/allocatBalance（池间转移） |
| 风控 RiskQueryService / 用户中心 UserForOrderExportService | JSF | 发放前风险评分/海外注册标签校验 |

**jingbean-core → 下游**
| 被调方 | 方式 | 场景 |
|--------|------|------|
| jifen-soa JingBeanJsfFacade | JSF | balanceBeans/incomeBeans/consumeBeans/enforceConsumeBeans 实际余额变更 |
| OCS OcsCalculationService | RPC | 抵扣计算后按 SKU 拆分京豆金额 |
| 交易中台 OrderRelationService | JSF | 退款时按子单查父单 |
| 统一支付 → jingbean-core（反向被调，SPI） | SPI | preparePay/prepareReverse/prepareRefund/commit/rollback |

**bean-deduction-rule → 下游**
| 被调方 | 方式 | 场景 |
|--------|------|------|
| jingbean 核心 BeanDeductionRuleQueryApi | JSF | queryRule/queryUserPinRuleDetail 取规则表达式与用户规则 |
| OCS OcsCalculationService | RPC | 京豆金额按比例拆分到 SKU、全球购击穿校验、费项分摊 |

**jingbean-binlake → 下游**
| 被调方 | 方式 | 场景 |
|--------|------|------|
| jingbean-core TransactionResourceJsf | JSF | 交易回滚 rollback()、查交易明细 queryTransaction() |
| 订单中间件 orderMiddlewareCBDExport | JSF | 退款查订单详情/SKU |
| 购物返利 shoppingbeans refundJingBeanJsfFacade | JSF | 退款按 SKU 算返京豆比例 |
| jingbean ERP jingbeanService | JSF | （宿迁）查豆池余额对账 |
| ↓ 产出 | JMQ | 交易明细 MQ、营销豆流水明细 MQ（供前台展示） |

**newadmin.jpos → 下游**
| 被调方 | 方式 | 场景 |
|--------|------|------|
| OA 流程中心 ProcessCenterAuthService | JSF | 活动创建/修改/追加/改权限/改阈值提交审批 |
| jingbean_erp JingbeanService | JSF | 接口权限授权 authoritySetting、改账户起止日 modifyBusinessAccounts |
| 京豆核心 ActivityQueryFacade | JSF | 审核状态更新、豆池余额 queryBeanPoolBalance、活动名查重 |
| 风控 RiskQueryService / 购物豆 ShoppingBeans*Service | JSF | 定向活动 PIN 风控校验 / 购物送豆查询 |

### 5.2 budget 域

**jingbean_erp（提供方 Provider）** — 上游：营销活动平台、京豆运营平台、京豆消费链路
| 接口 | 场景 |
|------|------|
| JingbeanService | 豆池创建/追加/调拨/授权/查询全套 |
| PoolBalanceCacheService | 豆池余额缓存 incr/decr/get（消费链路调用） |
| BeanPoolQueryJsfService | 豆池授权查询与方法级权限校验 |
| ActivityAlarmService / UseRuleService / PointInfoRpcFacade | 豆池阈值报警 / 使用规则 / 积分类型 |

**jingbean_erp → 下游**：jifen-soa 核心 TransactionResourceJsf（JSF，带 token）、咚咚 GrantService（活动关注人提醒）。

### 5.3 jobs 域 → 京豆台账

| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| newsoa.jpos | 京豆财务 award/enforceConsume/queryTransaction | JSF | 发放/强扣/查交易 |
| newsoa.jpos | 京豆中间件 JingBeanJsfFacade rollbackeBeans / JingBeanPoolJsfRPC | JSF | 回滚补偿 / 查实时豆池余额判超额 |
| points-expire | 台账扩展 TransactionResourceExtensionJsf normalConsume/normalBalance | JSF | 普通豆过期扣除/查余额 |
| points-expire | 台账 TransactionResourceJsf balance / 营销豆 MarketingResourceJsf | JSF | 推送前置查余额 / 查近 X 天营销豆过期 |
| jbeanAccount | JPOS 台账 JingBeanJsfFacade balanceBeans/consumeBeans/rollbackeBeans | JSF | 过期扣除查余额/扣豆/回滚 |
| jbeanAccount | JPOS 过期 queryExpireJpos / 用户中心 / POP 商家中心 | JSF | 推送前查过期数 / 总代校验 / 风控转发商家名 |
| jpos.work | jingbean_erp ActivityAlarmService / jpos-board JposBoardService | JSF | 豆池阈值报警 / 查每日发豆做安全天数评估、写报警日志 |
| jingbean-data-work | 京豆台账 UserStatisticsJsf | JSF | 用户日/月收支统计落账（0000/0004 成功） |
| points-expire（提供方）| PointsExpireJsfQueryFacade | JSF | 对外查用户实时过期普通豆数 |
| jingbean.dataBack.worker | 在线账务分库（JDBC 读删）+ 历史归档库（JDBC 写）| JDBC | 冷数据先写后验再删迁移 |

> jobs 域上游多为 JMQ 驱动：订单完成/评价/退货/财务明细/回滚/月度收支/京采豆 binlog 等消息落库后由 job 轮询消费。

### 5.4 board 域

| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| 财务京豆系统 → jpos-board | FinanceDetailJmqListener | JMQ | 接收交易明细做实时累计 |
| jpos.work / 监控方 → jpos-board | JposBoardService addActivityAlarmLog / queryBoardActivityDayStat | JSF | 上报豆池余额不足报警 / 查每日发豆 |
| jpos-board → 京豆系统 | JingBeanJsfFacade detailBeans（带 MD5 签名）| JSF | 查用户京豆交易流水明细 |
| jpos-board → 运营平台库 | 多数据源直连只读 | JDBC | 查活动状态/类型/审批/起止时间 |
| jpos-board-frontend → jpos-board | HTTP GET/POST（withCredentials）| HTTP | 全部看板数据接口 |

### 5.5 sep 域（商业化）

| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| jd-sep → 京豆服务 JPOS | JingBeanJsfFacade（3 隔离别名 ztcs/points-qinglv-lf/xstore-history-data）| JSF | 查余额/扣减/发放/回滚（0000/0004 成功，sn=兑换单 uuid 幂等） |
| jd-sep → 京豆服务 | 豆池查询 JingBeanPoolJsfFacade / 过期查询 | JSF | 豆池信息（带 token）/ 即将过期明细 |
| jposMiddleware（提供方）| 22 个对外 JSF facade（发/扣/强扣/冻结/回滚/逆向/退款/余额/流水）| JSF | 对所有外部调用方暴露积分能力 |
| jposMiddleware → marketingbeans 台账 | TransactionResourceJsf/MarketingResourceJsf 等 | JSF | 真正的积分增减落库方（门面委托台账） |
| jposMiddleware → jingbean_erp / 风控 / 权限 / 用户 / 过期 / 互动 | UseRuleService/PointInfoRpcFacade/RiskInterface… | JSF | 使用规则、风控、权限、过期查询、互动发奖 |
| dispatchsvc → marketing-bean 台账 | ActivityWarningTaskService.handleSingleTask | JSF | 派发进行中规则，阈值判定+短信报警在台账侧 |
| dispatchsvc → jpos 中间件 / 积分中台库 / 京采豆库 | updateActivityRuleStatus / JDBC | JSF+JDBC | 活动规则状态落库 / 京采豆→积分中台同步对账 |
| dispatchsvc(bean-data 子应用) → jpos 台账 | JingBeanJsfFacade incomeBeans/consumeBeans | JSF | 京喜/兑欧/一腾/青旅商城京豆迁移发/扣豆 |

### 5.6 shoppingbeans 域

| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| admin.shoppingbeans → 京豆运营平台 | JingBeanJsfFacade incomeBeans/enforceConsumeBeans/rollback/detailBeans | JSF | 返豆发放/退款逆向强扣/回滚/查流水（SN 幂等，0000/0004 成功） |
| admin.shoppingbeans → 京豆 | ActivityRuleJsfFacade（减碳值豆池）/ JingBeanReverseJsfFacade | JSF | 动态查豆池配置 / 逆向退豆 |
| admin.shoppingbeans（提供方）| ShoppingBeansRpcService / ManualCollectService / RefundJingBeanJsfFacade | JSF | 购物车预返查询/手动领取/退款退豆 |
| 上游 → admin.shoppingbeans | 订单完成/退款/比率变更/普改增 等 | JMQ | 触发返豆计算与逆向扣回 |

### 5.7 mall 域（表外/下游消费侧）

| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| fin-point-mall → 积分中台 | PointGateway deductPoint/rollbackDeductPoint | JSF | 京豆等积分扣减/回滚的实际通道（异常反查再回滚） |
| point-shop-sep → 京豆中台 | JingBeanJsfFacade incomeBeans/consumeBeans/balanceBeans/detailBeans/rollbackeBeans | JSF | 通兑/适配增减查回滚（sn=业务 uuid，REPEAT 视为成功） |
| point-shop-sep → 京豆中台 | ActivityRuleJsfFacade（仅兑鸥建池）/ JingBeanExpireQueryJsfFacade | JSF | 建积分池 / 查用户过期京豆 |
| point-shop-sep-score → 京豆中台 | BeanDeductRuleQueryJsfFacade queryMonthQuota/queryRuleDetailList | JSF | 查每月积分限额 / 查豆抵扣规则（channelId=-1） |
| point-shop-sep-score → 京豆中台 | BeanDeductRuleEditJsfFacade | JSF | 编辑京豆抵扣规则 |
| point-shop-sep-score → sep-shop | SepShopScoreOperateService | JSF | 店铺积分实际加减（**非京豆**，店铺积分余额在 sep-shop） |

---

## 6. 消费侧说明（消费者-提供者关系）

**jd-sep / fin-point-mall / point-shop-sep / point-shop-sep-score** 是京豆的**下游消费方**：

- **不持有京豆 SoT**：京豆余额、营销豆/普通豆分桶、有效期、过期分桶 FIFO 等核心记账规则**全部在京豆侧（jifen-soa/marketingbeans）**，消费侧仅通过网关/JSF 调用。
- **京豆在消费侧的双重身份**：①一种可消费积分（jd-sep 的 jingDouSupplier code=6；fin-point-mall/point-shop-sep 经积分中台扣减）；②一种可被兑换的商品（ExchangeWareType=18，积分换豆，走 SEND_JING_BEAN 发放任务）。
- **统一调用契约**：成功码 0000 / 幂等码 0004（部分 REPEAT/0008 已回滚同义）均视为成功；签名 = MD5(callerId_businessId_pin_key)；幂等键以业务 uuid/兑换单 uuid 作 sn；多租户按业务组+pointsType 路由豆池别名。
- **point-shop-sep-score 特例**：管的是 SEP **店铺积分**（余额在 sep-shop），对京豆是「抵扣规则只读消费方 + 抵扣规则编辑方」（调 BeanDeductRule 查/改），**不增减京豆余额**。其店铺积分规则不应并入京豆 Core。
- **jposMiddleware** 是商业化对外**门面层**：对外暴露京豆操作，但积分增减委托 marketingbeans 台账落库，本身不持账户 SoT。
- **admin.shoppingbeans** 是购物返豆的**计算与发放编排方**：产生发/扣指令并维护自己的发豆/扣豆台账，京豆账户真相仍在京豆运营平台。同时承载多种非京豆积分（青绿/茅台/酒水/减碳值/PLUS/黔货出山），属表外扩展，勿与京豆混写。

> ⚠️[需确认:产品] point-shop-sep-score 经 BeanDeductRule 系列接口读写「京豆在 SEP 兑换中的抵扣规则」，是否纳入京豆知识库「抵扣/兑换」边界，建议由 PM 拍板。

---

## 7. codegraph 索引状态

24 仓全部已 codegraph 索引（真源 `~/jd-repos`，`_meta/source-registry.yaml` 登记，last_status_verified **2026-08-16**）。业务规则正文以 `applications/<app>/knowledge/business-rules.md` 为准，锚点统一为 ClassName.method（去行号防漂移）；历史架构分析中的 file:line 仅作训练期审计证据。

| 域 | 应用（codegraph 已索引） |
|----|--------------------------|
| finance（8） | jifen-soa, marketingbeans, pop-bean, pop-bean-man, jingbean-core, bean-deduction-rule, jingbean-binlake, newadmin.jpos |
| budget（1） | jingbean_erp |
| jobs（6） | newsoa.jpos, jingbean.dataBack.worker, points-expire, jbeanAccount, jpos.work, jingbean-data-work |
| board（2） | jpos-board, jpos-board-frontend |
| sep（3） | jd-sep（最大仓 ~5181 Java 文件 / 132k nodes）, jposMiddleware, dispatchsvc |
| shoppingbeans（1） | admin.shoppingbeans.jd.local（3 应用同仓：后台+中间件+worker） |
| mall（3） | fin-point-mall, point-shop-sep, point-shop-sep-score |

> 默认 PRD 工作集仍为京豆核心 4 仓（jifen-soa, marketingbeans, pop-bean, pop-bean-man）；coreFinanceSet 扩展至 finance 域 8 仓。Core 与 Modules 不一致时必须抛 `[产品]` 追问让 PM 确认。

## 8. 全局边界（京豆账务核心共同的"不做什么"）

- 不做京豆定价（兑换比例由上层业务/站点配置决定，约 100 京豆≈1 元，非硬编码）
- 不做营销活动规则定义（活动规则归营销系统/运营后台 newadmin.jpos）
- 不做前端展示（返回数据，各端自行展示；看板展示归 board 域）
- 不做支付结算（京豆抵扣金额传给支付系统；抵扣计算只算不落账）
- 不做用户等级计算（等级/京享值归会员系统）

> 豆种差异（普通豆 vs 营销豆）领域知识见 `domains/finance/knowledge/bean-types.md`（普通豆=次年底过期+FIFO 聚合；营销豆=发放日+配置天数+按到期日分桶）。二者在代码层同库记账（marketingbeans 统一台账），产品规则上必须分别对待。
