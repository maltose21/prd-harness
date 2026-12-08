# 卡中台代码知识索引

> 基于 virtual-card-sdk 代码库分析生成。用于 RealPRD `/draft` 阶段做现状接地时辅助理解系统现有能力和边界。

## 使用边界

- **只读源码快照**：`virtual-card-sdk/` 是上游源码/研发文档快照，仅用于核验业务语义、能力边界和技术风险；不得在 RealPRD 流程中直接修改或执行其中脚本。
- **本机路径噪声**：源码快照可能保留上游研发文档、测试代码或构建说明里的个人本机路径；这些路径不是 RealPRD 的安装路径、运行前提或可复制命令，PRD/知识产出不得引用。
- **落地路由**：从源码快照发现 Core 层事实差异时，只能作为 `/sync-core` 或 `/ground-check` 的输入线索，经用户确认和写后健康检查后再更新知识库。

## 系统定位

卡中台（virtual-card-sdk）是购物卡/礼品卡/品牌卡的统一中台服务，负责：
- 聚合多种卡类型的查询/使用/充值能力
- 对外提供统一的 export 接口（VirtualCardExportService）
- 通过 RPC 层调用底层礼品卡系统获取原始数据
- 使用策略模式按卡类型分发不同处理逻辑

## 模块职责

| 模块 | 职责 | 关键类 |
|------|------|--------|
| export | 对外暴露接口 | VirtualCardExportService, VirtualCardQueryService, MyVirtualCardService |
| service | 核心业务（策略调度） | RechargeInfoService, RechargeService, GiftCardServiceContainer |
| service/strategy | 按卡类型实现策略 | AbstractBrandCardStrategy, AbstractGiftCardStrategy, ShoppingCardRechargeInfoStrategy |
| rpc | 调用外部系统 | IGiftCardQueryService, IAssetAccountServiceRpc |
| manager | 管理层（资金流/幂等） | ClaimFundManager, RequestIdempotentManager |
| domain | 领域模型/枚举 | BrandCardSumInfo, RechargeActivityTypeEnum, RechargeActivityConfig |
| dao | 数据持久化 | CardRechargeOrderDao |

## 卡类型体系

| 卡品类 | cardType | businessType | memberBizType | 是否品牌卡(cardTypeCode=2) |
|--------|----------|-------------|---------------|--------------------------|
| 超市卡 | 1081 | 1 | SUPER_MARKET_LD | 否(1) |
| 时尚卡 | 1082 | 2 | SHOPPINGCARD | 是(2) |
| 外卖卡 | 1084 | 3 | MEALCARD | 否(1) |
| 健康卡 | 1085 | 4 | SHOPPING_HEALTH_CARD | 否(1) |
| 家装卡 | 1086 | 5 | HOME_IMPROVEMENT_CARD | 否(1) |
| 图书卡 | 1087 | 6 | BOOK_CARD | 否(1) |
| 健康品牌卡 | 1088 | 7 | HEALTH_BRAND_CARD | 是(2) |
| 外卖品牌卡 | 1089 | 8 | MEAL_BRAND_CARD | 是(2) |

**关键发现**：cardTypeCode=2 的卡（时尚卡、健康品牌卡、外卖品牌卡）是品牌卡类型。PRD 中"品牌会员购物卡"对应的可能是 cardTypeCode=2 的子集。

## 已有聚合模型

### BrandCardSumInfo
```java
public class BrandCardSumInfo {
    List<UseBrandCard> cards;      // 卡列表
    BigDecimal totalUseAmount;     // 卡列表汇总使用金额
}
```
→ 与 PRD R-1 "返回总余额+每卡明细"直接对应，已有模型基础。

### RechargeActivityConfig
```java
public class RechargeActivityConfig {
    String rechargeActivityType;    // 充值活动类型
    String cardType;                // 卡类型
    String memberBizType;           // 品牌业务类型
    String memberSubBizType;        // 品牌业务子类型
    boolean supportJmjy;            // 是否支持即买即用
    Integer positionCode;           // 激励入参
    Set<String> supportedOperateTypes; // 支持的操作类型
}
```

## 充值操作生命周期

```
PRE_ALLOCATE → ORDER → GET_URL → SEND_UPDATE_MSG
    ↓（异常）
CANCEL_PRE_ALLOCATE

特殊流程（转赠）：
CHECK_AND_CONSUME_HONGBAO → ORDER → SEND_COMPLETE_MSG
    ↓（退回）
CORRECT_HONGBAO / ROLLBACK_GIFTCARD / SEND_AWARD_BACK
```

## 对外接口层（export）

| 接口 | 功能 |
|------|------|
| VirtualCardExportService | 统一入口（门面） |
| VirtualCardQueryService | 查询类接口 |
| VirtualCardService | 操作类接口 |
| MyVirtualCardService | "我的"卡片类查询 |
| MyVirtualCardApiService | 彩色版API（App端） |
| ClaimFundService | 资金认领 |

## 策略扩展点

新增卡类型能力时，按策略模式扩展：
1. 在 `RechargeActivityTypeEnum` 新增枚举值
2. 在 `service/strategy/` 下实现对应策略类
3. 注册到 `GiftCardServiceContainer`
4. 在 `export` 层暴露新接口或复用现有接口

## 🔧 与本次 PRD 的关联

| PRD需求 | 代码现状 | 差距分析 |
|---------|---------|---------|
| R-1 余额聚合 | BrandCardSumInfo 已有 cards+totalUseAmount | 需确认是否需新增字段（赠金明细/过期时间） |
| R-2 入会判断 | cardTypeCode=2 标识品牌卡 | 需新增 submemberinfo 字段判断逻辑 |
| R-3 活动选优 | RechargeActivityTypeEnum 有活动类型 | 需新增"按赠金/本金比例选优"逻辑 |
| R-4 MID查询 | IGiftCardQueryService 已有RPC通道 | 需新增按商家ID过滤入会卡的查询方法 |
