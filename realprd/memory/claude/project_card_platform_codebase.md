---
name: project-card-platform-codebase
description: 卡中台代码库 virtual-card-sdk 结构分析，用于知识索引生成和PRD分析
metadata: 
  node_type: memory
  type: project
  originSessionId: 72f41584-c023-4918-b88d-8f6079b07b1e
---

## 代码库基本信息

- 仓库地址：git@coding.jd.com:app/virtual-card-sdk.git
- 本地路径：knowledge/code-context/virtual-card-sdk/
- 技术栈：Java, Spring, Maven 多模块

## 模块结构

```
virtual-card-sdk/
├── virtual-card-sdk-common     # 通用工具类
├── virtual-card-sdk-dao        # 数据访问层（CardRechargeOrderDO等）
├── virtual-card-sdk-domain     # 领域模型和枚举
├── virtual-card-sdk-export     # 对外暴露的服务接口（VirtualCardExportService等）
├── virtual-card-sdk-manager    # 管理层（ClaimFundManager, CardRechargeOrderRepo等）
├── virtual-card-sdk-rpc        # RPC调用层（调用礼品卡IGiftCardQueryService等外部服务）
├── virtual-card-sdk-server     # 启动入口
└── virtual-card-sdk-service    # 核心业务逻辑（策略模式实现）
```

## 核心领域模型

- **BrandCardSumInfo**: 品牌卡汇总信息（cards列表 + totalUseAmount总金额）
- **RechargeActivityConfig**: 充值活动配置（活动类型、卡类型、memberBizType、支持的操作类型等）
- **RechargeActivityTypeEnum**: 充值活动类型枚举（超市卡/时尚卡/外卖卡/健康卡/家装卡/图书卡/品牌卡，各自有普通充值/送礼/转充等子类型）

## 策略模式架构

service层使用策略模式区分不同卡类型的处理逻辑：
- `AbstractBrandCardStrategy` → brand/ 下的子策略（Query/Select/Use）
- `AbstractGiftCardStrategy` → gift/ 下的子策略（Query/Select/Use/BatchUse/BatchRollback）
- recharge/ 下的充值策略（ShoppingCard/MonthlyCard/CardRight/GroupRecommend等）
- shopcard/ 下的购物卡操作策略（Submit/Complete/QueryPromotionInfo等）

## RPC 外部依赖

- `IGiftCardQueryService` — 礼品卡查询服务
- `IGiftCardPurchaseServiceRpc` — 礼品卡购买服务
- `IGiftCardStorageQueryServiceRpc` — 礼品卡库存查询
- `IMyGiftCardServiceRpc` — 我的礼品卡服务
- `IAssetAccountServiceRpc` / `IAssetEntityServiceRpc` — 资产账户/实体服务

## 卡类型体系（从RechargeActivityTypeEnum提取）

| 卡品类 | cardType编号 | businessType | memberBizType |
|--------|-------------|-------------|---------------|
| 超市卡 | 1081 | 1 | SUPER_MARKET_LD |
| 时尚卡 | 1082 | 2 | SHOPPINGCARD |
| 外卖卡 | 1084 | 3 | MEALCARD |
| 健康卡 | 1085 | 4 | SHOPPING_HEALTH_CARD |
| 家装卡 | 1086 | 5 | HOME_IMPROVEMENT_CARD |
| 图书卡 | 1087 | 6 | BOOK_CARD |
| 健康品牌卡 | 1088 | 7 | HEALTH_BRAND_CARD |
| 外卖品牌卡 | 1089 | 8 | MEAL_BRAND_CARD |

## 充值操作类型（RechargeOperateTypeEnm）

PRE_ALLOCATE / CANCEL_PRE_ALLOCATE / ORDER / GET_URL / SEND_UPDATE_MSG / FREEZE / UNFREEZE / CHECK_AND_CONSUME_HONGBAO / CORRECT_HONGBAO / ROLLBACK_GIFTCARD / APPLY_CHARGE_GIFT_CARD / TRANSFER_HONG_BAO / SEND_COMPLETE_MSG / SEND_AWARD_BACK

## 对本次PRD的关键发现

1. **BrandCardSumInfo** 已有"卡列表+总金额"的聚合模型，与PRD中R-1需求吻合
2. **RechargeActivityTypeEnum** 中已有品牌卡类型（cardTypeCode=2表示品牌卡），可用于"需要入会"判断
3. 系统已有策略模式处理不同卡类型，新需求应遵循此模式扩展
4. RPC层已有IGiftCardQueryService调用链路，新增接口应复用此通道
