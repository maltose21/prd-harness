# 推理轨迹 — 积分商城兑换·展示币种屏蔽（PRD-2026-024）

> 性质=决策思考链，对抗阶段2 的必查对象。file:line 级技术引用只进这里。deliver 不读。

## 方案决策

### 决策1：展示币种入参怎么加（extMap vs 正式字段）
- **选中**：jd-sep 走 extMap；fin-point-mall 加正式字段（SubmitExchangeParam）+ 对外 ExchangeApiParam 走 extMap。
- **why**：jd-sep `ExchangeWareParam` 两层都有 extMap（API 层 `ExchangeWareParam.java:148`、paas-ext 层同名 `:148`），且入口 `ExchangeWareHandler.doProcess` 用 `BeanUtils.copyProperties`（`:146`）自动透传，extMap 端到端可达、零字段改动。fin-pm 的 domain 层 `SubmitExchangeParam` 无任何 Map 扩展字段（`SubmitExchangeParam.java:8-206` 全正式字段），且转换类 `ExchangeOrderCommandApiImpl.buildSubmitExchangeParam`（`:83-194`）逐字段手工 set、不搬 extMap——所以 fin-pm 责任链要读到展示币种，SubmitExchangeParam 必须加正式字段。
- **取舍轴**：改动面最小 × 端到达无断链。两仓机制不同，各走各最省的路。
- **排除**：fin-pm "对外也加正式字段"——比走 extMap 多改对外契约，无收益，排除。
- **置信**：高（extMap 存在、BeanUtils 透传、转换类不搬 extMap 均实锤）。

### 决策2：屏蔽判断挂哪个位置
- **选中**：fin-pm 新增 `@CheckStep(CURRENCY_CHECK)` handler 插 check 链（就近 FREIGHT_CHECK 聚类）；jd-sep 在 doExchangeStandard 的 checkStock 之前插 checkCurrency；**转发路在 convertExchangeParam 补透传/或转发前拦**。
- **why**：屏蔽必须在扣减前。**扣减位置修正（对抗）**：check 链里的 STOCK_CHECK/POINT_CHECK 是预校验不是扣减（StockCheckHandler.activityWareStockPreCheck :72-74 注释"兑换单id还未生成"、PointCheckHandler.getUserPointBalance :48-50 只查余额），**真扣减在整条 check 链后的 Saga**（ExchangeOrderDomainService.java:94-96）。故 handler 插 check 链**任意位置**都在扣减前，就近海外购是为聚类可读，非扣减前提。
- **取舍轴**：语义正确（扣减前，check链任意处满足）× 与同类屏蔽就近聚类。
- **排除**：无（插位无强约束）。
- **置信**：中（"扣减在Saga、check链在其前"实锤；具体插位无唯一解、不影响正确性。原标"高"是基于错误的"必须插FREIGHT与STOCK间"伪精度，已撤）。

### 决策2b：转发拓扑必须堵三点（对抗新增）
- **选中**：屏蔽覆盖三条链——jd-sep老链路本地校验 + fin-pm责任链 + jd-sep→fin-pm转发路透传。
- **why**：doProcess:138 命中白名单即转发 fin-pm 并 return，走不到 jd-sep 本地 checkCurrency（:188分支）；convertExchangeParam:460-505 不 copy extMap → fin-pm 收币种null → fail-open 放行 → 白名单人群屏蔽落空。灰度期白名单内人群正是转发人群，漏这条=灰度期屏蔽形同虚设。
- **取舍轴**：覆盖完整性（不能有人群漏屏蔽）压倒改动量。
- **置信**：高（转发/return :138、convertExchangeParam 不搬 extMap :460-505 均实锤）。

### 决策3：错误码/开关仿海外购
- **选中**：错误码仿 fin-pm `ResultCodeEnum P-4023`、jd-sep `SepApiResponseEnum 4023`（两份都加）；DUCC 开关仿 fin-pm `WareBaseInfoConfig.isSupportOverseaPurchaseExchange`、jd-sep `SepConfig @LafValue`。
- **why**：海外购屏蔽是同构的"读属性→开关→屏蔽"，其错误码/开关是现成模板，仿建成本最低、风格一致。
- **取舍轴**：复用成熟模板 × 风格一致。
- **置信**：高（模板 file:line 实锤）。

### 决策4：降级取向（入参缺失/异常）
- **选中**：展示币种缺失/空 → 视为CNY放行（fail-open）。
- **why**：这是**整单**屏蔽，误挡代价=挡住一个正常人民币用户的全部兑换（面大）；而展示币种非CNY是多币种上线后的小众场景。整单误挡 > 漏挡的代价。⚠️与SKU级定价币种屏蔽取向相反（那级宜fail-closed，因单品误挡面小、且防的是真资损）——但SKU级本次PM明确不做。
- **取舍轴**：整单误挡面 vs 漏挡资损。此需求整单误挡面压倒。
- **排除**：fail-closed（缺失即屏蔽）——会把没传币种的存量端全挡住，误伤面太大，排除。
- **置信**：中（取向是产品判断，非代码事实；已标"研发若认为漏挡有资损则回退fail-closed"）。

## 判定根因（为何是"要改底层"而非复用/配置）
- 展示币种是**未上线新功能的全新信号**——现状代码无 currency/展示币种入参（`ExchangeApiParam` 无此字段实锤）、兑换链 dongcontext 零命中。屏蔽"机制"虽有海外购样板可仿，但"输入信号"要新增接口入参+端透传+两仓打通，够到接口签名变更门槛→要改底层。这不是"复用现成能力"（信号根本不存在），也不是"配置"（不是配个值的事）。
