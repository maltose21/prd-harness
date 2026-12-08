# gap 判定证据链 v1（PRD-2026-036）

> 本文件是 `sep-extract-pipeline` Step 4.5 要求的**原始证据落点**，允许含类名 / 文件路径 / 行号（PRD 正文禁止，过程文件豁免）。
> 取证方式：独立 Explore subagent + codegraph + `~/jd-repos` 本地代码仓实时查证。
> 取证时间 2026-11-25。

## 基线 commit（三仓 master == origin/release，同 commit）

| 仓库 | 分支 | commit | 日期 |
|---|---|---|---|
| `fin-point-mall` | master = origin/release | `d0e737787f8c1833053946e21ae08db188eb62f2` | 2026-10-14 |
| `jd-sep` | master = origin/release | `4841d4baa1f0f922e9c6794b989af4e13a5d395f` | 2026-10-28 |
| `jifen-soa` | master = origin/release | `ef99c2f3a76ef4c2eb43a854ed34cba9a266b3fa` | 2026-09-08 |

> `jifen-soa` 全仓无兑换资格 / 寄件 / EXPRESS 相关实现，它只是京豆账户门面，与本需求的查询类需求点无关。

---

## 一、取证结论总表（档位判定）

| # | 需求点 | 档位 | 跨团队依赖 |
|---|---|---|---|
| G1a | 单商品兑换资格查询（活动时间 / 库存 / 上限 / 积分） | **复用现有** | 无 |
| G1b | 不可兑原因第 4 种「命中名单」 | **配置/字段级可解** | 无 |
| G2a | 查「用户 + 业务商品 是否兑换成功过」 | **配置/字段级可解**（有命名不直觉的现成替代） | 无 |
| G2b | 查「兑到的寄件权益是否在有效期内 / 是否已使用」 | **配置/字段级可解 + 跨团队** | ✅ 读快递侧 |
| G3a | 「30 天有效」 | **已实现（硬编码常量）**；要可配＝改代码发版 | 有效期由本方传入，快递侧执行 |
| G3b | 「未使用到期自动退回」 | **已实现（MQ 驱动）** | ✅ 到期判定与消息产出在快递侧 |
| G4 | 「免首重」的代码表示 | **纯数据配置（零代码）** | ✅ 语义归属快递侧 |

**没有任何一项判为「要改底层」。** 这推翻了 v2 稿把多项列为「待确认 / 未知」的处理。

---

## 二、G1 兑换资格查询 —— 复用现有，接口在老架构

### 2.1 现成的对外预校验接口（无副作用）

`jd-sep/jd-sep-api/src/main/java/com/jd/sep/api/SepService.java:242-250`

```java
/**
 * 提交兑换前校验
 * <p>在真正提交兑换前做的一次"预校验"，检查积分、库存、兑换限制、地址等条件是否满足。</p>
 * <p>与 {@link #exchangeWare} 不同，此接口不产生副作用（不扣积分、不锁库存）。</p>
 */
ApiResult<ExchangeWareValidateResult> exchangeWareValidate(Protocol protocol, ExchangeWareValidateParam param);
```

实现链：`jd-sep-web-soa/.../SepServiceImpl.java:323-324` → `.../handler/api/ExchangeWareValidateHandler.java`

另有两个限购查询：`SepService.java:126 queryExchangeLimit`、`:136 batchQueryExchangeLimit`（批量，列表页用）。

> **关键**：`fin-point-mall`（新架构）**没有**对外预校验接口。其 16 节点校验链（`ExchangeOrderCheckChainFactory.java:32-80`，含 `USER_CHECK` 人群包/黑名单、`RIGHTS_PRE_CHECK`）**只在 submit 内部跑，未对外暴露**。
> → 本需求的资格查询要复用的是**老架构 jd-sep 的能力**，不是新架构。这一条直接修正了 v2 稿按新链路描述的倾向。

### 2.2 入参：活动ID + 业务商品ID(SKU) + 类型码，不是活动商品ID

`jd-sep-api/.../param/ExchangeWareValidateParam.java:13-56`

