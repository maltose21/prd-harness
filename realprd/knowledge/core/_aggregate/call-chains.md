# Core 横切聚合：调用链路与上下游依赖全景

> 横切派生自 knowledge/core/ 9 个模块 Core 文件 + _meta/graph.md + code-context/dev-docs/08。
> **本文件是链路/依赖的横切快速入口，细节以各模块 core 文件为准（每条带 `[core:{模块}.md §X]` 指针）。**
> 本层与模块 core 冲突时，以模块 core 为真相源。
> 最后更新：2026-12-08（代码快照 872c5a57a6a189fc1af74974635ebdd4bd82347e；同步单卡回滚灰度/非灰度双路径及红包按订单回滚）

---

## 1. 业务链路全景（按域）

> 链路格式：入口（对外接口/MQ触发）→ 委托链（编排 Service → Strategy）→ 下游（RPC/MQ）→ 外部系统。

### 商详展示域 / 我的卡域（shop-display / my-cards）
- **资产汇总查询**：查各卡类型数量+总余额 → 并行三源（礼品卡数量金额 + 红包可用余额 + 膨胀金数量金额，各 1s 超时）→ 按规则合并 [core:shop-display.md §13] [core:my-cards.md §三]
- **按卡查详情**：查单卡余额+明细+扩展 → 单卡串行（本金→余额组成→赠金→聚合）或批量异步并行 [core:shop-display.md §3]
- **充值档位信息入口**：按卡类型路由（购物卡→激励系统 / 月卡→饭卡系统 / E卡→礼品卡促销），本域只做入口路由，推档细节在推荐域 [core:shop-display.md §10]
- **[2026-07新增] 按商家ID批量查余额**：查商家下卡品牌 → 并行查本金+赠金（各 1s 超时）→ 按商家维度聚合。**卡品牌查询只取第 1 页（pageSize 200）、无翻页循环，单次 vendor 数或品牌数 >200 静默截断**（PRD 边界风险）[core:shop-display.md §17.2]
- **[2026-07新增] 按商家ID批量查充值活动**：查卡品牌（推荐模式做入会过滤）→ 查充值活动 → 风控抹赠金 → 推荐选优（力度比最大者）[core:shop-display.md §17.3-17.4]
- **[2026-07新增] 按SKU查适用卡**：给定商品 SKU + pin → 并行查两路（适用卡 queryAllCardsBySkus + 实名校验）→ 赠金按 mid 合并 → doFilter 屏蔽信用充/月卡信用的品牌饭卡(1089)。以 SKU 维度匹配适用卡，区别于按卡ID/按商家/资产汇总 [core:shop-display.md §18]

### 推荐域（recommendation）
- **即买即用推档位主链路**：按业务场景码路由策略 → 查 SKU 可用卡 → 试金石实验分流（固定/贴边/算法档位）→ 查档位 → 档位计算（版本分发）→ 验资（E卡查促销 token / 购物卡查红包规则）[core:recommendation.md]
- **风控抹赠金**：从老购物卡充值查询策略抽出为共用 helper，**老链路与新 vendor 链路共用**（详见 shop-display §17.4）[core:recommendation.md 风控节]

### 充值域（recharge）——★ 跨模块共用管线
- **提交管线**（充值域与转赠域共用）：分布式锁 → 冻结膨胀金 → 预占激励库存 → 核销红包 → 提单 → 通知激励 → 取支付链接 → 异常补偿（取消预占/冲正红包/回滚本金/解冻）。按活动类型的"支持操作集"裁剪步骤 [core:recharge.md §5] [core:transfer-gift.md §6]
- **履约管线**（充值域与转赠域共用）：发收礼/退回 MQ 给礼品卡 → 等本金到账回调 → 红包转移 → 发完成 MQ。路由依据=履约活动类型集合；**本金到账回调由 `GiftCardRecharge.CallBack.topic`→MqGiftCardRechargeCallBackMsgHandler 驱动履约阶段二** [core:recharge.md §6, §13.1] [core:transfer-gift.md §7]
- **异步重试兜底**：定时任务扫描待重试/停留超时订单，重试上限后置终态 [core:recharge.md §11]

