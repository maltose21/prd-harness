# gap 证据包 v1 — 同城急送权益接口接入

> 判据单一真相源：`domains/finance/knowledge/gap-judgment.md`。本文件存原始代码证据（类名/枚举/file:line/全量枚举清单），extract/draft 正文只写业务语言。
> 取证时间：2026-11-23。取证分支：`origin/release`（按 CLAUDE.md 要求，统一在 `~/jd-repos/<repo>` 执行 `git show origin/release:<path>`）。
> ⚠️ 本文件曾因 PRD 编号撞号被另一需求（洗衣地址限制）的同名文件覆盖，此为按原取证记录重建版，证据内容未变。

## GE-1-01｜接口类权益接入形态：复用 PLUS 异业统一协议

- **需求点**：R1 新增同城急送权益，走接口类接入
- **原始证据**：
  - `fin-point-mall` `fin-pointmall-infra-api/.../pluscoopreator/gateway/PlusCooperatorGateway.java`（origin/release）全量方法仅 3 个：
    ```java
    GatewayResult<SendRightsResult>   exhcangeUserRight(ExchangePlusCooperatorParam param);
    GatewayResult<Boolean>            checkCancel(PlusCooperatorCheckCancelParam param);
    GatewayResult<CancelRightsResult> cancelRight(PlusCooperatorCancelParam cancelParam);
    ```
  - `ExchangePlusCooperatorParam` 字段：`userPin, orderId, userIp, systemId, appKey, accountType, contractNo, wareId, plusCooperatorSkuType, userPhone`
  - `PlusCooperatorCheckCancelParam` 字段：`userPin, orderId, userIp, systemId, appKey, accountType, contractNo`
  - `PlusCooperatorCancelParam` 字段：`systemId, appKey, pin, contractNo, userIp, subPin, userAccount, accountType, refundOrderNo, refundTime`
  - 权益处理器与类型码：`PlusCooperatorHandlerImpl`；`PLUS_COOPERATOR=29`（`code-context/fin-point-mall.md:82`），落表 `se_ware_custom`（同上 `:224`）
- **业务翻译**：积分中台侧已有一套「合作方权益」统一接入协议，对外只有发放 / 能否取消校验 / 取消三个动作，且都以「合作方合同标识 + 账号模式 + 兑换单号」为入参。新增一个合作方不需要新增接口，只需新增配置并让合作方按该协议实现。
- **覆盖判断**：**只需配置**（积分中台侧）。同城急送侧需按该协议实现三个动作——属对方开发工作量，不是本方底层改动。

## GE-1-02｜券包内容由合作方自维护：合同标识是唯一绑定点

- **需求点**：R1 / 评审结论「合同 ID 不变，他自己这个 ID 下对应什么券包，同城急送自己去调整」
- **原始证据**：三个入参对象中与权益内容相关的字段只有 `contractNo`（合同号）与 `wareId`（商品），**不含券批次、券张数、券面值、券有效期任何字段**
- **业务翻译**：积分中台只把「合作方合同标识」透传给合作方，不感知该标识下具体发什么、发几张、效期多久。合作方在自己标识下变更权益内容，积分中台侧零配置变更。
- **覆盖判断**：**完全覆盖** 评审提出的「不能每月来重配」诉求。这同时解释了为什么券包方案（`PLUS_COUPON_PACKAGE=30`，积分中台侧组券）被否、而合作方接口方案可行。

## GE-1-03｜账号模式：站内服务可用「京东pin-京东pin」，无需采集手机号

- **需求点**：R2 用户标识形式
- **原始证据**：`PlusCooperatorSkuTypeEnum.java`（origin/release）**全量 8 值**（深查铁律：已读全枚举，非抽样）：
  ```
  1 PHONE_PHONE 手机号-手机号 / 2 JD_PIN_JD_PIN 京东pin-京东pin / 3 OPEN_ID_OPEN_ID openId-openId
  4 QQ_QQ QQ号-QQ号 / 5 WECHAT_WECHAT 微信号-微信号 / 6 JD_PIN_OPEN_ID 京东pin-openId
  7 JD_PIN_PHONE 京东pin-手机号 / 8 PHONE_JD_PIN 手机号-京东pin
  ```
  类注释原文：「中划线左侧表示兑换的时候，按xx提单；中划线右侧表示履约的时候，按xx履约」「存储在商品 se_ware_custom 表中的 extMap 字段中，ex：{"plusCooperatorSkuType":7}」
  `PlusCooperatorGatewayImpl.java:263` 仅对 `PHONE_PHONE` 做手机号特殊处理；`:271` `req.setAccountType(param.getPlusCooperatorSkuType())`
