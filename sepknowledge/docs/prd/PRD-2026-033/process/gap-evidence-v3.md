# PRD-2026-033 gap 判定证据链 v3（origin/release 代码实测）

> 本版**实测两仓 `origin/release`**，推翻 v1/v2 基于知识库摘要的三处判定。v1/v2 保留不删（留痕），以本版为准。
> 实测时间：2026-11-23。仓库：`~/jd-repos/fin-point-mall`（`origin/release`）、`~/jd-repos/jd-sep`。
> raw 技术标识只落本文件。

## 一、判定档位（以实测为准，覆盖 v1/v2）

| 需求点 | v1/v2 判定 | **v3 实测判定** | 依据 |
|---|---|---|---|
| 地址"是否常用"判定 | 复用 | **复用需两个前提成立，否则要改** | E30、E31 |
| 服务覆盖未开通拦截 | 配置（v2 误判） | **要改**（现状无可用能力） | E32 |
| 异常放行口径 | 自决 fail-closed | **现状是 fail-open，且早返回与家政共用；改为 fail-closed 必须加洗衣独立分支，否则越界改到家政** | E33 |
| 只约束地址维度（不带入近期未消费） | 显式不做即可 | **原样复用做不到**：外部一次裁定返回两类拦截，本方入参无业务维度 | E34、E35 |
| 生效清单粒度 | 商品清单（成立） | **成立，但 key 是"店铺_业务商品"，不含是否加价购** | E36 |
| 降级开关 | 新增独立开关 | **现状开关是家政洗衣共用维度，需确认能否按业务拆分** | E33、E36 |

> 结论变化：**不再是"全部复用/配置、无需 /design"**。本需求存在真实代码改造（洗衣独立分支、服务覆盖判定、独立降级开关、改地址入口），建议按"要改底层"对待，是否补 `/design` 由 PM 定。

## 二、实测证据

### E30 区域校验环节的真实结构（三段独立逻辑）
文件：`fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/checkhandler/submit/impl/AreaCheckHandler.java`（`origin/release`），注解 `@CheckStep(StepType.AREA_CHECK)`

按执行顺序，该环节内含三段互不相同的逻辑：

1. **ERP 单黑名单省份校验**
```java
boolean isErpOrder = OrderTypeEnum.isErpOrder(context.getSubmitExchangeParam().getOrderType());
if (isErpOrder && !blackProvinceGateway.isDegradeErpBlackProvince()) {
    Integer provinceId = ...getProvinceId();
    if (blackProvinceGateway.isErpOrderBlackProvinceIdList(provinceId)) {
        context.setError(ResultCodeEnum.ERROR_CODE_ERP_ORDER_PROVINCE_BLOCKED);
        return false;
    }
}
```

2. **ERP 单区域限购校验**（P-8024/P-8025 专属文案所在处）
```java
if (isErpOrder && !duccGateway.isDegradeAreaLimitCheck()) {
    if (!checkAreaLimit(context)) { return false; }
} else {
    log.info("非ERP订单或【区域限购校验】降级开关已开启，跳过区域限购校验");
}
```

3. **家政保洁地址校验**（即"常用地址"校验的真身）
```java
boolean isExpressDelivery = Objects.equals(...getDeliveryMode(), DeliveryModeEnum.EXPRESS_DELIVERY.getCode());
if (isExpressDelivery) { validAddressInconsistency(context.getSubmitExchangeParam()); }

// 家政保洁地址校验
// 1. 构建shopSku标识
String shopSkuKey = String.join("_", String.valueOf(...getShopId()), String.valueOf(...getWareBusinessId()));
// 2. 判断是否快递发货模式以及shopSku是否命中ducc配置
if (isExpressDelivery && !houseKeepingValidateGateway.isValidateAreaDegrade()
        && houseKeepingValidateGateway.isValidateAreaList(shopSkuKey)) { ... }
```

### E31 复用"是否常用地址"校验的两个硬前提
来自 E30 第 3 段的判定条件：
- **前提①配送方式 = 快递**（`DeliveryModeEnum.EXPRESS_DELIVERY`）。配送方式枚举共 4 值（快递/自提/系统发放/供应商履约，见 `DeliveryModeEnum`）；洗衣的实际配送方式在知识库**零记录**（见 gap-evidence-v2 E16）。若洗衣不是快递配送，该段代码根本不进入 → "复用"不成立。
- **前提②`shopSku` 命中 ducc 清单**（`isValidateAreaList(shopSkuKey)`，key = `shopId_wareBusinessId`）。
→ 故"复用现有校验"的正确表述是：**在上述两个前提成立时才可通过配置生效**；前提未坐实前不能写"纯配置即可"。

