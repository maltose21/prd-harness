# DS-bplus-cost-sharing   ⟵ 对齐 design/bplus-cost-sharing.md

> 推理轨迹（决策思考链）。对抗阶段2 的必查对象——拿代码事实反驳下方 why/取舍轴/置信。file:line 级引用集中在此。

## 【方案决策·必写】

### 决策1：分摊方模型 —— "按业务组×活动类型解析的期望集合"替代"全局枚举全集"
- **选中方案**：扩枚举为 4 值(platform/department/supplier/merchant) + 把两解析器的"`values()` 全集校验"改为"传入上下文期望集合校验"。
- **why**：现状分摊方唯一来源是 `CostDetailDepartNameEnum`（`CostDetailDepartNameEnum.java:5-12` 仅两值），两解析器用 `size()==values().length` + 全集present 做闭合校验（`PromoCostDetailParser.java:58-74`）。诉求要"第三方随自营/POP 变"，全局枚举无法表达上下文差异 → 必须把"期望集合"从全局常量变成上下文函数。
- **取舍轴**：改动最小 × 不打穿存量。沿此轴：不新建成本分摊服务/表（存储 JSON 已够，`ActivityWare.java:310`），只在"期望集合"这一个点引入上下文，把影响面锁在两个校验器内（impact 实锤：枚举仅被两解析器引用）。
- **排除**：
  - **排除 A：为 bplus 新建独立成本分摊枚举/校验链**——成本高、与京豆通逻辑重复，且违反奥卡姆；现状校验器结构完全可复用，只差"期望集合可变"。
  - **排除 B：分摊方全用自由 String 不做枚举校验**——省事但丢掉"分摊方合法性"校验，历史上正是靠枚举全集校验兜住脏数据（`PromoCostDetailParser.java:85 getEnumByName==null 拒绝`），放开=资损/脏数据风险。
  - **排除 C：只加 supplier/merchant 到全局枚举、仍走 `values()` 全集**——会让京豆通被迫要求 4 方，直接打穿存量（§五 5B②），否决。
- **置信**：**高**。现状枚举+校验结构全实锤，影响面 `git grep` 查全（枚举仅两解析器引用）。唯"期望集合"的具体载体（配置 vs 方法）留研发，属实现细节非方向不确定。

### 决策2：M2b —— bplus 校验闸只跑促销、关京豆
- **选中方案**：`checkCostDetail` 对 bplus 只调促销校验，不调京豆校验；前端不展示京豆块。
- **why**：`checkCostDetail` 现无条件连调两校验（`CostDetailValidator.java:37-44`）；支持的活动类型 4/5 全是加价购(`ActivityTypeEnum.java` payAndScore，exchangeScore>0)；京豆校验遇 `exchangeScore>0 && 京豆明细空` 抛 6045（`CostDetailValidator.java:107-113`）。所以"只做现金"若不解耦，bplus 加价购商品必被拦——这是功能阻断，非优化项。
- **取舍轴**：正确性（不违背 Q1）压倒改动量。必须改，无替代。
- **排除**：**排除"让运营给 bplus 也填京豆明细凑过校验"**——违背 PM 明确的"不做京豆"，且逼运营填无意义数据。
- **置信**：**高**。抛错路径实锤，Q1 是 PM 明确回答。

### 决策3：M3 —— 判据严格白名单
- **选中方案**：`needCostDetailCheck` 从单值 `isJingBeanBusinessGroup`(5901) 改为严格白名单(5901+bplus)。
- **why**：不改此判据只加 C1 放行 list，会导致 `needCostDetailCheck` 对 bplus 返 false（`CostDetailValidator.java:52-56` 非京豆通业务组直接 return false 不校验）→ 录入放行但金额一致性校验跳过 → 资损。
- **取舍轴**：资损第一 × 放大面最小。严格白名单（仅两个明确业务组号）而非宽泛判据，把"被卷入校验"的业务组面锁死。
- **排除**：**排除用宽泛判据（如"所有 PLUS 业务组"`isPlusBusinessGroup` `SepConfig.java:2546`）**——会把其他 PLUS 业务组误卷进强制成本分摊校验（§五 5B①放大坑），否决。
- **置信**：**高**。needCostDetailCheck 跳过逻辑实锤（`CostDetailValidator.java:52-56`）。

### 决策4：M4 —— 京东价可手改，公式不变
- **选中方案**：新增京东价入参，bplus 时覆盖 `setSalePrice`；校验仍用 `getSalePrice()` 减兑换价。
- **why**：PM 明确"查京东价这步不变、支持手动改、公式不变"。现状京东价全后端查硬覆盖（`ActivityWareAddHandler.java:191-199`），无入参口子 → 必须加入参 + 覆盖点。校验基准 `jdPrice=getSalePrice()`（`CostDetailValidator.java:82`）天然消费 salePrice，公式不用动。
- **取舍轴**：贴合 PM 口径 × 保住资损不变式。手改的是"公式里的京东价"而非"目标额自由填"，所以分摊和仍须对齐"修正后京东价−兑换价"，非自指。
- **排除**：**排除"目标额自由录入、分摊和对齐目标额"**（我 v1 的初始代拍）——那会让校验自指、脱钩真实优惠，被 clist F3 揪出；PM 的口径正好避开此坑。
- **置信**：**中偏低**（对抗 Round1 后下调）。入参+覆盖实锤；但 salePrice 消费面比初判大得多——不止成本校验，还进 `PromotionBuilder.java:62` 真实促销价 + `JdPaasSubmitOrderServiceImpl.java:897` 提单 discount（对抗查全）。手改是否对这些消费方有副作用未穷尽验证 → 入 §七研发确认。这是本方案最大盲区。**Round2 已补**：M4 加默认强制约束"手改价≤系统查出价"堵资损口。

### 决策5（Round2 新增）：加价购平行入口的校验绕过 —— 校验挂落库点
- **选中方案**：把 checkCostDetail 挂到写入 chokepoint `buildActivityWare`（或在 payAndScore 两 handler 补挂），使所有写 promoCostDetail 的路径都必过校验，而非分散在各入口。
- **why**：对抗查出 `promoCostDetail` 写入 chokepoint `ShopHandlerUtilService.buildActivityWare:1920` 有 4 个调用方，加价购批量入口 `ActivityWarePopPayAndScoreAddHandler:125`/`SelfMarketPayAndScoreAddHandler:137` 走它写数据但只调 `checkPromotionPrice` 不调 checkCostDetail。现状不爆仅因入参构建器不喂 promoCostDetail（`ShopPayAndScoreHandlerUtilService:221-253`）——脆弱防线。
- **取舍轴**：防绕过彻底性 × 改动集中。挂落库点=一处兜住所有写路径，优于逐入口补挂（易漏）。
- **排除**：**排除"只在入口层逐个补 checkCostDetail"**——写路径未来可能再增，逐入口补易漏，落库点兜更稳。
- **置信**：**中**。绕过事实实锤（git grep 确认 payAndScore 不调 checkCostDetail）；但"挂落库点"的具体实现（buildActivityWare 拿不到 businessType 上下文？）需研发核，入 §七。

## 【判定根因·仅翻案才写】
- 不翻案。extract 判"要改底层"站得住，对抗未查出现成解法。

## 【不收敛诊断·仅达 MAX 轮次未收敛才写】
- 不适用（未达 MAX 轮次）。
