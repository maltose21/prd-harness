# PRD-2026-021 gap 证据链 v1（raw 代码锚点）

> 本文件存 raw codegraph/代码锚点，供 extract-reviewer 阶段2 查证。extract/v1.md 只写业务语言。
> 取证来源：jd-sep（origin/release 已核实关键证据逐字存在）+ fed.shop-brand。
> ⚠️ 分支核实：后端 agent 报 HEAD 在 feature 分支，但 `git grep origin/release` 确认 `promoRiskSourceDeletable`(PromotionManangerImpl.java:449) 与 `support.promo.not.deleted.businessGroup`(SepConfig.java:3481) 在 release 逐字存在、行号一致，结论可信。

---

## GE-1-1：京麦商品下柜无法拦截兑换（改进点1 事实基础）
- 需求点：需求点 1（下柜兑换风险提示）
- 原始证据：
  - 兑换主链路无下柜状态校验：`jd-sep-service/.../service/exchange/` 目录 grep `SkuStatusEnum/下柜/下架/onShelf` **无命中**（唯一 `ExchangeServiceImpl.java:404` 是发券无库存插入下架任务，与主站下柜无关）。
  - 仅价格接口间接感知：`WareRightsServiceImpl.java:488`、`WareRightsVirtualServiceImpl.java:459`、`WareVopProductServiceImpl.java:758` 注释「京东前台价，可能小于0 -1：很大程度上是商品下柜造成」。
  - 状态枚举存在但仅用于选品/展示：`SkuStatusEnum.java:8-10 UP(1)上柜/DOWN(2)下柜/DELETE(4)`。
  - 京麦/jingmai：主代码无兑换相关命中，确认外部系统，积分商城侧无直连感知。
- 业务翻译：积分商城兑换主链路不校验京东主站/京麦侧商品上下柜状态，京麦下柜确实无法拦截兑换（需求断言属实）。
- 覆盖判断：需求只要求"加提示文案"，不要求拦截 → 展示档完全可满足。

## GE-1-2：ERP 活动类型 = 创建 ERP 订单的活动范围（改进点1/2/3 页面范围）
- 需求点：需求点 1/2/3（"涉及所有创建 erp 订单的活动页面"）
- 原始证据：
  - ERP 订单判断：`ActivityWareServiceImpl.java:744 activity.getActivityOrderType()==OrderTypeEnum.ERP` 决定是否创建促销/erp下单；下单 `JdSubmitOrderServiceImpl.java:76 createErpOrder`。
  - 活动类型枚举 `ActivityTypeEnum.java:16-55`：`SINGLE(1)店铺活动`、`POP_SCORE_AND_PAY_ACTIVITY(4)`、`SELF_MARKET_SCORE_AND_PAY_ACTIVITY(5)`、`SELF_MARKET_ACTIVITY(6)自营营销`、`ZERO_ORDER_ACTIVITY(7)0元单`、`SPEC_PRICE_ORDER_ACTIVITY(8)指定价格订单`。
  - 前端订单类型枚举 `activityModify/index.vue:77-82,571-577 activityOrderTypeForFront`：2普通/100 ERP0元单/1 ERP/10 POP ERP/11 自营 ERP/200 指定价格订单。
  - 无独立"兑换优惠价"枚举——它是独立模块 `sepDiscountedPrice`（`/dpActivity`），前端 `router/index.js:449-475`。
- 业务翻译："创建 ERP 订单的活动" = 老版活动管理里订单类型为 ERP 的活动（自营 ERP/POP ERP/0元单/指定价格）+ 兑换优惠价活动。前端两个入口：老版活动管理 `sepActivityManage` + 兑换优惠价 `sepDiscountedPrice`。
- 覆盖判断：页面/类型已有现成枚举与计算属性区分，改造只是在这些入口加提示/校验。