```java
private Long activityId;           // 活动ID
private String wareBusinessId;     // 商品业务id，如skuId、优惠券批次等
private Integer exchangeWareType;  // 兑换商品类型 ← 传 24
private Integer quantity;
private Integer exchangeScore;     // 商品兑换积分（调用方必传，服务端不反查）
private String userPin;
```

必填校验（`ExchangeWareValidateHandler.checkParam`）：`activityId, exchangeWareType, exchangeScore, wareBusinessId, quantity, userPin` 全部非空。

> **产品必须知道的契约坑**：`exchangeScore`（本次兑换所需积分）**要调用方自己传，服务端不反查**。意味着快递侧调资格查询前，必须先拿到该商品的积分价 → 决定了调用顺序：**先查积分价，再查资格**，不能反过来。
> 对比 `queryExchangeLimit` 入参更宽（`QueryExchangeLimitParam.java` 同时支持 `activityId` / `activityWareId` / `wareBusinessId`，`skuId` 已 `@Deprecated`）。

### 2.3 校验维度（`ExchangeWareValidateHandler.java:87-158`）

| 步 | 维度 | 覆盖 |
|---|---|---|
| 1 | 活动存在 + 活动状态 `ActivityStatusEnum.NORMAL` | ✅（抛异常，非 result） |
| 2-4 | 区域限制（家政验资 / PLUS 白名单）、ERP 区域库存 | ⚠️ **仅 `exchangeWareType == SKU(1)` 才跑** |
| 5 | 活动时间（未开始 / 已结束） | ✅ |
| 6 | 活动商品存在 + `WareStatusEnum.UPPER` 上架 | ✅ |
| 7 | 库存 `stock - alreadyExchangeQty < quantity` | ✅ |
| 8 | 兑换次数上限（JIMDB `scard(limitCacheKey)`） | ✅ |
| 9 | 积分余额（`supplierHolder.getUserScore`） | ✅ |
| 10 | 每日兑换上限 | ✅ |
| 11 | 车牌号验资（DUCC 白名单 SKU） | ✅ |
| — | **人群包 / 黑白名单** | ❌ **未校验** |

### 2.4 返回：带原因码，不是裸布尔

`jd-sep-api/.../result/ExchangeWareValidateResult.java:8-18`

```java
private boolean canExchange;      // 是否可兑换
private Integer validateErrCode;  // 错误编码
private String validateErrMsg;    // 错误描述
```

### 2.5 四种不可兑原因：3 种现成可区分，第 4 种缺

`jd-sep-api/.../common/enums/SepApiResponseEnum.java`

```java
27:  ERROR_CODE_NO_ACTIVITY_WARE_EXISTS(1011, "没有对应活动商品")
87:  ERROR_CODE_EXCHANGE_RESTRICTION_CHECK_FAIL(1062, "人群包限制兑换")
95:  ERROR_CODE_ACTIVITY_DO_NOT_START(3001, "活动还未开始")
96:  ERROR_CODE_ACTIVITY_HAS_ENDED(3002, "活动已结束")
97:  ERROR_CODE_STOCK_NOT_ENOUGH(3003, "库存不足")
98:  ERROR_CODE_SCORE_NOT_ENOUGH(3004, "积分不足")
99:  ERROR_CODE_VAL_BEYOND_LIMIT_COUNT(3005, "超过兑换次数限制")
100: ERROR_CODE_ACTIVITY_WARE_OFF_SHELF(3006, "活动商品已下架")
102: ERROR_CODE_VAL_BEYOND_ACTIVITY_WARE_LIMIT_COUNT_DAY(3008, "超过活动商品每天兑换次数限制")
```

- 活动未开始 → 3001（已结束 3002）✅
- 无库存 → 3003 ✅
- 已达上限 → 3005（累计）/ 3008（每日）✅
- **命中名单 → ❌ 查不到**：码 `1062` 存在但 `ExchangeWareValidateHandler` 不引用；人群包校验只在 `fin-point-mall` 的 submit 链内（`UserCheckHandler.java:143-175` → `pinGroupCheckGateWay.checkPinGroup`）；且该 handler 唯一的名单分支（PLUS 白名单 3058）被 `exchangeWareType == SKU(1)` 挡住，**类型 24 直接跳过**。

