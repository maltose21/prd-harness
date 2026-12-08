# PRD-2026-024 Metrics

## Phase 1 (extract) 指标

| 轮次 | 需求点数 | 问题数([产品]阻塞) | 知识库自动回答/复用 | 剩余人工确认 | 备注 |
|------|---------|-------------------|-------------------|------------|------|
| 手写v1(未走skill) | 2 | 5(Q1-Q5) | — | 5 | 手写，未走 skill 闸门 |
| 手写v3(PM确认Q1-4后) | 2 | 1(Q8)+2轻确认 | 6 | 3 | 手写代码验证纠2处 |
| **extract/v1(skill正式)** | 2 | **2(Q9/Q8)** +1轻确认(Q7) | 6+PM已确认4 | 3 | **skill两道闸门新挖Q9(规则1/2非对称致命),去③选优虚增** |

## skill 重走 vs 手写 的增量价值（本次实证）

1. **card-brd-logic-critic 挖出手写遗漏的致命问题**：规则1(品牌会员卡展示)/规则2(非品牌会员卡只过滤)/规则3(泛指展示)三条对非品牌会员卡指示矛盾 → 非品牌会员卡露不露出未定义(Q9)。手写v1-v3全程把所有卡一视同仁，没发现这个非对称。
2. **card-reality-gap-checker 修正手写的定性虚增**：③"余额最多选优"手写判"新增规则、口径区别于比例最高"；skill深查推卡决策域发现 decideNoMixStrictOnlyOneCard 早有"取余额较大推卡"口径 → 真新增只是"接入余额链路+过滤+tie-break"，口径可复用。虚增改动面被纠正。
3. **④跳转链接复用陷阱确认**：buildRechargeUrl 在能力B且依赖充值档位，余额链路不查档位 → 落地页链接接入是新增不是复用。手写v3已模糊指向研发(T3)，skill给出精确依据。

## 关键教训（已固化为硬规则）

手写虽能出完整产出，但漏了逻辑闸门的致命发现(Q9)+虚增了改动面。印证"PRD任务必须走skill"硬规则(CLAUDE.md/AGENTS.md + 记忆 use-project-skills-not-manual-for-prd)。
采集侧：card-extract-pipeline / card-brd-logic-critic / card-reality-gap-checker 三次 Skill 调用已产生 skill-observer 上报事件。

## Phase 2 (draft) 指标

| 轮次 | Reviewer 发现数 | 严重 | 处理 |
|------|---------------|------|------|
| Writer v4 + Reviewer 1轮 | 3 | 1(Finding1) | Finding1定点修(Q9品牌会员过滤真新增非透传)/Finding2标注(tie-break单调性)/Finding3升T6(共享能力隔离) |

- AI-loop 轮次：2（Writer首轮 + Reviewer1轮定点修，未重写）达理想态
- 层级：L1+（可进 Phase 3）
- 采集：card-draft-pipeline / card-prd-writer(内部) / card-prd-reviewer 已上报

## Phase 3 (deliver) 指标

| 项 | 值 |
|----|----|
| 交付版行数 | ~174 → 裁剪后约 150（去 §0/0.5/0.6/6技术分析/7路由/8溯源/9变更/10迭代 + @reasoning） |
| 语言合规 | card-language-compliance 首验发现 3类硬技术(QPS/UV/商家ID)+~20处业务伪装型(链路/入参出参/透传/降级开关/缓存/渲染/并行) → 全部改净，复扫✅ |
| 结构完整 | §1-6 齐全，结构化块(字段来源/选取四要素/异常表/验收10条)保留 |
| 采集 | card-deliver-pipeline / card-language-compliance 已上报 |

**语言合规教训**：我自己 grep 只拦类名，漏了 QPS/UV/入参出参/透传/链路 这些"业务伪装型"技术表达；card-language-compliance skill 独立抓出——印证 skill 封装的检查比手写自查严，是"必须走 skill"的又一实证。

## 收尾
- 本 PRD deliver 完成 = AI 产出完成态，**非终版确认/上线态**。知识沉淀(/harvest)待线下评审通过+上线后由 PM 主动发起，当前不执行(核心原则11)。
- 全流程 Skill 调用（采集覆盖）：card-extract-pipeline、card-brd-logic-critic、card-reality-gap-checker、card-draft-pipeline、card-prd-writer、card-prd-reviewer、card-deliver-pipeline、card-language-compliance。

---

## Phase 3 交付指标（2026-09-28 重生成）

| 项 | 值 |
|---|---|
| draft 源 | v4.md 359 行（L1+） |
| deliver 旧版（8/17 系统） | 173 行 |
| deliver 新版（本次） | 132 行（-24%） |
| 2 维验证 | 语言合规 ✅（tech-scan exit 0）· 残留检查 ✅（@reasoning 0/[from: 0/分析腔 0） |
| 结构 | §1-§5：背景/故事/功能（2 功能点完整规则）/非功能/方案开放项（T1-T5 转业务语言） |
