# 接口文档：按 vendorId 批量查询（卡余额 / 充值活动）

> 适用场景：店铺/直播间会员 tab — 同卡类型多商家批量查卡余额或充值活动+档位
> 作者：shanxiaorui1 · 日期：2026-06-03

## 1. 接口总览

| 能力 | JSF 接口 | JSF 方法 | Color 网关接口 | Color 方法 |
|---|---|---|---|---|
| 按 vendorId 批量查卡余额 | `com.jd.trade.card.export.integrate.service.MyVirtualCardService` | `queryCardBalanceByVendor` | `com.jd.trade.card.export.integrate.color.MyVirtualCardApiService` | `queryCardBalanceByVendorAPI` |
| 按 vendorId 批量查充值活动+档位 | `com.jd.trade.card.export.integrate.service.MyVirtualCardService` | `queryRechargeInfoByVendor` | `com.jd.trade.card.export.integrate.color.MyVirtualCardApiService` | `queryRechargeInfoByVendorAPI` |

JSF 与 Color 共用同一 Service/Strategy 实现：
- Service：`QueryCardBalanceByVendorService` / `QueryRechargeInfoByVendorService`（`virtual-card-sdk-service`）
- Strategy bean：`giftCard_queryCardBalanceByVendorStrategy` / `giftCard_queryRechargeInfoByVendorStrategy`
- 方法常量：`MethodConstants.API_METHOD_QUERY_CARD_BALANCE_BY_VENDOR` = `"queryCardBalanceByVendorStrategy"`；`API_METHOD_QUERY_RECHARGE_INFO_BY_VENDOR` = `"queryRechargeInfoByVendorStrategy"`

---

## 2. queryCardBalanceByVendor — 按 vendorId 批量查卡余额

### 2.1 JSF 方法

```java
Result<List<PropertyVO>> queryCardBalanceByVendor(VendorCardBalanceQueryParam param);
```

- 入参：`VendorCardBalanceQueryParam`
- 出参：`Result<List<PropertyVO>>`，按 vendorId 分组的余额信息
  - 顶层每条 `PropertyVO` 对应一个 `vendorId`（聚合维度）
  - `PropertyVO.propertyVoGroupList` 为 `memberId` 维度子卡列表（多类卡聚合结构）

### 2.2 Color 方法

```java
Result<List<PropertyVO>> queryCardBalanceByVendorAPI(Map<String, Object> params);
```

- 入参 `Map<String, Object>`：
  - `body`：`VendorCardBalanceQueryParam` 的 JSON 字符串
  - 其余 key 走 `BusinessEnvVO`（`pin` / `clientType` / `clientVersion` / `IP` 等），网关侧会调 `getBusinessEnvVO(params)` 注入到 `param.businessEnvVO`，并用 `env.pin` 覆盖 `param.pin`（若存在）
- 实现逻辑（`MyVirtualCardApiServiceImpl#queryCardBalanceByVendorAPI`）：
  1. `params == null || params.get("body") == null` → 返回 `INVALID + "params/body不能为空"`
  2. `JSONObject.parseObject(body, VendorCardBalanceQueryParam.class)` 反序列化
  3. 注入 `BusinessEnvVO` 与 `pin`
  4. 委托同名 Service `queryCardBalanceByVendorService.execute(param)`
  5. 异常兜底：`SYSTEM_EXCEPTION`

### 2.3 入参 — `VendorCardBalanceQueryParam`

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `pin` | `String` | 是 | 用户 pin |
| `vendorIdList` | `List<String>` | 是 | 商家 ID 列表，支持批量 |
| `subType` | `String` | 是 | 卡子类型（限定同卡类型批量查询）。常用值：`1082`=时尚卡，`1081`=超市卡，`1084`=外卖饭卡 |
| `businessEnvVO` | `BusinessEnvVO` | 否 | 业务环境信息（Color 网关自动注入） |
| `uniformBizInfo` | `UniformBizInfo` | 否 | 国际化业务信息 |
| `extMap` | `Map<String,String>` | 否 | 扩展属性 |

参数校验（`QueryCardBalanceByVendorService#checkParam`）：
- `param != null`
- `pin` 非空
- `vendorIdList` 非空
- `subType` 非空

### 2.4 出参 — `Result<List<PropertyVO>>`

`Result` 通用字段：`code` / `msg` / `data` / `finish` / `uniformBizInfo`

