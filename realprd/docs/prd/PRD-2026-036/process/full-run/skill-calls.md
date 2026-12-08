# PRD-2026-036 本轮真实调用记录

项目：`/Users/cuizhaoming1/Documents/trae_projects/realprd`。唯一需求输入：`docs/prd/PRD-2026-036/brd.md`。当前模型保持不变；本轮不触发 harvest、不改知识库/规则/代码、不记录人工采纳或上线。

时间使用 UTC。入口调用发生于 2026-10-27T13:59:52Z 至 2026-10-27T14:07:49Z 的已观测窗口内；无法从当前工具结果取得更精确的单次调用时间，不虚构秒级时间。

## 阶段状态

| 阶段 | 真实工具与 Skill | 状态 | 对应产物/限制 |
|---|---|---|---|
| Phase 1 入口 | `functions.Skill(skill="card-extract-pipeline")` | 加载成功；实际提取未完成 | 工具返回 `Launching skill`，随后真实加载完整流程；不等同子任务完成 |
| 知识加载 | `functions.Skill(skill="card-knowledge-loader")` | 真实加载成功，知识准备执行未完成 | 执行子任务回报及status.json已记录加载；随后再次429，未进入独立闸门 |
| 逻辑闸 | `card-brd-logic-critic` | 待调用 | 须独立执行并保存报告/读取清单 |
| 现状闸 | `card-reality-gap-checker` | 待调用 | 须独立执行并保存报告/读取清单 |
| 问题路由 | `card-question-router` | 待调用 | 来源系统口径/归属按规则留业务/研发，不代定算法 |
| 追问边界 | `card-scope-filter` | 待调用 | 须独立执行并保存报告/读取清单 |
| 提取收敛 | 已加载入口指引 | 未完成 | 本轮从 `extract/v2.md` 起；不覆盖旧版本 |
| 方案设计 | `card-solution-design` | 未进入 | 从 `design/feature-list-v2.md` 起 |
| 独立方案审核 | `card-solution-reviewer` | 未进入 | 不允许主流程自审 |
| 草稿入口 | `card-draft-pipeline` | 未进入 | 需先过方案审核 |
| 独立写审循环 | `card-prd-writer` / `card-prd-reviewer` | 未进入 | 从 `draft/v2.md` 起，保留旧 review-log |
| 干净上下文现状复验 | `card-reality-gap-checker` | 未进入 | 不跨未通过阶段 |
| 交付入口 | `card-deliver-pipeline` | 未进入 | 不提前生成交付版 |
| 独立交付审查 | `card-language-compliance` / `card-completeness-checker` | 未进入 | 保存各报告，不能自审代替 |
| 收尾 | `neat-freak` | 已加载用于阻塞对账；交付后收尾未进入 | 只核对本 PRD；本次沿用已加载指引，不重复调用，不计作完整流程收尾通过 |

## 本轮实际读取清单

### 入口前核对（主流程，不冒充独立子任务）

