---
schema_version: 1
id: SHOPDISPLAY-RULE-016
type: business-rule
title: shop-display · 17. 按商家 ID（vendorI…
domain: shop-display
tags:
- '17.'
- 按商家
- ID
- vendorId
- 批量查询能力
- 2026-07
- 新增
- shop-display
summary: 17. 按商家 ID（vendorId）批量查询能力（2026-07 新增） 面向店铺/直播等"商家维度"展示场景：给定一批商家 ID + pin，批量查该用户在这些商家下的卡余额（能力 A）或充值活动+档位（能力 B）。区别于
  §3 按卡 ID 查、§13 资产汇总查——本能力以 商家 ID 为聚合维度 。QPS…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#17. 按商家 ID（vendorId）批量查询能力（2026-07 新增）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:17. 按商家 ID（vendorId）批量查询能力（2026-07 新增）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 420
  legacy_end_line: 506
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 17. 按商家 ID（vendorId）批量查询能力（2026-07 新增）
  conclusion: 17. 按商家 ID（vendorId）批量查询能力（2026-07 新增） 面向店铺/直播等"商家维度"展示场景：给定一批商家 ID + pin，批量查该用户在这些商家下的卡余额（能力 A）或充值活动+档位（能力
    B）。区别于 §3 按卡 ID 查、§13 资产汇总查——本能力以 商家 ID 为聚合维度 。QPS…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 17. 按商家 ID（vendorI…

## 定义
17. 按商家 ID（vendorId）批量查询能力（2026-07 新增） 面向店铺/直播等"商家维度"展示场景：给定一批商家 ID + pin，批量查该用户在这些商家下的卡余额（能力 A）或充值活动+档位（能力 B）。区别于 §3 按卡 ID 查、§13 资产汇总查——本能力以 商家 ID 为聚合维度 。QPS…

## 结构
#### 17. 按商家 ID（vendorId）批量查询能力（2026-07 新增）

> 面向店铺/直播等"商家维度"展示场景：给定一批商家 ID + pin，批量查该用户在这些商家下的卡余额（能力 A）或充值活动+档位（能力 B）。区别于 §3 按卡 ID 查、§13 资产汇总查——本能力以**商家 ID 为聚合维度**。QPS 目标 3000（店铺会员 tab）。

##### 17.1 两个独立能力入口

| 能力 | JSF 门面方法 | 编排 Service | 执行 Strategy | 出参 |
|------|------------|-------------|--------------|------|
| A. 按商家 ID 批量查卡余额 | `MyVirtualCardService.queryCardBalanceByVendor`（+Color 版 `queryCardBalanceByVendorAPI`） | QueryCardBalanceByVendorService | QueryGiftCardBalanceByVendorStrategy | Result\<List\<PropertyVO\>\> |
| B. 按商家 ID 批量查充值活动+档位 | `MyVirtualCardService.queryRechargeInfoByVendor`（+Color 版） | QueryRechargeInfoByVendorService | QueryGiftCardRechargeInfoByVendorStrategy | Result\<List\<RechargeInfoVo\>\> |

> ⚠️ 代码与研发 TRD 的差异（以代码为准）：TRD 设计"一个 VendorCardQueryService 承载 A+B"，实际代码拆成**两个独立 Service + 两个独立 Strategy**；TRD 说能力 A 复用 PropertyQueryGroupParam 加字段，实际**新建了独立入参 VendorCardBalanceQueryParam**。
[core:代码分析 QueryCardBalanceByVendorService.java doBusiness/36-64]
[core:代码分析 QueryRechargeInfoByVendorService.java doBusiness]
[core:代码分析 QueryGiftCardBalanceByVendorStrategy.java doBusiness/88-121]

##### 17.2 能力 A：按商家 ID 查余额（三步）

入参 `VendorCardBalanceQueryParam`：pin（必填）、vendorIdList（必填，商家 ID 列表，支持批量）、subType（必填，卡子类型）、businessEnvVO、uniformBizInfo、extMap。
[core:代码分析 VendorCardBalanceQueryParam.java 全字段]

