# Extract 清单独立审核报告 — PRD-2026-018（重跑版 v1）

> sep-extract-reviewer（context:fork 独立上下文）三阶段隔离审核。审的对象=`extract/v1.md`（重跑全量快照）。
> 独立取证：两仓 release 实时代码（fin-point-mall `216945b6b` / jd-sep `b04f3f2472`，均 detached origin/release）。**阶段1 蒙住 gap-evidence 与清单依据，先独立查代码判定并落盘**；阶段2 才对照 GE 证据。

## Verdict: 清单通过（0 严重 · 3 一般 · 4 提醒）

重跑版三条关键判断我**独立复核全部 CONFIRMED**：①R1/R2 合并"要改底层"正确、无漏现成能力；②门店×周期升 [研发]-1 的 switch 抛异常漏洞真实成立；③本 extract 阶段 0 个 [产品] 问题成立。核心 gap 机制、两仓归属、LIM2 成对、ext-JSON 降本、R2 扣减现役、R4 方向修正——逐条与我独立读到的代码吻合。

**唯一实质缺陷（F1，一般）**：§二💡 主动献策把"自然月/年边界"说成"降为配置级、复用现有 key 机制"——这个 PM 面向的降本口径**高估了节省**。自然月/年仍需两仓枚举扩值 + 6+ 处 key builder 补分支（现 `else` 直接 throw）+ CacheEnum 新格式，本身已是"较轻的要改底层"、不是"配置级"。"可配重置时刻是把成本从配置档抬到改底层档的唯一因素"这句不成立。方向对（自然边界确实便宜得多），但别让 PM 以为砍掉可配点就近零成本。不改 Verdict（仍走 /design）。

---

## 阶段1 独立判定表（先于 gap-evidence，据结论骨架 + 独立查码落盘，commit 不回改）

| 需求点 | 我判类型 | 独立查码后判 gap 档 | 边界该怎么圈 | 代拍依据成不成立 | 越界? |
|--------|---------|-------------------|------------|----------------|-------|
| **R1 活动级月/年限购** | 决策·配置型 + 消费写(LIM) | **要改底层** — 独立读两仓 `ActivityLimitTypeEnum` 仅 4 值(NO_LIMIT/DAY/ACTIVITY/BIND_MAIN)无月/年；`buildActivityLimitCacheKey` 用 `DateUtil.getDay()` 拼日串、`else` 分支 throw `UnsupportedOperationException("不支持的新枚举类型！")`(fin-pm:134/184/297, jd-sep:662)；深查 monthly/yearly/period/cycle/resetDay/anchor 两仓兑换限购域=空 | 月/年周期 key 串 + 重置锚点存储 + TTL 对齐 + 校验(submit)/扣减(saga)/回滚(cancel)三触点 + 两仓双链路扩值 | 成立：回滚 `RollbackUserLimitCountCacheActionImpl:88` 用 `exchangeOrderBO.getCreated()` 重建 key、扣减用 context 缓存 key → 二者必用同一周期归属函数否则打错周期（LIM2 成对真实） | 无 |
| **R2 活动商品级月/年限购** | 决策·配置型 + 消费写(LIM) | **要改底层**（同 R1；`ActivityWareLimitTypeEnum` 5 值含 4/5=门店 counter，无月/年；ware 级 `buildExchangeLimitWareCacheKey` 未知值返回 `""`、`getLimitType`/`getActivityCounterWareLimitType` 未知值 throw） | 同 R1 + **门店×月/年复合维度必须显式处理**（不是自由选择） | 成立 | 无 |
| **门店×周期分叉** | 消费写机制约束 | **[研发]真问题**（非自决）— `getActivityCounterWareLimitType` switch `default: throw`(fin-pm:195/jd-sep:178)，唯一实调用方 `ActivityIssuedCounterHandler:209`（门店下发建 counter ware）。加月/年后门店活动商品下发即运行时崩 | 二选一：禁止月/年用于门店活动商品 / 补月/年×门店映射 | 成立：涉伊藤 GIFT counter 领地 + fin-pm 新链路 `ExchangeLimitCheckHandler:59` 明写"当前逻辑不适用于门店" | 无 |
| **R3 重置点值域/非法日** | 配置型 P10 保存校验 | **要改底层的配置校验部分**（随 R1/R2） | 非法日落当月/当年实际最后一天 + 时刻 00:00:00–23:59:59 双校验 | 成立（自决默认合理），但需 /design 核对与周期归属函数一致（见提醒） | 无 |
| **R4 超长活动缓存** | 存量坑辨析 | **非本需求引入、方向相反** — TTL=`dateDiffForSeconds(now, showEndTime)+86400`(=活动展示结束+1天, ActivityServiceImpl:240-242)，到 2049 活动的"每天型"单 key 存活≈24 年=真存量坑；月/年周期反而少 1~2 数量级 | 月/年 key 有效期取本周期末；已有 `cleanNeverExpireOrderLimitCaches` 清理 job 兜底 | 成立 | 无 |
| **〇 架构定位** | 正交 | 两仓都改 | jd-sep 老链路(paas-horz/web-soa)独立 build key、fin-pm Saga 各一套，行为须一致 | 成立：构造签名不同（fin-pm 含 codeStr，jd-sep 无）—**非"逐字节相同"** | 无 |