### 2.6 深查确认（证明不是「没查全就下结论」）

- `jd-sep-shop-api/.../SepShopExchangeUserScopeService.java:37-48` 确有两个对外资格查询 `queryActivityWareQualificationInfo` / `queryExchangeUserScope`，但入参是 `businessType + activityId + **activityWareId**`（不接受 SKU），返回只有 `qualificationStock` / `alreadyOccupyQty`（资格库存/已占用数），**不回答「这个 pin 是否命中名单」**。
- `fin-point-mall` 限制类型枚举已穷举，仅两项且第二项未生效：`ExchangeRestrictionTypeEnum.java:3-9`「人群包限制、黑白名单限制（**本期仅人群包限制生效**）」。

### 2.7 G1b 的回归面风险（需架构拍板）

放开 `exchangeWareType == SKU(1)` 门槛会同时影响其它 6 个接口类权益（类型 25/26/27/28/29/30，都是 `se_ware_custom`），需评估回归面。

---

## 三、G2 已兑换状态查询

### 3.1 G2a 查「是否兑换成功过」——有命名不直觉的现成替代，但有硬坑

现成替代：`queryExchangeLimit` 入参正好 `userPin + activityId + exchangeWareType + wareBusinessId`，返回

`jd-sep-api/.../result/QueryExchangeLimitResult.java:36-50`
```java
private Integer currentExchangeCount;  // 已兑换次数
private Integer maxExchangeCount;      // 最大兑换次数
```
`currentExchangeCount > 0` 即「兑换过」。

**硬坑**：`jd-sep-web-soa/.../QueryExchangeLimitHandler.java:69-74,107-117`
```java
result.setCurrentExchangeCount(0);
result.setMaxExchangeCount(-1);
...
// 无限制或门店限制
if ((!isNeedLimit || isCounterLimit) && !needActivityLimit) {
    return result;   // ← 直接返回默认 0 / -1
}
```
→ **该活动商品未配置限购时 `currentExchangeCount` 恒为 0，不能当「已兑换过」用**。只有配了限购才可信（免首重业务上一定要配 4 次上限，所以本场景可用）。另：计数来源是 JIMDB `scard(limitCacheKey)` 缓存，不是兑换单表。

**兑换记录查询接口均不支持按商品过滤**：
- `jd-sep` `SepService.queryExchangeList` / `queryExchangeListByBusinessGroup`
- `fin-point-mall` `ExchangeOrderQueryApi.java:20-28`（仅 list / detail / payUrl）
- `QueryExchangeOrderListApiParam.java:14-65` 只有 `userPin/userType/status/statusList/exchangeWareType/exchangeWareTypeList/exchangeFrom/exchangeTo/businessGroup/businessType/page/pageSize`，**无 `wareBusinessId` / `skuId`**
- 底表**有**字段可支撑：`FinExchangeOrderMapper.xml:10,29` 映射 `sku_id`、`ware_id`，`whereConditions` 在 528 行；ES 索引 `fin_mall_all_new_index` 也含 `skuId`/`wareId` → **字段级可解**

### 3.2 G2b 权益「有效期内 / 已使用」——状态在快递侧，但接口现成、DTO 已建好

积分商城侧**没有**任何权益状态查询能力。`fin-point-mall/.../rights/handler/RightsHandler.java:16-66` 是权益抽象的**完整方法清单**：
`sendRights / cancelRights / compensateRights / compensate / getWareType / checkCanCancelRights / postCode / preVerify` —— **无任何查询方法**。

`fin-point-mall/.../infra/rights/express/gateway/JdExpressGateway.java:6-12` 同样只有两个方法：
```java
public interface JdExpressGateway {
    GatewayResult<String> sendUserRights(ReceiveJeRightParam param);
    GatewayResult<Boolean> cancelUserRights(String userPin, String exchangeId);
}
```

**决定性证据**：快递侧外部 JSF 接口真实方法集（反编译已引入的 jar `~/.m2/repository/com/jd/jdwl/marketing-member-api-open/UAT-1.0.1-SNAPSHOT`）：

