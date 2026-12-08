# 技术方案草案：价格风控删除权限下沉到活动商品维度

> ⚠️ 本文件是**供产研评审的草案**，非可开工终稿，不替代产研评审。技术判断来源已标注（实锤/推测/盲区），评审重点核推测与盲区。
> 对应需求：PRD-2026-021 改进点2。基准分支：jd-sep `origin/release`。

## 〇 需求与判定回溯
- **真实目的**：让商家在活动商品维度自己决定"这个商品对应的促销要不要防价格风控删除"，而不是像现在这样全店按业务组一刀切。默认防删（更安全），商家可主动开放。
- **extract 判定**：**要改底层**（gap：删除权限只有业务组级一个注入口，缺活动商品维度的配置字段 + 前端控件 + 透传链路）`[from:extract Step4.5]`
- **为什么要改**：促销被价格风控删→兑换失败→用户进线投诉，商家需要按商品自主控制这个风险。

## 一 现状层（删除权限现在怎么定）

- **促销创建链路**：shop controller → soa handler → `ActivityWareServiceImpl`/`ActivityServiceImpl` → `PromotionBuilder.buildCreatePromoParam` → `PromotionManangerImpl.createPromo`。`[from:jd-sep代码 ActivityWareServiceImpl.java:685, ActivityServiceImpl.java:1197]`
  - 新增活动商品：`insertActivityWareUpdateWareStock`(:527) 落库后 :585 调 `addPromotion`(:653) → :685 建促销。
  - 编辑已开始活动/批量完成：`ActivityServiceImpl.java:1197`。
- **删除权限当前判定**（`PromotionManangerImpl.java:447-449`）：`[from:jd-sep代码]`
  ```java
  promoTO.addExtInfo("promoOtherSourceDeletable", "0");   // 其他来源删：恒传"0"=防删，无条件
  if (sepConfig.isBusinessGroupSupportPromoNotDeleted(createPromoParam.getBusinessGroup())) {
      promoTO.addExtInfo("promoRiskSourceDeletable", "0"); // 价格风控删：仅业务组命中白名单才传"0"=防删
  }
  ```
- **两个参数语义**（无独立文档，由参数名 + 上下文判定）`[推测:基于参数名Other/Risk + 传参逻辑,未见独立注释]`：
  - `promoOtherSourceDeletable`=其他来源（促销中心运营/他人）删，现**恒防删**。
  - `promoRiskSourceDeletable`=价格风控系统删，现**仅业务组白名单内防删**。
- **业务组白名单现状**（`SepConfig.java:3481-3488`）：`@LafValue("support.promo.not.deleted.businessGroup")`，`isBusinessGroupSupportPromoNotDeleted(businessGroup)` 判断业务组是否在名单内。**代码默认值 `new ArrayList<>(5901)` 是初始容量参数、不是元素**，即**默认白名单为空**——除非 DUCC 线上另配。`[from:jd-sep代码 SepConfig.java:3481]` ⚠️ 注释写"默认加京豆通"与代码不符，线上真实白名单需查 DUCC `⚠️[需确认:研发]`。
- **businessGroup 取值粒度**：`PromotionBuilder.java:47 createPromoParam.setBusinessGroup(business.getBusinessGroup())` —— 取自**店铺**，非商品。builder 全程不读 activityWare 的 ctlFlag/extInfo。`[from:jd-sep代码 PromotionBuilder.java:47]`
- **只有会建促销的活动商品才涉及删除权限**：`checkNeedSkipCreatePromotion`(:735-751) 对 0元单/指定价格订单/非ERP订单/提单价≥京东价 都跳过建促销。`[from:jd-sep代码 ActivityWareServiceImpl.java:735-751]`

## 二 gap 层（诉求 vs 现状差哪一点）

- **精确 gap**：删除权限的决策维度错位——现状是**店铺业务组级**（`createPromoParam.getBusinessGroup()` 查白名单），诉求要**单个活动商品级**（每个商品自己的开关）。
- 差三样东西：
  1. 活动商品维度存"是否防风控删"的字段（现状活动商品对象里没有）；
  2. 前端单选控件 + 该值从前端透传到后端保存；
  3. 促销创建时读商品级开关，替代/叠加现在的业务组白名单判定。
- **深查确认**：已查全 `promoRiskSourceDeletable`/`promoOtherSourceDeletable`/`isBusinessGroupSupportPromoNotDeleted` 全仓引用（仅 3 处），确认无"命名不直觉的商品级删除权限开关"被漏。`[from:codegraph 查全]`

