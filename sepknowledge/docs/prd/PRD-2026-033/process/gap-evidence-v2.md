# PRD-2026-033 gap 判定证据链 v2（增量取证后更新）

> 承接 `gap-evidence-v1.md`。本版由一次独立知识库检索（Explore 子 agent，穷举式）补充，**修正 v1 的三处判定**并新增一个此前漏掉的真实缺口。
> raw 技术标识只落本文件；extract/draft/deliver 正文均为业务语言。

## 一、对 v1 判定的修正（重要）

| 项 | v1 判定 | v2 修正后 | 原因 |
|---|---|---|---|
| N3 服务范围判定 | 配置/待研发定档 | **配置（明确）** | 现状已有「区域限购 + sku 级专属地址文案」能力，配 sku 清单即生效，连文案都现成 —— 证据 E15 |
| N7 生效范围识别 | 配置（依据读书资格校验的"配置清单"先例） | **配置（证据升级）** | 直接同类现成机制就是 sku 清单配置，不必类比读书 —— 证据 E15 |
| N1「洗衣属权益类、发放后不可回滚」 | 作为硬依据引用 R012 | **降级为待研发确认** | 洗衣的商品类型码在知识库中**零记录**，不能据"权益类"反推 R012 适用 —— 证据 E16、E17 |

## 二、新增缺口（v1 漏掉，需进 v2 需求点）

### G-NEW-1 兑换成功后改收货地址可绕过本次准入限制

- 现状能力存在：`domains/finance/knowledge/error-codes.md:215-217`
  - `P-5002 | 该商品不支持修改地址`
  - `P-5003 | 只能修改一次收货地址`
  - `P-5004 | 当前兑换状态不能修改收货地址`
- 现状链路存在：`architecture/frontend-context/jdreact-client/address-list.md`
  - `改单换址（带 exchangeId，从已生成兑换单进）：点地址 → 弹"仅修改一次"确认框，确认后调收货地址修改，回订单详情`
  - 后端能力：`SEP_UPDATE_RECEIVE_ADDRESS`（`receiveAddress`），注记 `改单仅允许一次`
- 风险推演：本需求只在**提单**环节做地址准入。若洗衣兑换单允许改地址（即不命中 P-5002/P-5004），用户可先用常用地址提单成功、再改到非常用地址或未覆盖区域，**地址限制被旁路**，且改单后权益已发放、不可回滚（若洗衣属 R012 类）。
- 因子定位：CN9「多入口收口防旁路套利」 + AMEND 族（AM1 可改要素/可改窗口、AM2 改后重校验）。
- 处置：进 draft v2 作为功能规则（改单入口须复用同一准入判定）+ [研发] 确认洗衣兑换单当前是否允许改地址。
- **此项 v1 完全漏掉**，由 v2 检索发现；属"同一限制的多入口一致性"缺口，不是技术细节。

## 三、新增证据条目

### E15 区域限购 + sku 级专属地址文案（现成能力，N3/N7 直接复用）
- 位置：`domains/finance/knowledge/architecture/code-context/fin-point-mall.md:266`
- 原文：`区域限购新增特定 sku 专属错误文案 P-8025（"当前地址尚未覆盖该服务"，ducc limit.error.sku.list 命中生效），区别于通用 P-8024` `[from:代码 ResultCodeEnum.java:244；AreaCheckHandler.java:241-244]`
- 码表侧：`error-codes.md:293-294`
  - `P-8024 | 抱歉，当前地址不可兑换或达到兑换上限`
  - `P-8025 | 当前地址尚未覆盖该服务 |（区域限购未通过且 sku 命中 ducc limit.error.sku.list 时的专属文案，2026-07 新增）`
- 意义：
  1. "地址未覆盖服务"的**判定 + 专属文案 + sku 级生效开关**三件事现状都已具备，洗衣只需把对应 sku 配进该清单；
  2. 直接印证 N7 的"按商品清单生效、不按金额推断"是现状既有做法（不是类比推断）；
  3. 该能力挂在区域校验处理环节，与 E1 的 16 步校验链「区域」步一致。
- 遗留确认：该机制的区域覆盖数据来源是否能表达"洗衣服务覆盖范围"（而非通用区域限购），属 [研发] D1。

### E16 洗衣权益在知识库中的记录状况（负向证据，穷举）
- 全库「洗衣/洗鞋」命中仅 4 处，均非商品类型事实：
  - `domains/finance/skills/sep-scope-filter/SKILL.md:46` —— `权益本身：plus生活服务包洗车/家政/洗衣履约 → 权益中心；但"积分兑换/退分/库存"在积分商城内`（域边界规则）
  - `domains/finance/knowledge/requirement-type-spines.md:237` —— 历史 PRD 类型标注行「二期洗衣洗鞋跳转性能」，**无正文**（`prd-archive/` 仅含 .gitkeep）
  - `domains/finance/knowledge/judgment-cards/finance-jdg-004.md:23` —— 售后状态诉求的列举转述
  - `docs/prd/PRD-2026-032/extract/original-input.md:27` —— 范围排除行「洗衣兑换 TOP5 地址限制（BRD 2.4-2）| ❌ 不在本次范围」
- 结论：洗衣的**商品类型码、配送方式、是否需收货地址、能否取消**四项**均未找到**，不得推断。