- **业务翻译**：账号模式有 8 种可选，存在商品扩展配置里，改模式是改配置不是改代码。同城急送是站内服务（评审原话「他站内的同城，其实是站内对站内的」），可选「京东账号→京东账号」模式，C 端兑换无需额外采集手机号；德邦走的是手机号模式，不必照搬。
- **覆盖判断**：**只需配置**。
- ⚠️ 首版手写 PRD 曾把此项列为「待研发确认手机号还是 pin」——属判浅，枚举里早有站内账号模式。

## GE-1-04｜与京东快递共享 4 次上限：现成能力「绑定主活动限购」

- **需求点**：R3 与京东快递共享 4 次兑换上限
- **原始证据**：`ActivityLimitTypeEnum.java`（origin/release）**全量 6 值**（深查铁律：已读全枚举）：
  ```
  1 NO_LIMIT 无限制 / 2 LIMIT_PER_PIN_DAY 每人每天 / 3 LIMIT_PER_PIN_ACTIVITY 每人活动期间
  4 BIND_MAIN_ACTIVITY_LIMIT 绑定主活动限购（desc="主活动限购"）
  5 LIMIT_PER_PIN_MONTH 每人每月 / 6 LIMIT_PER_PIN_YEAR 每人每年
  ```
  - 共享语义：`gap-judgment.md:29` 实证「5个子活动绑同一主活动天然共享计数」；`PRD-2026-015/design/每x天兑n件限购.adversary.md:78` 复核「`BIND_MAIN_ACTIVITY_LIMIT` 确是『绑定主活动共享计数』、走同一 SET/scard」
  - 与年/月周期可组合：`code-context/fin-point-mall.md:281`「绑定主活动场景父活动重置周期存子活动 ext JSON」；`code-context/jd-sep.md:245`「绑定主活动限购在子活动 ext 冗余存储主活动限购类型+重置周期，查询限购次数时免查库从 ext 还原父活动，**ext 缺周期字段时报错**」
- **业务翻译**：「多个权益共用一个兑换次数上限」是运营配置里已有的档位——把同城急送的活动绑定到京东快递现有主活动上即可共享计数，且可与「每人每年」周期组合，无需任何底层改动。
- **覆盖判断**：**只需配置**。
- ⚠️ 首版手写 PRD 曾把此项列为「待研发确认共享上限如何实现」——属判浅，漏了命名不直觉的现成档位。
- 🔧 风险（已入 draft 待产研讨论）：子活动扩展信息缺重置周期字段会报错，绑定配置必须带全周期字段。

## GE-1-05｜发放结果不确定时的处理：已有不回滚保护

- **需求点**：R2 下发动作的失败路由
- **原始证据**：`PlusCooperatorGatewayImpl.java:77-88`
  ```
  :77  协议约定不会出现的 Null → 抛异常，联系 plus 异业研发排查
  :79  409 表示与上一次请求间隔过短，上游做了重试拦截，并非明确失败：原请求可能仍在处理或已成功
  :82-85  resultCode==409 → 作为未知状态抛出异常等待 saga 重试
  :88  除 409 以外的其他非 200 返回码，按明确失败处理
  ```
  配套不变式：`applications/exchange/knowledge/business-rules.md:49-51`（权益已发放⇒强制成功不回滚 / 确未发出⇒才回滚 / 结果不确定⇒重试发放而非取消）
- **业务翻译**：合作方返回「请求过于频繁被拦截」这类不确定结果时，积分中台按「结果未知」重试下发，不会错误退积分；只有明确失败才退。该保护已存在，新合作方自动适用，前提是合作方返回码能区分「明确失败」与「不确定」。
- **覆盖判断**：**完全覆盖**，但对合作方有协议要求（已写入 draft 第 4 节）。