- `/Users/cuizhaoming1/Documents/trae_projects/realprd/CLAUDE.md`：全文，134 行，项目流程与边界硬规则。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/AGENTS.md`：全文，134 行，兼容流程硬规则。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-036/brd.md`：全文，19 行，唯一需求输入。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-036/meta.yaml`：全文，18 行，仅核对旧状态。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-036/process/knowledge-read-manifest.md`：全文，95 行，仅核对旧失败/核查历史，不当作本轮成功执行。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-036/process/metrics.md`：全文，35 行，仅核对旧流程历史。
- `/Users/cuizhaoming1/.claude/projects/-Users-cuizhaoming1/memory/test-memory.md`：真实 Read 失败，文件不存在；未获得内容，不视为已读。
- 通过 `functions.Bash` 有界目录搜索核对本 PRD、局部规则及 hooks 路径；未全文扫描旧 PRD 或源码。

### 入口加载

- `functions.Skill` 真实加载 `/Users/cuizhaoming1/.claude/skills/card-extract-pipeline` 的指引全文；未用 Read 技能说明代替调用。
- 独立子任务尚未返回；其读取清单后续按实际结果原样归档，不从旧清单复制冒充。

## 旧历史保留与版本基线

2026-10-27T14:07:49Z 核对：只有旧 v1，无 v2，无既存 full-run。本轮版本从 v2 起，若被占用顺延。旧记录包含 Unknown skill、429 及未审核状态，全部保留，不能改写为本轮通过。

以下 SHA-256 由真实 `shasum -a 256` 取得，后续只核对是否保持不变。

| 旧文件（相对本 PRD 目录） | SHA-256 |
|---|---|
| `brd.md` | `63c45d1a7bb8f57559f117d48c42644796887ee992b6c7031f0c1edff356d3a6` |
| `meta.yaml` | `0f68b26f13bf5ea551d9be8246b3495bcc9b42036ac27b8164a266e11652cb7d` |
| `extract/v1.md` | `136d1ba3e24be6d229392501b876a151c3a29671f6d82082458c37ca11f93079` |
| `extract/answers.md` | `d697e4e81fee614f72c2aaa3865e817b48b3b483f570038ef404e14d9fec81ef` |
| `design/feature-list-v1.md` | `10b3be87bba611872f48f5cd2c3734b3b35f889cadd0e229ee51212f67cdcf9b` |
| `draft/v1.md` | `ad8132aae251306b3638374a3c3024f2860689a4b56428c8f369c40c08f2a8e7` |
| `draft/review-log.md` | `879804ca1a70b44293958eeb7489b35f104d4fd92244710f747c6829c0cb918c` |
| `process/knowledge-read-manifest.md` | `ea11dfd1e4b7734f20735a8c05fbc49918c2ee2ebf700fd492c95306a4f2624d` |
| `process/metrics.md` | `d4cc7447e88258729945a6a2957099ae62cf78f4c98e6582d080bf5c3b25b8f2` |

## Trace / Observer

- 旧过程记录称已有本地 Trace start；本轮尚未直接核实 Trace 文件，不重复伪记 start。
- 尚未产生本轮草稿，不记录本轮 draft、accept、complete 或 harvest。
- CLI Skill Observer 仅按实际技能调用及其既有契约处理，不手工伪造成功埋点。上传情况未核实。

## 错误与重试边界

- 主会话说明此前 429 已等待 65 秒，本次为唯一续作；若本轮再遇 429/Stream 中断，立即通知主会话并停在具体闸门，不重复重试、不换模型、不手写替代、不跨阶段。
- 主会话另试原生 Zero 子会话因 `CWD_NOT_AUTHORIZED` 未创建；本轮不创建 Zero 会话、不修改目录权限。
- 前次阻塞：知识准备期间再次返回429（tokens limit for minute），requestId=`1793110194299e9024d7966494d13897266d0bc752519`。当时执行子任务停止；没有新extract/v2或后续业务产物，不能计为提取完成。父会话当时将`status.json`更新为blocked。

## 2026-10-27 后续续作与最新阻塞

核对时点：2026-10-27T14:27:11Z；此为真实`date -u`核对时间，不冒充每次工具调用的秒级时间。

- 再次实际调用`functions.Skill(skill="card-knowledge-loader")`，返回`Launching skill`并加载全文指引；没有再次执行PRD编号占位，也没有重复调用neat-freak。
- 主流程重新读取的材料：`CLAUDE.md:1-134`、`AGENTS.md:1-134`、`brd.md:1-19`、`knowledge/core/global.md:1-317`、`knowledge/product-prd-framework/PM_AGENT.md:1-26`、`knowledge/domain/learned-rules.md:1-152`、`skills/card-extract-pipeline/SKILL.md:1-126`（仅刷新已调用入口的指引，不计新Skill调用）。
- L0索引首个Read因内容超过工具单次上限未返回正文；随后分页实际读取`knowledge/_index/cards.json:1-100`及`:101-291`，得到完整284条索引。这是读取方式修正，不是知识加载阶段完成；模块双层与条件材料仍未完成。
- 发起独立SDK执行任务`a4e3327accc0df3b7`，目标为完成Phase 1；首个模型请求即429，未执行其指引中的Skill、未产生独立闸门报告或新业务稿。不能把子任务提示词里的计划Skill算成实际调用。
- 最新真实错误：`RATE_LIMIT` / `tokens limit for minute`，requestId=`1793111150414ec446b37905644a4a714dce6a5d2b5f1`。失败通知明确记录实际API模型为`gpt-6.1-sol`，执行任务已停止，没有循环重试。
- 调度参数误带`model=opus`，未获用户授权，不应使用；此次失败通知显示实际发往API仍为`gpt-6.1-sol`。此错误调度未计作有效阶段执行；没有据此换模型继续。后续调度须省略模型覆盖。
- 未重试原生子会话、未改变目录授权。核对提取/方案/草稿目录仍仅旧v1；9份旧文件SHA-256基线此前复核全部一致，没有新extract/v2、方案v2、draft/v2或交付版。
- 该次状态为blocked，停于Phase 1知识准备；已完成阶段任务为空。未生成新PRD代替失败流程，后续独立审核、写审、交付和交付验证均未执行。

## 2026-10-28：10次授权批次的最新状态

- 实际发起5/10次恢复：1、4次返回429，2、3次仅中止通知，第5次归档真实入口调用和知识读取后，独立逻辑SDK首请求403预算/鉴权拒绝，并出现初始化模型与当前模型不一致。详见`retry-batch-2026-10-28.md`，第6–10次未执行，不把未执行写成失败或成功。
- 第4/5次主流程实际调用`card-extract-pipeline`、`card-knowledge-loader`，读取归档见`phase1-reads-recovery-05.md`。三域Core/Product、术语与流程材料已读；模块必确认维度片段仍仅定位未读。没有知识准备完整放行或提取完成记录。
- 独立逻辑上下文没有实际Skill调用/BRD读取/报告；SDK初始化和失败不算`card-brd-logic-critic`成功调用。现状闸、问题路由、独立职责过滤及设计/写审/交付仍未执行。
- 父会话真实读取`phase1-sdk-logic-recovery-05.jsonl:1-12`及`phase1-sdk-logic-recovery-05-error.json:1-64`，验证403原文、模型不一致及缺失requestId；sessionId不是requestId。该拒绝属于独立SDK执行入口，不证明当前主模型预算已耗尽。
- 当前已停止该入口，`status.json`记录blocked、5/10及余下5次未执行原因。没有新业务v2或交付版，不改旧稿或知识库，不记录人工采纳/评审通过/上线/完整流程完成。沿用已加载neat-freak指引做本需求阻塞日志对账，不重复调用、不计交付收尾通过。