1. **查卡品牌**：调礼品卡 `queryStorageManageMidListByVendor(vendorIdList, bizType)` 拿到每个商家下的卡品牌列表，按 vendorId 分组，汇总去重所有卡的 memberId。无卡返回空成功。底层 `IPromotionService.queryStorageManageMidList(QueryStorageCmd{venderIdList, businessType, pageNo=1, pageSize=200(QUERY_STORAGE_MID_PAGE_SIZE), queryCardBrand=true})`，**只取第 1 页、无翻页循环**——单次 vendor 数或品牌数 >200 时结果被静默截断（PRD 边界风险）。[core:代码分析 MyGiftCardServiceRpcImpl.java queryStorageManageMidListByVendor/1050]
2. **并行查余额（各 1 秒超时）**：线程池并发两路——(a) 本金 `queryCardBalance(pin, memberIds)`；(b) 赠金 `getUsableHongBaoList(pin, [该 subType 对应的红包体系 hongbaoOrg])`。超时/异常返回空 Map，不中断主流程。
3. **按商家聚合组装**：每个 vendorId 构造顶层 PropertyVO（该商家总本金+总赠金+总余额），内部按 memberId 逐卡组装子 PropertyVO（单卡本金/赠金/余额/赠金明细/按到期日分组）。
[core:代码分析 QueryGiftCardBalanceByVendorStrategy.java doBusiness/88-121 queryPrincipalBalanceByMembers/146-172 queryBonusByOrg/179-202 assembleVendorPropertyVO/207-263]

##### 17.3 能力 B：按商家 ID 查充值活动 + 推荐选优

入参 `RechargeInfoGroupQueryParam`（含 rechargeInfoQueryParamList，每项带 vendorId/subType/activityType）。
**入参强约束**（checkParam）：列表内所有项的 subType 必须一致、activityType 必须一致（同卡类型同活动）；未跳过风控时 riskInfoVo.eid 必填。
[core:代码分析 QueryGiftCardRechargeInfoByVendorStrategy.java checkParam/66-99]

主流程：查卡品牌（推荐模式下做**入会过滤**：卡的入会信息 subMemberInfo 非空才保留）→ 查充值活动 `queryGiftCardRechargeInfoV2` → **风控抹赠金**（见 §17.4）→ DTO 转 VO（回填 vendorId/卡名/开卡信息到 extMap）。
[core:代码分析 QueryGiftCardRechargeInfoByVendorStrategy.java doBusiness/108-195 buildRechargeInfoParams/230-250]

**推荐模式选优算法**（extMap["recommend"]=="true" 时，按 vendorId 分组各选一张最优卡 pickBest）：
1. 跳过无档位的卡
2. 取该卡**第一个"赠金>0 且充值额>0"的档位**（不是绝对第一档，过滤掉无赠金档位）
3. 算力度比 = 赠金 ÷ 充值额（保留 4 位，四舍五入）
4. 取力度比最大的卡；力度比相同时取活动 ID 字典序最大的卡
5. 该商家下无任何卡有赠金档位 → 该商家无推荐结果（被过滤）
[core:代码分析 QueryGiftCardRechargeInfoByVendorStrategy.java applyRecommendByVendor/256-272 pickBest/274-306]

> ⚠️ 代码与 TRD 差异（以代码为准）：TRD 说推荐卡在出参 extMap 标记 "recommended"="true"，实际代码 `pickBest` **只做过滤（每商家留一张），未设任何推荐标记 extMap**。若 PRD 涉及"如何告知调用方哪张是推荐卡"，此点须产研确认。

**充值链接拼接**（extMap["RECHARGE_INFO_FILL_URL"]=="true" 时）：读 `metaData` 中按 subType 的充值链接配置，调 `RechargeHelper.buildRechargeUrl(config, vo, 档位, channel, null)`（channel 来自 extMap["URL_CHANNEL"]），结果填到档位的 rechargeUrl。
[core:代码分析 QueryGiftCardRechargeInfoByVendorStrategy.java applyRechargeUrl/311-332]

**折扣率计算**（转换时写入档位 extMap["discountRate"]）：折扣率 = 充值额 ÷（充值额 + 赠金）（保留 2 位，向下取整）；档位按充值额升序排序。
[core:代码分析 CardRechargeInfoConvertHelper.java 116-142]

##### 17.4 风控抹赠金机制（RechargeRiskHelper，充值活动查询链路共用）

充值活动查询完成后触发一次风控判断，命中即抹掉本次返回的所有卡所有档位的赠品信息。**老的购物卡充值查询链路（QueryGiftCardRechargeInfoStrategy）与新的 vendor 查询链路共用此 helper**（原逻辑从老 Strategy 抽出，避免两份漂移）。

**2026-11 变更——风控并行化（老购物卡链路独有，vendor 链路保持串行）**：RechargeRiskHelper 由单一入口 checkAndEraseGift 重构为 startRiskControl/completeRiskControl/cancelRiskControl 三段编排。请求 extMap 带 "rechargeInfoParallelRiskControl"=="true" 或全局开关 metaData.isQueryRechargeInfoParallelRiskSwitch()（@LafValue queryRechargeInfoParallelRiskSwitch，默认 false）开启时，风控任务在活动查询前用共享线程池 jsfTaskExecutor 并行提交（此时风控入参故意不设 price/riskScene/sceneTag，不依赖活动结果）；活动查询抛异常时 cancelRiskControl 取消任务。老链路 QueryGiftCardRechargeInfoStrategy 已接入该编排（风控分叉点=开卡查询后、活动查询前）；vendor 两条链路未动，仍走保留的串行兼容入口 checkAndEraseGift（helper 注释明确"确保 vendor 查询等既有调用方保持活动查询后同步风控的时序"）。原私有方法 checkAndPromotionRechargeInfoList 已从老 Strategy 删除（语义挪入 helper，非废弃）。[core:代码分析 2026-11] [core:代码分析 RechargeRiskHelper.java 84-160,214-220; ExpKeyConstants.java 113-114; MetaData.java 239-240; QueryGiftCardRechargeInfoStrategy.java 374-391]