## GE-1-06｜已知缺陷：能否取消与实际取消传下游的标识取值不一致

- **需求点**：R4 取消动作
- **原始证据**：`applications/exchange/knowledge/common-risks.md` 待定事项原文：
  > PLUS异业权益在「校验能否取消」与「实际取消」两个环节，传给下游的合同标识取值来源不一致（一处取商品SKU标识、另一处取商品业务标识），需研发确认是否有意区分 [from:fin-point-mall代码 checkCanCancelRights取skuId / cancelRights取wareBusinessId]
- **业务翻译**：现有合作方接入链路上，「问能不能取消」和「真的去取消」两步传给合作方的标识来源不同。同城急送接入时若两处标识配得不一致，会出现「校验说能取消、实际取消找不到这笔」。
- **覆盖判断**：不覆盖——属存量待确认缺陷，本需求接入时会命中，已入 draft 的待产研讨论。

## GE-1-07｜伊藤自查（CLAUDE.md 常驻例外项）

- **结论**：不影响。本需求不涉及库存预占/归还——合作方权益走接口下发，库存由积分活动侧按普通活动商品管理，未触碰伊藤(GIFT类)独立库存链路与父子店为 0 的特殊处理。
- **证据**：权益处理器清单中伊藤商品属「可取消」实物类（`business-rules.md:134`），与合作方权益类型（29）分属不同处理器，无共用链路。

## 判定汇总

| 需求点 | 判定档位 | 依据证据 | 后续动作 |
|--------|---------|---------|---------|
| R1 新增同城急送权益（接口类接入） | **配置** | GE-1-01 / GE-1-02 | 不走 /design，直接 /draft |
| R2 按标识下发权益 | **配置** | GE-1-01 / GE-1-03 / GE-1-05 | 同上 |
| R3 与京东快递共享 4 次上限 | **配置** | GE-1-04 | 同上 |
| R4 按标识校验能否取消 + 取消 | **配置**（命中存量待确认缺陷） | GE-1-01 / GE-1-06 | 同上，缺陷入待产研讨论 |
| R5 权益内容由合作方自维护 | **配置** | GE-1-02 | 同上 |

**整体结论：本需求积分中台侧全部落在「配置」档，无需走 /design 出技术方案。** 真实开发工作量在同城急送侧（按合作方协议实现三个动作）与运营配置侧。

## 对抗复核（gap-judgment §四）

| 对抗问题 | 复核结果 |
|---------|---------|
| 「现有能力真的完全覆盖诉求吗？」 | 覆盖积分中台侧全部四个动作。不覆盖的是合作方侧实现与运营配置数据，已如实标为依赖而非本方 gap。 |
| 「判配置档——有没有把真实 gap 判漏？」 | 逐一核过：下发/查询/取消三动作在现有协议内；共享上限有现成档位；账号模式有站内档位。唯一未在枚举内解决的是「合作方返回码必须能区分明确失败与不确定」，这是协议要求不是本方代码 gap。 |
| 「有没有现成的、命名不直觉但能干这事的能力被漏掉？」 | 本轮正是靠这一问捞回 `BIND_MAIN_ACTIVITY_LIMIT`（首版判为待确认）与 `JD_PIN_JD_PIN`（首版判为待确认）。两仓均已查全对应枚举。 |
| 「券包类型（30）是否其实也能用？」 | 能用但被评审否决，否决理由是运营维护成本（券效期 1~2 个月、需每月重配），非技术不可行。已在 draft 背景中如实记录为方案取舍。 |
| 「集成类清单（backend-logic-checklists §三）6 条判据是否都有落点？」 | review-v1 复核后发现 v1 缺 3 条（对外防重依据、超时重试与不可用兜底、与合作方一致性核对），已在 draft v2 补齐；回调类判据因无外部回调入站而显式豁免并写明。 |

## GE-1-08｜取消资格校验的真实失败方向 + 一条漏写的应急旁路（2026-11-25 增补）

> 来源：独立 Reviewer 中断前指向「降级开关与 saga 补偿语义」，据此独立取证。本条**修正了 draft v2 的一处表述、并补上一条 v2 漏写的现状规则**。

- **需求点**：R4 按标识校验能否取消

