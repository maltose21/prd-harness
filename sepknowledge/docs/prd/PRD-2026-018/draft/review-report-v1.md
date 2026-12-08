# Review Report — Round 1（PRD-2026-018 灵活配置兑换上限·月/年周期限购）

> Reviewer：sep-prd-reviewer（中立独立判定）。三阶段隔离执行：阶段1 只读 `draft/v1.md` + KB + 独立查代码（两仓 origin/release），落 D7-A、D1-D6、D9；阶段2 才读 `v1.reasoning.md` 落 D7-B；阶段3 才读 `design/*` 落 D8。独立判定优先级高于 Writer trace。

## Quality Judgment: **L2**

理由一句话：L0 全过、L1 全过（含 D8 上游风险闭环 L1 阻塞项全部闭环、D9 集合化专项覆盖）、L2 全过；D1「要改底层」+ 最高风险 T4/R-a 已独立打穿代码证实且在 PRD 转成明确产品风险；D7 六功能点均达 A/A- 级，无 trace 虚标、无类型分歧、无 CN5 越界。findings 全为一般/提醒档，无严重、无阻塞返工。

---

### L0 Checks
| # | Rule | Result | Detail |
|---|------|--------|--------|
| L0-1 | 模板章节完整 | ✅ | §0-§11 全在（BRD评估/维度分解/功能点蓝图/背景/用户故事/功能需求/验收/非功能/待产研/待确认/溯源/知识库提议/前端范围/自评）|
| L0-2 | 功能点子字段 | ✅ | F1-F6 每点含 需求类型/用户场景/业务规则/边界/异常/输出/架构定位；配置型附三层下放表、F5 附状态流转表 |
| L0-3 | 零技术术语 | ✅ | 独立 grep（类名 CamelCase+Service/Enum/Handler/Mapper、HTTP码、表名、Saga、limitKey、yyyyMMdd、scard/srem、redis）→ 0 命中。正文全业务语言 |
| L0-4 | 溯源标注 | ✅ | 每条规则标 [from:code-context]/[from:codegraph-evidence:GE-x]/[from:PM确认]/⚠️[代拍决策:产品]；§8 溯源记录 10 条 |
| L0-5 | 架构定位 | ✅ | 每个功能点显式标 jd-sep(老)+fin-point-mall(新)两仓，且点明两仓机制不同（F5） |

**L0: 5/5 通过**

### L1 Checks
| # | Rule | Result | Degradation | Detail |
|---|------|--------|------------|--------|
| L1-1 | 规则准确性(D1) | ✅ | — | 9 条 code 来源规则独立核验全 Match（见 D1 明细），无 mismatch/no-source。「要改底层」深查铁律通过 |
| L1-2 | 追问必要性(D2) | ✅ | — | 0 个 `[产品]` 当场问题（P-1 北京时间语义 extract 已问已答），D1-D10 全代拍并列依据+"不对就改"。数量合规（≤1）|
| L1-3/4 | 方案可行性/宪法(D3) | ✅ | — | 依赖对 cross-calls/capability 一致；不违反 C1幂等/C2最终一致/C3库存原子/C4不可取消类型（本需求不碰库存与积分扣减本身）|
| L1-7 | 字段级规格(D9) | ✅ | — | 配置三层下放表 + F6 值域表（1-31/月1-12/00:00:00-23:59:59）可投影 §3A；仅重置点默认值偏薄（提醒 P3）|
| L1-8 | 下游可开工度(D9) | ✅ | — | 四问全过：无甩产研、无自相矛盾、推断已收敛为代拍值、现状衔接（§0.5+D10+历史空值）齐 |
| D8 | 上游风险闭环 | ✅ | 不可降级 | design/adversary/feature-list 全部风险在 PRD 有业务落点，0 丢失、0 未闭环（见 D8 表）|
| D9 | 集合化/周期专项 | ✅ | — | 周期归零/跨周期返还/并发竞态/门店×周期/共用池×周期/伊藤 均有落点（见 D9-集合化表）|

**L1: 通过**（无降级项）

### L2 Checks
| # | Rule | Result | Degradation | Detail |
|---|------|--------|------------|--------|
| L2-1 | 自洽性(D4) | ✅ | — | F1-F6 数据流一致：计数维度（用户×活动/活动商品×周期）、两级 AND、扣/回同一周期 key 全文一致，无命名冲突 |
| L2-2/3/4 | 遗漏检测(D5) | ✅ | — | 兑换模块 KB diff：取消返还/存量/门店/伊藤/共用池均覆盖。可退窗口 vs 记录保留时长的边界见 F-1（一般）；可取消性交叉引用见 P4（提醒）|