### 转赠域（transfer-gift）——两条独立链路
- **链路A 膨胀金升级转礼品卡**：主动调用入口 → 查膨胀金→查映射→查活动→落库 → 异步走**提交管线** → **银行对账成功 MQ（`giftcard.recharge.topic`→MqRechargeMsgHandler）驱动支付闭环：条件解冻膨胀金（活动类型∈膨胀金转集合才解冻）→ payComplete/unfreezeSuccess**。注：提交管线 step8 doUnfreeze 虽列解冻步骤，链路 A 线上解冻实由本对账消费者独立触发 [core:transfer-gift.md §2, §9.1]
- **链路B 外卖卡/品牌饭卡转赠**：送礼系统 MQ（收礼/退回）触发 → **提交管线**（仅核销红包+提单+回滚+冲正）→ 礼品卡本金到账回调 → **履约管线**（红包转移+发完成 MQ）。**两阶段异步，中间靠本金到账回调 MQ 串联** [core:transfer-gift.md §6-7]

### 结算核销域（settlement）
- **批量核销**：组装参数 → 礼品卡一次下发混合核销 [core:settlement.md §3]
- **单卡核销**：并行 5 路（红包核销 + 促销 token 预占 + 本金核销 + 月卡资产消费 + 即买即用红包发放，各 1s 超时），全部成功才成功 [core:settlement.md §4]
- **回滚**：先按请求 `extMap grayTag` 分流。`grayTag=1` 优先并行提交五路（礼品卡订单/红包交易按订单/月卡资产/促销 token/红包发放按订单），逐路最长 1000ms，任一空结果/失败/异常/超时使整体失败；非1保留旧 YHD/非 YHD 与组合分支，其中原并行四路（本金/赠金/月卡/促销）不删除。最终一致由结算页 MQ 兜底；静态路径不证明灰度已开启 [core:settlement.md §6]

### 认款域（claim-fund）
- **创建→审批→核款**：创建落库（幂等）→ 定时任务补建 XBP 单（可选 AI 预审）→ XBP 审批回调（**线上入口是 HTTP `GET /api/xbp/callback`，非纯 JSF**）→ 通过发 MQ 通知备查 / 驳回记录 → 回执 → 终态 [core:claim-fund.md §2-6]
- **三个扫描 Job（类名与职责倒挂，以 biz 方法为准）**：`ClaimFundRetryCountJob`(60s)=补建 XBP 申请单（processExceptionForXbp 扫 XBP_WAITING）；`ClaimFundFlowRetryJob`(60s)=超 5 分钟积压报警（仅 log.error）；`ClaimFundXbpAgentAskJob`(120s，默认关)=扫待 AI 预审单调 Agent [core:claim-fund.md §4]
- **回执乱序补偿**：备查回执（send）可能先于 KA 审核结果到达，此时抛异常等 MQ 重试，依赖 KA 流程先落地（buildReverseProcess）[core:claim-fund.md §6.3]

### 外卖卡/月卡域（meal-card）
- **月卡推档位**：并行（激励系统查普通档位 + 饭卡系统查月卡券包 + 资产账户查月卡次数）→ 档位计算 → 验资 → 模拟勾选试算 [core:meal-card.md §3-4]

---

## 2. 外部系统依赖总表（18 个 / 代码严格 40 接口·23 命名空间）

> **依赖计数双口径（并存，防低估链路）** [core:global.md §外部系统依赖]：
> - **业务域口径 = 18 个**（本表主视图，便于阅读）：dev-docs/08 总览写"17个"，正文列 18 个实体（B2B 用户单列 + 白条红包），global.md 已统一按 18 对齐。18 是把同家族多命名空间合表所得。
> - **代码严格口径 = 40 个 Consumer 接口 / 23 个独立外部 SDK 根命名空间**：`spring-config-jsf.xml`（唯一 JSF Consumer 声明处）去重后得，RpcImpl 防腐类 20 个（一个 RpcImpl 常封装同系统 2-3 接口）。同家族在代码里是多命名空间（如 giftcard 家族 3 个 `com.jd.giftcardsoa`/`.soa.promotion`/`.soa.purchase`；红包家族 4 个 `myhongbao`/`hongbao.trade`/`hongbaocube`/`jdt.jdtx.vip.prize`；finance 2 个 asset.account/asset.bill）。
> 用途：业务分组便于阅读，代码计数防"只依赖 18 个下游"的链路遗漏。