### E17 新链路真实兑换范围（9 类权益处理器）
- 位置：`applications/exchange/knowledge/business-rules.md:144-157`；同源 `architecture/code-context/fin-point-mall.md:73-83`
- 清单：SKU(1) / COUPON(2) / EXPRESS(24) / ASK_DOCTOR(25) / READ_BOOK(26) / HEALTH_CHECK(27) / JD_PAY_COUPON(28) / PLUS_COOPERATOR(29) / PLUS_COUPON_PACKAGE(30)
- 原文：`商品类型枚举共 27 类，但当前仅以上 9 类接入了权益处理器，其余类型在新链路提交时会因"未找到权益适配器"而失败——这 9 类可视为新链路当前的真实兑换范围`
- 另：`docs/prd/PRD-2026-023/process/gap-evidence-v2.md:92` —— `type30 生活服务包（PLUS_COUPON_PACKAGE）下发走另一个 SDK LifeServiceRpc → 异业 type29 与生活服务包 type30 是两个不同下游服务`
- 意义：洗衣若走新链路必落 9 类之一（最可能 29 或 30），但**具体落哪类无记录** → 影响"是否可取消/是否需地址"的判断，故 N1 的不可回滚依据必须降级为待研发确认。

### E18 生活服务包业务组编码与风控通道（范围限定机制）
- 位置：`architecture/code-context/fin-point-mall.md:254-257`
- 原文：
  - `风控查询双通道路由：生活服务包业务组（ducc life.service.businessGroup 默认 7007）且非优惠券走 plusPointTransaction 专用通道，其余走 simple_activity` `[from:代码 RiskServiceGatewayImpl.java:42-48]`
  - `另有五个业务组白名单配置，默认均只含生活服务包业务组 7007` `[from:代码 DuccConfiguration.java:820-848,887-911]`
  - `既有 ERP/异业/支付券三个风控白名单从仅 5901 扩容为 5901+7007`
- C 端侧：`frontend-context/jdreact-client/settlement.md:100` —— `PLUS 店(7007/5901) → 先弹二次确认框`
- 意义：①"按业务组维度限定生效范围、不全局开启"有现成机制与现成编码；②生活服务包业务组 = 7007。

### E19 伊藤隔离的具体依据（自查升级为可核查）
- 类型隔离：`docs/prd/PRD-2026-022/process/gap-evidence-v1.md:64-71` —— `ExchangeWareTypeEnum.java:46 GIFT(17,"伊藤商品") vs :59 PLUS_COOPERATOR(29)`；`处理器隔离：RightsServiceImpl.java:47 rightsHandlerFactory.getInstance(wareType) 按类型分发`；`库存隔离：伊藤独立库存在 jd-sep 专用服务 CIYServiceImpl、GiftCardServiceImpl、PreYtWareStockHandler，与 PLUS异业无交集`
- 业务组隔离：`frontend-context/man-fe/permission-list.md:16` —— `业务组"伊藤"（编码 2025）为父子店`
- 既有同类结论写法：`docs/prd/PRD-2026-023/draft/v2.md:181`、`docs/prd/PRD-2026-032/draft/v1.md:262`
- 意义：本需求伊藤自查可给出**双隔离**依据（业务组 7007 vs 2025；商品类型不同、处理器与库存链路不同），不是一句空话。

### E20 灰度链路归属不可断言
- `docs/prd/PRD-2026-023/extract/v2.md:18` —— `异业权益(类型码29)兑换主要走 fin-point-mall 新链路`
- `docs/prd/PRD-2026-031/process/gap-preliminary-v1.md:12` —— 把`生活服务包本次必走某条链路`明确列为**不可推断项**
- 分流判据：`docs/prd/PRD-2026-023/process/gap-evidence-v2.md:89` —— `ForwardSwitchUtilService.checkSwitchRule() 按 DUCC rewardFinPointMallSwitch + 业务白名单 rewardBusinessTypeWhite + pin 白名单 rewardPinWhite + pinRatio 灰度分流`
- 意义：draft 不得断言"洗衣一定走新链路"。架构归属须写成"入口在兑换枢纽按灰度分流；判定随兑换链路生效，两条链路都需覆盖"——否则灰度未命中时限制失效（**漏覆盖风险**，进 draft v2 [研发] 项）。

### E21 「TOP5 / 常用地址 TOP N / 地址白名单」零命中
- 全库字面 0 命中（除 PRD-2026-032 范围排除行）。既有近邻机制只有：非常用地址验资拦截（见 v1 E10）、区域限购（E15）、地址条数过多提示（无具体数值）。
- 意义：**"5" 这个数值在现状中无任何承载**。draft 按"是否常用地址"二值口径收敛是唯一有现状支撑的写法；若业务坚持"恰好 5 条"，属新增能力（需新建常用地址列表查询 + 数量口径定义），须单独排期。

### E22 新鲜度状态
- `docs/prd/PRD-2026-032/process/grounding-and-traceability.md:209` —— `code_context / architecture / frontend_context 的 TTL 均为 30d`，知识库最近提交 2026-11-20，兑换模块 2026-11-03 sync-core 增量（`_meta/kb-status.md:29`）
- 处置：TTL 内但同批 PRD 已约定把 `[from:代码]` 事实写成「现状（待研发复核）」，不写「已支持/已确认/复用现有」。**draft v2 全面按此措辞**，并保留 D1/D2/D5 三项必须研发复核。

## 四、取证限制（沿用 v1 并补充）

| 限制 | 说明 |
|---|---|
| 未执行 codegraph 实时取证 | 两版均只检索本地知识库，未在 `~/jd-repos/<repo>` 对 `origin/release` 实时核验。E15 的 sku 清单机制、E18 的业务组配置、G-NEW-1 的改地址限制是否对洗衣生效，均须研发或 `/sync-core` 复核 |
| 洗衣商品类型未坐实 | 见 E16，四项基本属性均未找到；draft v2 已把依赖该结论的表述全部降级 |
| 洗衣链路归属未坐实 | 见 E20；draft v2 要求判定对两条链路都生效 |
