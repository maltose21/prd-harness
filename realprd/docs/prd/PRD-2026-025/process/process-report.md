# PRD-2026-025 生成过程复盘

> 复盘对象：购物车场景购物卡露出策略优化（一期品牌购物卡）  
> 生成时间：2026-08-17 · 单会话完成 · 复盘方法：对话记录 + 落盘产物双源交叉  
> 重要修正：本报告按 `--until-line 634` 截断生成阶段；L635 之后是本复盘 skill 自身上下文，不能混入本次 PRD 生成过程。

---

## 一句话总结

**这次 AI 没有弹窗打断你，但不是“0 互动”。** 过程里你主动追问/补充了 **4 条关键输入**：初始 BRD 任务、询问购物车现状、要求基于现状判断方案、发截图并说明“正在向业务确认”。严格意义上“你纠正 AI 产出”是 **0 轮**，但“业务/现状补充”是 **3 条**，这些直接改变了后续深查和起草。流程上实际走了 **extract → draft** 两阶段，调用了 **2 个 skill + 6 次子助手/agent**；其中 draft 阶段一个 reviewer agent 超时失败，随后改用拆小 Explore 复核补救，属于一次明确的失败恢复 loop。

---

## 数字概览

| 指标 | 数 | 说明 |
|------|-----|------|
| AI 弹窗打断你 | **0 次** | `AskUserQuestion=0`，只代表没用弹窗提问，不代表没有讨论 |
| 你主动追问/补充 | **4 条** | 初始任务 1 条 + 中途追问/补充/截图 3 条 |
| 你纠正/补规则 | **严格纠错 0 轮；业务/现状补充 3 条** | L335/L354/L403 都不是“闲聊”，必须进过程复盘 |
| 走了几个阶段 | **2 个** | extract → draft；deliver 尚未发生 |
| 真正调用的 skill | **2 个，成功率 100%** | `card-extract-pipeline`、`card-draft-pipeline` |
| 子助手/agent | **6 次，5 成 1 败** | `Explore` 3/3；`general-purpose` 2/3，1 次 API/超时失败 |
| loop / 失败恢复 | **1 个明确候选** | reviewer agent 失败后，改用 Explore 拆小复核 |
| 自污染截断 | **L634** | L635 起进入 prd-process-analyzer 复盘上下文，必须截断 |

---

## 互动盘点：我问了什么、你又补了什么

**AI 打断式提问（AskUserQuestion）**：0 次。这里的“0”只表示没有弹窗打断式提问。

**你主动追问/补充/给证据**：4 条，其中 3 条发生在生成中途，直接影响 PRD 方案。

| 类型 | 你补了什么 | 对 PRD 生成的影响 |
|---|---|---|
| 初始任务 + 需求变更 | 基于桌面 BRD 生成卡中台 PRD，并说明“这个需求有变更，当做新任务来做” | 明确不能沿用 PRD-2026-024，需要从新 BRD 和图片重新抽取 |
| 用户追问 | “现在购物车的逻辑是什么” | 触发对购物车现状、分堆推荐、选卡/选档链路的代码深挖 |
| 用户追问 + 现状补充 | “基于现状再看看到底该怎做” | 促使 AI 从“BRD 想要什么”切换到“现状能力怎么最小改造” |
| 截图证据 + 业务确认中 | 发业务/研发截图，并说“你先起草，我正在向业务确认” | 把截图里的选卡现状纳入方案，起草时把业务未确认项标成待确认/代拍 |

**修正点**：旧报告把这些写成“都只是推进，不是返工”，所以摘要写成“你也没纠正过我一次”。更准确的说法是：**严格纠错 0，但用户主动补充/讨论 3 条；这些补充是生成过程的重要输入。**

---

## 纠错/补充盘点

| 轮次 | 类型 | 内容 | 根因/影响 |
|---|---|---|---|
| 1 | 现状追问 | “购物车逻辑是什么” | 初始 BRD 没给现网链路；需要查代码和知识库确认，不是 AI 产出错误 |
| 2 | 方案追问 | “基于现状该怎做” | 用户要求基于现状重新判断方案，推动 AI 做最小改造判断 |
| 3 | 截图证据/业务确认 | 截图 + “正在向业务确认” | 外部规则仍在确认，PRD 起草必须保留待确认项，不能假装已定 |

**严格纠错口径**：没有发现“AI 写错了，用户要求改回来”的轮次。  
**过程复盘口径**：有 3 条中途输入补充，不能报成 0。

---

## 输入完整度

4 页 BRD 给清了“要什么”（购物车露档位、动态文案、AB 三组），但“怎么落地”依赖大量现状和业务规则补齐：