| # | 外部系统 | 依赖模块 | 方式 | 用途 | 备注 |
|---|---------|---------|------|------|------|
| 1 | 礼品卡系统（GiftCard SOA） | shop-display, my-cards, recharge, recommendation, transfer-gift, settlement | JSF双机房 | 本金增删改查、查卡、提单、绑码、退款转移 | 接口最多 |
| 2 | 红包系统 | shop-display, my-cards, recharge, recommendation, transfer-gift, settlement | JSF | 赠金查询/试算/核销/冲正/转移/规则校验/按订单回滚 | 核销200/冲正301；灰度回滚交易侧 success=true 或固定码318成功、发放侧仅 success=true，318不是可执行 DUCC 白名单 |
| 3 | 膨胀金/钱包 | shop-display, my-cards, transfer-gift | JSF | 膨胀金列表/统计/冻结解冻/转E卡 | — |
| 4 | 消费卡平台 CCP | settlement | JSF+MQ | 沃尔玛卡使用/回滚/查询 | 已降级 |
| 5 | 资产账户系统 | shop-display（余额组成）, settlement（月卡）, meal-card（月卡账户）, recommendation | JSF | 月卡账户管理、充值消费/回滚、余额成分 | — |
| 6 | 饭卡/月卡系统（MealCard SOA） | meal-card | JSF | 信用充费用查询、月卡规则查询 | 仅2个方法 |
| 7 | 激励中台 | recharge, recommendation, transfer-gift | JSF+MQ | 充值档位查询、库存预占 | MQ:预占取消/更新 |
| 8 | 礼品卡购卡/充值 | recharge, transfer-gift | JSF | 充值下单/反查/支付链接/回滚、实名、**风控** | vendor 风控 promotionRisk 走此系统 |
| 9 | 礼品卡促销 | recommendation, transfer-gift | JSF | 膨胀金↔礼品卡映射、E卡促销token、营销活动 | — |
| 10 | 台账系统 | recharge（异步） | JSF | 充值订单终态确认 | — |
| 11 | XBP 审批系统 | claim-fund | JSF | 创建/查询审批工单 | — |
| 12 | 备查系统 | claim-fund | JSF+MQ | 查备查资金、创建（当前 MQ 驱动） | — |
| 13 | 用户服务 | claim-fund, recommendation | JSF | 实名认证、B/C 端 pin 判断、B端用户 | 含 B2B 合并 |
| 14 | 营销标签系统 | recommendation | JSF | 批量校验新人标 | 卡中台自行调用（非结算传入） |
| 15 | CRM 会员系统 | global（会员开卡） | JSF | 会员卡开通/查询、等级 | — |
| 16 | AI 算法推理平台 | recommendation | JSF | 算法档位预测 | — |
| 17 | 智能问答 AutoBots | claim-fund（AI 预审） | JSF | AI 工作流（认款预审） | — |
| 18 | 白条红包系统 | global（查询） | JSF | 白条红包余额/列表/详情 | — |

> ⚠️ **graph.md 依赖漏记（本次发现，Task 3 已同步修正 graph.md）**：
> 1. 转赠域实际依赖礼品卡购卡+红包+膨胀金+激励中台，graph.md 只列了"交易账户服务"（而交易账户实际在 shop-display 查余额组成用）
> 2. 认款域实际还依赖备查系统、用户服务、AutoBots，graph.md 只列 XBP
> 3. 充值域实际还依赖激励中台、膨胀金、礼品卡购卡，graph.md 只列礼品卡+红包

---