### E32 "服务覆盖未开通"在现状中无可用能力（推翻 v2 判定）
- v2 曾依据知识库摘要认为可复用"区域限购 + 特定 sku 专属文案 P-8025（当前地址尚未覆盖该服务）"。
- 实测：该能力位于 E30 **第 2 段**，入口条件是 `isErpOrder`。配置项 `limit.error.sku.list` 在 `fin-pointmall-infra-impl/.../ducc/DuccConfiguration.java:1003`（`@LafValue("limit.error.sku.list")`）。
- 洗衣 C 端兑换单属积分商城内部单（非 ERP 单）时，第 2 段整段跳过（代码有显式日志"非ERP订单…跳过区域限购校验"）→ **即使把洗衣 sku 配进 `limit.error.sku.list` 也不触发**。
- 第 3 段家政校验返回的两类拦截（见 E34）里**没有"服务未覆盖"语义**。
→ 结论：服务覆盖判定需洗衣侧提供判定能力（与 BRD"常用地址限制由洗衣提供"方向一致），本方新增拦截与提示，属**要改**，不是配置。

### E33 异常/空结果现状是放行，且早返回与家政共用
```java
PlusRiskInfoResultModelDTO<HouseKeepingValidateDTO> plusRiskInfoResultModelDTO
        = houseKeepingValidateGateway.houseKeepingAreaValidate(plusRiskInfoParamBO);
if (plusRiskInfoResultModelDTO == null || plusRiskInfoResultModelDTO.getData() == null) {
    log.warn("[家政验资]校验结果为空");
    return true;        // ← 空结果直接放行（fail-open）
}
```
- 另有整段降级开关 `houseKeepingValidateGateway.isValidateAreaDegrade()`（开启则整段跳过，家政洗衣同一维度）。
- 风险（反作弊视角）：把这个 `return true` 直接改成拦截，**家政会一起变 fail-closed**，越出"只做洗衣"的范围限定。故 fail-closed 必须实现为"仅命中洗衣清单的兑换走拦截分支"，且洗衣需独立降级开关，不得共用 `isValidateAreaDegrade`。

### E34 外部校验一次裁定、拦截类型仅两值
```java
public enum ExchangeAreaValidateEnum {
    JINGHAIROAD(1, "经海路校验"),
    PLUS_WHITE_LIST(2, "积分白名单校验");
}
```
对应分支：
```java
Integer checkUseType = plusRiskInfoResultModelDTO.getData().getCheckUseType();
if (... checkUseType.equals(ExchangeAreaValidateEnum.JINGHAIROAD.getCode())) {
    context.setError(ResultCodeEnum.ERROR_EXCHANGE_ADDRESS_UNUSUAL.getCode(), ...errMsg...); return false;
}
if (... checkUseType.equals(ExchangeAreaValidateEnum.PLUS_WHITE_LIST.getCode())) {
    context.setError(ResultCodeEnum.ERROR_NO_RECENT_REAL_ORDER.getCode(), ...errMsg...); return false;
}
```
- `ERROR_EXCHANGE_ADDRESS_UNUSUAL` = 地址非常用；`ERROR_NO_RECENT_REAL_ORDER` = 近期未消费实物商品。
- 文案支持 ducc map 按拦截类型覆盖：`isValidateAreaFailMsgMap(checkUseType)` / `getValidateAreaFailMsg(checkUseType)` → 印证"文案配置化下放"结论成立。
→ **原样复用即被动带入"近期未消费"拦截**，这是 BRD 未要求的维度，`scope-v1.json` 里"不做近期消费校验"的排除声明在该路线下**不可达**。

### E35 本方入参无业务维度
`PlusRiskInfoParamBO`（由 `builPlusRiskInfoParamBO(SubmitExchangeParam)` 构建）只携带用户账号与四级地址类信息，**不携带业务/商品维度**（无 businessType/skuId）。
对照：`jd-sep` 侧存在 `HouseKeepingValidateAreaDTO`（含 businessType/skuId），与新链路入参**不对称**。
→ 想"只跑地址维度、不跑近期消费"需要改入参或改外部契约，不是配置能解决。

### E36 配置项与清单粒度
`fin-pointmall-infra-impl/.../ducc/DuccConfiguration.java` 相关配置：`validateAreaList`（店铺_商品清单）、`validateAreaDegrade`（整段降级）、`validateAreaFailMsgMap`（按拦截类型分键的文案）、`limit.error.sku.list`（区域限购专属文案 sku 清单，仅 ERP 单链路有效）。
→ ①生效范围用"店铺_业务商品"清单是现状既有做法（N7 口径成立）；②清单 key **不含"是否加价购"**，故 BRD"加价购不限制"能否落地，取决于**免费兑换与加价购是否对应不同业务商品**——该前提须研发坐实。