`PropertyVO` 关键字段（顶层为 vendorId 聚合）：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | `String` | 卡号 |
| `key` | `String` | 卡密 |
| `pin` | `String` | 用户 pin |
| `memberId` | `String` | 礼品卡唯一标识（用以查店铺列表） |
| `vendorId` | `String` | 商户 ID（聚合维度） |
| `typeId` / `typeName` | `Integer` / `String` | 资产类型 |
| `subTypeId` / `subTypeName` | `String` / `String` | 资产子类型 |
| `balance` | `BigDecimal` | 总余额（本金+赠金） |
| `subBalance` | `BigDecimal` | 赠金余额 |
| `subPropertyDetailVOList` | `List<SubPropertyDetailVO>` | 账户余额明细 |
| `subPropertyGroupByExpireDateVoList` | `List<SubPropertyGroupByExpireDateVo>` | 按到期日期分组的子资产 |
| `logoUrl` / `brandPicUrl` | `String` | 品牌 logo |
| `cardBrandId` | `Long` | 卡品牌 ID |
| `balanceComponentVoList` | `List<BalanceComponentVo>` | 余额组成（含转赠次数） |
| `propertyVoGroupList` | `List<PropertyVO>` | **memberId 维度子卡列表**（多类卡聚合） |

### 2.5 错误码

| code | text | 触发场景 |
|---|---|---|
| `INVALID` | `params/body不能为空` | Color 入参缺失 |
| `SYSTEM_DEGRADATION` | 系统降级 | 策略 `giftCard_queryCardBalanceByVendorStrategy` 不可用 |
| `FAIL` | 策略 errMsg | 策略执行失败 |
| `SYSTEM_EXCEPTION` | 系统异常 | 未捕获异常兜底 |

---

## 3. queryRechargeInfoByVendor — 按 vendorId 批量查充值活动+档位

### 3.1 JSF 方法

```java
Result<List<RechargeInfoVo>> queryRechargeInfoByVendor(RechargeInfoGroupQueryParam param);
```

- 入参：`RechargeInfoGroupQueryParam`，`rechargeInfoQueryParamList` 每项的 `vendorId` 表示一个商家
- 出参：`Result<List<RechargeInfoVo>>` — 充值活动+档位信息列表

### 3.2 Color 方法

```java
Result<List<RechargeInfoVo>> queryRechargeInfoByVendorAPI(Map<String, Object> params);
```

- 入参 `Map<String, Object>`：
  - `body`：`RechargeInfoGroupQueryParam` 的 JSON 字符串
  - 其余 key 走 `BusinessEnvVO`（同上）
- 实现逻辑（`MyVirtualCardApiServiceImpl#queryRechargeInfoByVendorAPI`）：
  1. `params == null || params.get("body") == null` → `INVALID`
  2. 调用 `buildRechargeInfoGroupQueryParamFromColor(params)` 反序列化并组装入参（与 `queryVirtualCardRechargeInfo` 共用同一构造方法）
  3. 委托 `queryRechargeInfoByVendorService.execute(param)`
  4. 异常兜底：`SYSTEM_EXCEPTION`

### 3.3 入参 — `RechargeInfoGroupQueryParam`

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `pin` | `String` | 是 | 用户 pin |
| `rechargeInfoQueryParamList` | `List<RechargeInfoQueryParam>` | 是 | 充值查询条目列表（每项一个商家） |
| `businessEnvVO` | `BusinessEnvVO` | 否 | 业务环境信息 |
| `uniformBizInfo` | `UniformBizInfo` | 否 | 国际化业务信息 |
| `extMap` | `Map<String,String>` | 否 | 扩展开关：`recommend`=true→推荐模式；`needRechargeUrl`=true→拼充值链接；`channel`=渠道参数 |
| `rechargeInfoSpiltAndSortParam` | `RechargeInfoSpiltAndSortParam` | 否 | 排序/拆分参数 |
| `userInfoVO` | `UserInfoVO` | 否 | 用户信息 |
| `riskInfoVo` | `RiskInfoVo` | 否 | 风险信息 |

`RechargeInfoQueryParam`（list 元素）字段：

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `type` | `String` | 否 | 资产类型：`3`=购物卡，`4`=外卖月卡权益 |
| `subType` | `String` | 否 | 子资产类型编码：`3`=E卡 / `1081`=超市卡 / `1082`=时尚卡 / `1084`=外卖卡 / `1085`=健康卡 / `1086`=家装卡 / `1087`=图书卡 / `1088`=健康品牌卡 / `1089`=品牌饭卡 / `PZJ`=膨胀金 / `CZJ`=储值金 / `GWK`=购物卡 |
| `eid` | `String` | 否 | 实体 ID |
| `activityId` | `String` | 否 | 活动 ID |
| `activityType` | `String` | 否 | 活动类型 |
| `memberId` | `String` | 否 | 卡品牌 ID（时尚卡时必传） |
| `vendorId` | `String` | 是* | 商家 ID（外卖品牌卡按商家维度查询时必传） |
| `extMap` | `Map<String,String>` | 否 | 扩展：`rechargeInfoQueryOpenCardInfo=true` 查开卡信息；`queryCreditMealBrand=true` 查信用饭卡档位；`targetRechargeAmount=金额` + `queryAlgorithmRechargeInfo=true` 用激励算法计算赠金 |