**L2: 通过**

---

### Findings
| ID | Dimension | Severity | Location | Finding | KB/Code Source |
|----|-----------|----------|----------|---------|-----------|
| F-1 | D9/D7-F5(E3) | **一般** | §5.2 / §6第5条 | 记录保留时长写"至少覆盖到活动结束"，design 侧 TTL=活动展示结束+1天；但**未与"可退窗口(CN8)上界"reconcile**。若某可取消商品的可退窗口 > 活动结束+1天，晚到的跨周期取消仍会因历史周期 key 已过期而返还落空——与 T4/R-a 同一失败面的残余。建议 §6 显式约束"可退窗口 ≤ 记录保留时长"或保留时长覆盖可退窗口，并交研发确认。 | 兑换模块 business-rules（CN8可退窗口）+ design §四 TTL=活动结束+1天 |
| P-1 | D7-F5(SM3) | 提醒 | §3.5 状态流转表 | 表内所有周期状态"是否终态"均标"否"，未显式定义"活动结束→周期停止"终态；reasoning F5 块也未写 SM3 行（覆盖点名判为跳步一行）。判提醒非严重：循环重置类 SM3 是弱锚点，活动结束属既有活动生命周期职责、非本需求新增，且 SM1全枚举/E3落同周期/CN5 已完整覆盖。严格机械读会扣 F5 到 B，独立判定维持 A-。 | spines §四 状态流转 A级锚点 |
| P-2 | D8 | 提醒 | §6第4条 | 对抗小4「运维清理静默 return null → 清不掉月/年 key」归并进 §6第4条，但 §6第4条表述聚焦"报错/按不限购放行"，未精确涵盖"静默清不掉 key"这一失败态。建议 §6第4条或 §5.4 点明该运维态。已独立核验 `SyncExchangeOrderLimitHandler` 两处 return null 属实。 | design adversary 小4 + 独立 code 核验 |
| P-3 | D9(L1-7) | 提醒 | §3 F1/F6 | 重置点控件的默认值（运营首次选月/年周期时默认几号/几时几分）未定，交 /prototype 阶段。非阻塞。 | — |
| P-4 | D5/L2 | 提醒 | §5.1 | 月/年额度返还仅对"可取消流"生效；PRD 未交叉引用"商品可取消性(9类权益类型 R010-R012)"这一前置门。非遗漏（可取消性是既有正交门、非本需求职责），可选加一句 cross-ref。 | 兑换模块 business-rules R010-R012 |

> 计数口径：D8 全闭环（0 严重）、D9 集合化全覆盖（0 严重）、D7 无虚标/无越界，均已并入本表或在专表标注 ✅，无遗漏计数项。

---