### E37 常用地址相关服务
`fin-pointmall-domain/.../third/address/service/FrequentUsedAddressService`：`queryAddressByUserPinAndAddrCode(userPin, addrCode)` 用于快递配送时校验入参地址与库内地址一致性（`validAddressInconsistency`）。
`jd-sep` 侧亦存在 `FrequentUsedAddressService` 与"查用户常用地址列表"相关常量。
→ "常用地址列表"能力在老链路侧可能存在，是否可支撑"只给 5 个可选"的候选式方案，须研发核（与 PM 的"看接口是不是同一个"待办同一条线）。

## 三、与 PM 决定的衔接

PM 2026-11-23 对唯一产品问题的决定：**"留待办看接口是不是同一个"**。
对应要核的具体事项（写入 draft §6 首项，阻塞）：
1. 洗衣计划复用的地址校验接口，与家政现用的是否**同一个**？
2. 若同一个：必须一并处置 E31（快递配送前提）、E33（空结果放行 + 共用降级开关）、E34/E35（被动带入近期未消费拦截）三项副作用。
3. 若不同（洗衣侧另提供接口）：则服务覆盖判定与地址判定可一并由洗衣侧接口承载，本方按新增外部依赖对接，且可只取地址维度。
在此确认前，路线不定稿；draft 把两种情形的差异写明，不代 PM 选。

## 四、取证限制

| 限制 | 说明 |
|---|---|
| 未跑 codegraph 查全调用方 | 本次用 `git grep` + `git show` 直读 `origin/release` 源码；未做全仓调用链分析。洗衣是否还有其他下单入口（代兑/内部单）未穷举 → 列 [研发] |
| 老链路实现未逐行核 | 仅确认 `jd-sep` 侧存在同名服务与含业务维度的校验 DTO，未核其完整逻辑；"两条链路都需覆盖"的结论因此仍成立（不可只改新链路） |
| 洗衣商品四项属性仍零记录 | 商品类型/配送方式/是否需地址/可否取消，知识库与本次实测均未取得 → 仍列 [研发] 必答 |

---

## 五、补充实测：家政地址验资实际调用的下游接口（2026-11-25）

> 回答 PM 的核心问题"现在家政调的哪个接口"。全部来自 `~/jd-repos/fin-point-mall` `origin/release` 直读。

### E38 下游接口标识
- 调用点：`HouseKeepingValidateGatewayImpl.houseKeepingAreaValidate()`
  （`fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/area/gateway/HouseKeepingValidateGatewayImpl.java`）
- 下游：**`com.jd.hk.openservice.api.HkVoucherSkuOuterApiService#getPlusRiskInfo(PlusRiskInfoParam)`**
  - `com.jd.hk` = 京东家政（housekeeping）的对外开放服务包，**不是积分商城自有能力，也不是通用地址服务**
- 接入方式：JSF 消费者，注册于 `fin-pointmall-main/src/main/resources/spring-config-jsf-consumer.xml:34-39`
  ```xml
  <!-- 京东家政-地址验资接口 -->
  <jsf:consumer id="hkVoucherSkuOuterApiService"
                interface="com.jd.hk.openservice.api.HkVoucherSkuOuterApiService"
                protocol="jsf" alias="${hk.area.validate.jsf.alias}"
                timeout="${hk.area.validate.jsf.timeout}" retries="0" filter="jsfLogFilter">
      <jsf:parameter key="token" value="${hk.area.validate.jsf.token}" hide="true" />
  </jsf:consumer>
  ```
  - 配置项见 `fin-pointmall-main/src/main/resources/profile/jsf.properties:16-18`（仓内为测试环境值：alias=jdtest、timeout=5000、token=...）
  - **retries="0"**：不重试

### E39 入参（证实"无业务维度"）
`buildPlusRiskInfoParam()` 只塞 5 个字段：
```java
plusRiskInfoParam.setUserPin(...);
plusRiskInfoParam.setProvinceId(...);
plusRiskInfoParam.setCityId(...);
plusRiskInfoParam.setCountyId(...);
plusRiskInfoParam.setTownId(...);
```
→ 仅 **用户账号 + 省/市/区/镇四级地址 ID**。没有 businessType / skuId / 业务组等任何业务维度，**调用方无法告诉下游"我问的是洗衣还是家政"**。

### E40 返回与处置
- 返回 `ResultModel<PlusRiskInfoDTO>` → 映射为 `HouseKeepingValidateDTO`：`checkResult`（通过与否）、`checkUseType`（拦截类型）、`pinInCuttingTest`（切量测试标识）
- `checkUseType` 枚举仅 2 值（`ExchangeAreaValidateEnum`）：1=经海路校验（对外提示"地址非常用"）、2=积分白名单校验（对外提示"近期未消费实物商品"）
- `plusRiskInfoResult == null` 时 `buildSuccessPlusRiskInfoResultModelDTO()` 构造 checkResult=true → **放行**