| 最终用到的关键信息 | 初始 BRD 有吗 | 怎么补的 |
|---|---|---|
| 购物车现状是“分堆推荐、每堆选一张卡” | 没给 | 用户追问后，AI 查知识库 + 代码深挖 |
| 现状没有“按充值金额选最低/最高档”的能力 | 没给 | 查全档位计算规则坐实 |
| 文案“充 xxx 送 yy”拼装归端，不归卡中台 | 没给 | 知识库 + 代码职责边界确认 |
| “最低档/最多档”到底按哪个金额字段选 | 没给 | 起草中标待业务确认 |
| 选卡的“理由档”与展示档可能不一致 | 没给 | 用户截图后 AI 发现矛盾并标待确认 |
| 命中风控赠金被抹 0 | 没给 | 独立审查从代码链路补出 |

**结论**：初始输入不是“差”，而是这类需求本来就需要现网链路和业务确认补齐。复盘应该把这些补齐动作写出来，而不是只报“0 提问/0 纠错”。

---

## 这次实际怎么做出来的（真实流程）

| 步骤 | 阶段 | 用了什么 | 成败 | 做了什么 |
|---|---|---|---|---|
| 1 | extract | `card-extract-pipeline` skill | ✅ | 启动提取阶段，读取 BRD/图片，拉起知识接地和现状判断 |
| 2 | extract | `Explore` agent | ✅ | 深查购物车/购物卡推荐链路，找代码和知识库证据 |
| 3 | extract | `general-purpose` agent | ✅ | 做 BRD 逻辑/边界审查，辅助判断哪些能自决、哪些需待确认 |
| 4 | extract | `Explore` agent | ✅ | 在用户追问“基于现状怎么做”后，再查分堆选档链路 |
| 5 | draft | `card-draft-pipeline` skill | ✅ | 进入起草阶段，读取 extract 产物和 draft 流程要求 |
| 6 | draft | `general-purpose` agent | ✅ | Writer 类任务，生成/补全 PRD 草稿主体 |
| 7 | draft | `general-purpose` agent | ❌ | Reviewer 类任务遇到 API/120 秒超时，提前失败 |
| 8 | draft | `Explore` agent | ✅ | 拆小复核，补救 reviewer 失败，抓到风控抹赠金等缺口 |

**实际流程图**：

```text
初始 BRD + 图片 + “需求有变更”
  → card-extract-pipeline ✅
  → Explore / general-purpose 深查现状 ✅
  → 你追问购物车逻辑、要求基于现状判断
  → Explore 再深查分堆/选档链路 ✅
  → 你发截图并说明业务确认中
  → card-draft-pipeline ✅
  → Writer agent ✅
  → Reviewer agent ❌ 超时/API 失败
  → Explore 拆小复核 ✅（失败恢复 loop）
  → draft/v1.md + review-log.md
```

**loop / 重试 / 失败恢复**：

- `Explore` 出现 3 次：不是同一件事无意义重复，而是三段不同职责：初始代码深查、用户追问后的现状补查、reviewer 失败后的拆小复核。
- `general-purpose` 出现 3 次：前两次成功承担逻辑审查/写作，第三次 reviewer 失败。
- 明确失败恢复：draft 阶段 reviewer agent 失败后，紧跟 `Explore` 复核补救。这必须写入流程，不能只写“派了小助手”。

---

## 查了哪些知识库：怎么找到、先看什么、证据在哪

这次不是“凭空流程必读”。从 transcript 看，AI 先按 card 流水线做知识接地，再用 Read/Bash/Grep 深查购物车场景和代码。`knowledge_accesses` 里能看到明确证据。

| 文件/资料 | 怎么找到（机制 + 证据） | 查到/用于什么 | 采纳 |
|---|---|---|---|
| `knowledge/core/recommendation.md` | 先用 Bash 盘点推荐相关知识文件（L48），随后直接 Read（L56） | 购物车推荐、选卡/选档现状的核心规则入口 | ✅ |
| `knowledge/modules/recommendation.md` | 同一轮知识接地盘点（L48），随后直接 Read（L64） | 产品侧推荐模块口径，与 core 交叉验证 | ✅ |
| `knowledge/judgment-cards/recommendation-recharge-tiers.md` | 知识接地盘点（L48），随后直接 Read（L78） | 判断“充值档位推荐/选档”是否已有规则卡 | ✅ |
| `knowledge/process/requirement-type-spines.md` | 直接 Read（L83） | 起草时按需求类型套展示聚合/决策骨架 | ✅ |
| `knowledge/process/reality-grounding.md` | 直接 Read（L91） | 要求把 BRD 与现网真实能力接地，不只看需求字面 | ✅ |
| `knowledge/domain/glossary.md`、`learned-rules.md`、`card-platform-constitution.md` | 直接 Read（L96/L102/L107） | 术语、历史规则、卡平台硬约束 | 部分采纳 |
| `knowledge/domain/thinking-factors.md` | 关键词检索（L238：定位 DISP / M-IMPACT / M10 等段落） | 检查展示聚合类需求的思考因子 | ✅ |
| `knowledge/templates/draft-template.md` | draft 阶段直接 Read（L443） | PRD 草稿结构模板 | ✅ |
| `knowledge/code-context/virtual-card-sdk/...` | Bash/Grep 关键词检索（L124/L132/L137/L142 等） | 查购物车场景码、推荐链路、档位计算版本 | ✅，这是主力证据 |

