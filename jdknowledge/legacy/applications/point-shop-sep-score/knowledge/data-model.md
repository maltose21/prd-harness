# point-shop-sep-score 核心数据模型与状态机（data-model）

> 单应用数据模型/状态机事实层。来源：arch-analysis §5/§8 + 各枚举 file:line 核对。
> ⚠️ 边界：本仓只记**店铺积分流水/冻结/统计/风控**；**用户积分余额本身不在本仓**，由下游店铺积分系统（sep-shop）持有（BR-SEPSCORE-35）。MyBatis mapper XML 未找到独立目录（DAO 注解/外置映射），字段未逐字段核对。

## 核心表结构

| 表 | 用途 | 关键字段 |
|------|------|---------|
| se_score_change | 积分变更流水（核心台账） | uuid、businessType、scoreId、scorePlanId、scorePlanCode、changeType、changeScore、amount、sourceGroup、state、outChangeId、freezeScoreId、changeReason |
| sep_score_freeze | 冻结积分台账（支持部分回收） | totalNum/leftNum、totalAmount/leftAmount、scorePlanId、outBusinessId、thawTime、status |
| se_score_sta_plan | 计划维度统计（限额校验依据） | scorePlanId、planDeliverScore、planConsumeScore |
| se_risk_user / se_risk_user_history | 风控用户及审批历史 | riskLevel、approveStatus |
| se_risk_order / se_risk_order_history | 风控订单及审批历史 | status、autoSuccess/autoSuccessUnit、riskRuleId |
| se_risk_user_limit | 风控自动到账限制规则 | businessType、autoSuccess、autoSuccessUnit |
| se_score_blacklist | 黑名单 | userPin、controlLevelExchange、controlLevelGet |
| se_score_user | 用户积分关系（旧表，配置开关控制写入，待删） | scoreId、userPin、businessType |

> 注：用户积分余额本身由下游 sep-shop 持有；本仓只在上述流水/冻结/统计/风控表记账。[arch-analysis §8；BR-SEPSCORE-35]

## 状态机

### 冻结积分状态机（FreezeScoreStatusEnum:12-16）

| 状态值 | 名称 | 终态 | 进入条件 |
|--------|------|------|---------|
| 1 | 冻结中 | 否 | 发放时解冻时间非空，记冻结台账初始态 |
| 2 | 发放成功 | ✅ | 解冻 Worker 到期 → unfreezeScore 置 2（SepScoreFreezeManagerImpl.java:114）；或回滚回收剩余清零 → 置 2（ScoreRollBackIncomeOperateHandler.java:200-203） |
| 3 | 发放失败 | ✅ | 解冻/发放失败 |

> 冻结台账记 totalNum/leftNum、totalAmount/leftAmount，支持**部分回收**（回滚遇冻结时校验剩余≥待回滚，更新剩余，清零才置终态）。[BR-SEPSCORE-12/23]

### 积分流水状态（ScoreChangeStateEnum:3-11）

处理中(1) / 处理成功(2) / 处理失败(3) / 消耗中(4) / 消耗成功(5) / 消耗失败(6)。
**成功判定 = {2, 5}**（checkSuccess:43-50），幂等补结果返回时以此判定。[BR-SEPSCORE-16]

### 积分变更类型（ScoreChangeTypeEnum:9-21，含三逆向语义）

| 值 | 名称 | 方向归类 |
|----|------|---------|
| 1 | 发放 DELIVER | 发放语义 |
| 2 | 消耗 CONSUME | 消费语义 |
| **3** | **发放回滚 DELIVER_ROLLBACK** | **消费语义（逆向扣回）** |
| **4** | **消费回滚 CONSUME_ROLLBACK** | **发放语义（返还）** |
| 5 | 手动发放 DELIVER_MANUAL | 发放语义 |
| 6 | 手动扣减 CONSUME_MANUAL | 消费语义 |
| 7 | 冻结 SCORE_FREEZE | 发放语义 |
| **8** | **冻结积分回收 FREEZE_SCORE_RETURN** | **消费语义（扣冻结余额）** |
| 9 | 解冻 SCORE_UNFREEZE | 无（null） |

> **三种逆向语义并存且区分记账**（BR-SEPSCORE-10）：①发放回滚(3，逆向扣回) ②冻结积分回收(8，扣冻结余额) ③消费回滚(4，返还)。发放回滚遇冻结记录走"冻结积分回收"，否则走"发放回滚"委托下游。方向归类驱动计划统计表"已发放/已消费"归集（isConsume/isDeliver:68-74；BR-SEPSCORE-34）。

### 用户风险等级（RiskLevelUserEnum:12-15）

正常(0) / 疑似风险(1) / 确认风险(2) / 白名单(-1)。[BR-SEPSCORE-27]

### 订单风险等级（RiskLevelOrderEnum:12-14）

允许兑入(0) / 允许兑入需延迟(1) / 禁止兑入(2)。**仅"延迟"态需审批**；"禁止兑入"直接拦截无须审批。[BR-SEPSCORE-27/28]

### 用户审批状态（RiskUserApproveStatusEnum，引用处 RiskUserManagerImpl.java:213）

PENDING（待审批） / RISK（审批为风险→入黑名单） / OVERTIME（超时自动转正常）。[BR-SEPSCORE-29/30]

## 关键业务枚举

- **积分场景（ScoreSceneEnum:13-37）**：默认/积分兑换/营销发放/营销扣减/积分计划发放/积分计划扣减/运营手动发放/运营手动扣减（1-8）。
- **渠道类型（ScoreChannelTypeEnum:14-41）**：消费返利(1)/营销活动(2)/其他(3)/浏览(4)/加购(5)/预约(6)/关注(7)/品牌入会(8)/商羚浏览(10)/商羚评论(11)/关注频道(12)。除"营销活动""其他"外均需绑定奖励规则（PrizeRule）。[BR-SEPSCORE-32]
- **冻结类型（ScoreChannelFrozenTypeEnum:13-17）**：按商品属性(1)/自定义时间(2)/不冻结(3)。[BR-SEPSCORE-04]