## 3. MQ 消息流全景

### 消费方向（外部 → 卡中台）

| topic 配置名 | 生产方 | 触发场景 | 域 |
|------------|--------|---------|---|
| `GiveGift.Receive.topic` | 送礼系统 | 收礼领取 → 触发转赠履约（Fulfill） | transfer-gift |
| `GiveGift.Return.topic` | 送礼系统 | 超时未领 → 触发退回（Return） | transfer-gift |
| `GiftCardRecharge.CallBack.topic` | 礼品卡系统 | 本金到账回调 → 续跑履约阶段二（驱动履约，静默消费不重投）| recharge/transfer-gift |
| `RechargeSubmit.rollback.topic` | 礼品卡系统 | 充值下单回滚 | recharge |
| `giftcard.recharge.topic` | 礼品卡系统/银行对账 | 对账成功 → 链路A(膨胀金转)支付闭环：条件解冻膨胀金（MqRechargeMsgHandler，confirmStatus==3 才处理）| recharge/transfer-gift |
| `expansion.refund.topic` | 膨胀金系统 | 膨胀金退款 | global |
| `kaapply.result.topic` | KA 系统 | KA 审核结果 → 推进认款到终态 | claim-fund |
| `send.deal.result.topic` | 备查系统 | 备查处理结果 → 按订单更新（含乱序补偿）。**同 topic 挂两个消费者**（MqSendDealHandler 走 jmq.transport、MqSendDealResultHandler 走 card 库 jmq.refund.transport），逻辑相同都调 sendDealConsume，潜在重复消费 | claim-fund |
| `cmp.jmq.ccp.user.relation.topic` | CCP 平台 | CCP 用户关系变更 | global |

### 生产方向（卡中台 → 外部）

| topic 配置名 | 目标系统 | 触发场景 | 域 |
|------------|---------|---------|---|
| `recharge.receive.topic` | 礼品卡系统 | 收礼履约—申请本金充值 | transfer-gift |
| `recharge.expired.topic` | 礼品卡系统 | 过期退回—申请本金充值 | transfer-gift |
| `recharge.complete.topic` | 下游业务方 | 履约/退回全部完成通知 | recharge/transfer-gift |
| `allocate.cancel.topic` | 激励中台 | 取消预占（异常补偿） | recharge |
| `allocate.update.topic` | 激励中台 | 下单成功通知 | recharge |
| `remittance.topic` | 备查系统 | 审批通过后创建认款申请单 | claim-fund |
| `giftcardpromotion.rollback.topic` | 礼品卡促销 | 活动资格回滚 | recharge |

> ★ **转赠两阶段履约 MQ 链路**（最复杂）：`GiveGift.Receive/Return`（入）触发阶段一 → 卡中台发 `recharge.receive/expired`（出）给礼品卡 → 礼品卡本金到账后发 `GiftCardRecharge.CallBack`（入）续跑阶段二 → 完成后发 `recharge.complete`（出）通知业务方。任一环节失败由定时任务重试兜底。 [core:transfer-gift.md §7.1, §9]

---

## 4. 溯源指针（查详细看哪个 core）

| 想查 | 详细 Core 文件 |
|------|--------------|
| 某域完整业务链路步骤 | 对应 core/{module}.md 的"业务流程/主流程"章节 |
| 提交/履约共用管线细节 | core/recharge.md §5-6 + core/transfer-gift.md §6-7 |
| vendor 批量查询链路 | core/shop-display.md §17 |
| 按 SKU 查适用卡链路 | core/shop-display.md §18 |
| 依赖计数双口径明细（40 接口/23 命名空间） | core/global.md §外部系统依赖 |
| 认款 XBP 回调 HTTP 入口 / 三个扫描 Job | core/claim-fund.md §1（XbpCalBackController）+ §4 |
| 某外部系统的调用方法/DTO | 对应 core/{module}.md 的"RPC 依赖"章节 + dev-docs/08 |
| MQ 消费门禁/幂等 | core/transfer-gift.md §9 + core/claim-fund.md §15 |