参数校验（`QueryRechargeInfoByVendorService#checkParam`）：
- `param != null`
- `pin` 非空
- `rechargeInfoQueryParamList` 非空

### 3.4 出参 — `Result<List<RechargeInfoVo>>`

`RechargeInfoVo` 关键字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `type` / `subType` | `String` / `String` | 资产类型/子类型 |
| `activityId` | `String` | 充值活动唯一标识 |
| `activityName` | `String` | 活动名称 |
| `activityTip` | `String` | 利益文案 |
| `activityStartTime` / `activityEndTime` | `Long` / `Long` | 活动起止时间 |
| `rechargeBizScene` | `String` | 业务场景：`1`=日常活动 / `2`=权益月卡会员 / `3`=兜底活动 |
| `rechargePriceInfos` | `List<RechargePriceInfo>` | 充值档位列表 |
| `memberId` / `memberName` | `String` / `String` | 卡品牌 ID / 名称 |
| `vendorId` | `String` | 商家 ID |
| `hbStartTime` / `hbEndTime` | `Long` / `Long` | 红包使用起止时间 |
| `hongBaoExpireDay` | `Integer` | 红包相对过期天数 |
| `userRightsInfo` | `UserRightsInfo` | 用户权益信息（月卡） |
| `giftCardDirectUseCheckResultVo` | `GiftCardDirectUseCheckResultVo` | 礼品卡即买即用校验 |
| `deductId` | `String` | 预占 ID |
| `pageUrl` | `String` | 活动规则 URL（外卖送券） |
| `supportCreditRecharge` | `Boolean` | 是否支持信用充值 |
| `supportMonthlyCard` | `Boolean` | 是否支持月卡充值 |
| `relatedGroupCardInfos` | `List<RelatedGroupCardInfo>` | 聚合卡模式下的子卡信息 |
| `selectResult` | `VirtualCardSelectResult` | 虚拟卡勾选结果 |
| `extMap` | `Map<String,String>` | 透传字段：`actType` / `position` / `cardType` / `openCardData` / `riskMark` / `refundGiveInfo` |

### 3.5 错误码

| code | text | 触发场景 |
|---|---|---|
| `INVALID` | `params/body不能为空` | Color 入参缺失 |
| `SYSTEM_DEGRADATION` | 系统降级 | 策略 `giftCard_queryRechargeInfoByVendorStrategy` 不可用 |
| `FAIL` | 策略 errMsg | 策略执行失败 |
| `SYSTEM_EXCEPTION` | 系统异常 | 未捕获异常兜底 |

---

## 4. 调用示例

### 4.1 JSF 调用 — queryCardBalanceByVendor

```java
VendorCardBalanceQueryParam param = new VendorCardBalanceQueryParam();
param.setPin("jd_user_001");
param.setVendorIdList(Arrays.asList("100001", "100002"));
param.setSubType("1082");

Result<List<PropertyVO>> result = myVirtualCardService.queryCardBalanceByVendor(param);
```

### 4.2 Color 调用 — queryCardBalanceByVendorAPI

```java
Map<String, Object> params = new HashMap<>();
VendorCardBalanceQueryParam body = new VendorCardBalanceQueryParam();
body.setPin("jd_user_001");
body.setVendorIdList(Arrays.asList("100001", "100002"));
body.setSubType("1082");
params.put("body", JSONObject.toJSONString(body));
params.put("pin", "jd_user_001");

Result<List<PropertyVO>> result = myVirtualCardApiService.queryCardBalanceByVendorAPI(params);
```

### 4.3 JSF 调用 — queryRechargeInfoByVendor

```java
RechargeInfoGroupQueryParam param = new RechargeInfoGroupQueryParam();
param.setPin("jd_user_001");

RechargeInfoQueryParam item1 = new RechargeInfoQueryParam();
item1.setSubType("1084");
item1.setVendorId("100001");

RechargeInfoQueryParam item2 = new RechargeInfoQueryParam();
item2.setSubType("1084");
item2.setVendorId("100002");

param.setRechargeInfoQueryParamList(Arrays.asList(item1, item2));

Map<String, String> ext = new HashMap<>();
ext.put("recommend", "true");
ext.put("needRechargeUrl", "true");
param.setExtMap(ext);

Result<List<RechargeInfoVo>> result = myVirtualCardService.queryRechargeInfoByVendor(param);
```

### 4.4 Color 调用 — queryRechargeInfoByVendorAPI

```java
Map<String, Object> params = new HashMap<>();
params.put("body", JSONObject.toJSONString(rechargeInfoGroupQueryParam));
params.put("pin", "jd_user_001");

Result<List<RechargeInfoVo>> result = myVirtualCardApiService.queryRechargeInfoByVendorAPI(params);
```