## GE-2-2【F1 实锤，改写改进点2 覆盖范围】哪些活动才真正创建促销
- 需求点：需求点 2（价格风控删除开关的生效范围）
- 原始证据（origin/release 实锤，`ActivityWareServiceImpl.java:735-751`）：
  ```java
  private boolean checkNeedSkipCreatePromotion(ActivityWare activityWare, Activity activity) {
      if (Objects.isNull(activity) || Objects.isNull(activity.getActivityOrderType())) { return true; } // 无订单类型→跳过
      if (ZeroOrderEnum.zeroOrderActivity(activity.getActivityType(), activity.getZeroOrder())) { return true; } // 0元单→跳过建促销
      if (!Objects.equals(activity.getActivityOrderType(), OrderTypeEnum.ERP.getCode())) { return true; } // 非ERP订单→跳过
      if (ActivityTypeEnum.isSpecPriceActivity(activity.getActivityType())) { return true; } // 指定价格订单→跳过建促销
      return payAmountGteSalePrice(activityWare); // 提单价≥京东价→跳过（≥京东价不需促销）
  }
  ```
  - 调用点 `ActivityWareServiceImpl.java:555, 669`（保存活动商品时判断建不建促销）。
- 业务翻译：**只有"真正 ERP 订单 + 提单价 < 京东价"的活动商品才创建京东促销**。**0元单、指定价格订单、非 ERP 订单都不创建促销**。
- 覆盖判断修正：改进点2 的"是否允许价格风控删除"开关**只在会创建促销的活动商品上有意义**（自营 ERP/POP ERP + 提单价<京东价）。**指定价格活动、0元单活动上没有促销可保护，开关是空操作** → v1 把"指定价格活动"写进改进点2 覆盖范围是错的（跟着 PM 需求原文的认知偏差走了），v2 已纠正。

## GE-3-2【F2 实锤，纠正改进点3 锚点】checkPrice 校划线价非兑换价、且已注释
- 需求点：需求点 3
- 原始证据（`activityShopManage/index.vue`）：
  - `:754-760 checkPrice`：`if (value < frontPrice && linePriceType === '2') callback(new Error('划线价不可低于当前京东前台价'))` —— 校的是**划线价 linePrice**，绑在 `linePrice` 表单项。
  - `:860 // { validator: checkPrice, trigger: 'blur' }` —— checkPrice **被注释未启用**。
  - `:825 frontPrice: 0`（声明）、`:1333 this.addActivityGoodsForm.frontPrice = frontPrice`（后端 getWareInfo 返回写入）—— frontPrice=京东前台价，**提交前前端已有此值**。
- 业务翻译：京东价（frontPrice）前端提交前确有，但现成 checkPrice 校的是划线价、不是兑换价、且没启用。改进点3 是**新增**"兑换价 < frontPrice×0.8 → $confirm"校验，**不是复用现成 checkPrice**。
- 覆盖判断：gap 档仍是配置/展示（frontPrice 现成、$confirm 现成），但表述从"复用 checkPrice"纠正为"复用 frontPrice 值 + 新增 0.8 阈值校验 + 新增 $confirm"。
- F5 边界：frontPrice 默认 0，下柜商品京东价可能为 0/-1（GE-1-1），frontPrice≤0 时 `兑换价<frontPrice×0.8` 恒不触发、弹窗静默失效 → draft 需明确 frontPrice≤0 时的处置（建议 frontPrice≤0 时不做 80% 校验或另行提示取不到京东价）。

## GE-3-3【F3】兑换优惠价第二入口字段口径不同
- 需求点：需求点 3（覆盖"老版活动管理 + 兑换优惠价"两入口）
- 原始证据：兑换优惠价入口 `sepDiscountedPrice/components/DPZYGood/index.vue:240-245`、`PopSubTable/index.vue:20-28` 用字段 `salePrice`(京东价)/`payAmountStr`(兑换金额)，现有校验是"不可大于京东价"。与老版 `activityShopManage` 的 `frontPrice`/`payAmountStr` 字段名不同。
- 业务翻译：改进点3 的 80% 校验要覆盖两个入口，两入口的京东价/兑换价字段口径不同，draft 需分别给出挂载点，别只做老版一个入口（涉资损，漏一个=兑换优惠价可定超低价不拦）。

## GE-2-3【F4】"其他人删" vs "风控删"是两个促销标志位
- 需求点：需求点 2
- 原始证据：`PromotionManangerImpl.java:447 promoOtherSourceDeletable="0"`（恒传、无条件防其他来源删）；`:449 promoRiskSourceDeletable="0"`（仅业务组白名单命中才传、防风控删）。
- 业务翻译：需求原文"开启=允许其他人删"措辞含糊。代码里"其他来源删"（promoOtherSourceDeletable）现在是**无条件防删**，"风控删"（promoRiskSourceDeletable）才受配置门控。改进点2 的开关按需求语义主要对应**风控删除**（promoRiskSourceDeletable）；"是否也放开其他来源删除"需 /design + 业务厘清（列 R 项）。

