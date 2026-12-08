# 知识关联图索引

> 基于 virtual-card-sdk 代码库分析和知识库内容生成。记录知识节点之间的引用关系。

## 业务规则 → 代码实现 映射

### 卡中台通用规则

| 规则 ID | 规则名称 | 实现位置 | 验证状态 |
|---------|---------|---------|---------|
| G1 | 余额=本金+全部赠金 | virtual-card-sdk: BrandCardSumInfo (cards + totalUseAmount) | ✅ |
| G2 | 异常返回错误状态不降级 | virtual-card-sdk: export 层接口 | ✅ |
| G3 | 数据透传不过滤 | virtual-card-sdk: VirtualCardQueryService | ✅ |
| G4 | 接口切换一刀切 | virtual-card-sdk: export 层 | ✅ |
| G5 | 新增卡类型遵循策略模式 | virtual-card-sdk: RechargeActivityTypeEnum + strategy/ | ✅ |
| G6 | 调用外部系统走已有RPC | virtual-card-sdk: IGiftCardQueryService, IAssetAccountServiceRpc | ✅ |
| G7 | 中台返回完整数据 | virtual-card-sdk: VirtualCardExportService | ✅ |
| G8 | 重复触发保护 | virtual-card-sdk: RequestIdempotentManager | ✅ |

### 店铺展示域规则

| 规则 ID | 规则名称 | 实现位置 | 验证状态 |
|---------|---------|---------|---------|
| S1 | 入会判断按单卡独立 | virtual-card-sdk: cardTypeCode=2 判断逻辑 | ✅ |
| S2 | 需入会判断条件 | virtual-card-sdk: cardTypeCode + submemberinfo | ✅ |
| S3 | 进行中活动委托激励系统 | virtual-card-sdk: 不做二次时间判断 | ✅ |
| S4 | 多卡选优规则 | virtual-card-sdk: 待新增选优逻辑 | ⚠️ 待实现 |
| S5 | 全档位赠金=0不推荐 | virtual-card-sdk: 待新增过滤逻辑 | ⚠️ 待实现 |
| S6 | 仅统计有商家信息的卡 | virtual-card-sdk: venderId 关联查询 | ✅ |
| S7 | 本金来自礼品卡/赠金来自红包 | virtual-card-sdk: IGiftCardQueryService + 红包系统RPC | ✅ |

### 充值域规则

| 规则 ID | 规则名称 | 实现位置 | 验证状态 |
|---------|---------|---------|---------|
| R1 | 充值遵循生命周期状态机 | virtual-card-sdk: PRE_ALLOCATE→ORDER→GET_URL→SEND_UPDATE_MSG | ✅ |
| R2 | 卡类型x充值方式=独立活动类型 | virtual-card-sdk: RechargeActivityTypeEnum + RechargeActivityConfig | ✅ |
| R3 | 预占失败必须回滚 | virtual-card-sdk: CANCEL_PRE_ALLOCATE | ✅ |
| R4 | 转赠非原子操作需补偿 | virtual-card-sdk: CORRECT_HONGBAO / ROLLBACK_GIFTCARD / SEND_AWARD_BACK | ✅ |
| R5 | 充值异步守护任务推进状态 | virtual-card-sdk: core/recharge.md 轮询推进 | ✅ |
| R6 | 超过重试次数进入终态 | virtual-card-sdk: core/recharge.md 重试门禁 | ✅ |

### 结算域规则

| 规则 ID | 规则名称 | 实现位置 | 验证状态 |
|---------|---------|---------|---------|
| T1 | 混合结算（E卡+品类卡+赠金） | virtual-card-sdk: GiftCardServiceContainer | ✅ |
| T2 | 勾选时赠金试算和分摊计算 | virtual-card-sdk: service 层策略 | ✅ |
| T3 | 使用和回滚支持单卡/批量 | virtual-card-sdk: VirtualCardService | ✅ |
| T4 | 混合/非混合接口并存，新需求默认走混合结算 | virtual-card-sdk: core/settlement.md 接口分层 | ✅ |
| T5 | 下单前有独立校验步骤 | virtual-card-sdk: core/settlement.md 使用前校验 | ✅ |

### 转赠域规则

| 规则 ID | 规则名称 | 实现位置 | 验证状态 |
|---------|---------|---------|---------|
| Z1 | 转赠次数限制 | virtual-card-sdk: IAssetAccountServiceRpc 查询 | ✅ |
| Z2 | 超时未领取自动退回 | virtual-card-sdk: CORRECT_HONGBAO + SEND_AWARD_BACK | ✅ |
| Z3 | 当前支持转赠的卡类型 | virtual-card-sdk: 外卖卡/外卖品牌卡/时尚卡 | ✅ |
| Z4 | 转赠履约通过 MQ 事件驱动 | virtual-card-sdk: core/transfer-gift.md 事件链路 | ✅ |
| Z5 | 下单失败需红包冲正 + 本金回滚 | virtual-card-sdk: core/transfer-gift.md 双路回滚 | ✅ |