## 三 改造层（要动什么）

改动顺着现状链路，分四处（存储→前端→透传→判定）：

1. **存储：复用活动商品 ctlFlag 空闲位**（不建表、不加列）`[from:jd-sep代码 ActivityWareFlagBitEnum.java 全枚举]`
   - `ActivityWareFlagBitEnum` 现用位 index=0,1,4,5,6,7,8,9，**空闲 index=2、3**。新增一个位如 `PROMO_RISK_NOT_DELETABLE(2)` 存"是否防风控删"。
   - 同类布尔开关（免邮 FREE_SHIPPING、实名 REAL_NAME 等）全走 ctlFlag，此方案贴合现状用法。extInfo（`ActivityWareExtInfoEnum` 仅 1 个 key、存 JSON DTO）适合复杂结构，布尔开关用 ctlFlag 位更轻。`[推测:基于同类开关惯例,未验证具体位赋值]`
   - 写入复用现有机制 `ShopHandlerUtilService.java:493 getCtlFlagMap(param)` 加一行、handler `setCtlFlag(buildActivityWareFlag(...))`；读取 `isOpen(ctlFlag, PROMO_RISK_NOT_DELETABLE)`。`[from:jd-sep代码 ShopHandlerUtilService.java:493]`
   - **⚠️ 编辑覆盖写约束（对抗查出，必守）**：shop 编辑链 `getCtlFlagMap` 是**从 param 布尔整体重建 ctlFlag、覆盖写、不 merge 旧值**（`buildFlag` 从 0 累加）。所以新位**必须同步加进 `getCtlFlagMap` + `BaseActivityWareEditParam`**，否则编辑任意活动商品时新位被写 0、配置丢失。`[from:jd-sep代码 ShopHandlerUtilService.java:493, BitOptEnumTool.java:14]`
   - **⚠️ man/shop 双写路径分裂（对抗查出，必处理）**：man 端编辑 `ActivityController.java:719/990` 走 `setCtlFlag(oldActivityWare.getCtlFlag())` 整体拷贝、**不经 getCtlFlagMap**——若只改 shop 链，man 端改该开关不生效。两条写路径都要覆盖，或明确开关只在 shop 端配置。`[from:jd-sep代码 ActivityController.java:719/990]`

2. **前端：加单选控件**（前端 fed.shop-brand，见 draft 落交互）
   - 活动商品新增/编辑表单加"是否允许价格风控删除"单选，默认关闭=防删。仅在会建促销的活动商品展示（真ERP+提单价<京东价）。

3. **透传：入参加字段**`[from:jd-sep代码 BaseActivityWareEditParam.java:198-255]`
   - `BaseActivityWareEditParam`（新增/编辑共用父类）已有一批同型开关（freeShipping/realNameVerification/exchangeRestriction/exchangeCancelNotRollbackStock），仿照加一个布尔字段。
   - 透传链成熟：controller `ActivityWareController.java:37/46` → soa `SepShopActivityWareServiceImpl.java:166/191` → handler（`getCtlFlagMap` 写位）→ service。

4. **判定：促销创建读商品级开关**`[from:jd-sep代码 PromotionManangerImpl.java:447-449, CreatePromoParam.java:19-46]`
   - `CreatePromoParam` 现无删除权限字段（字段清单 :19-46），**需新增一个字段**承载商品级开关值。
   - `PromotionBuilder.buildCreatePromoParam` 从 activityWare 读 ctlFlag 的新位，set 进 CreatePromoParam。
   - `PromotionManangerImpl:448` 判定条件从"业务组白名单命中"改为"商品级开关=防删"（叠加或替代业务组逻辑，见 §七需产研定优先级）。
   - `promoOtherSourceDeletable`（其他来源删）**不动**，保持恒防删——需求只针对"价格风控删"。`[from:T5 语义判定]`

- **依赖波及**：`buildCreatePromoParam` 的两个调用点（`ActivityWareServiceImpl:685`、`ActivityServiceImpl:1197`）都走同一 builder，改 builder 一处两点都覆盖。`[from:codegraph callees]`

## 四 影响面层（改了碰倒什么）★