**“流程必读”到底是什么流程？** 这里指 card 系列 pipeline 的知识接地流程：extract/draft 阶段会先做知识接地，读取 core/modules/process/domain/templates 等层级，再按需求词做代码和知识库检索。报告里以后不能只写“流程必读”，必须像上表一样写清楚“哪个流程 + 哪个动作 + 哪行证据”。

**知识库健康度**：知识库能提供推荐/档位判断入口，但“购物车按充值金额选最低/最高档现状无、受控点在上游选档规则”这条仍主要靠代码深查坐实，建议终版后沉淀到 `recommendation-recharge-tiers`。

---

## 耗时与消耗

| 项 | 数 | 说明 |
|---|---:|---|
| 时间跨度 | 约 2 小时 49 分（07:44→10:34） | 含等待和复盘前后，不等于净工时；生成阶段建议看截断前 |
| input token | 约 562k | 含 cache，不等于实际计费 |
| output token | 约 29k | 硬记录 |
| 分步单独耗时 | 拿不到 | 主流程无分阶段计量 |
| 子助手耗时 | 有部分记录 | 部分 token 为 NaN，不能编 |

---

## 闸门与记忆

- **hooks**：有 UserPromptSubmit / Stop / PreToolUse / PostToolUse 等生命周期记录；真拦截为 0。非阻断错误属于环境/辅助脚本噪音，不等于业务闸门拦截。
- **memory**：本次没有在自然文本里显式点名 memory slug；这只能说明“显式提及缺失”，不能证明记忆没有静默影响。
- **subagent 读取清单**：本次缺 `[读取清单]`，所以知识库/代码读取仍要靠 Read/Grep/Bash 记录还原。建议给 realprd 的 subagent prompt 接入读取清单约定。

---

## 数据可得性（这份报告的天花板）

| 项 | 取到没 | 说明 |
|---|---|---|
| AI 弹窗提问 | ✅ | `AskUserQuestion=0` 是硬信号 |
| 真人互动/补充 | ✅ | `human_input_events=4`，其中用户追问 2、业务/现状补充 3、截图 1 |
| skill/agent 调用序列 | ✅ | `flow_analysis` 可还原每一步和 loop |
| 知识库 Read/Grep/Bash 证据 | ✅ | `knowledge_accesses` 能说明怎么找到 |
| subagent 自报读取清单 | ❌ | 还没接入 `[读取清单]` 约定 |
| memory 显式提及 | ❌ | 无显式 slug，不等于没生效 |
| 自污染截断 | ✅ | 建议 `--until-line 634`；L635 后是复盘上下文 |

---

## 优化方向

1. **报告口径修正**：以后所有复盘都必须区分 `AskUserQuestion` 和 `human_input_events`。不能再把“AI 没弹窗”写成“全程 0 提问/0 互动”。
2. **流程复盘必须用 `flow_analysis`**：逐步写清 skill/agent、成败、阶段、loop。只写“调用了 2 个 skill”不合格。
3. **知识库来源必须写机制 + 证据**：`流程必读` 必须落到具体 pipeline/步骤/Read 或 Bash 行；否则标待确认。
4. **realprd 子助手接入读取清单**：给 card-extract/draft/deliver 及 reviewer/Explore 类任务末尾加 `[读取清单]`，让下次复盘不用靠还原。
5. **沉淀购物车选档规则**：终版后把“购物车按充值金额选最低/最高档现状无、受控点在上游选档规则”补进 `recommendation-recharge-tiers`。

---

## 数据来源（供复算）

<!--
- transcript: ~/.claude/projects/<local-realprd-workspace>/24edef44-36c0-4dd7-890d-570ca63d8729.jsonl
- 生成阶段扫描命令: python3 scan_transcript.py <jsonl> --until-line 634 --json
- 自污染检测: L635 prd-process-analyzer skill injection → suggested_until_line=634
- AskUserQuestion: 0
- human_input_events: L5 初始任务+变更; L335 购物车逻辑追问; L354 基于现状再判断; L403 图片+业务确认中
- skill_sequence/flow_analysis: L15 card-extract-pipeline ✅; L182 Explore ✅; L224 general-purpose ✅; L368 Explore ✅; L424 card-draft-pipeline ✅; L454 general-purpose ✅; L485 general-purpose ❌; L496 Explore ✅
- loop_candidates: Explore repeated×3; general-purpose repeated×3; L485 failure_recovery → L496 Explore
- knowledge_accesses: L48 Bash盘点知识文件; L56 Read core/recommendation; L64 Read modules/recommendation; L78 Read recommendation-recharge-tiers; L83 Read requirement-type-spines; L443 Read draft-template; L124/L132/L137/L142 Bash/Grep code-context
-->
