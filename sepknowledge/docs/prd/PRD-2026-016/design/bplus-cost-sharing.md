# 技术方案草案：bplus 业务组接入促销成本分摊（自营/POP 三方）

> ⚠️ 本文件是**供产研评审的草案**，非可开工终稿，不替代产研评审。技术判断来源已标注（实锤 `[from:]` / 推测 / 盲区），评审时重点核推测与盲区。
> 需求点来源：PRD-2026-016 extract/v3.md 需求点1（extract Step4.5 判"要改底层"）。

## 〇 需求与判定回溯
- 真实目的（剥离自带方案后）：**让新业务组 bplus 能像京豆通(5901)那样，在自营/POP ERP 活动加商品时录入现金促销成本分摊；但分摊方比京豆通多一方（自营+供应商、POP+商家），且成本分摊的目标总额可基于一个独立可改的"基准金额"算（默认取京东价，不碰真实京东价）。** 只做现金块，不做京豆积分收入分摊。
- extract 判定：**要改底层** `[from:extract Step4.5]`。gap：现有分摊方是"全局两值枚举 + 全集必present闭合校验"，无法表达"随自营/POP 变化的第三方"；且校验闸把促销/京豆两块无条件连调，bplus 只做现金会被京豆校验误拦。

---

## 一 现状层（这能力现在怎么实现）

**承载类（全实锤，均 jd-sep origin/release）：**
- 分摊方枚举 `CostDetailDepartNameEnum` — 仅 2 个全局值 `PLATFORM("platform")` / `DEPARTMENT("department")` `[from:jd-sep代码 CostDetailDepartNameEnum.java:5-12]`
- 促销成本校验器 `PromoCostDetailParser.parsePromoCostDetailAndSumCostAmount` — 解析 JSON + 求和 `costAmount` `[from:PromoCostDetailParser.java:36-55]`
- 京豆成本校验器 `JinbeanCostDetailParser` — 同构，求和 `jingbeanAmount` `[from:JinbeanCostDetailParser.java]`
- 校验编排 `CostDetailValidator.checkCostDetail(businessType, activityWare)` `[from:CostDetailValidator.java:34-45]`
- 入口放行 `SepShopActivityWareServiceImpl.addActivityWare/updateActivityWare` `[from:SepShopActivityWareServiceImpl.java:166-215]`
- 活动类型闸 `ActivityTypeEnum.isSupportCostDetail` = {POP加价购(4), 自营加价购(5)} `[from:ActivityTypeEnum.java:116-121]`
- 配置 `SepConfig`：`isJingBeanBusinessGroup(单值==5901)` `[from:SepConfig.java:3191]`、`isBusinessGroupSupportCostDetailInShopEndPoint(list)` `[from:SepConfig.java:3474]`
- 存储 `ActivityWare.promoCostDetail`/`jingbeanCostDetail` = 自由 JSON String 字段 `[from:ActivityWare.java:310-315]`
- 京东价来源：`ActivityWareAddHandler` 查 `renderWareActualPrice` → `param.setSalePrice(ware.getPrice())` **硬覆盖** `[from:ActivityWareAddHandler.java:191-199]`；AddParam **无**京东价入参 `[from:ActivityWareAddParam.java 全字段+BaseActivityWareEditParam.java:38 salePrice 仅出现在 base，由后端 set]`

