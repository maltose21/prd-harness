# gap 证据 — PRD-2026-024 积分商城兑换币种屏蔽（v1）

> 原始 codegraph / 源码证据，供 extract-reviewer 阶段2 查证。extract/v{N}.md 只写业务语言，raw 证据在此。
> 取证时间：2026-09-13。两仓均 HEAD detached at origin/release（所读即 release 分支代码）。
> 取证方式：codegraph query/search/grep + git show origin/release 交叉核实。
> 需求来源：桌面《【已评】多币种-京豆+积分商城屏蔽.pdf》3.2「积分商城屏蔽兑换」（标题在、内容空白，参照 3.1 京豆屏蔽样板做本系统兑换屏蔽）。

---

## GE-1-01 · 兑换主数据无 currency 定价币种字段

- **需求点**：R1（SKU定价币种非人民币 → 屏蔽该SKU兑换）
- **原始证据**：
  - jd-sep：`Ware.java`/`ActivityWare.java`（`jd-sep-domain/.../po/`、`jd-sep-paas-ext/.../ware/model/ActivityWare.java`）无 currency 字段。仅有的 currency 全在支付/返利域且单值：`JdPayCurrencyEnum` 只有 CNY，`SettlementCurrencyEnum` 只有 RMB。
  - fin-point-mall：`ActivityWareBO`/`WareBaseBO` 无 currency。SKU 主数据经 `productRpc.querySku(request)` 取回 `Map<String,String>`（`WareBaseInfoGatewayImpl.java:113-124`），字段集由 `OutProductBaseFieldEnum` 定义——当前含 `IS_OVERSEA_PURCHASE("112","isOverseaPurchase")`、`BUSI_MODEL`，无 currency。
- **业务翻译**：兑换链路读取的商品主数据当前不透出"定价币种"。京豆PRD说"querySKU透出字段currency"，对应到积分商城=需在同一套字段映射（`OutProductBaseFieldEnum`）里新增 currency 透出项——机制与现有"海外购标 isOverseaPurchase"完全同款。
- **覆盖判断**：不覆盖（差 currency 字段透出）；但新增方式=复制现有 isOverseaPurchase 的字段映射套路，非新建数据模型。

## GE-1-02 · 兑换链路拿不到 dongcontext / 用户展示币种

- **需求点**：R2（展示币种非人民币 → 整单屏蔽用豆/兑换）
- **原始证据**：
  - 两仓 grep `dongContext`/`displayCurrency` 零命中。
  - 唯一 currency 上下文是出站给京东商城下单的 `systemInfo.setCurrencyCode(...)`，硬编码常量 `CURRENCY_CODE="CNY"`：jd-sep `JdPaasSubmitOrderServiceImpl.java:114,940`；fin-point-mall `UserActionExportGatewayImpl.java:68,234`、`JdPassSubmitOrderGatewayImpl.java:100,839`。
- **业务翻译**：积分商城兑换入参/上下文当前不含"用户所选展示币种"。京豆侧从 dongcontext 上下文解析展示币种，是因为京豆试算发生在结算页、天然能拿到 dongcontext；积分商城兑换侧要拿这个信号，需上游（结算/兑换入口调用方）透传。这是 C2 案例的"信号源头缺失"——本侧当前感知不到展示币种。
- **覆盖判断**：不覆盖（差展示币种入参透传）；信号源头需上游透传或本侧接 dongcontext。

## GE-1-03 · 现成的"SKU属性→条件屏蔽"校验机制（海外购活样板，最关键）

- **需求点**：R1 + R2（屏蔽机制挂哪）
- **原始证据**：
  - **fin-point-mall（新架构）**：`ExchangeOrderCheckChainFactory.java` 注解驱动责任链——`@CheckStep(StepType.XXX)` 标注 handler，`stepOrder` 定义17步顺序，`AbstractExchangeOrderCheckHandler.check()` 逐节点执行、任一 `doCheck` 返回 false 即中断。校验链清单：PARAM→CURRENT_LIMITING→RE_SUBMIT→SHOP→AREA（区域限售/黑名单省份）→ACTIVITY→ACTIVITY_WARE→IDEMPOTENT→USER→WARE→FREIGHT（内含海外购屏蔽）→STOCK→EXCHANGE_LIMIT→POINT→MIX_PAY（支付方式校验）→RIGHTS_PRE。
  - 最贴近样板：`FreightCheckHandler.java` 读 SKU 海外购标 `wareBaseInfoService.queryOverseaPurchase()`，命中 `!isSupportOverseaPurchaseExchange()` 即 `setError(ERROR_CODE_SUBMIT_NOT_SUPPORT_OVERSEA_PURCHASE)` 屏蔽；`WareCheckHandler.checkSpecialWare()`（引凤商品按 busiModel 屏蔽）、`AreaCheckHandler`（区域黑名单屏蔽）同构。
  - **jd-sep（老架构）**：JD Matrix SDK 扩展点（`IDomainAbilityExtension`+`@DomainAbilityExtension`），编排器 `ExchangeWareStandardServiceImpl.doExchangeStandard()` 顺序调 Ability→Ext：queryAndCheckWare→checkOverseaPurchaseAndGetFaxFromCache(`:595-619`，读SKU标+config开关+抛 ApiErrCodeException)→checkStock→checkMixPay 等。Ext 清单见 `jd-sep-paas-ext/.../extension/exchange/`。