## GE-2-1【核心】促销删除权限当前是业务组级配置，无商品级开关（改进点2 gap）
- 需求点：需求点 2（价格风控删除单选开关）
- 原始证据：
  - `PromotionManangerImpl.java:447-450`（origin/release 逐字核实，:449）：
    ```java
    promoTO.addExtInfo("promoOtherSourceDeletable", "0");   // 写死"0"：不允许其他来源删除
    if (sepConfig.isBusinessGroupSupportPromoNotDeleted(createPromoParam.getBusinessGroup())) {
        promoTO.addExtInfo("promoRiskSourceDeletable", "0"); // 配置命中才传：不允许风控删除
    }
    ```
  - 配置定义 `SepConfig.java:3481-3488`（origin/release :3481）：`@LafValue("support.promo.not.deleted.businessGroup")` + `isBusinessGroupSupportPromoNotDeleted(businessGroup)` 判白名单。
  - 促销创建入口 `PromotionManangerImpl.createPromo(...) L334` → `promoWriteServiceSDK.create(var1) L452`；参数由 `PromotionBuilder.buildCreatePromoParam L32` 构建。
  - 促销参数对象 `CreatePromoParam.java` 无独立删除权限字段（靠 extInfo 两个 key 承载）。
- 业务翻译：积分商城 ERP 活动商品保存时创建京东单品促销，用两个促销扩展参数控制删除权限。"是否允许风控删除"现在是**业务组级 DUCC 白名单（全店一刀切）**，无活动商品维度的单选开关，也无前端选项。需求要"下沉到活动商品维度 + 前端单选"。
- 覆盖判断：**不覆盖**。缺的是：①活动商品维度的删除权限配置字段（数据模型/入参）②前端单选控件③保存链路把该字段透传到促销创建的 `promoRiskSourceDeletable` 传参逻辑。→ **要改底层**。
- ★深查确认：现有只有"业务组级"这一种粒度（grep `promoRiskSourceDeletable`/`promoOtherSourceDeletable` 仅此一处传参点；grep `support.promo.not.deleted` 仅业务组配置），无"命名不直觉的商品级开关"被漏。
- **对抗验证修正（确认要改底层，但缩小存储侧改动）**：对抗查实 ①存储字段有现成复用位、无需新建 DB 列——活动商品已有通用标志位 `ActivityWareFlagBitEnum`（`ActivityWareFlagBitEnum.java:5-38`，落 `ActivityWare.java:145 ctlFlag` 列，保存链路 `ActivityWareServiceImpl.java:987/1154/1162` 已读写，有空闲位）+ 通用 `extInfo` map（`ActivityWare.java:303-305`），加"是否防删"可复用 `ctlFlag` 空闲位，零迁移。②但透传链路真断：`promoRiskSourceDeletable` 全仓仅 1 处赋值（`PromotionManangerImpl.java:449` 硬编码"0"，唯一入参业务组白名单），促销入参 `CreatePromoParam.java:17-47` 无任何 deletable/extInfo 字段、上层传不进来，`PromotionBuilder.buildCreatePromoParam:32-113` 也没透传。→ **确认要改后端底层**：FE 单选 + CreatePromoParam 加字段 + PromotionBuilder 透传 + PromotionManangerImpl:448-449 改判定条件；唯一修正是存储侧复用 ctlFlag 位不新建表字段。