**现状交互链（实锤）：**
1. shop 端提交 add/update → `SepShopActivityWareServiceImpl`：若"支持成本分摊活动 && 成本字段非空"，查 `isBusinessGroupSupportCostDetailInShopEndPoint`，不支持则抛 6046/6047 禁止 `[from:SepShopActivityWareServiceImpl.java:169-181]`
2. 进 `ActivityWareAddHandler`：查京东价覆盖 salePrice → `isSupportCostDetail(活动类型)` 通过则调 `checkCostDetail` `[from:ActivityWareAddHandler.java:132-133,199]`
3. `checkCostDetail`：`needCostDetailCheck`（京豆通业务组 && 京东价/兑换价非空）为 true → **无条件连调** `checkPromoCostDetailValidIfNotEmpty` **和** `checkJinbeanCostDetailValidIfNotEmpty` `[from:CostDetailValidator.java:37-44]`
4. 促销校验：京东价>兑换价（促销单）时，促销分摊必填且 `sum(costAmount)==京东价−兑换价`，否则抛 6042/6043 `[from:CostDetailValidator.java:79-98]`
5. 京豆校验：`exchangeScore>0` 时京豆分摊必填且 `sum(jingbeanAmount)==exchangeScore`，否则抛 6044/6045 `[from:CostDetailValidator.java:100-118]`
6. 格式校验两解析器：`costDetail.size()==CostDetailDepartNameEnum.values().length` 且枚举全集必present `[from:PromoCostDetailParser.java:58-74 / JinbeanCostDetailParser.java:62-79]`

**两仓核对：**
- jd-sep：录入/校验/枚举/活动类型闸全在此，是唯一真相源。
- fin-point-mall：**有下游透传代码但无枚举校验**——`JdPassSubmitOrderGatewayImpl` 把 `promoCostDetail`/`jingbeanCostDetail` JSON `parseObject`→`toJSONString` 原样塞 extMap 提单 `[from:fin-point-mall代码 JdPassSubmitOrderGatewayImpl.java:441-462]`。jd-sep 侧下游 `JdPaasSubmitOrderServiceImpl.java:469` 同为原样透传。

---

## 二 gap 层（诉求 vs 现状差哪一点）

**精确 gap（3 处）：**
1. **分摊方集合固定且全局**：`CostDetailDepartNameEnum` 只有 platform/department 两个全局值，且两解析器用 `values()` 全集做"长度相等 + 全present"闭合校验。bplus 要三方、且第三方（供应商/商家）随自营/POP 变——**现有模型无处表达"上下文相关的分摊方集合"**。
2. **校验闸判据是单值 + 促销/京豆强耦合**：`needCostDetailCheck` 用 `isJingBeanBusinessGroup`（单值 5901），bplus 进不去；即使进去，`checkCostDetail` 会连带跑京豆校验，而支持的活动类型全是加价购（`exchangeScore>0`），bplus 无京豆明细必被 6045 拦截 → 违背"只做现金"。
3. **无独立分摊基准字段**：成本分摊的目标总额现在只能用系统查出的真实京东价（`salePrice`）减兑换价，没有一个"可独立于真实京东价、单供成本分摊算账用"的基准字段。bplus 场景下系统查出的京东价不一定准，需要一个可改的独立基准。

**深查确认（★深查铁律）：** 已查全 `CostDetailDepartNameEnum` 全部引用（`git grep` 仅两解析器引用它 `[from:codegraph 查全]`）、查全 `SepConfig` 全部成本相关配置（3 个业务组开关 list，无任何"按业务组可配分摊方"机制）、起独立对抗 subagent 反问"有没有现成的按业务组可配分摊方被漏掉"——确认**无现成解法**，gap 真实。对抗同时打穿 3 处夸大：业务组放行=纯 DUCC、自营/POP 维度已现成、JSON 存储不用改。

---

## 三 改造层（要动什么）

> 顺现状层证据推，实锤打底、推测标清。分摊方模型是核心，其余是配套。

### 改动 M1 · 分摊方从"全局枚举"改为"按活动类型解析的集合"（核心）
- **改造方向**：把"分摊方 = `CostDetailDepartNameEnum.values()` 全局全集"改为"分摊方 = 按（业务组 + 活动类型自营/POP）解析出的期望集合"。
- 具体（`[推测:基于现状枚举+校验结构推,具体实现产研定]`）：
  - 分摊方枚举扩为 4 值：platform/department/**supplier(供应商)**/**merchant(商家)** `[from:extract 自决 deptName 取值]`。
  - 新增"期望分摊方集合"解析：京豆通(5901)→{platform,department}（维持现状）；bplus + 自营→{platform,department,supplier}；bplus + POP→{platform,department,merchant}。载体可以是"业务组×活动类型→分摊方集合"的配置或方法，替代 `values()` 全集假设。