- **波及面收敛（关键正向事实）**：`promoRiskSourceDeletable`/`promoOtherSourceDeletable`/`isBusinessGroupSupportPromoNotDeleted` 全仓**仅 3 处引用**，改动高度集中在促销创建这一条链路。`[from:codegraph 全仓 grep 仅3处]`
- **要害点（逐个过）**：
  - `ActivityWareServiceImpl.java:685` addPromotion（新增活动商品建促销）— 走 builder，覆盖。
  - `ActivityServiceImpl.java:1197`（编辑已开始活动/批量完成建促销）— 走同 builder，覆盖。**编辑=删了重建促销**（`updatePromotion:1141` = deletePromo + createPromo），必过新判定、不绕过；但仅 ERP 执行、activityWare 从 DB 重查，开关在编辑生效依赖新位已正确落库（见下 E 风险）。`[from:jd-sep代码 ActivityServiceImpl.java:1141-1197 对抗核实]`
  - `PromotionBuilder.java:32-64` — 加读 ctlFlag + set 新字段，是改造集中点。
  - `CreatePromoParam.java:19-46` — 加字段。
  - `ShopHandlerUtilService.java:493 getCtlFlagMap` — 加一行写位。
  - `ctlFlag` 读写点 `ActivityWareServiceImpl.java:987/1154/1162`（编辑回填 oldCtlFlag）— 新位随现有位图一起读写。
- **风险点**：
  - **存量语义翻转（最大风险，见 §五 5B）**：白名单默认空→存量商品现在多为"允许风控删"，新默认改"防删"是行为反转。
  - **⚠️ ctlFlag 编辑覆盖写 + man/shop 双写路径分裂（对抗查出，中等洞）**：shop 编辑链 ctlFlag 整体重建覆盖写（不 merge），新位必须同步进 getCtlFlagMap + 入参对象，否则编辑时被写 0；man 端编辑走另一条整体拷贝路径、不经 getCtlFlagMap，两条路径需一并处理或明确开关仅 shop 端配置。这直接决定开关在编辑场景能否生效。`[from:jd-sep代码 ShopHandlerUtilService.java:493, ActivityController.java:719/990]`
  - ctlFlag 位 index=2 历史脏数据占用 — 对抗已核实**无占用**（全仓无 bit 2 魔数运算），此盲区收窄。`[from:对抗核实]`

## 五 验证层

### 5A · 自身失效扫描（方案自己会不会崩）
- **STK 超卖**：不适用（不碰库存）。
- **E6 幂等**：不适用（开关是配置态写，不是消费写；同一保存重复提交幂等由现有活动商品保存链路保证，本方案不改该语义）。
- **LIM 绕过**：不适用。
- **CN5 逆向**：不适用（不碰兑换逆向）。
- **迁移**：**需补**——见 5B 存量语义翻转，是本方案主要风险。另 ctlFlag 编辑覆盖写（§四 E）需保证新位在 shop/man 两条编辑路径都正确落库，否则开关配了不生效（实现约束）。
- **回滚对称**：方案是"加一个配置位+传参分支"，无状态机、无补偿，回滚=去掉传参分支恢复业务组判定，对称简单。

### 5B · 放大扫描（存量坑）★
- **触发**：本需求"把店铺级判定改成商品级"属**放开限制/改判定口径**类，命中放大扫描。
- **存量坑**：现状白名单默认空（`SepConfig.java:3481 new ArrayList(5901)` 是容量非元素）→ **存量绝大多数活动商品的促销现在都是"允许价格风控删"**（promoRiskSourceDeletable 不传）。
- **本需求怎么放大它**：改成商品级开关 + 默认关闭=防删后，**存量已建但未来重建促销/新建的商品会从"可删"翻转成"防删"**。防删本身更安全（促销不会被风控误删导致兑换失败），但这是**全店默认行为的静默反转**，可能：①让原本该被风控删的低价促销删不掉（风控失去对这批促销的处置权）②与京东价格风控团队的现有预期冲突。
- **缓解建议（≥1条，必写）**：
  1. **存量不追溯**：新开关只对"改造上线后新建/编辑的活动商品"生效；存量已建促销不批量改删除权限，避免一次性翻转全店。
  2. **灰度 + 监控**：上线先灰度部分店铺，监控"促销被风控删除数量"变化，异常告警。
  3. **保留业务组白名单作兜底/过渡**：商品级开关未显式设置时回落业务组白名单老逻辑（见 §七优先级待定），而非一刀切默认防删。
  4. **与价格风控团队对齐**：防删促销增多会改变风控侧可处置范围，需跨团队知会（越界协作项，§七）。