## GE-3-1：京东价保存时后端能拿到，但无 80% 阈值判断（改进点3 gap）
- 需求点：需求点 3（兑换价<京东价80% 弹窗）
- 原始证据：
  - 保存时后端实时查京东价：`ActivityWareAddHandler.java:191,199 wareService.renderWareActualPrice(...)` 后 `param.setSalePrice(ware.getPrice())`。
  - jdPrice 字段已存在：`ActivityWareDto.java:272 private BigDecimal jdPrice`、`ActivityWareSkuPayAndScoreDto.java:48`；价格来源 `WareRightsServiceImpl.java:489 priceResult.getJdPrice()`。
  - 现有比较仅整值：`ActivityWareServiceImpl.java:761-772 payAmountGteSalePrice`（判 `payAmount>=salePrice`，≥京东价则不建促销），**无 0.8 系数**。
  - 现有价格校验已被注释关闭：`ShopHandlerUtilService.java:2174-2185 checkPromotionPriceEqualsJdPrice` 标 `@Deprecated`；调用处 `ActivityWareAddHandler.java:280` 已注释 `//shopHandlerUtilService.checkPromotionPriceEqualsJdPrice(...)`。
  - 全仓 grep `0.8/80%/二次确认/secondConfirm/needConfirm`：主代码无命中。
  - 前端已有文字提示无强校验：`activityShopManage/index.vue:242-252`「兑换价格不可高于商品京东价 / 若兑换价低于商品京东价将创建促销」；`checkPrice`（:754-761「划线价不可低于当前京东前台价」）**被注释未启用**。
- 业务翻译：京东价保存时后端能实时查到（已渲染进 salePrice/jdPrice）。但"<京东价80%"阈值判断和"保存/提交时二次确认弹窗"全无现成——无阈值系数、无弹窗后端标记、现有价格校验还被注释关闭。
- 覆盖判断（**对抗打回后修正**）：**配置/展示档，后端零改动**。对抗验证查实：前端 `activityShopManage/index.vue:825 frontPrice`（京东前台价）**提交前已是表单字段**，由后端 `getWareInfo` 返回写入（:1318/1333）；现成校验函数 `checkPrice`（:755-757）已在做 `value < frontPrice` 比较。80% 只是把已有比较改成 `payAmountStr < frontPrice*0.8` 触发 `$confirm`（:1825 样板现成）。**我原判"要改底层"被推翻——前端手里已有京东价，纯前端加弹窗即可。**
- 对抗证据：`activityShopManage/index.vue:825 frontPrice 声明`、`:1318/1333 getWareInfo 写入`、`:755-757 checkPrice 已用 frontPrice 比较`、`:244-247 已有"兑换价低于京东价"文案`、`:1825 $confirm 范式`。frontPrice=京东价由错误文案"划线价不可低于当前京东前台价"证实。

## GE-4-1：0元校验+二次确认弹窗无现成（改进点4 gap）
- 需求点：需求点 4（0元单兑换价=0 弹窗）
- 原始证据：
  - 0元单活动类型：`ActivityTypeEnum ZERO_ORDER_ACTIVITY(7)`；前端 `activityShopManage/index.vue:936-972 isZeroOrder(zeroOrder===2)` 计算属性现成。
  - 支付金额现有校验：`activityShopManage/index.vue:1506-1527`（支付金额不能为空/为零校验，但这是"不能为0"，与需求"0元单确认价格为0"方向相反——0元单场景价格本就该是0，要的是提示确认而非拦截）。
  - 二次确认弹窗样板现成：`sepDiscountedPrice/createActivity/index.vue:487-498 this.$confirm(...dangerouslyUseHTMLString...)`；`activityShopManage/index.vue:1824-1833 this.$confirm(...)`。
- 业务翻译：0元单活动类型有现成枚举/计算属性区分；二次确认弹窗有现成 `$confirm` 样板可复用。需求只是新增"兑换价=0时保存前弹窗提示确认"。
- 覆盖判断：无数据模型 gap，纯前端加一个提交前 `$confirm` 判断 → **配置/展示档**。

## 前端主战场（改动点定位）
- 老版活动商品新增/编辑：`src/views/sepActivityManage/activityShopManage/index.vue`（整页表单，字段 `exchangeScore`/`payAmountStr`，提交链路 `validateForm→submitForm`，校验对象 `createGoodsRules`）。
- "修改商品信息"弹窗：`sepActivityManage/components/editDialog.vue`。
- 兑换优惠价：`src/views/sepDiscountedPrice/createActivity/index.vue` + 组件 `DPGood`(POP)/`DPZYGood`(自营)/`MoneySetDialog`。
- 订单类型区分计算属性：`activityShopManage/index.vue:936-972 isErpActivityOrder/isZeroOrder/isPopErpOrderType`。
- 现成"开关+说明文字"样板：`activityShopManage/index.vue:609-628`（el-switch+灰字说明）、`:351-380`（radio+说明）；顶部提示条 `components/add-tips.vue:3-20 el-alert`。