- **依赖波及**：`PromoCostDetailParser.validateCostDetail` 的 `size()==values().length` 与"枚举全集present"两处校验（`[from:PromoCostDetailParser.java:58-74]`）改为"对齐上下文期望集合"。

### 改动 M2 · 促销校验器按上下文期望集合校验
- 把 `PromoCostDetailParser` 的全集校验参数化：传入"本次期望分摊方集合"，校验录入的 costDetail 恰好等于它。求和逻辑（`sum(costAmount)`）不变。

### 改动 M2b · 校验闸对 bplus 只跑促销、关闭京豆（Q1 落地，防误拦）
- `CostDetailValidator.checkCostDetail`：对 bplus **只调** `checkPromoCostDetailValidIfNotEmpty`，**不调** `checkJinbeanCostDetailValidIfNotEmpty`。京豆通(5901)维持两块都跑。
- 前端配套（M5）：bplus 表单不展示"积分收入分摊"块。
- **v2 补（对抗中洞 D4）**：后端补一道**拒绝 bplus 误传 jingbeanCostDetail** 的防御——关掉京豆校验后，若入参仍带京豆明细，当前会不校验直接入库并透传下游（`JdPaasSubmitOrderServiceImpl.java:469` 原样带出）。bplus 不做京豆，后端应显式拒绝而非静默放行，不能只靠前端不展示兜底。
- 依据：支持的活动类型 4/5 均加价购 `exchangeScore>0` `[from:ActivityTypeEnum.java]`，京豆校验遇空明细必抛 6045 `[from:CostDetailValidator.java:107-113]`。

### 改动 M3 · 校验闸判据从单值扩为白名单
- `needCostDetailCheck` 里 `isJingBeanBusinessGroup`（单值）改为"京豆通 或 bplus"的严格白名单判据（`[推测:新增 isCostDetailBusinessGroup(businessGroup) 之类,仅含5901+bplus]`）。
- **★必须与 M2b 联动**：判据放行 bplus 后，走的必须是"只促销"分支，否则等于把 bplus 卷进京豆校验。
- **资损红线**：不改此判据只加 C1 放行 list，会导致 bplus 录入被放行但 `needCostDetailCheck` 返回 false → 金额一致性校验被静默跳过（分摊和可对不上京东价−兑换价）→ 资损。

### 改动 M4 · 新增独立「成本分摊基准金额」字段（不碰真实京东价）
> **v3 语义订正（PM 定）**：不覆盖真实京东价 `salePrice`，而是**新增一个独立字段"成本分摊基准金额"**，只用于算成本分摊的目标总额。真实京东价、真实促销价、提单优惠额全不受影响——**原 v2 的 salePrice 结算链路资损（D2/D3/§5B③）因此不复存在**。
- **后端**：AddParam/UpdateParam 新增独立字段"成本分摊基准金额"（默认取系统查出的京东价 `ware.getPrice()`，运营可改，**允许高于京东价**）。**不改** `param.setSalePrice(ware.getPrice())` 那句——真实京东价照旧。
- **校验基准改指新字段**：`checkPromoCostDetailValidIfNotEmpty` 的 `expectedCost` 从 `jdPrice(=getSalePrice()) − exchangePrice` 改为 `成本分摊基准金额 − exchangePrice`（`[from:CostDetailValidator.java:82-95]` 是要改的点）。分摊总和对齐"基准金额 − 兑换价"。
- **默认值来源**：基准金额默认预填系统查出的京东价（`renderWareActualPrice` 照常查，只是不再硬覆盖到 salePrice 之外还要喂给新字段作默认值）。
- **无资损约束**：基准金额**允许高于京东价**（PM 明确）——因为它只影响成本分摊这本内部财务账、不影响用户实际兑换花多少钱，不存在"放大真实优惠→套现"的链路。原 v2"不得高于系统价"约束**取消**。
  - 唯一残留的软风险：基准金额填虚高会让平台/事业部/供应商被摊的内部成本虚高（财务归属失真，非资损）。处置=**软提示 + 留痕**（基准偏离系统查出京东价时给黄字提醒 + 记录改动），不硬拦截。