### 证据 A：异常方向是 fail-closed（证实 draft 原口径）

`PlusCooperatorGatewayImpl.checkCancel` 的 catch 分支（origin/release）：
```java
} catch (Exception e) {
    Profiler.functionError(callerInfo);
    result.setSuccess(false);
    result.setData(false);
    result.setCode(ResultCodeEnum.ERROR_PLUS_COOPERATOR_CHECK_CANCEL_ERROR.getCode());
    ...
    throw e;      // ← 抛出，中断取消流程
}
```
- **业务翻译**：向合作方查询取消资格时发生异常，不会放行取消，而是中断整个取消流程。
- **结论**：draft v2 把「查询异常判为不可取消」标为 `⚠️ [代拍决策:产品]` 属**低估了依据强度**——这不是代拍，是现状代码事实。v3 已升级为 `[from:code-context]`。

### 证据 B：存在一个全合作方共用的 fail-open 应急旁路（v2 漏写）

`PlusCooperatorGatewayImpl.checkCancel:122` 起：
```java
// 降级开关检查：如果降级开关为true，直接允许取消
if (duccGateway.getCooperatorDegradeSwitch()) {
    LOGGER.info("plus异业取消降级开关已开启，直接允许取消，兑换单ID: {}", param.getOrderId());
    result.setSuccess(Boolean.TRUE);
    result.setData(Boolean.TRUE);
    result.setMessage("降级开关开启,支持取消");
    result.setCode(ResultCodeEnum.SUCCESS.getCode());
    return result;      // ← 不调合作方，直接放行
}
```
开关定义与默认值：
- `DuccGatewayImpl.java:415-424`：注释「plus异业 检查取消 降级开关 / true 开启 false 关闭 **默认关闭**」，实现委托给 `duccConfiguration.isCooperatorDegradeCancelCheck()`
- `DuccConfiguration.java:661-665`：
  ```java
  /** plus异业 是否取消 降级开关 / true 开启 false 关闭 默认关闭 */
  @LafValue("check.cancel.cooperator.switch")
  private boolean cooperatorDegradeCancelCheck = false;
  ```
- 配置键 `check.cancel.cooperator.switch` **不带合作方维度** → 全合作方共用一个开关

### 证据 C：实际回收无降级分支，故不构成「权益未回收却退分」的资损

`PlusCooperatorGatewayImpl.cancelRight` 全文（origin/release）：**无任何降级开关判断**，总是真实发起 RPC 回收；合作方返回非 200 即 `result.setSuccess(false)`，异常则 `throw e`。
- 叠加取消补偿顺序（权益 → 积分 → 次数 → 库存）：即使前置资格校验被开关跳过，合作方在实际回收时仍可拒绝，此时「取消权益」步失败 → 整笔取消失败 → **积分不退**。
- **结论**：该开关的真实语义是**把"能否取消"的裁决权从「查资格接口」移到「实际回收接口」**，不是绕过回收。Reviewer 提示的 saga 补偿语义风险，经此核验**不成立为资损漏洞**。

### 对 PRD 的影响（已落 v3）

| 项 | v2 | v3 |
|---|---|---|
| 查询异常判不可取消 | 标为代拍决策 | 升级为现状事实，附来源 |
| 应急旁路 | **未写** | 3.3 新增一条规则，说明默认关闭、开启后的链路、以及为何不会导致权益未回收却退分 |
| 「沿用现有合作方降级能力」兜下发不可用 | 这样写了 | **更正**：该开关只作用于取消资格校验、不作用于下发，不能用它兜下发不可用 |
| 全合作方共用开关的联动影响 | 未提 | 入 6. 待产研讨论：为德邦应急开启会同时作用于本权益，需确认是否按合作方拆分 |

- **覆盖判断**：仍为**配置**档（本条未改变判定档位，只补齐了现状规则与风险）。

## GE-1-09｜「零代码改动」的真实边界条件：合作方路由凭证按**店铺**映射（2026-11-25 增补）

> 本条是独立 Reviewer 原任务里"appKey 是读配置还是硬编码"那一问的自行取证结果。**结论证实了「配置」档，但发现了一个此前未识别的前置条件。**