### 对本需求的结论（关键）
1. 该接口是**京东家政域自己的对外服务**，判定口径与服务覆盖范围都是家政的；洗衣是另一条业务（京东洗衣），直接复用拿到的是家政的判定结果，**语义上对不上**。
2. 入参无业务维度（E39），所以"只取地址这一维""按洗衣口径判定"这两件事在现有契约下都做不到。
3. 因此洗衣要么由**洗衣侧提供对等的地址判定能力**，要么推动**家政侧扩展该接口支持业务维度**（同时扩出洗衣的覆盖范围与常用地址口径）。这不是"配一下清单就能复用"。
4. 评审当时"把那个接口挪过去用就完全一样"的判断，在代码层面不成立。

---

## 六、纠正：接口契约反查结果（2026-11-25，推翻第五节的结论）

> 第五节据"入参无业务维度"推断"洗衣用不了家政这个接口"，**该推断错误**。从 jar 包反查接口契约 + 读老链路实现后纠正如下。

### E41 接口契约（权威，来自 jar 反编译）
`~/.m2/repository/com/jd/hk/openservice/hk-openservice-api/3.0-SNAPSHOT/hk-openservice-api-3.0-SNAPSHOT.jar`
```
public interface com.jd.hk.openservice.api.HkVoucherSkuOuterApiService {
  ResultModel<SkuInfoBaseResult> queryVoucherSkuInfo(SkuInfoBaseParam);
  ResultModel<VoucherReservationNewMapInfoDTO> queryVoucherReservationNewMapInfo(VoucherReservationNewMapInfoParam);
  ResultModel<PlusRiskInfoDTO> getPlusRiskInfo(PlusRiskInfoParam);   // ← 地址判定用这个
}
class PlusRiskInfoParam { String userPin; Long provinceId; Long cityId; Long countyId; Long townId; }   // 仅 5 个字段
class PlusRiskInfoDTO   { Boolean checkResult; Integer checkUseType; Boolean pinInCuttingTest; }
```

### E42 业务维度在调用方本地，不在接口上
- 新链路 `AreaCheckHandler`：`shopSkuKey = shopId + "_" + wareBusinessId` → `isValidateAreaList(shopSkuKey)` 命中才调
- 老链路 `AreaValidateServiceImpl.houseKeepingAreaValidate()`（`jd-sep-service/src/main/java/com/jd/sep/service/area/impl/AreaValidateServiceImpl.java`）：`shopSkuKey = businessType + "_" + skuId` → `sepConfig.isValidateAreaList(shopSkuKey)` 命中才调，**传给下游的仍只有 pin + 四级地址**
- 即：**业务维度只用于本地决定"要不要调"，从不传给下游**。两条链路做法一致。

### E43 纠正后的结论
1. 该接口**业务无关**：只按"人 + 四级地址"给结论，不是家政专用。**洗衣可以直接复用**——把洗衣的「店铺_商品」配进 ducc 清单即可走同一套校验。评审原话"把那个接口挪过去用就完全一样"**成立**，第五节判其不成立是错的。
2. 第五节的推理错误在于：把"入参无业务维度"当成"不能用于洗衣"的证据；实际恰恰相反，无业务维度说明它对调用业务不敏感。
3. **仍存在的真实缺口（且只有这一个）**：返回的拒绝原因枚举只有 `1=经海路校验`、`2=积分白名单校验`（`ExchangeAreaValidateEnum`），**没有"区域未覆盖洗衣服务"这一语义**。BRD 要求的"地址超出服务范围 → 提示该区域尚未覆盖京东洗衣"这条，这个接口是否覆盖、`checkResult=false` 是否已内含覆盖范围判断，**从契约看不出来，须问接口提供方（京东家政侧）**。不得再据契约反推结论。
4. 老链路对该接口的异常处理是 **catch 后返回"验证通过"**（注释原文"验资接口验证出现异常，视为验证通过"），与新链路"结果为空即放行"一致 → 洗衣若要异常拦截，两条链路都要加洗衣独立分支。

### E44 本次纠错留痕
同一问题上判断反复三次：①初版按知识库摘要判"可复用"→②第五节按入参推断判"不可复用、需新接"→③本节按契约与老链路实现纠正回"可复用，但有一个覆盖范围缺口"。根因：第②步用单一代码片段做反向推断，未反查接口契约、未读老链路同类实现。教训已记入流程指标。
