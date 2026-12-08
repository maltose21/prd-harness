# PRD-2026-024 Review Log

## Round 2 — skill 正式重走（card-draft-pipeline Writer-Reviewer loop，2026-08-17）

**背景**：按项目硬规则用 skill 重走。extract 由 card-extract-pipeline + card-brd-logic-critic（闸门1逻辑）+ card-reality-gap-checker（闸门2现状）驱动，挖出手写遗漏的 Q9 致命歧义 + 纠正③选优虚增。draft v4 由 card-prd-writer 写、card-prd-reviewer 独立验。

**Writer v4 相对手写 v3 的变更**：
- Q9=b：露出范围收窄到品牌会员购物卡（非品牌会员卡不展示），解决 BRD 规则1/2 非对称致命歧义
- Q8=b：本金/赠金任一路异常即返错误、端不露出（不再静默显示偏小余额）
- ③选优定性：从"新增规则"改为"口径复用推卡决策域、真新增只是接入+过滤+tie-break"（去虚增）

**card-prd-reviewer 裁定**：L0 通过；1 严重(L1缺口) + 2 提醒(L2)。三个重点结论经代码独立坐实全成立（Q9=b可落地/Q8=b自洽且现状diff讲清/③口径去虚增正确）。

### Finding 1（严重/L1）— 已修
Q9=b 品牌会员过滤被当"能力A现有透传字段"，实为真新增。Reviewer 坐实：能力A（QueryGiftCardBalanceByVendorStrategy.assembleVendorPropertyVO）不读/不输出会员标，该过滤只在能力B recommend 模式。原始 submemberinfo 可得但能力A丢了。
- **修**：①字段来源表"是否品牌会员"改为"🆕加工（新增读取会员标+过滤）"、logo同标现状未输出；②三档定性表"露出卡范围"改为**真新增**；③新增 T5（会员标读取接入研发项）。
- 性质：与前期"异常降级当现成"同类错——把新增当现成透传。skill reviewer 独立抓出，手写 v3 也有此隐患（v3 未收窄范围故未暴露）。

### Finding 2（提醒/L2）— 已标注
并列 tie-break"标识越大=越新"单调性假设未坐实（与历史坑"活动ID最大=最新依赖ID递增"同源）。已在 §7 Q3 补 Reviewer 提醒；风险低（并列余额相同对用户无差异，仅影响链接可复现），不阻塞。

### Finding 3（提醒/L2）— 已升级为正式约束
"中台不做业务过滤"历史坑规避原写在"仅供参考"区。已提为正式待产研 **T6**（三重过滤+异常改造须场景开关隔离，不改坏会员中心/直播间）。

**终止判断**：Finding1 修后 → L1+，可进 Phase 3。产品结论 Q9=b/Q8=b/③去虚增经代码坐实成立。

---

## Round 1 — 独立代码验证（干净上下文 agent，2026-08-16，手写阶段）

**验证对象**：draft/v2.md
**验证方式**：general-purpose agent 独立读 core/shop-display §17、接口文档、能力A策略源码（QueryGiftCardBalanceByVendorStrategy.java 全文）、modules 产品层，在看不到 Writer 推理的前提下逐条核查现状主张。

### 6 个核心主张核查结论

| # | 主张 | 结论 | 证据 |
|---|------|------|------|
| 1 | 按商家查余额能力已有，出参含 balance/memberId/vendorId | ✅属实 | assembleVendorPropertyVO L207-263；接口文档 §2.4 |
| 2 | 能力A出参无链接字段=真新增 | ✅属实 | 组装全程未 set URL（L217-260）|
| 2b | "复用能力B的 buildRechargeUrl+channel 机制"拼链接 | ⚠️夸大→已删 | 能力B是独立 Strategy+独立入参(RechargeInfoGroupQueryParam.extMap)，能力A入参 VendorCardBalanceQueryParam 不读 extMap，不能直接复用；属跨能力误用+替研发指定实现 |
| 3 | 能力A返回全部卡不选优、"余额最多"是新口径 | ✅属实 | assembleVendorPropertyVO 遍历所有卡无 pick；现状"比例最高"只在能力B pickBest |
| 4 | 200 静默截断 | ✅属实 | core §17.2 锚点 queryStorageManageMidListByVendor pageSize=200 只取第1页 |
| 5 | isQueryShoppingCardSwitch 关→降级 | ✅属实 | degradation() L318-320 |
| 6 | 1082=时尚卡；入参 subType 单值 | ✅属实 | core §4；VendorCardBalanceQueryParam.subType 单值 String |

### 证伪级问题（1 处，硬伤）

**❌ AC8/DD4「异常返错误状态、不静默降级」与能力A实际行为矛盾。**
- 实锤：QueryGiftCardBalanceByVendorStrategy 本金 queryPrincipalBalanceByMembers(L146-172)、赠金 queryBonusByOrg(L179-202) 均 catch Throwable 返空 Map，getOrEmptyMap 超时也返空，组装照样 setCode(SUCCESS)(L120-130)。
- 即：本金/赠金某路系统异常时，能力A **静默降级为空/0 且返回成功**，端无法区分"无卡"与"系统挂了"。
- 根因：v2 把 §3 按卡ID查详情的"任一失败即 SYSTEM_DEGRADATION"语义错套到了按商家查余额链路，且 §3.1 异常场景自己又写"单路超时返空不中断"——自相矛盾。
- **处置**：v3 如实改为现状"静默降级"，并按 reality-grounding 用户视角自检升为 **Q8 产品决策**（展示场景静默显示错余额=预期落差，比不露出更坑，须 PM 定该不该改）。

### 越界问题（1 处）

**⚠️ 跳转链接"复用能力B机制"= 替研发指定复用哪个类/字段，属技术实现映射（违反核心原则2/4）。**
- **处置**：v3 删除所有 buildRechargeUrl/needRechargeUrl/channel 技术表述，产品层只留"卡中台拼链接+渠道后缀"，接入方式归研发（T3）。

### 遗漏提示（reviewer 提，已评估）

- "余额>0才展示、全0不返回"改变现网透传契约（modules 业务规则7"透传不过滤"）——v3 候选4 已识别为 learned-rule 候选，定性修正为"展示场景专属规则，须与列表场景隔离"。
- "会员中心+直播间都当能力A复用者"不准——直播间(9000,最优卡)更像能力B。v3 隐式关联提醒已弱化表述，隔离结论不受影响。

## v2 → v3 变更清单

1. 现状判断表新增"异常时余额展示=需产品决策"行；@reasoning 去掉"复用能力B机制"表述
2. §3.1 异常场景整段重写：现状真实行为表 + Q8 产品决策
3. §3.1 ④ 跳转链接：删技术机制表述
4. §3.2 店铺位异常：补"总余额同样受静默降级影响"
5. AC8：改为随 Q8 定验收口径
6. §6 T3 去技术类名 + 新增 T4（异常降级语义改造）
7. §7 新增 Q8（阻塞 AC8）；Q2 去技术表述
8. §8 溯源：纠"异常不降级"→"静默降级"，加验证记录行
9. §10：L2→L1+，Q8 列为进 deliver 前的拍板项

## 待 PM 决策项（进 deliver 前）

- **Q8（阻塞验收）**：异常时余额少算，静默显示偏小 vs 任一路失败即不露出。建议后者。
- Q7（轻确认）：店铺位聚合页链接是否也卡中台拼。
- Q3并列兜底（轻确认）：余额相同取 memberId 较大，PM 可覆盖。
- Q6（研发，不阻塞）：搜后 QPS + 单次批量商家数。