### 饭卡域规则

| 规则 ID | 规则名称 | 实现位置 | 验证状态 |
|---------|---------|---------|---------|
| M1 | 商详/购物车/门详/到手价/结算 5 个场景均可触发饭卡推荐 | virtual-card-sdk: core/meal-card.md 推荐入口 | ✅ |

## 宪法 → 业务规则 映射

| 宪法条目 | 关联的业务规则 | 关系 |
|---------|-------------|------|
| CONST-001 卡中台返回完整数据 | G7, G3 | implemented_by |
| CONST-002 策略模式扩展 | G5, R2 | constrains |
| CONST-003 入会判断按单卡独立 | S1, S2 | implemented_by |
| CONST-004 多卡选优兜底取活动ID最大 | S4 | implemented_by |
| CONST-005 接口切换一刀切 | G4 | constrains |
| CONST-006 复用已有RPC通道 | G6 | constrains |
| CONST-007 余额=本金+赠金 | G1, S7 | implemented_by |
| CONST-008 重复触发保护 | G8, T3 | constrains |
| CONST-009 充值状态机不可跳步 | R1, R5, R6 | constrains |
| CONST-010 容灾双机房 | G6（外部调用主备容灾约束） | constrains |

## 宪法 → 学习规则 映射

| 宪法条目 | 关联的学习规则 | 关系 |
|---------|-------------|------|
| CONST-001 返回完整数据 | LR-002 透传原则 | confirmed_by |
| CONST-005 接口切换一刀切 | LR-001 异常不降级 | confirmed_by |
| CONST-003 入会按单卡独立 | LR-003 活动判断委托激励系统 | depends_on |
| CONST-007 余额=本金+赠金 | LR-004 明细数据来源 | confirmed_by |

## 模块 → 代码系统 映射

| 模块 (MOD-) | 主要代码系统 | 关系 |
|------------|------------|------|
| MOD-shop-display | virtual-card-sdk (export + service/strategy) | implemented_by |
| MOD-recharge | virtual-card-sdk (service + manager + dao) | implemented_by |
| MOD-settlement | virtual-card-sdk (service + GiftCardServiceContainer) | implemented_by |
| MOD-my-cards | virtual-card-sdk (export: MyVirtualCardService + MyVirtualCardApiService) | implemented_by |
| MOD-transfer-gift | virtual-card-sdk (service + rpc: IAssetAccountServiceRpc) | implemented_by |
| MOD-recommendation | virtual-card-sdk (service/strategy + domain: RechargeActivityConfig) | implemented_by |
| MOD-claim-fund | virtual-card-sdk (manager: ClaimFundManager + export: ClaimFundService) | implemented_by |
| MOD-meal-card | virtual-card-sdk (rpc: MealCardServiceRpcImpl implements IMealCardSoaService; 下游 SOA MealCardBizJsfService) | implemented_by |
| MOD-global | virtual-card-sdk (export: VirtualCardExportService — 统一门面) | implemented_by |

## 模块 → 外部系统依赖

| 模块 | 外部系统 | 调用方式 | 用途 |
|------|---------|---------|------|
| MOD-shop-display | 礼品卡系统 | IGiftCardQueryService (RPC) | 查卡信息、本金 |
| MOD-shop-display | 红包系统 | RPC | 赠金+过期时间 |
| MOD-shop-display | 激励系统 | RPC | 活动状态判断 |
| MOD-recharge | 礼品卡系统 | RPC | 充值下单 |
| MOD-recharge | 红包系统 | RPC | 红包核销/回滚 |
| MOD-transfer-gift | 交易账户服务 | IAssetAccountServiceRpc (RPC) | 转赠次数查询 |
| MOD-claim-fund | XBP审批系统 | — | 认款审批 |

## 悬空节点（有引用但未填充）

| 引用 ID | 被谁引用 | 状态 |
|---------|---------|------|
| S4 | CONST-004 | ⚠️ 选优逻辑待实现，代码中尚无对应实现 |
| S5 | MOD-shop-display | ⚠️ 全档位赠金=0不推荐，过滤逻辑待实现 |

## 矛盾检测

| 节点 A | 节点 B | 矛盾描述 | 状态 |
|--------|--------|---------|------|
| — | — | 暂未发现矛盾 | ✅ |