### 改动 M5 · 前端 fed.shop-brand 表单
- `shouldShowCostDetail()`：放行条件加入 bplus 业务组（现硬编码 `[5901]` `[from:index.vue:1171-1174]`）。
- 分摊方下拉/行数随活动类型切换：自营(activityOrderTypeForFront=11)→平台/事业部/供应商三行；POP(10)→平台/事业部/商家三行；方名固定不可选（现 options 硬编码 platform/department `[from:index.vue:769-801]`）。
- 新增"成本分摊基准金额"栏，默认填系统查出的京东价、可改、允许高于京东价；旁注说明"仅用于算成本分摊目标总额，不改真实京东价"。
- bplus 不展示"积分收入分摊"块（配合 M2b）。

### 配套（非 gap，实锤确认可直接用）
- **C1 放行**：DUCC `support.cost.detail.add.businessGroup` 加 bplus 业务组号 `[from:SepConfig.java:3465-3475]`。⚠️ 注意 `SepConfig.java:3468` 的 `new ArrayList<>(5901)` 是**初始容量 5901 的空 list**（非默认含 5901），5901 本身也靠 DUCC 配（对抗 D5 订正）。
- **C2 自营/POP 维度**：`ActivityTypeEnum` 4/5 + 前端 activityOrderTypeForFront 10/11 已现成，不新造 `[from:ActivityTypeEnum.java:116 / index.vue:1171-1174]`。
- **C3 存储/透传**：`promoCostDetail` 自由 JSON 承载三方，DB/PO 不改；jd-sep + fin-point-mall 两条透传均 `parseObject→toJSONString` 原样带出，无枚举校验，三方明细不丢 `[from:JdPassSubmitOrderGatewayImpl.java:441-462 / JdPaasSubmitOrderServiceImpl.java:469]`。

---

## 四 影响面层（改了碰倒什么）★

> **v2 修订（对抗 Round1 致命洞 D1）**：Round1 只从 `checkCostDetail` 调用方**正推**"影响面封闭"，漏了从写入 chokepoint `buildActivityWare` **反查**。本版补全写入路径全集——发现存在**平行写入路径绕过 checkCostDetail**。

**`git grep` 全量引用（禁止靠猜，逐个过）：**

### 4.1 改枚举的影响面 = 仅 2 处（封闭）
- **`CostDetailDepartNameEnum` 全部引用 = 仅 2 个校验器**（除自身定义）`[from:git grep 查全]`：
  - `PromoCostDetailParser.java:58,63,85` — 长度校验/全集遍历/合法性
  - `JinbeanCostDetailParser.java:63,68,91` — 同上
  - → 改枚举只碰这两个校验器。京豆解析器虽也引用它，但 bplus 走"只促销"分支（M2b）不进京豆解析器；京豆通仍两块都跑，枚举扩值须保证**京豆通期望集合仍解析为原两值**（回归要害，见 §五 5B②）。

### 4.2 promoCostDetail 写入路径全集（★★ 对抗致命洞，防绕过）
`promoCostDetail` 真正落库 chokepoint = `ShopHandlerUtilService.buildActivityWare`（写入 `ShopHandlerUtilService.java:1920-1921`）。它有 **4 个调用方，分两类**：

| 写入路径 | 入口 | 过 checkCostDetail? | 证据 |
|---------|------|:---:|------|
| 单条 add | `ActivityWareAddHandler` → `SepShopActivityWareServiceImpl.addActivityWare`（`activity/ware/add`）| ✅ :133 | `ActivityWareAddHandler.java:123,133` |
| 单条 update | `ActivityWareUpdateHandler` | ✅ :118 | `ActivityWareUpdateHandler.java:118` |
| 批量 add | `ActivityWareBathAddServiceImpl:550` → 注入 AddHandler → AddHandler.service | ✅（经 AddHandler）| `ActivityWareBathAddServiceImpl.java:56,129,550` |
| **加价购批量 add（POP/自营）** | `ActivityWarePopPayAndScoreAddHandler:125` / `ActivityWareSelfMarketPayAndScoreAddHandler:137`（`activityWarePayAndScore/add/pop`、`/add/selfMarket`）| **❌ 只调 checkPromotionPrice，无 checkCostDetail** | `ActivityWarePopPayAndScoreAddHandler.java:125,132`；`...SelfMarket...:137,149` |