```
public interface com.jd.jdwl.marketing.member.point.api.PlusUserRightsApi {
  CallResult<SendUserRightsRes> sendUserRights(SendUserRightsReq);     ← 已接
  CallResult<Void> cancelUserRights(CancelUserRightsReq);              ← 已接
  CallResult<List<UserRightsRes>> getUserRights(GetUserRightsReq);     ← 未接 ★
  CallResult<Void> preUseRight(OperateRightsReq);                      ← 未接
  CallResult<Void> doUseRight(OperateRightsReq);                       ← 未接
  CallResult<Void> restoreRight(OperateRightsReq);                     ← 未接
  CallResult<Void> modifyUserRights(ModifyUserRightsReq);              ← 未接
  CallResult<RightsLogGroupRes> queryUserRightsLog(RightsLogGroupReq); ← 未接
}
```

`getUserRights` 入参 `GetUserRightsReq{userPin, rightId, rightStatusSet, businessSerialNo}`，返回 `UserRightsRes{rightId, rightName, businessSerialNo, rightBeginTime, rightEndTime, rightUseTime, rightCancelTime, rightUpdateTime, rightsUseScopeDesc, rightStatus, discountAmount, businessNo}` —— **正好是产品要的「有效期内 / 是否已使用」**（`rightEndTime` + `rightUseTime` + `rightStatus`）。

而 `jd-sep` **已经把这对 DTO 建好了并 import 进接口，却没声明方法**（死 import）：

`jd-sep/jd-sep-paas-core/jd-sep-core-infras/.../third/JDExpressService.java:1-21`
```java
import com.jd.sep.domain.third.jdSend.GetJeRightsReqParam;   // ← 死 import
import com.jd.sep.domain.third.jdSend.GetJeRightsResult;     // ← 死 import
...
public interface JDExpressService {
    ApiResult<ReceiveJeRightResult> exchangeUserRight(ReceiveJeRightParam param);
    // 没有 getJeRights 方法
}
```
`jd-sep/jd-sep-domain/.../third/jdSend/GetJeRightsResult.java:13-24` 字段与 `UserRightsRes` 一一对应。

> 结论：「已兑换但未使用」当前查不到，但**不是「要改底层」**——快递侧接口现成、DTO 在 `jd-sep` 已建好，缺的是一层 gateway + 对外方法。属**跨团队依赖（读快递侧）**。
> **这一条推翻了 v2 稿 Q13「状态由谁持有未知」的处理**：答案明确，且工作量很小。

---

## 四、G3 权益有效期与自动退回 —— 都真实存在

### 4.1 类型码确认（两仓一致）

`jd-sep/jd-sep-domain/.../ExchangeWareTypeEnum.java:55` 与 `fin-point-mall/fin-pointmall-common/.../ExchangeWareTypeEnum.java:53`
```java
EXPRESS(24, "EXPRESS", "京东寄件", null, 1, "se_ware_custom", "custom", 0,
        CanCancelEnum.CANNOT_CANCEL_ONLY_SUCCESS.getCode()),
```

### 4.2 发放权益调用的外部系统

`com.jd.jdwl.marketing.member.point.api.PlusUserRightsApi.sendUserRights`（`jdwl` = 京东物流），JSF hessian。两处调用：
- 新架构 `fin-point-mall/.../JdExpressGatewayImpl.java:48,64`
- 老架构 `jd-sep/.../JdExpressServiceImpl.java:48,80`

JSF consumer：`fin-point-mall/fin-pointmall-main/src/main/resources/spring-config-jsf-consumer.xml:217-221`，alias/timeout 在 `profile/jsf.properties:119-120`（`jdSend.user.plusUserRightsApi.alias=jdtest`，timeout 5000）。
仓内文档：`fin-point-mall/docs/04-跨系统交互说明.md:88`。

### 4.3 「30 天有效」—— 代码里确有，但是硬编码常量，不在配置