> **独立深查铁律结论（钉死）**：全仓 grep monthly/yearly/per_month/per_year/周期/自然月/cycle/rolling/resetDay/anchor —— 兑换限购域**零命中**。唯一 `monthlyLimitPoint` 落在 `ScorePrivate`（积分**发放**限额，score 中台子系统，非兑换限购域，不可借用）；`StockLimitTypeEnum` 仅到"每天/每天每门店"。**无现成月/年周期能力被漏。R1/R2="要改底层"非过度设计。**

---

## 阶段2 对照表（阶段1 落盘后才读 gap-evidence-v1.md + 清单依据；分歧才是信号）

| 主题 | 我独立判 | 清单/GE 说 | 是否一致 | 备注 |
|------|---------|-----------|---------|------|
| 两仓限购枚举无月/年 | 4值/5值，两仓一致 | GE-1-1 同 | ✅一致 | 我另确认 code=4 是 BIND_MAIN（对应"与其他活动共用"，非被漏解法） |
| "每天"机制=key 拼 `getDay()` | fin-pm:114/163、jd-sep:643、ware:1716 一致 | GE-1-2/对抗#1 同 | ✅一致 | — |
| key builder `else` throw、新枚举必补分支 | fin-pm 3处+ware+cleanup、jd-sep 2处，共 6+ | GE-1-7 列 6 处 | ✅一致（我数到 ≥6，含 `SyncExchangeOrderLimitHandler:376` cleanup 分支）| 清单 M6 写"6处"偏保守但方向对 |
| LIM2 回滚用 order-create-time 重建 key | RollbackImpl:88 `buildActivityLimitCacheKey(bo,pin,created)` | GE-1-3/constraint 同 | ✅一致 | 扣减/回滚 key 来源不对称是真实 LIM2 隐患，清单已抓 |
| 门店 switch default throw + 唯一调用方门店下发 | fin-pm:195, 调用方 `ActivityIssuedCounterHandler:209` | 对抗C/GE-1-7 同 | ✅一致 | 升 [研发]-1 判据成立 |
| fin-pm 新链路不实现门店限购 | `ExchangeLimitCheckHandler:59` 注释坐实 | 对抗C 同 | ✅一致 | 支持"倾向①禁止叠加" |
| TTL=活动展示结束+1天、R4 方向 | ActivityServiceImpl:240-242 坐实 | GE-1-8/对抗D 同 | ✅一致 | 清单已把前一轮 R3 方向错误修正 |
| ext-JSON 类型化存储降本 | `ActivityWareExtInfoEnum.EXCHANGE_RESTRICTION`→`ExchangeRestrictionDTO.class`+checkFunc(:17) | 对抗B 同 | ✅一致 | 有类型化 DTO+校验先例，比"裸 JSON"更具体，判定档不变 |
| R2 活动商品级扣减现役 | DeductImpl:71/77-80 扣 ACTIVITE_WARE key（现役），仅 WARE_LIMIT(:74/86-90) 注释态 | GE-1-10 同（并纠前一轮 F2）| ✅一致 | 前一轮 F2 确系"商品级"误当"活动商品级"，GE-1-10 澄清正确 |
| 清理 job 存在 | `ExchangeOrderLimitCacheCleanApiImpl` 仅 STOP/FINISH 活动可清(:151) | [研发]-2/-4 同 | ✅一致 | — |

**阶段2 结论：主流程判定与我独立判定零方向性分歧。** 唯一非一致=清单 §二💡 的降本口径（见 F1），属清单**多说**而非漏说。

---

## 阶段3 上游材料闭环表（背景 + answers.md 逐条比对需求点落点）

