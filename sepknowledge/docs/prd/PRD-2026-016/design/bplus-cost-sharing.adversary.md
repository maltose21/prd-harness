# 对抗报告：bplus 促销成本分摊方案

> solution-design 强制两阶段对抗（查产出物 + 查思考过程）。对抗 subagent = 上下文干净 + 带 codegraph/git 的 Explore，prompt 交代"默认方案有错、尽力打穿、涉资损严查"。供 PM/元审核核对抗真做了两阶段。
> Round 1 对抗结论：**方案层致命洞 1 个（写入路径影响面错，漏 payAndScore 加价购入口）+ 中偏致命洞 2 个（salePrice 下游结算消费面低估、京东价手改约束缺位）** → 步内 loop 重做方案（判定层不翻案，gap 真实）。

## 阶段1 · 查产出物

### 致命洞 D1【影响面错误·资损】方案 §四"写入路径 3 条闭合且都过 checkCostDetail"可证伪为假
- **事实**：`checkCostDetail` 全局仅 2 个调用点（`ActivityWareAddHandler.java:133` / `ActivityWareUpdateHandler.java:118`）。但 `promoCostDetail` 真正落库 chokepoint 是 `ShopHandlerUtilService.buildActivityWare`（写入 `ShopHandlerUtilService.java:1920-1921`），它有 **4 个调用方**，其中两个是活动类型 4/5（POP/自营**加价购**）专用批量入口，**不调 checkCostDetail**：
  - `ActivityWarePopPayAndScoreAddHandler.java:125`（buildActivityWare）→ 只 `checkPromotionPrice`（:132），无 checkCostDetail `[已核实 git grep]`
  - `ActivityWareSelfMarketPayAndScoreAddHandler.java:137` → 同上（:149）
  - 对外 SOA `addPopSpuSkus`/`addSelfMarketSkus`（`SepShopActivityWarePayAndScoreServiceImpl.java:74-80`）
- **为什么严重**：活动类型 4/5 就是加价购，payAndScore 是加价购专用入口，与 bplus "自营/POP ERP 加价购加商品"高度重合。方案从 checkCostDetail 的调用方**正推**"影响面封闭"，漏了从写入点 buildActivityWare **反查**——方法性缺陷。
- **现状为何未爆**：payAndScore 的入参构建器 `ShopPayAndScoreHandlerUtilService.buildActivityWareAddParam:221-253` **没 setPromoCostDetail**，故经此路 promoCostDetail 恒 null 不写入。"恰好没喂数据所以不出事"。
- **风险**：bplus 若走加价购批量入口录入成本分摊 → buildActivityWare 照写、checkCostDetail 永不触发 → **金额一致性校验静默绕过 → 资损**。
- **处置**：回退补做——先定 bplus 录入入口（通用 `activity/ware/add` vs 加价购 `activityWarePayAndScore/add/*`）；若涉后者，M2b/M3 校验编排在 payAndScore 链路不存在，需额外补挂 checkCostDetail。**根因在方案层（影响面），不翻 extract 判定。**

### 中洞 D2【资损】决策4 把 salePrice 手改的下游消费面缩为 2 个 price 校验，实际直接进结算
- **事实**：`getSalePrice()` 手改后流入真实结算链路 `[已核实]`：
  - `PromotionBuilder.java:62` `createPromoParam.setPrice(activityWare.getSalePrice())` — 创建京东促销价基准
  - `JdPaasSubmitOrderServiceImpl.java:897` `salePrice.subtract(payAmount)` — 提单算促销优惠额 discount
  - `checkPromotionPrice`（Add/Update 均调）只拦"京东价<兑换价"，**不拦调高**
- **含义**：京东价手改改变**真实创建的促销价 + 提单 discount**，不是局部 2 个校验。决策4"中"置信偏高。
- **处置**：M4 正文补下游结算消费面；决策4 置信降"中偏低"，salePrice 多消费方进 §七研发确认。