`fin-point-mall/.../rights/handler/impl/JdExpressHandlerImpl.java:35,53-58`
```java
public static final Integer RIGHT_EFFECTIVE_DAYS = 30;
...
receiveJeRightParam.setRelativeValidityDays(RIGHT_EFFECTIVE_DAYS);
```
老架构同样硬编码：`jd-sep/.../JdExpressServiceImpl.java:44`（用于 `syncExchangeWare` 第 181 行）。
字段语义：`ReceiveJeRightParam.java:22-26` `relativeValidityDays`「相对有效天数」。

**不在 DUCC**：`DuccConfiguration.java` 全部 express 相关键只有三个，**无有效期配置**：
```
638: compensate.express.order.max.retry.count        = 3
827: degrade.express.check.risk                      = false
893: express.support.exchange.risk.businessGroup.list = [7007]
```
→ 「30 天」要改＝改代码发版；按商品差异化更不可能（常量是全局的）。

### 4.4 「未使用到期自动退回」—— 机制真实存在，MQ 驱动，时钟在快递侧

链路：快递侧发「权益过期」MQ → 积分商城消费 → 调自家取消接口**只退积分**。

1. MQ 实体 `fin-point-mall/.../listener/domain/RightExpireMqEntity.java:11-30`：`userPin / exchangeId / wareBusinessId / modified`，与快递侧 jar 中 `RightsExpiredNoticeDto` **字段逐一对应** → 证实消息由快递侧产出
2. Topic：`docs/04-跨系统交互说明.md:132` `order.right.expire.topic=sep_right_expire_test`，`jmq4.mall`
3. 监听 `RightExpireListener.java:56-67`
4. 处理 `OrderRightExpireGatewayImpl.java:67-79`
```java
cancelExchangeParam.setAllowErpCancel(true);
// 权益侧已过期，无需再次申请作废权益，仅退积分、库存、兑换限制次数
cancelExchangeParam.setRollbackType(RollBackTypeEnum.ONLY_ROLLBACK_BEANS.getCode());
exchangeOrderDomainService.cancelExchange(cancelExchangeParam);
```

**★ 生效前提（4 道门，同文件 `:46-63`）——产品必须知道**：
1. 兑换单存在
2. 状态 ≠ `HAS_CANCEL`
3. `oldExchangeId.length() == Constants.ORDER_LENGTH`（新订单才处理）
4. **`shopId ∈ duccGateway.getErpOrderMqMigratePlusShopIdList()`（PLUS 店铺 DUCC 白名单），否则直接 return**

> **这是本次取证发现的最高风险点**：快递寄件场域若走新的 shopId 且未加入该 DUCC 白名单，「到期自动退积分」会**静默失效**——用户积分被扣、权益过期、积分不退回，属资损 + 客诉级。必须在 PRD 落为风险项与验收项。

### 4.5 取消 / 退回条件

- 枚举级：`CanCancelEnum.CANNOT_CANCEL_ONLY_SUCCESS(3, "只有兑换成功-可以取消")`，判定入口 `ExchangeWareTypeEnum.canCancelExchangeOnSuccess`（枚举第 358 行）
- C 端允许取消的类型白名单含 EXPRESS：`ExchangeOrderQueryDomainService.java:318-325`
```java
// 非伊藤业务组，寄件、爱康 问诊允许、京东支付券（科技券）c端取消
checkUserCanCancel = Objects.equals(ExchangeWareTypeEnum.EXPRESS.getCode(), exchangeWareType)
        || Objects.equals(ExchangeWareTypeEnum.HEALTH_CHECK.getCode(), exchangeWareType)
```
- handler 层不额外设限：`JdExpressHandlerImpl.java:113-116` `checkCanCancelRights` **恒返回 true**
- 「已使用不可退」由快递侧错误码兜底：`JdExpressGatewayImpl.java:120-126`
  `【1 成功】【2 参数异常】【-1 其他异常】【1001 请求太频繁】【1003 找不到权益发放记录】【1004 当前权益状态无法执行此操作】`，映射到 `ERROR_CODE_CANCEL_JDEXPRESS_RIGHT_INVALID` 等（`:42-45`）
- 兑换失败的 SAGA 补偿：`JdExpressHandlerImpl.java:69-101`，重试上限读 DUCC `compensate.express.order.max.retry.count`（默认 3）
- 提交前置校验仅风控：`JdExpressHandlerImpl.java:127-150`，受 `degrade.express.check.risk` 降级开关与 `express.support.exchange.risk.businessGroup.list=[7007]` 双重门控