| 上游诉求（背景/meta/answers） | 落成需求点? | 位置 |
|------------------------------|-----------|------|
| 活动兑换上限新增"每人每月X个" | ✅ | R1 |
| 活动兑换上限新增"每人每年X个" | ✅ | R1 |
| 活动商品兑换上限新增"每人每月X个" | ✅ | R2 |
| 活动商品兑换上限新增"每人每年X个" | ✅ | R2 |
| 每种含"周期重置时间点"可配（每月A号XX:XX:XX / 每年X月X号XX:XX:XX）| ✅ | R1/R2 constraint + M3/M4 + R3(值域) |
| 场景=超长活动（到 2049）额度粒度 | ✅ | R1 why + R4(容量辨析) |
| 前端两处下拉 + 联动重置点控件 | ✅ | M7 + 〇配置入口 |
| PM 答复 P-1（北京时间+到点即切归零）| ✅ | §二 [已确认·PM] + answers.md |

**闭环结论：上游诉求 8/8 全落需求点，漏 0。** 无把范围外当本域（product-scope"不做什么"=支付/物流/采购，均未触碰）。

---

## Findings（严重度排序）

| ID | 维度 | 严重度 | 位置 | Finding | 独立依据 |
|----|------|--------|------|---------|---------|
| **F1** | D1 | **一般** | §二💡 主动献策 | 降本口径高估节省：把"自然月/年边界"说成"降为配置级、复用现有 key 机制"，并称"可配重置时刻是把成本抬到改底层档的**唯一**因素"。**不成立**——自然月/年仍需：①两仓 `ActivityLimitTypeEnum`+`ActivityWareLimitTypeEnum` 各扩 2 值 ②6+ 处 key builder 补分支（现 `else` throw）③CacheEnum 新格式 ④两仓双写。即自然边界=**较轻的"要改底层"**，非"配置级"。可配锚点只是**额外**加了"周期归属函数"，不是从配置档跨到改底层档的唯一因素。风险：PM 可能误以为砍掉可配点≈近零成本而放弃真需要的灵活性。**方向对（自然边界确实便宜很多），Verdict 不变（仍走 /design）**，仅需把该项措辞改成"降为较轻的改底层：省掉周期归属函数，但枚举扩值+key builder 分支+两仓同步仍在"。 | 独立读两仓 4 处 key builder 均 `else throw`；DateUtil `yyyyMM`/`yyyy` 只是格式常量、不能免除枚举+分支改动 |
| **F2** | D2/D4 | **一般** | [业务]-1 / 存量 | 运行中超长活动**中途切换限购类型**（如"每天"→"每月"）的资损边界未显式点出：新旧周期 key 不共享计数，切换瞬间用户在新 key 下额度归零重置=**跨切换点短时超兑窗口**。清单 [业务]-1 已捕"存量活动能否改月/年"但按 P9 历史兼容框定、未点资损边界。**非月/年专属**（今日"每天↔活动期间"切换已有同款不连续），但被"到 2049 超长活动"放大。建议 /design 明确：要么禁止运行中活动改限购类型，要么接受并声明该不连续。 | 独立读 key builder：不同 limitType→不同 CacheEnum 前缀，无跨类型计数迁移 |
| **F3** | D2/LIM3 | **一般** | R1 / BIND_MAIN | "与其他活动共用限购数量"(BIND_MAIN_ACTIVITY_LIMIT) × 月/年 的交互未显式推理：清单未说明子活动绑定的主活动若配月/年周期，共用池按谁的周期算。**代码上经递归自动覆盖**（`buildActivityLimitCacheKey` 命中 BIND_MAIN 后 `current=mainActivity` 重入同一 if-else，复用主活动的月/年分支），风险低；但清单应显式声明"共用池周期=主活动周期"供 /design 确认，避免遗漏 depth>1 校验与主活动重置点缺失场景。 | 独立读 fin-pm ActivityServiceImpl:115-136 / jd-sep:644-664 递归结构 |
| F4 | D2/LIM6 | 提醒 | R1/R2 acceptance | 超限文案仅"提示已达上限"；现役码超限统一返回 `ERROR_CODE_VAL_BEYOND_LIMIT_COUNT`("P-3005 超过兑换次数限制")，无周期语义。月/年下"本月/本年还可兑X个"更优。配置型豁免展示帧合理（过拟合守卫正确），此点作 /design 可选 DISP/LIM6，非阻塞。 | 独立读 fin-pm `ResultCodeEnum:85` |
| F5 | D1/R3 | 提醒 | R3 非法日兜底 | 自决"非法重置日落当月/当年实际最后一天"是合理默认，但需 /design 核对与周期归属函数**自洽**：若重置日=31、某月落 30，周期归属函数对"该月 31 日不存在→归上一或下一周期"的判定须与配置侧兜底同源，否则边界日出现计数漏归/错归。 | 逻辑推导（配置侧兜底 vs 运行时归属函数须同一口径）|
| F6 | D2 | 提醒 | 门店映射（[研发]-1 之下）| [研发]-1 倾向①"禁止月/年用于门店活动商品"若被采纳，需同时补**配置侧拦截 + 下发侧防御**两处，否则仅拦一处仍可能从旧数据/并发路径漏进 switch 触发 throw。清单已提"配置侧拦+下发侧防御"，此为提醒 /design 别只做一半。 | 独立读 switch 唯一入口=下发 `ActivityIssuedCounterHandler:209`，但配置保存不经该 switch |
| F7 | D0.5 | 提醒 | 取证基线 | fin-pm 工作树 HEAD=`216945b6b`(2026-06-16)、jd-sep=`b04f3f2472`。核心枚举/key-gen/saga 为稳定代码，我独立读取与 GE 逐项吻合，不影响结论；若 origin/release 6 月后前进，建议 /design 以最新 origin/release 复核运维清理接口等近期可能新增面。 | git HEAD；kb-status 全线 TTL 到期 |