### 中洞 D3【资损】京东价手改只列"待确认"、后端无强制约束，缓解力度不足
- **事实**：现有防线只拦一个方向——`checkPromotionPrice` 只拦京东价<兑换价，调高无约束；促销校验 `jdPrice=getSalePrice()` 自洽但不防操纵（`CostDetailValidator.java:82,95`）；前端 targetAmount=price−payAmount 也用手改值，同样自洽。运营可把真实京东价 100 改 200、兑换价 95 → "优惠"105 全额三方分摊补贴 → 虚高 100 资损，且该 discount 经 PromotionBuilder/提单进真实结算。
- **处置**："手改价不得高于 `renderWareActualPrice` 查出价"应改为**默认强制约束**，非可选待确认项。

### 中洞 D4【防御缺失】M2b 关京豆校验后，后端未拒绝 bplus 误传京豆明细
- **事实**：M2b 对 bplus 只跑促销、前端不展示京豆块，但后端无"拒绝 bplus 传 jingbeanCostDetail"校验。误传则京豆明细不校验直接入库并透传下游（`JdPaasSubmitOrderServiceImpl.java:469` 原样 toJSONString）。
- **处置**：M2b 补后端防御性拒绝。

### 小洞 D5【实锤瑕疵】C1 依赖的 SepConfig 默认值是空 list 非 [5901]
- `SepConfig.java:3468` `new ArrayList<>(5901)` 是**初始容量 5901 的空 list**，注释误导。5901 能录入全靠 DUCC 覆盖。不影响结论（DUCC 本就要配），但方案 C1 实锤措辞需订正。

### 小洞 D6【前端】两处取 businessGroup 字段名不一致
- `index.vue:1171` 用 `businessInfoAndConfig?.business?.businessGroup`，:977 用 `businessInfo?.businessGroup`。M5 放行改造需用对来源。

## 阶段2 · 查思考过程（reasoning 反驳）

- **决策1（分摊方模型，置信高）**：why 的 file:line 全对得上（枚举两值、两解析器 `values()` 全集、枚举仅两解析器引用均已核）。**但**取舍轴"影响面锁在两校验器内、封闭"只对"枚举扩值"成立，被外推成"整体改造封闭"，漏了写入/校验编排的 payAndScore 两路（D1）。置信对枚举部分成立、对整体偏高。
- **决策2（M2b 关京豆，置信高）**：站得住。`checkJinbeanCostDetailValidIfNotEmpty` 在 `exchangeScore>0 && 空` 抛 6045 已核；checkParam 保证 type 4/5 exchangeScore>0（`ActivityWareAddHandler.java:353`）。唯漏"关校验后后端未拒误传京豆明细"（D4）。
- **决策3（M3 白名单，置信高）**：无硬伤。"非京豆通 return false 跳过校验"实锤对（`CostDetailValidator.java:50-53`）；排除宽泛判据 `isPlusBusinessGroup` 合理。
- **决策4（京东价手改，置信中）**：**置信虚高**。why 只列 2 个 price 校验，严重低估——实际进 PromotionBuilder/提单 discount/多结算链路（D2）。诚实标了盲区但盲区实际范围远大于 reasoning 认知。资损本质"jdPrice 可被操纵调高"只在脚注提及，定级不足（D3）。
- **判定根因**：同意不翻案。gap 三处真实、无现成配置解法。根因在方案层（影响面错、salePrice 消费面低估），非判定层。

## 总结
- **有代码事实支撑的致命洞 → 回退重做方案（Round 2）**：D1 写入路径影响面错（漏 payAndScore 加价购入口）。根因方案层。
- **必做补充**：① 先定 bplus 录入入口（通用 add vs 加价购 payAndScore）→ 决定校验挂点；② 京东价手改改后端强制约束（不得高于系统查出价）；③ M2b 补后端拒绝 bplus 传京豆明细；④ 订正 D2 salePrice 下游结算消费面 + 决策4 置信；⑤ 订正 C1 实锤措辞（默认空 list）。
- **不翻 extract 判定**：要改底层成立。
