# Extract 清单审核报告 — Round 1

## Verdict: 有严重需回修

（1 项严重：clist 漏了"促销/京豆校验在代码里同闸耦合"这一改动点，与 PM 已答的 Q1「只做现金」直接冲突且会 functionally 阻断 bplus 加价购商品。）

> 本报告由 extract-reviewer（context:fork, Explore, 只读）独立核验 origin/release 代码后产出，主流程持久化。三阶段隔离协议已执行。

### 阶段1 独立判定表（看主流程依据前落盘，基于独立 git-show 代码，不得回改）

| 需求点/改动点 | 我判类型 | 我独立查后判的 gap 档 | 我判边界该怎么圈 | 我核代拍依据成不成立 | 有无越界/破边界 |
|--------|---------|-------------------|----------------|-------------------|---------------|
| 总: bplus 三方促销成本分摊 | 决策类(配置型·运营后台)+金额校验(资损) | 要改底层 ✅ | shop 端 add/update 两写入口；仅 bplus+5901 白名单 | 成立 | 无 |
| M1 分摊方枚举 | 重构 | 要改底层 ✅（枚举=仅 PLATFORM/DEPARTMENT 两值） | 期望集合按自营/POP 动态解析 | 成立 | 无 |
| M2 双解析器闭合校验 | 改 | 要改底层 ✅（`size()!=values().length`+每枚举必present，promo 与 jinbean 两解析器同逻辑） | 期望集合按上下文，不再 `values()` | 成立 | 无 |
| M3 校验闸判据 | 改 | 要改底层 ✅（`needCostDetailCheck` 用单值 `isJingBeanBusinessGroup`==5901） | **必须同时解耦京豆校验**——见 F1 | **不成立/不完整**（漏耦合） | 无 |
| M4 手动仓报价基准 | 新增 | 要改底层 ✅（后端 targetAmount 零落点，前端纯展示 span） | 需定"替换 vs 交叉校验"基准 | 依据薄（资损面未闭）见 F3 | 无 |
| M5 前端表单 | 改 | 要改底层 ✅（硬编码 5901+硬编码 platform/department options） | **前端也要解耦京豆块**——见 F1 | 不完整（漏解耦） | 无 |
| C1 录入入口放行 | 纯配置 | 非 gap ✅（`supportCostDetailBusinessGroups.contains()` list） | DUCC 加号 | 成立 | 无 |
| C2 自营/POP 维度 | 现成 | 非 gap ✅（`isSupportCostDetail`=code4POP+code5自营；前端 10/11） | — | 成立 | 无 |
| C3 JSON 存储 | 现成 | 非 gap ✅（PO `promoCostDetail`/`jingbeanCostDetail` 自由 String） | — | 成立（但 fin-point-mall 有并行透传，见 F2） | 无 |

**关键独立发现（阶段1）**：`CostDetailValidator.checkCostDetail`（line 34）在 `needCostDetailCheck` 为 true 时**无条件连调** `checkPromoCostDetailValidIfNotEmpty` **和** `checkJinbeanCostDetailValidIfNotEmpty`。两个受支持活动类型（code4/5）**都是"积分加价购"**（`exchangeScore>0`），京豆校验遇 `exchangeScore>0 && jingbeanCostDetail 为空` **抛错**。`promoCostDetailSwitch`/`jingbeanCostDetailSwitch` 字段**不参与校验门控**（校验器里无引用），前端 `shouldShowCostDetail()` 也把促销块与京豆收入块**同一开关渲染+同时校验**。

### 阶段2 对照表

| 需求点 | 主流程判/我判 | 主流程写的依据 vs 我核的 | 主流程漏判此点? | 分歧? | 以谁为准+处置 |
|--------|-------------|----------------------|---------------|-------|-------------|
| M1/M2 枚举+闭合校验 | 都判要改底层 | clist 依据准 | 否 | 无 | 一致，通过 |
| M3 校验闸=资损裂缝 | 都判要改 | clist 说"覆盖 bplus 否则金额校验被跳过"——方向对 | **漏**："覆盖 bplus 会连带打开京豆校验" | **有(严重)** | 以我为准 → F1 |
| Q1「只做现金」落地 | clist 当 scoping 陈述 | 只在 constraint 声明，未映射到改动点 | **漏**：无对应"解耦京豆校验"改动点 | **有(严重)** | 以我为准 → F1 |
| 架构定位 fin-point-mall | clist 判"无成本分摊代码" | 独立 grep：fin-point-mall **有** DTO/网关/BO 字段 | — | **有(一般)** | 以我为准 → F2（结论仍成立，主仓=jd-sep，但"无代码"陈述失实） |
| M4 手动仓报价 | 都判新增+待口径 | clist 代拍"手动优先"+T1 defer | 部分漏：未标手动基准弱化资损不变式 | 有(一般) | F3 |
| C1/C2/C3 | 都判非 gap | clist 依据准 | 否 | 无 | 一致，通过 |
| 伊藤自查 | 都判不影响 | clist 说"更新时跳过成本分摊链路" | 否 | 无 | 一致（`updateActivityWare` 有伊藤早返回；`addActivityWare` 无——与"更新时"精确吻合）通过 |

### 阶段3 上游材料闭环表