## 六 对抗结论（两阶段，详情见 adversary.md）
- **阶段1 查产出物**：致命洞 0 / 中等 1（E）/ 小 0。
  - 两个方案地基**独立核实为真**：A ctlFlag 空闲位 2/3（全仓无 bit 2/3 魔数占用）、B 白名单默认空（`new ArrayList<>(5901)` 是初始容量非元素、`@LafValue` 注释"默认加京豆通"与代码不符、代码为准）。C/D 对，F 波及面仅 3 处属实。
  - **G 对方案有利**：编辑=删了重建促销（`updatePromotion:1141`=deletePromo+createPromo），必过新判定、不绕过。
  - **中等洞 E**：编辑 ctlFlag 整体覆盖写（不 merge）+ man/shop 双写路径分裂——新位必须同步进 getCtlFlagMap+入参对象、两条写路径都处理，否则编辑时开关失效。
- **阶段2 查思考过程**：reasoning 的 why/取舍轴/排除**无硬伤**（file:line 属实）；置信"中偏高"**虚高一档**（漏了 E 洞）→ 已降为"中"。
- **处理**：E 洞步内修正（§三加实现约束、§四补风险点、§五迁移补约束），方案方向不变、无致命洞、无需回弹重判。

## 七 需确认行动表

### 已自决（不需人拍）
| 决策 | 依据 | 若不认可的调整口径 |
|------|------|------------------|
| 存储用 ctlFlag 空闲位 index=2，不建表不加列 | ctlFlag 有空闲位、同类布尔开关全走 ctlFlag [from:ActivityWareFlagBitEnum] | 不对就改（可改用 extInfo key）|
| 只改 promoRiskSourceDeletable（风控删），promoOtherSourceDeletable 恒防删不动 | 需求只针对"价格风控删除"，其他来源删无需求 [T5] | 若需求也要放开其他来源删，再加一位 |
| 开关默认关闭=防删 | 需求明定"默认关闭"；防删更安全 | 不对就改 |
| 仅在会建促销的活动商品展示开关（真ERP+提单价<京东价）| 0元单/指定价格/非ERP不建促销，开关无意义 [GE-2-2] | 不对就改 |
| 前端控件/文案/放哪 | UX 自决，draft 给默认 | 评审在原型上改 |

### 需人定（过闸后的少数项）

| 确认点 | 原因（什么盲区/风险逼出的） | 交谁 |
|--------|--------------------------|------|
| 商品级开关 vs 业务组白名单的**优先级**：商品级完全替代白名单？还是"商品级未设则回落白名单"？ | 多等价解需工程取舍 + 存量迁移安全（回落白名单更平滑，替代更干净）| 研发 |
| **存量迁移策略**：存量活动商品是否追溯改删除权限，还是只对上线后新建/编辑生效 | 存量语义翻转风险（白名单默认空→存量多为可删，默认防删是全店反转）| 产品+研发 |
| 线上 DUCC 白名单真实内容 | 现状查不清盲区（代码默认空，线上可能另配）| 研发 |
| 防删促销增多，与京东价格风控团队对齐可处置范围 | 跨系统/跨团队越界协作 | 产品+研发 |
| ctlFlag index=2 历史是否被脏数据隐式占用 | ~~现状查不清盲区~~ 对抗已核实无占用，此项关闭 | — |
| **开关是否需在 man 端也可配** | man/shop 编辑 ctlFlag 双写路径分裂（man 走整体拷贝、不经 getCtlFlagMap），若 man 端也要能改该开关需另改 man 路径 | 产品+研发 |

> §七无 `[产品]` 类当场追问——本流程唯一问题名额未使用但也无够格项（这些都是研发工程取舍/跨团队协作/盲区核实，非"只有 PM 主观意图能定"）。存量迁移策略虽交产品，但属"代拍+评审否决"性质：**代拍默认取"存量不追溯、只对上线后生效"**（依据 5B 缓解建议1，最安全），产研评审时可改。

## 八 方案结论（给产研的一句话）
- **核心改动**：活动商品维度加一个"是否防价格风控删除"布尔开关（复用 ctlFlag 空闲位 index=2），前端加单选、透传到促销创建把 `promoRiskSourceDeletable` 的判定从店铺业务组级下沉到商品级。
- **影响面**：全仓仅 3 处相关引用，改动集中在促销创建单链路（builder + CreatePromoParam + 判定 + 前端/透传），无库存/兑换/逆向波及。
- **主要风险**：存量语义翻转——白名单默认空导致存量促销现多为"可删"，新默认"防删"是全店静默反转，须存量不追溯 + 灰度 + 与风控团队对齐。
- **工作量档次**：**中**。存储零迁移（复用位）、透传链成熟（仿现有开关）、波及面窄，但涉及促销创建判定改动 + 存量迁移策略 + 跨团队对齐，不是纯前端小改。