### 证据 A：路由凭证确实是配置、无硬编码映射（证实「配置」档）

`PlusCooperatorHandlerImpl.queryCooperatorAppKeyByShopId`（origin/release）：
```java
public String queryCooperatorAppKeyByShopId(String shopId) {
    try {
        Map<String, String> configs = duccGateway.queryCooperatorAppKeyShopConfig();
        if (CollectionUtils.isEmpty(configs)) {
            return appKey;                              // 未配置 → 回落 PLUS 统一 appKey
        }
        return configs.getOrDefault(shopId, appKey);    // 命中店铺取专属，否则回落
    } catch (Exception e) {
        LOGGER.error("【系统异常】【plus异业】根据业务组获取对应appKey异常,使用plus的appKey", e);
        return appKey;                                  // 异常 → 回落
    }
}
```
配置定义 `DuccConfiguration.java:920-925`：
```java
/** 异业权益的appKey 店铺配置 */
@LafValue("cooperator.app.keys")
@JsonConverter
private Map<String, String> cooperatorAppKeys = new HashMap<>();
```
`systemId` 为应用级配置注入（`PlusCooperatorHandlerImpl.java:55-59` `@Value("${plus.cooperator.systemId}")` / `${plus.cooperator.appKey}`）。

- **业务翻译**：合作方路由凭证来自运营可改的配置，不在代码里写死。新增合作方**不需要改代码**——「配置」档成立。
- 三处降级（未配置 / 店铺未命中 / 读取异常）**都回落到 PLUS 统一凭证**，与知识库 `business-rules.md:161` 一致。

### 证据 B：⚠️ 映射键是**店铺**，一个店铺只能对一个凭证（新发现的前置条件）

`configs.getOrDefault(shopId, appKey)` —— 映射是 `店铺 → 凭证` 的一对一。

- **推论**：若同城急送与京东快递、德邦等**同挂在生活服务包这一个店铺**下，它们会取到**同一个凭证**；无法在同一店铺内为不同合作方配不同凭证。
- 合作方之间真正的区分落在合同标识（`contractNo`，取自商品维度）上，凭证只决定"调哪个异业网关、用谁的身份调"。
- **因此「零代码改动」成立的前提是**：同城急送能与生活服务包现有合作方共用同一个异业网关凭证，或为其单独开店铺。
- **若同城急送必须用独立凭证、又必须挂在同一店铺** → 现状映射结构撑不住 → 该需求点档位要从「配置」改判「要改底层」。
- 本条**无法从代码判定**（取决于同城急送是不是独立的异业对接方、以及运营是否接受单独开店铺），已作为阻塞判定的待确认项入 PRD，**未自行假定答案**。

### 证据 C：合同标识三处取值不一致，比知识库记载更精确

`PlusCooperatorHandlerImpl`（origin/release）三处赋值：
| 动作 | 行 | 取值 |
|------|----|------|
| 下发权益 | `:96` | `exchangeParam.getWareBusinessId()` —— 商品业务标识 |
| 实际取消 | `:127` | `wareBase.getWareBusinessId()` —— 商品业务标识 |
| **校验能否取消** | `:242` | `exchangeOrder.getSkuId()` —— **商品 SKU 标识** |

- 知识库 `common-risks.md` 原记为「校验取 skuId / 取消取 wareBusinessId」，本次核验补全了**下发也取 wareBusinessId**：即三处中**只有「校验能否取消」一处不同**，下发与取消一致。
- **业务后果**：同城急送在"校验"请求里收到的合同标识，与"下发/取消"请求里的可能不是同一个值。若它按合同标识认权益，校验会查不到或查错这笔。
- draft 原表述「两步传给合作方的标识来源不一致」应修正为「三处中校验那一处与下发/取消不一致」。

### 对 PRD 的影响（已落 v3 二次增补）

| 项 | 修正 |
|---|---|
| 判定档位 | 仍为「配置」，但标注前置条件（能否共用凭证）；条件不成立则需改判 |
| 新增待确认 | 同城急送是否需要独立异业网关凭证、能否与现有合作方共用或单独开店铺 —— **阻塞判定** |
| 标识不一致的表述 | 修正为"三处中校验那一处与下发/取消不同"，并点明业务后果 |