---

## Summary

- **需求点数**：清单 R1/R2/R3/R4 + 门店分叉 / 我核应有同套 —— **差 0，无漏需求点**（上游诉求 8/8 闭环）。
- **D1 判定档**：Match 全部（R1/R2 要改底层、门店[研发]、R4 方向修正均独立 CONFIRMED）/ Mismatch 0 / **漏现成能力 0**（深查铁律两仓穷尽，无月/年能力被漏）。
- **D2 完整性**：漏需求点 0 / 未落判定 0 / 🔴 LIM 因子——LIM1(维度)✅、LIM2(计数回滚成对)✅、LIM5(校验时机并发,GE-1-7/校验链)✅、LIM6(超限文案)→F4 提醒、P8/P9/P10 均有落点(P9 历史兼容✅/P10 值域校验 R3✅)；**LIM3(跨活动共享)→F3 一般（清单未显式,码自动覆盖）**。
- **D3 反作弊**：**0 未堵**——"自然月 `yyyyMM` 绕过"这个最偷懒解法被对抗A 主动点名并堵死（强正信号）；回滚同周期归属函数约束已置顶（防错周期回滚超兑）。
- **D4 取舍**：资损优先级已守（超兑★★★★★ + LIM2 成对置顶）；新增 F2（中途切类型超兑窗口）一般。
- **D5 越界**：**0**——纯活动配置侧，无退现金/物流/积分发放/余额；product-scope"不做什么"(支付/物流/采购)均未碰；伊藤自查合理（准入层无 GIFT 分支，唯门店×周期触碰已升 [研发]-1）。
- **阶段2 分歧**：主流程判定方向性分歧 0；唯一非一致=清单 §二💡 降本口径**多说**（F1）。
- **阶段3 上游闭环**：诉求 8 / 落点 8 / 漏 0。
- **三条重跑关键判断复核**：①R1/R2 合并要改底层=**对**（配置级从来不可得，连自然边界都需改码）；②门店×周期升 [研发]-1=**对**（switch default throw 真实、唯一调用方门店下发、涉伊藤、是代码约束非 PM 主观）；③0 个 [产品]=**对**（重置语义 PM 已答、UI 定形态、门店是代码约束、边界可自决；全流程唯一名额正确留到 design/draft）。
- **回修项（严重）**：**0 项**。
- **Verdict**：**清单通过**。F1 建议改 §二💡 措辞（降本口径别叫"配置级"）；F2/F3 建议补进 /design 输入；F4-F7 提醒非阻塞。

### 审核结论

重跑版是高质量 extract 清单：深查铁律做到位（两仓穷尽、点名"自然月 yyyyMM 神似而非"）、LIM2 成对与 ext-JSON 降本独立坐实、门店×周期抛异常这个前一轮两判定都漏的真研发问题被揪出并正确升 [研发]-1、R4 方向从前一轮错误中修正、前一轮 F2 虚惊由 GE-1-10 逐行澄清。我在 live 仓独立重判，三条关键判断与核心 gap 机制全部 CONFIRMED。唯一实质修正是 §二💡 主动献策把"自然月/年"误标"配置级"、高估降本（F1，一般）——不改判定档、不阻塞进 /design，仅需修措辞防误导 PM 成本预期。可进入 Phase 2（先 /design 出方案，R1/R2/R3=要改底层）。