**2026-11 变更——riskScene 推导优先级**：buildPromotionRiskParam 现在优先用入参 queryParam.activityType 经 RechargeActivityTypeEnum.getRechargeActivityTypeEnum 推导 riskScene；仅当前置未拿到活动类型（riskScene 仍为 null）才走老路径：活动结果 position+cardType 反向索引 getRechargeActivityTypeEnumByPositionCodeAndCardType。并行模式下 riskScene/price/sceneTag 均不设置。调用方传准 activityType 时风控场景判定更精确；不传时回退老逻辑，兼容。sceneTag ext key 从 helper 私有常量迁到 ExpKeyConstants.SCENE_TAG（挪动非删除）。[core:代码分析 2026-11] [core:代码分析 RechargeRiskHelper.java 250-254,275-294; ExpKeyConstants.java 98]

**短路条件（任一命中即跳过风控，返回原始赠金）**：
1. 查询结果为空/首张卡无档位
2. 风控总开关 `isQueryCSKPromotionRiskSwitch` 关闭
3. 调用方传 extMap["escapeRiskControl"]=="true"（主动跳过）

**主流程**：取首张卡首档作代表，构造风控入参（pin、userIp、价格=首档充值额、设备指纹 eid、风控场景 riskScene 推导见上、是否投资金渠道）→ 调礼品卡 `promotionRisk` → 返回明确为"不通过"（isFinish 且 data==false）才抹除。

**抹除范围**：所有卡所有档位——赠品信息清空、赠金额置 0；卡级 extMap 打标记 riskMark="Failed risk control, gift info restricted."
[core:代码分析 RechargeRiskHelper.java checkAndEraseGift/84-117 eraseGiftAll/173-192 buildPromotionRiskParam/129-168]

> 🔧 待产研讨论（语义变更，研发已标"待 PRD 签字"）：**风控 RPC 异常时的兜底语义变了**。老逻辑：风控 RPC 异常会冒泡导致整个查询返回系统异常（查询整体不可用）。新逻辑：helper 内 catch（Throwable），异常时**不抹除、返回原始活动+赠金**（语义=风控不可用≠风控失败，向"业务连续"倾斜）。风控返回 null 时同样保守不抹。此改动使"风控失败"从"查询报错"变为"放行赠金"，需产品确认是否可接受。2026-11 同步确认该 fail-open 方向未回退（catch Throwable 返回 null 时不抹除语义保持）。[core:代码分析 RechargeRiskHelper.java checkAndEraseGift/107-117]

**活动类型取值域提示（2026-11）**：充值活动类型枚举新增 CASHBOX_MARKET_RECHARGE（"cashboxMarketRecharge"，position=17，actCode=5，卡类型 1081 超市卡，渠道 SUPER_MARKET_XJK，"小金库充超市卡"），参与本节 riskScene 推导（入参 activityType 优先路径）及 §10 档位查询路由的 activityType 取值域。枚举全量归属充值域，详见 recharge.md §10。配套 Constants 新增 UP_PRICE_TYPE=5（上浮档位类型）、TIER_CUSTOMER_TYPE_CROWD_POOL=13。[core:代码分析 2026-11] [core:代码分析 RechargeActivityTypeEnum.java 310-314; Constants.java 261,302]

##### 17.5 vendor 能力降级开关

| 开关 / Key | 语义 |
|-----------|------|
| `isQueryShoppingCardSwitch` | 关闭 → 能力 A/B 整体降级（返回 SYSTEM_DEGRADATION） |
| `isQueryCSKPromotionRiskSwitch` | 关闭 → 跳过风控（不调 promotionRisk） |
| extMap["escapeRiskControl"]=="true" | 调用方主动跳过风控 |
| extMap["recommend"]=="true" | 开启推荐选优模式 |
| extMap["RECHARGE_INFO_FILL_URL"]=="true" | 开启充值链接拼接 |
[core:代码分析 QueryGiftCardBalanceByVendorStrategy.java degradation/318-320]
[core:代码分析 QueryGiftCardRechargeInfoByVendorStrategy.java degradation/359-361]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#17. 按商家 ID（vendorId）批量查询能力（2026-07 新增）` |