---

## 五、G4「免首重」在代码里怎么表示 —— 代码里完全没有，只是一个 SKU 值

全仓检索（三仓，含非 java 文件）：

| 关键词 | 命中 |
|---|---|
| `免首重` | **0** |
| `首重` | **0** |
| `freeFirstWeight` / `firstWeight` / `free_first_weight` | **0** |
| `快递月卡` / `月卡` | **0** |
| `同城急送` / `急送` | 0（仅 `宅急送 ZJS` 物流公司名，`LogisticsEnum.java:128`，无关） |

真实表示方式：**`wareBusinessId`（一个 SKU 字符串）**，由积分商城原样转发给快递侧：
`JdExpressHandlerImpl.java:56` → `receiveJeRightParam.setSku(submitExchangeParam.getWareBusinessId())`
`JdExpressGatewayImpl.java:54` → `sendUserRightsReq.setSkuId(param.getSku())`

- **不是独立权益类型**：类型码只到 24（`EXPRESS`），枚举已穷举到 30（`PLUS_COUPON_PACKAGE`），无「免首重」专属码
- **不是活动**：活动只是承载它的 `activityId`
- **是一条自定义商品数据**：`EXPRESS(24,...)` 的 `tableName = "se_ware_custom"`、`viewName = "custom"`，运营在后台配
- **免首重 / 月卡 / 急送的区分完全在快递侧**：积分商城对三者无任何代码分支；快递侧按 `skuId` 决定权益含义，并在查询结果回传语义字段 `UserRightsRes.rightName` / `rightsUseScopeDesc` / `discountAmount`
- 「按 SKU 走 DUCC 名单」在本仓**有现成范式可抄**：车牌号验资白名单 `sepConfig.getCheckCarNoWarIdList()`（`ExchangeWareValidateHandler` 末尾 `checkUserCarNo`）

> 这解释了知识库「免首重」全库零命中：它不是代码概念，是数据配置。
> **推论（影响剩余可兑次数口径）**：既然积分商城对三个快递权益无分支、限购按 `activityId + wareBusinessId` 维度配置，则「按单个业务商品拆分已兑次数」在维度上是可行的——待第二份取证（限购计数 key 构造）确认。

---

## 六、「深查铁律」的实际收获（记录下来供后续复用）

逐项反问「有没有现成的、命名不直觉但能干这事的能力」，四次命中：

1. **G1 的答案藏在老架构** `jd-sep` 而非新架构 `fin-point-mall`，方法名 `exchangeWareValidate`（不含 `canExchange`/`check`，关键词搜不到，靠中文 javadoc「提交兑换前校验」命中）
2. **G2a 的答案藏在 `queryExchangeLimit`**（名字是「限购查询」，实际返回已兑换次数）
3. **G2b 的答案藏在已引入 jar 的未调用方法** `getUserRights` + `jd-sep` 的死 import DTO——只看 `.java` 源码会误判为「快递侧没这个接口，要跨团队新建」
4. **G4 的「查不到」本身就是答案**：不存在即说明是数据配置而非代码概念

> 若按 v2 稿那样不取证，这四条会分别被误判为「新增能力 / 查不到 / 跨团队新建 / 未知」，直接导致 PRD 的改动点与工作量判断全错。

---

## 七、取证暴露的两处需拍板风险

| # | 风险 | 落点 |
|---|---|---|
| R1 | 放开 `exchangeWareType == SKU` 门槛以支持类型 24 走名单校验，会同时影响其它 6 个接口类权益（25/26/27/28/29/30 都是 `se_ware_custom`），需评估回归面 | 🏗️ 架构决策 + PRD 风险项 |
| R2 | 「到期自动退回」只对 `getErpOrderMqMigratePlusShopIdList()` 内的 shopId 生效。快递寄件页若走新 shopId 未加白，自动退积分**静默失效**（扣了积分、权益过期、不退回） | [研发] + PRD 风险项 + 验收项 |