- **现状为何未爆**：加价购路的入参构建器 `ShopPayAndScoreHandlerUtilService.buildActivityWareAddParam:221-253` **不 setPromoCostDetail**，故经此路 promoCostDetail 恒 null 不写入——"恰好没喂数据所以不出事"。`[from:已核实]`
- **本需求录入走哪条（实锤）**：现有成本分摊表单（`activityShopManage/index.vue`，`shouldShowCostDetail()` 所在）提交走 `addActivityGoods` → `activity/ware/add`（`index.js:170`）= **单条 add 路（过 checkCostDetail ✅）**。bplus 复用同一表单同一入口 → 主链路安全。`[from:fed.shop-brand index.vue:1533 / index.js:170]`
- **★遗留风险（必处置）**：加价购专用批量入口是活动类型 4/5（正是成本分摊支持的类型）的天然入口，**当前不过 checkCostDetail 只因入参没喂 promoCostDetail**。这是一层"靠上游不喂数据"的隐性防线，脆弱。bplus 上线后若有人给加价购批量入口补 promoCostDetail 入参（或运营从该入口录），金额校验被静默绕过 → 资损。**处置**：在 `buildActivityWare` 写入 chokepoint 或 payAndScore 两 handler 补挂 checkCostDetail（让校验挂在落库点而非分散在各入口），使所有写 promoCostDetail 的路径都必过校验。列 §七研发确认落点。

### 4.3 成本分摊基准金额字段（v3 订正，原"京东价 salePrice 手改"作废）
> **v2 曾误设计为"手改 salePrice"**，因此担心 salePrice 流入真实结算（`PromotionBuilder:62`/`JdPaasSubmitOrderServiceImpl:897`）造成资损。**v3 PM 定：不碰真实京东价，新增独立"成本分摊基准金额"字段**——salePrice 完全不动，上述结算链路不受影响，**该资损放大点消失**。
- 新字段只被 `checkPromoCostDetailValidIfNotEmpty` 一处消费（算 expectedCost），影响面回到最小、封闭。
- 真实京东价 `salePrice` 保持"系统查出硬覆盖"原样，`checkLinePrice`/`checkParam`/`PromotionBuilder`/提单 discount 全不受本需求影响。

**风险点（逐条）：**
- 缓存 key 迁移：无（成本分摊不走缓存，存 DB JSON 字段）。
- 并发原子性：无新增并发点（配置态录入，非兑换扣减）。
- 存量迁移：京豆通存量数据格式不变（仍两值），无迁移。
- 回滚对称性：不适用（无扣减/回滚，纯配置录入校验）。
- **枚举扩值全局副作用**：`CostDetailDepartNameEnum` 全局枚举扩为 4 值后，京豆通若仍走 `values()` 全集校验会错误要求 4 方 → M1 必须改"上下文期望集合"，否则打穿京豆通存量（§五 5B②）。
- **平行写入路径绕过校验**：见 4.2，加价购批量入口不过 checkCostDetail（要害）。

---

## 五 验证层（方案会不会崩）

### 5A · 自身失效扫描
- **STK 超卖**：不适用（不涉库存扣减）。
- **E6 幂等**：不适用（配置态录入，非兑换写；重复提交由现有活动商品新增/编辑幂等兜，本方案不新增写路径）。
- **LIM 限购绕过**：不适用。
- **CN5 逆向越界**：不适用（无退/取消链路）。
- **金额一致性（资损，核心）**：**需覆盖**——M3 判据必须让 bplus 走金额校验（`sum==京东价−兑换价`），不可只放行不校验。M2b 只关京豆校验、**不能连促销金额校验一起关**。已在改造层写明。
- **迁移/回滚对称**：不适用。
- **前后端分摊方同源**：**需补**——前端下拉方名与后端期望集合必须同源（同一份"业务组×活动类型→分摊方"定义），否则前端填了后端不认、或反之。建议后端接口下发分摊方集合，前端不硬编码。