### D8 上游风险闭环（协议阶段3 · 走过 /design，adversary.md 齐备）
| 上游风险/对抗洞（来源段） | PRD 落点 | 闭环? | 处置 |
|------------------------------------------|---------|-------|------|
| **T4/R-a 老链路跨周期取消漏返还（致命1·资损相邻·最高）** | §5.1风控(★最高风险行) + §5.2 + F5架构定位(点透两仓机制不同) + §6第1条(★★★ 完整后果+产品期望+为什么老链路漏+需研发确认) | ✅ 闭环 | **四处落点，业务语言把"用户资格永久少一次"说透**。独立 code 证实：jd-sep `getActivityLimitKey` 仅 `DateUtil.getDay()`=当前时刻、无 createOrderTime 重载；fin-pm 取消用 `exchangeOrderCreated` 精确重建历史周期 key。不对称属实。**任务重点项——通过** |
| T2/R-b 缓存同步网关(4处)覆盖月/年 | §6第2条 | ✅ 闭环 | 业务话"多处数据同步通道…月/年若某处没覆盖→跨架构计数丢失/算错" |
| T3/R-c 枚举分支全覆盖(漏一处崩/按不限购放行) | §6第4条 + F1/F3 异常场景 | ✅ 闭环 | 独立证实：`getActivityCounterWareLimitType` switch 未知值 throw；`buildActivityLimitKey` else throw UnsupportedOperationException；含"计数有效期计算"环节（对应 adversary 小4 的 TTL 路径 `getParentActivityBO` throw，独立证实）|
| T5 月/年 key 沿用长TTL 不缩（对抗中等2 反转） | §5.2 + §6第5条 | ✅ 闭环 | PRD 结论与 design 反转后一致（记录不能提前清理）；未残留 v1 的"缩TTL"错误结论 |
| T9/R-e 门店活动商品×月/年 保存拦截（涉伊藤） | F3/F4 ★边界 + §6第3条 + D4 | ✅ 闭环 | 独立证实 jd-sep 门店 counter 是活代码（`getActivityCounterLimitKey` 在用）；拦截口径交研发确认 |
| T1 两仓上线时序（跨团队） | §6第7条 + §7 架构决策 | ✅ 闭环 | 标 [架构]/[研发]，不占产品名额 |
| T6 DB表无需改（降本） | §6 降本提示 | ✅ 闭环 | limit_key 已存周期串（独立证实 DO 有 limit_key/limit_type/limit_value 列）|
| T7 存量膨胀方向减轻 | §5.4 + §6第6条 | ✅ 闭环 | 方向纠正（月/年 key 比每天型少1-2数量级）|
| T8 老链路影响面大 | §6第6条 | ✅ 闭环 | 华冠/七鲜/全渠道多租户扩展+门店 counter |
| R-d 并发原子性无新风险 | §5.3 | ✅ 闭环 | 显式声明沿用现有原子扣减 |
| **§5B 放大存量坑（三段式核对）** | §5.4 + §5.2 + §6第6条 | ✅ 闭环 | ①现状老行为(每天型+超长活动膨胀=既有隐患) ②怎么被放大(方向相反、反减轻) ③缓解(不缩TTL/补对账监控/存量治理交产研) —— **三段齐，非只标注** |
| design §七 A1/A2 需确认行动表 | §6第7条(A1) + §6第2条(A2) | ✅ 闭环 | 均落 [研发]/[架构] 收集项 |

> **D8 结论：闭环 12 / 丢失 0 / 未闭环 0。** adversary.md 存在（无"对抗证据缺失"finding）。最高风险 T4/R-a 逐条独立打穿代码后确认 PRD 已转成明确产品风险——D8 最核心失败模式（上游看见、下游丢弃）未发生。

### D9 字段级规格 + 下游可开工度（阶段1产出）
| 功能点 | 交互/纯后端形态 | L1-7字段级规格 | 纯后端替代检查 | L1-8四问结果 | 严重度 | 处置 |
|--------|----------------|----------------|----------------|--------------|--------|------|
| F1/F3 | 有页面(配置写) | ✅ 配置三层下放表(类型/数量/重置点+历史空值兜底列) | — | 全过 | — | 通过 |
| F2/F4 | 有页面(配置写) | ✅ 差异对照引用 F1/F3（年粒度控件多"月"维度）| — | 全过 | — | 通过 |
| F5 | 纯后端(周期语义底座) | n/a(无页面) | ✅ 状态流转表+扣/回同一周期约束（走状态流转骨架非 backend-checklist，因是准入计数非批处理/集成）| 全过 | — | 通过；终态/保留见 F-1/P-1 |
| F6 | 有页面(保存校验) | ✅ 值域表(1-31/月1-12/时刻范围)+非法日兜底 | — | 全过 | 提醒 | 默认值偏薄(P-3) |

> L1-8 四问逐项：①无甩产研（阈值/资损口径均产品自决为要求，D1-D10）②无自相矛盾（§5.4"减轻"与§5.2"长保留"一致，v1 的 TTL-缩矛盾已随 design 反转消除）③推断已收敛为代拍确定值 ④现状衔接齐（§0.5不改现有4种+D10存量+历史空值兜底）。