- **业务翻译**：两仓都有成熟的"读某个SKU属性→按开关条件屏蔽兑换"机制，海外购屏蔽就是1:1可套用的活样板。币种屏蔽 = 复制海外购屏蔽套路：新增一个校验节点（fin-pm 加 `@CheckStep` handler 或在 WareCheck/Freight 内扩展；jd-sep 在 doExchangeStandard 增一步或复用 Ext）+ 新增 ResultCode/错误文案。
- **覆盖判断**：机制完全覆盖（复用海外购同款屏蔽扩展点）；只是屏蔽的"判断输入"（currency 字段/展示币种）需按 GE-1-01/02 补齐。

## GE-1-04 · 兑换粒度=一单一SKU（非购物车）

- **需求点**：屏蔽粒度落点
- **原始证据**：
  - jd-sep `jd-sep-api/.../param/ExchangeWareParam.java` 单值 `skuId/wareBusinessId/activityWareId/quantity`；
  - fin-point-mall `SubmitExchangeParam.java` 同样单 `skuId/wareBusinessId/quantity`（已含 `isOverseaPurchase`、`provinceId` 等）。
  - 入口分流：jd-sep `ForwardUtil.checkForwardConditionByExchangeOrderId`（按兑换单ID长度=16转发新商城），白名单外走老 Matrix 链。
- **业务翻译**：积分商城兑换提交是"一单一SKU"，不是购物车式多SKU。所以"SKU定价币种屏蔽"和"整单屏蔽"在**提交侧等价**（一单就一个SKU，拦SKU=拦单）。京豆PRD的两级粒度（展示币种→整单、SKU定价币种→单SKU）差异主要体现在**展示侧**（列表/详情/结算页多商品同时展示时，展示币种影响整页、SKU定价币种影响单商品）。
- **覆盖判断**：提交侧屏蔽粒度简单（拦单）；展示侧屏蔽需另look展示接口（本次未深查商品列表/详情展示链路）。

## GE-1-05 · 无多币种/全球售/HKD/汇率痕迹，仅有海外购基础

- **需求点**：现状基础盘点
- **原始证据**：
  - `HKD`/`MOP`/`globalSale`/`多币种`/`汇率`/`regionCode`：两仓零命中。
  - 已有基础=海外购(overseaPurchase/全球购)：fin-point-mall `WareBaseInfoService(Impl)`（二级缓存+RPC，`OutProductBaseFieldEnum.IS_OVERSEA_PURCHASE=112`）、`FreightCheckHandler`、DUCC 开关 `isSupportOverseaPurchaseExchange`；jd-sep `ExchangeWareStandardServiceImpl.checkOverseaPurchaseAndGetFaxFromCache` + `sepConfig.isSupportOverseaPurchaseExchange()`。git 佐证：`OutProductBaseFieldEnum` 最近提交 "全球购二级缓存+rpc调用"（origin/release）。
- **业务翻译**：积分商城当前完全没有多币种概念，商品定价隐含都是人民币。这个"多币种屏蔽"需求本质是**多币种项目落地前的防御性屏蔽**——在积分商城还没做多币种适配时，先把非人民币场景（展示币种非CNY/SKU定价币种非CNY）挡在兑换门外，避免用积分/京豆去兑一个非人民币定价的商品导致价值错乱/资损。海外购屏蔽是可参照的最近先例（同样是"某类特殊商品先挡住不让兑"）。
- **覆盖判断**：无冲突的存量多币种逻辑；海外购是可复用的机制先例。

---

## 综合 gap 判定（喂给 Step 4.5）

| 维度 | 现状 | gap | 初判档位 |
|------|------|-----|---------|
| 屏蔽机制（校验链挂载点） | ✅ 有海外购活样板（责任链/扩展点） | 无 | **复用** |
| SKU定价币种输入（currency字段） | ❌ 主数据不透出 currency | 需在 OutProductBaseFieldEnum 加 currency 透出（同 isOverseaPurchase 套路） | **配置/字段级**（偏配置，但依赖上游商品主数据真有 currency 值） |
| 展示币种输入（dongcontext） | ❌ 兑换链路拿不到展示币种 | 需上游透传展示币种入参 | **要改底层**（信号源头缺失，需接口层加入参+上游传） |
| 屏蔽粒度 | ✅ 一单一SKU，提交侧拦单简单 | 展示侧多商品屏蔽未深查 | 提交侧复用；展示侧待查 |