| 上游诉求（来源：需求原文/Q1） | 清单对应需求点 | 落点? | 处置 |
|--------------------------------|--------------|-------|------|
| 新增业务组 bplus 做类似成本分摊 | 需求点1 主诉求 | ✅ | 通过 |
| 自营=平台+事业部+供应商三方 | acceptance2 + M1 | ✅ | 通过 |
| 三方(POP)=平台+事业部+商家三方 | acceptance2 + M1 | ✅ | 通过 |
| 无成本不需分摊 | acceptance4 + 自决表 | ✅ | 通过（`checkPromoCostDetailValidIfNotEmpty` 空值放行确存在） |
| 仓报价=手动录入，复用图一目标金额 | M4 + 代拍 | ⚠️ 落点在，资损基准口径未闭 | F3 |
| 逻辑完整、有真实交互 | acceptance + §六 /prototype | ✅ | 通过 |
| Q1: 只做现金、不做京豆积分收入分摊 | constraint 声明 | ❌ **声明了但无落地改动点** | **F1 严重** |

### Findings（按严重度排序）

| ID | 维度 | 严重度 | 需求点/位置 | Finding | 代码来源 |
|----|-----------|--------|-----------|---------|-----------|
| F1 | D2/D3 | **严重** | M3+M5+Q1 | 促销校验与京豆校验**同闸耦合**：`checkCostDetail` 在 `needCostDetailCheck`=true 时无条件连调 promo+jinbean；受支持活动类型(4/5)均"积分加价购"→`exchangeScore>0`；`checkJinbeanCostDetailValidIfNotEmpty` 遇 `score>0 && jingbean 空` **抛错**。M3 只写"覆盖 bplus"，照做会连带打开京豆校验→ bplus 加价购(无京豆明细)商品被拦截，**违背 Q1「只做现金」**。改动点漏一条必做项："对 bplus 关闭京豆校验(后端 `checkCostDetail` 分支+前端 `shouldShowCostDetail` 同样耦合)"。switch 字段不参与门控，无现成开关。 | `CostDetailValidator.java:34,37,京豆分支`；`ActivityTypeEnum.isSupportCostDetail:116`；`index.vue:1171,517,562` |
| F2 | D1 | 一般 | 〇架构定位 | "fin-point-mall **无**成本分摊代码"失实。独立 grep：fin-point-mall 有 `PromoCostDetailDTO`/`JingBeanCostDetailDTO`/`JdPassSubmitOrderGatewayImpl`(解析 JSON 写 extMap 提单)/`ActivityWareBO`(带两字段)。结论(主仓=jd-sep、录入/校验/枚举在 jd-sep)**仍成立**——fin-point-mall 是下游纯透传无枚举校验；但陈述错，且并行提单透传路径未纳入 C3，应确认 bplus 三方明细经该路径原样透传(经查 `JSON.toJSONString` 原样入 extMap，可透传)。 | fin-point-mall `JdPassSubmitOrderGatewayImpl.java:441-462`；`ActivityWareBO.java:305,310` |
| F3 | D3/D4 | 一般(资损) | M4+代拍 | 手动仓报价"手动优先"把校验基准从系统派生、防篡改的 `jdPrice−exchangePrice` 换成运营手工值，使"分摊之和==目标额"变**自指**(sum 只需等于运营自己填的数)，与真实优惠脱钩，**削弱资损不变式**。按资损第一，design 须定：手动仓报价是**替换**还是**与 jdPrice−exchangePrice 交叉校验**。 | `CostDetailValidator.checkPromoCostDetailValidIfNotEmpty`(`expectedCost=jdPrice.subtract(exchangePrice)`)；`index.vue:1335-1342` |
| F4 | D2 | 提醒 | 写入路径 | `ActivityWareAddHandler:133`/`UpdateHandler:118` 均走 `checkCostDetail`。但 `addActivityWareSync`/`updateActivityWareFromStartedActivity` 等其他写入口是否也过校验未确认——design 应确认无绕过校验的 bplus 写入路径。 | `SepShopActivityWareServiceImpl.java` |
| F5 | D1 | 提醒 | 京豆校验 | `exchangeScore` 为 `Integer`(可空)，京豆分支 `exchangeScore == 0` 拆箱理论空值 NPE(存量，加价购一般非空)；触及该路径建议补空值守卫。 | `ActivityWare.java:60`；`CostDetailValidator.java` |

### Summary
- 需求点数：清单 1 / 应有 1（业务需求点无遗漏；漏的是改动点/约束落地）
- D1 判定档：Match 8 / Mismatch 0 / 漏现成能力 0 —— gap 档全对
- D2 遗漏：漏改动点 1（F1，核心 money 路径）
- D3 反作弊未堵：1（F1 京豆同闸 + F3 手动基准自指）
- D4 取舍未标：1（F3 资损基准手动化）
- D5 越界/破边界：0（伊藤边界精确未破）
- 阶段2 分歧：主流程漏判 2（F1 京豆耦合、F2 fin-point-mall 代码存在）
- 阶段3 上游闭环：上游诉求 7 / 有落点 6 / 未落地 1（Q1 → F1）
- Verdict: 有严重需回修
- 回修项（严重，交 extract）：1 项（F1）