### D9-集合化专项（触发：周期/定时重置语义）
| 功能点 | 触发形态 | 批次/集合键 | 原子性 | 幂等/重跑 | 资源复核 | 竞态 | 特殊路径自查 | 判定 |
|--------|----------|-------------|--------|-----------|----------|------|--------------|------|
| F5(横跨F1-F4) | 周期/定时重置 | 周期计数 key(pin+活动/商品+周期串)=集合身份键，§3.5/§6第1条 ✅ | 扣/回落同一周期 §3.5★+§6第1条；并发原子沿用现有 §5.3 ✅ | 限购计数 srem 天然幂等+现有回滚幂等(KB)；显式重述偏薄(提醒级) | 兑换准入实时算周期 ✅ | 同 pin 并发防突破周期上限 §5.3 ✅ | 门店×周期(F3/F4边界+§6#3)✅ / 共用池×周期(F5边界 D9，以主活动锚点)✅ / 伊藤(§7隐式关联 已自查不影响)✅ | **通过** |

> 任务点名的 4 项特殊路径（周期归零/跨周期回滚原子性幂等/并发竞态/门店×周期+共用池×周期）全部有落点。资损/限购场景的原子性(§5.3)+返还正确性(§6#1)已闭环，无缺原子性/幂等的严重项。

---

### D7-A 独立判定（阶段1 产出，看 trace 前落盘，未回改）
| 功能点 | 我判类型 | 应命中A级锚点(spines§四) | PRD实际命中 | 我判CN5 | 我判颗粒度 |
|--------|---------|--------------------------|-----------|---------|-----------|
| F1 活动限购月 | 决策类·配置型 + 限购准入overlay | P8三层下放 + P9历史空值 + P10校验时机 + AUTH(运营端) ∪ LIM2计数回滚成对 | P8✅(三层下放表) P9✅(兜底列+D10) P10✅(R1.2+F6) AUTH=n/a(加下拉不新增权限主体，合理) LIM2✅(R1.4→F5) | n/a(F1本体无退/回滚，返还抽到F5) | **A** |
| F2 活动限购年 | 同F1(年粒度) | 同F1 | 同F1(差异对照引用，差异<30%) | n/a | **A** |
| F3 活动商品限购月 | 决策类·配置型 + 限购准入 | 同F1 + 门店维度硬约束 | 同F1 + 门店拦截✅(★边界+§6#3+D4) | n/a | **A** |
| F4 活动商品限购年 | 同F3(年粒度) | 同F3 | 同F3(差异对照引用) | n/a | **A** |
| F5 周期语义与计数归零 | 状态流转类(周期切换=计数重置) | SM1状态全枚举 + SM3终态 + SM4失败非对称 + E3回滚(含落同周期) + COMP1补偿 | SM1✅(状态流转表) E3✅(取消返还落同周期) CN5✅(限购计数归还本域) SM4=n/a(单点原子无多步部分成功) COMP1=n/a(不涉多系统多步补偿) **SM3终态=偏弱/未显式(见P-1)** | ✅ 不越界（限购计数归还=本域，非退款/退货物流/退积分，独立核验限购路径无退款分支）| **A-** |
| F6 值域校验兜底 | 决策类·配置型(保存校验) | P10校验时机 | P10✅(保存时+值域表) C计算=n/a(日期合法性非金额) | n/a | **A** |

### D7-B trace对照（阶段2 产出，读 reasoning 后）
> 先做覆盖点名：照 D7-A 应命中锚点集逐条点 trace 有没有写这一行，再对已写行对照。
| 功能点 | trace类型 / 我判 | 应写锚点行 vs trace实际写了 | 缺行(跳步)? | 分歧? | 处置 |
|--------|----------------|--------------------------|-----------|-------|------|
| F1 | 配置型+限购 / 同 | trace写全 P8/P9/P10命中 + AUTH不适用 + LIM1/LIM2/LIM5 | 无 | 无 | 一致确认，无虚标（PRD 逐条独立验有）|
| F2 | 同F1 / 同 | trace"同F1、周期差异不改因子" | 无 | 无 | 一致 |
| F3 | 配置型+限购 / 同 | trace写 P8/P9/P10 + 门店分叉(升级为保存拦截) | 无 | 无 | 一致。**门店从 extract 自决"不叠加"升级为"保存拦截+下发防御"= trace 展示真实对抗（对抗结论C 纠正为运行时崩），加分观察非扣分**|
| F4 | 同F3 / 同 | trace"同F3" | 无 | 无 | 一致 |
| F5 | 状态流转 / 同 | 应写 SM1/SM3/SM4/E3/COMP1；trace 写了 SM1命中/E3命中/LIM2命中/CN5命中/SM4不适用/COMP1不适用 —— **未写 SM3 行** | **是(缺SM3行)** | 无(其余一致) | 覆盖点名判 F5 trace 跳过 SM3终态一行。**严重度独立判定=提醒（非严重）**：循环重置类 SM3 是弱锚点、活动结束终态属既有职责，核心 SM1/E3/CN5 已覆盖。记为 P-1，F5 维持 A-（严格机械读会扣 B，独立判定不扣）|
| F6 | 配置型 / 同 | trace 写 P10命中 + C不适用 | 无 | 无 | 一致 |

> 两表并存可查。D7-A 与 trace **非可疑地完全一致**（F5 存在 SM3 分歧、门店存在"自决→拦截"升级），排除"偷看 trace 补判 D7-A"的信号。trace 虚标数=0（所有命中 claim 在 PRD 独立验有）。

---

### D1 规则准确性明细（独立查代码核验，两仓 origin/release）
| PRD 主张 | 来源标 | 独立核验方式 | 判定 |
|---------|-------|------------|------|
| 现有限购类型枚举无月/年、两仓各一份 | GE-1-1 | 读 4 个 enum 源：jd-sep `ActivityLimitTypeEnum`(4值:无限制/每天/活动期间/绑定主活动)、`ActivityWareLimitTypeEnum`(5值+2门店)；fin-pm 同名两枚举值语义一致。无月/年 | **Match** |
| 「要改底层」深查铁律(真无现成月/年被漏?) | design判定 | grep 全 jd-sep release 月/年/month/year：命中仅 `ScoreChannelRiskControl`(积分**发放**风控每日/每周/每月，异域)+dashboard/bill(报表)。**无兑换限购月/年能力** | **Match（确认要改底层）** |
| "每天"靠 key 拼自然日串、有效期不参与周期切分 | GE-1-2 | 读 `buildActivityLimitCacheKey`：LIMIT_PER_PIN_DAY 分支用 `DateUtil.getDay()`/`DATE_FORMAT_DAY(yyyyMMdd)` 拼进 key；CacheEnum day-key format `sep.activity.limit.day.%s.%s.%s.%s`(pin,活动,day,版本) TTL=-1 | **Match** |
| 校验/扣减/返还三触点 + 校验库存后扣积分前 | GE-1-2/3 | KB business-rules 16步链 STOCK→LIMIT→POINT；Saga 扣库存→扣限购→扣积分。PRD R1.2"库存→限购→积分"一致 | **Match** |
| 限购数量X现字段可承载、重置点复用扩展位无需加表 | GE-1-4 | DB DO `FinExchangeOrderLimit` 有 limit_type/limit_key/limit_value 列，计数无需加表 ✅；ext JSON 扩展位据 design 摘要（未逐字段开 JSON） | **Match**（ext位 ⚠️[据摘要判]）|
| 新增类型须逐处补分支、漏一处报错或按不限购放行 | GE-1-7 | 独立证实三处：`getActivityCounterWareLimitType` default→throw；`buildActivityLimitKey`/`getParentActivityBO` else→throw UnsupportedOperationException；`SyncExchangeOrderLimitHandler` else→return null(静默) | **Match（强证据）** |
| 限购准入层与伊藤正交、不影响伊藤 | GE-1-9 | grep 限购校验/saga/key 生成文件无伊藤/GIFT 分支；KB 伊藤特殊逻辑在库存预占层 | **Match（自查完成）** |
| 活动级+活动商品级扣减路径均现役 | GE-1-10 | jd-sep 标准 ext `checkActivityLimitAndAddCount`+`checkLimitAndAddCount` 均活代码；fin-pm 两枚举均在用 | **Match** |
| 老链路跨周期取消漏返还（最高风险） | code-context/T4 | 独立证实：jd-sep `getActivityLimitKey(activity,userPin)` 仅 `DateUtil.getDay()`=当前时刻、**无 createOrderTime 重载**；fin-pm `RollbackUserLimitCountCacheActionImpl:76/82/88` 用 `exchangeOrderCreated` 重建历史周期 key。两仓不对称属实 | **Match（打穿）** |
| 周期重置=北京时间+到点即切归零 | PM确认(P-1) | PM 主观语义，不可 code 核验，接受 | **Match（PM源）** |

> **D6.5 新鲜度**：本次 D1 未依赖过期 KB——所有"现状/复用现有/两仓机制不同"结论均有 `~/jd-repos` origin/release 实时 code 取证，非仅摘要。仅"重置点复用 ext JSON 位"一处标 ⚠️[据摘要判]（不影响判级）。

---

### Summary
- **L0**: 5/5 通过
- **L1**: 通过（含 D8 上游风险闭环 L1阻塞项全过、D9集合化专项全覆盖），0 降级
- **L2**: 通过，0 降级
- **D7 思维完整性**：F1 A / F2 A / F3 A / F4 A / F5 A- / F6 A（六点全 A/A-）
- **D7-B 分歧数**：trace虚标 0 / 类型分歧 0 / 跳步(缺锚点) 1（F5 缺 SM3 行，独立判定降级为提醒 P-1，不扣 F5 到 B）
- **D8 上游风险闭环**：闭环 12 / 丢失 0 / 未闭环 0（含 §5B 放大坑三段式齐、最高风险 T4/R-a 四处落点已打穿）
- **D9 字段级/可开工度**：字段级不足 0 / 纯后端替代缺失 0 / 自相矛盾 0 / 甩产研 0 / 推断未收敛 0 / 衔接缺失 0；集合化专项全覆盖
- **Verdict: L2**
- **Findings**：严重 0 / 一般 1（F-1 可退窗口 vs 记录保留时长）/ 提醒 4（P-1 SM3终态、P-2 运维清理静默、P-3 重置点默认值、P-4 可取消性交叉引用）
- **Action items for Writer**：1 项必改（F-1：§6 明确"可退窗口 ≤ 记录保留时长"或保留覆盖窗口，交研发确认）+ 4 项可选优化（提醒档，可 deliver/prototype 阶段补）。**无阻塞返工**，可进入 /prototype + deliver。

---

## [读取清单]

**知识库（KB）**
- `domains/finance/skills/sep-prd-reviewer/SKILL.md`（三阶段协议 + D1-D9 + 层级判定）
- `domains/finance/knowledge/requirement-type-spines.md`（配置型/状态流转 A级锚点 §四、CN5闸、集合化）
- `domains/finance/knowledge/thinking-factors.md`（LIM1-6/STK/CN5-11/P8-11/AUTH 因子定义）
- `applications/exchange/knowledge/business-rules.md`（16步校验链 STOCK→LIMIT→POINT、取消 Saga 补偿顺序、权益发放强制成功不变式、可取消性三类 R010-R012）
- `applications/exchange/knowledge/common-risks.md`（取消校验链待确认、认知陷阱）
- `domains/finance/knowledge/constitution.md`（C1-C4）、`product-scope.md`（不做什么：退款/物流越界边界）、`learned-rules.md`

**代码（两仓 origin/release，独立取证）**
- jd-sep：`ActivityLimitTypeEnum`/`ActivityWareLimitTypeEnum`（枚举全集+门店映射 switch throw）、`ActivityServiceImpl.getActivityLimitKey`(L623，仅 getDay()、无 createOrderTime 重载)、`CacheEnum`(day-key 格式)、`ExchangeAddAndCheckExchangeLimitExtStandardHorzService`(校验扣减活代码)、`CancelExchangeServiceImpl`(取消无 createOrderTime 重建)、`ExchangeRollbackExtStandardHorzService`
- fin-point-mall：`ActivityLimitTypeEnum`/`ActivityWareLimitTypeEnum`、`ActivityServiceImpl.buildActivityLimitCacheKey`(双重载：now + createOrderTime，else throw)、`SyncExchangeOrderLimitHandler.buildActivityLimitCacheKey`(L358，第三触点、else return null)、`RollbackUserLimitCountCacheActionImpl`(L76/82/88 用 exchangeOrderCreated)、`getParentActivityBO`(TTL路径 else throw)、`FinExchangeOrderLimit`(DB DO limit_key/limit_type/limit_value)、`ExchangeOrderLimitCacheCleanApiImpl`(永不过期key清理)
- grep：jd-sep 全 release 月/年深查铁律（命中仅积分发放风控+报表，异域）

**上游产出（阶段3 D8 专用）**
- `design/周期限购月年配置.md`（现状/gap/改造5块/影响面/R-a~R-e/§5B放大坑/§七需确认）
- `design/周期限购月年配置.adversary.md`（致命1 + 中等2/3 + 小4，全已亲验属实、design 已回退重写）
- `design/feature-list-v1.md`（F1-F6 + T1-T9）

**关键判断依据**
1. 阶段1 D7-A 在读 reasoning/design 前，从 code+spines 独立落盘并输出，未回改；F5 SM3 分歧、门店"自决→拦截"升级排除了偷看 trace 补判的信号。
2. 最高风险 T4/R-a 逐行打穿代码：jd-sep 取消用当前时刻算 key（`getActivityLimitKey` 无 createOrderTime 重载）、fin-pm 用兑换单创建时间重建历史周期 key——不对称属实，且 PRD 已在 §5.1/§5.2/F5/§6第1条四处转成明确产品风险（任务重点项通过）。
3. 「要改底层」深查铁律独立复核：grep 两仓无现成月/年兑换限购能力，判定成立、非误判。
4. 唯一一般 finding（F-1）是 T4/R-a 同失败面的残余边界（可退窗口 vs 记录保留时长），属完整性收口、非阻塞；其余 4 项提醒可后置。