### 5B · 放大扫描（审存量坑）★
- **触发判定**：本需求属"开新入口/扩复用面"（把成本分摊从 5901 一个业务组扩到 bplus + 分摊方从 2 扩到 3）→ 命中触发，必查。
- **存量坑①（判据放大）**：`needCostDetailCheck` 是促销校验闸的总开关，全链路共用。M3 若把判据写宽（如用某个宽泛的"是否 PLUS 业务组"list），会把**本不该做成本分摊的其他业务组**卷进强制校验 → 误拦其他业务组加价购商品。
  - **放大点**：判据从"精确单值 5901"放宽到"多业务组"，触发面从 1 个业务组扩大。
  - **缓解建议**：判据用**严格白名单**（仅 5901 + bplus 两个明确业务组号，DUCC 可配），灰度按业务组切；上线加"成本分摊校验触发业务组"维度监控，异常业务组被卷入立即告警。
- **存量坑②（全局枚举放大）**：`CostDetailDepartNameEnum` 扩值直接影响京豆通存量校验（两解析器用 `values()`）。
  - **放大点**：全局枚举从 2 值变 4 值，京豆通若仍走全集校验则被迫要求 4 方 → 存量京豆通商品编辑全部报错。
  - **缓解建议**：M1 必须把校验基准从"枚举全集 `values()`"改为"上下文期望集合"，并对京豆通回归验证（期望集合仍解析为原两值）；上线前用京豆通存量活动商品跑编辑回归。
- **存量坑③（v3 已消除）**：v2 曾因"手改真实京东价 salePrice"担心放大真实促销价/提单 discount。**v3 改为独立"成本分摊基准金额"字段、不碰 salePrice，此放大坑不复存在**。基准金额只影响成本分摊内部账，允许高于京东价（PM 定），唯一残留是"基准填虚高致内部成本归属失真"——非资损，软提示+留痕即可，不硬拦。

---

## 六 对抗结论（两阶段，详情落 adversary.md）
- 阶段1 查产出物：**致命洞 1（D1 写入路径影响面错，漏加价购 payAndScore 入口不过 checkCostDetail）+ 中洞 3（D2 salePrice 结算消费面低估 / D3 京东价手改约束缺位 / D4 关京豆后未拒误传京豆明细）+ 小洞 2（D5 SepConfig 默认空 list 实锤瑕疵 / D6 前端 businessGroup 字段名不一致）**。
- 阶段2 查思考过程（reasoning 反驳）：决策1 取舍轴"影响面封闭"被从"枚举扩值"外推到"整体改造"（漏 payAndScore）；决策4 京东价手改置信"中"虚高（salePrice 下游结算消费面远大于 reasoning 认知）。决策2/3 无硬伤。判定层不翻案（gap 真实，无现成解法）。
- 处理（**Round2 已修**）：① §四重做影响面——补 promoCostDetail 写入路径全集，点出加价购入口绕过校验，实锤本需求录入走单条 add 路（安全），遗留风险列处置（校验挂落库点）；② M4 补 salePrice 下游结算消费面 + 默认"手改价≤系统价"强制约束；③ M2b 补后端拒绝误传京豆明细；④ reasoning 决策4 置信降级、订正 D2；⑤ §七订正 C1 实锤（默认空 list）。**根因在方案层（影响面），已步内 loop 修复，未回弹 extract。**
- 残留分歧（交产研）：加价购入口补挂校验的落点——见 §七。
- **v3 后续订正（PM 定语义）**：M4 从"手改真实京东价"改为"独立成本分摊基准金额字段、不碰 salePrice、允许高于京东价"。**对抗 Round2 的 D2/D3（salePrice 结算链路资损）+ §5B③放大坑因此全部消解**——不碰 salePrice 就无结算资损。基准填虚高只影响内部成本归属（非资损），软提示+留痕即可。

---

## 七 需确认行动表