**关键张力**：机制可复用（海外购样板），但两个判断输入信号（currency 字段 + 展示币种）现状都不存在。其中"展示币种透传"涉及接口入参与上游改造，够到"要改底层"门槛 → 建议整体走 /design 把"信号从哪来、怎么透传、屏蔽挂哪个节点、展示侧要不要做"这条链设计清楚。详见 extract Step 4.5 判定 + 对抗结论。

---

## 对抗验证结论（Step 4.5 对抗 subagent，2026-09-13）

对抗验证者带 codegraph 独立查代码，推翻/下调了 4 条判定中的关键 2 条：

- **挑战1（机制复用）→ 部分推翻**：fin-point-mall 侧责任链复用成立，但新增 handler 非"加个类+注解"——`stepOrder` 是硬编码 List（`ExchangeOrderCheckChainFactory.java:32-82`），不在 List 里会被静默跳过，需改 4 处（新类+注解+StepType枚举+stepOrder插位，机械低成本）。**jd-sep 侧根本不是责任链**（是 `doExchangeStandard` 硬编码顺序方法流 `:236-459` + Matrix @Extension），"1:1套用"夸大，需改口径。
- **挑战2（展示币种，最关键）→ 推翻定位**：积分商城兑换在**结算页下游**（jd-sep `ExchangeWareHandler.doProcess` → `checkSwitchRule` → `rewardNewFinPointMall` → JSF `submitExchange`）。结算页/试算在上游 `jd-sep-web-client CurrentOrderController`，产出结算缓存 `SEP_BALANCE_HOME_USER_ACTIONS`，兑换侧只是读这份缓存。转发参数 `ExchangeApiParam` 无任何 currency/region/displayCurrency 字段，dongcontext 在兑换链零命中。**结论：展示币种整单屏蔽应在上游结算页/试算侧做（与京豆整单屏蔽同层），积分商城不需重复判断展示币种。原判定3"积分商城改底层拿展示币种"方向错了。**
- **挑战3（currency字段配置级）→ 下调**：`OutProductBaseFieldEnum` 加映射项形式可行，但前提是上游商品主数据真有 currency 字段——代码零证据（全仓 currency 全是硬编码 "CNY" 常量，`JdPayCurrencyEnum` 仅 CNY）。故"加映射即可"是乐观假设，很可能卡在上游商品中心先支持多币种，非纯配置级。
- **挑战4（现成总控）→ 确认+纠正**：`checkSwitchRule/checkSwitchRuleOld` 是路由开关（老vs新链路，按 businessType 白名单+activityWare 黑名单），无 SKU 维度、无币种维度，不能改造成币种屏蔽。真正可套的 SKU 级屏蔽样板是 `checkActivityWareExchangeRestriction`（人群包/黑白名单）与海外购 `FreightCheckHandler`。无现成币种总控，需新增校验节点成立。

**对抗后的净判定**：
1. 屏蔽机制：fin-pm 复用责任链成立；jd-sep 复用扩展点但非责任链，口径改为"仿海外购 checkOverseaPurchase 硬编码步"。
2. SKU定价币种 currency 输入：**下调为"依赖上游商品主数据有 currency 字段"**——上游有→配置级（加字段映射）；上游无→上游依赖（商品中心先支持多币种），不是积分商城单方能配的。
3. 展示币种整单屏蔽：**归属上游结算页/试算**，非积分商城域改底层。积分商城侧本次只做 **SKU 定价币种屏蔽**（提交侧拦单）。
4. 走 /design：原理由（积分商城透传展示币种）不成立。真正的"改底层/待确认"在两个上游未知项——①上游商品主数据 currency 字段是否就绪 ②展示币种整单屏蔽归属谁。**若本次范围仅积分商城 SKU 币种屏蔽且上游 currency 就绪 → 够不到 /design 门槛，仿 FreightCheckHandler 直接落地；若含上游两项 → 需先澄清归属再定 /design。**

**这引出全流程唯一最关键的待澄清点**（见 extract 问题清单）：**积分商城本次屏蔽的范围边界**——是只做"SKU定价币种非CNY→拦兑换"（本域可闭环、复用海外购样板），还是也要在积分商城侧做"展示币种非CNY→整单屏蔽"（对抗证明该信号在上游、本域拿不到）。这决定要不要拉上游一起改，破坏半径大且取决于项目分工。