> 已过自决闸：代码事实能定的（枚举取值/透传能否承载/自营POP维度）已自决，不入表；UX（下拉切换/京东价栏可编辑形态）产品自定，不入表。下表只留"真需人定"的。全流程提问名额已用 2 个（Q1/Q2），剩余 ≤1——`[产品]` 项已无当场问名额，转"代拍+依据"；下表保留的是 `[研发]` 工程取舍 + 资损相关必须产研拍的点。

### 已自决（不入表，列出供审计）
- 供应商/商家 deptName = supplier/merchant（对齐现有小写英文风格）。
- bplus 不展示京豆收入分摊块（Q1 已定不做京豆）。
- 三方 JSON 经两条透传路径原样带出（实锤 `JdPassSubmitOrderGatewayImpl.java:441-462`，T3 消解）。

### 需人定（产研评审拍板）

| 确认点 | 原因（什么盲区/风险逼出的） | 交谁 |
|--------|--------------------------|------|
| **加价购专用入口（`activityWarePayAndScore/add/pop`、`/add/selfMarket`）是否需补挂 checkCostDetail** | 防绕过（对抗致命洞 D1）：这两条加价购批量入口写 promoCostDetail 但不过金额校验，现仅靠"入参不喂数据"兜。bplus 主录入走单条 add（安全），但该平行路是资损隐患。建议把校验挂到落库点 `buildActivityWare` 统一兜 | 研发 |
| M3 校验闸判据的白名单实现（新增 `isCostDetailBusinessGroup` 含 5901+bplus，还是复用 `support.cost.detail.add.businessGroup` list 做判据） | 多等价解需工程取舍；判据宽窄=资损/误拦放大风险（§五 5B①） | 研发 |
| 成本分摊基准金额填虚高的软提示口径 | 非资损（只影响内部成本归属失真）：基准偏离系统查出京东价多少给提醒、是否留痕。方案默认软提示+留痕、不硬拦、允许高于京东价（PM 定）| 产品+研发 |
| M2b 后端拒绝 bplus 误传京豆明细的实现 | 防御缺失（对抗 D4）：关京豆校验后若误传，京豆明细不校验直接入库透传下游 | 研发 |
| 京豆通(5901)两方分摊回归基线 | 存量放大风险：全局枚举扩值+校验改造不能改坏 5901 现状（§五 5B②） | 研发 |

---

## 八 方案结论（给产研的一句话）
- **核心改动**：把促销成本分摊的"分摊方"从"全局两值枚举 + 全集校验"改为"按业务组×活动类型解析的期望集合"（bplus 自营=平台/事业部/供应商，POP=平台/事业部/商家）；校验闸对 bplus 只跑促销金额校验、关掉京豆校验（并拒绝误传京豆明细）；**新增独立"成本分摊基准金额"字段**（默认京东价、可改、允许高于京东价、不碰真实京东价），目标总额与金额校验改用它；前端表单配套。
- **影响面**：改枚举仅碰 2 个校验器（封闭）；新增基准金额字段只被金额校验一处消费、不碰 salePrice（无结算资损）；promoCostDetail 有 4 条写入路径，本需求录入走单条 add（过校验，安全），但**加价购批量入口不过 checkCostDetail**（现靠"不喂数据"兜，需把校验挂到落库点堵住）。
- **主要风险**：① 资损——校验闸判据宽窄（误拦/漏校验）须严格白名单；② 资损——加价购平行入口绕过校验，须补校验落点；③ 存量——全局枚举扩值不能打穿京豆通两方校验，M1 必须用"上下文期望集合"。（原 v2"京东价手改放大结算"资损已因 M4 改独立字段而消除。）
- **工作量档次**：**中**。改动集中在 jd-sep 一仓（枚举+两校验器+校验闸+新增基准字段 + 加价购入口校验落点）+ fed.shop-brand 一个表单文件；无 DB 迁移/缓存/并发/回滚改造，不碰真实京东价故无结算链路波及；难点=分摊方按上下文解析的抽象 + 校验挂落库点统一防绕过 + 京豆通回归。
