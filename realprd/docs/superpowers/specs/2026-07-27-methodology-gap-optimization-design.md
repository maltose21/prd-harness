# RealPRD 全方面优化设计（对照 AI 协作五机制方法论）

> 历史参考：本设计是 RealPRD 能力演进记录，不是当前业务事实源、不是当前执行指令源；若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

> 日期：2026-07-27
> 输入：桌面 `AI-COLLABORATION-PATTERNS_副本.md`（姊妹项目「积分商城 PRD plugin」沉淀的 5 机制方法论 v2）
> 方法：派 6 个审计 agent 逐机制读 RealPRD **真实文件**对照找 gap（不信 CLAUDE.md 自述），主 agent 亲自核实 4 个 P0/P1 硬改点。
> PM 三项范围决策：①全做 P0+P1+P2；②资损硬校验=照搬方法论；③提问模式=转「代拍+附依据+留否决」。

---

## 一、审计结论总览

RealPRD 整体落地扎实——机制1（三档闸门）、机制5（骨架槽）比方法论自身案例做得还彻底。但存在 **1 个可让违规产出溜过的硬洞**，且机制2（方法论本周最强调）是最弱环节。

| 机制 | 状态 | 核心 gap（文件:行证据） |
|------|------|------|
| ①主动思考 | 良好 | 深查铁律缺「查全部代码来源」反问；穷举缺「被篡改/安全」维度 |
| ②避免频繁提问 | **最弱** | 自决闸只在 `reality-grounding.md:98-109`（Phase1 专用），**没进每会话必加载**（教训A重演）；`question-router.md:31` 第1关判据用了方法论明确否定的「人能不能答」；全局规则仍是旧阻塞式追问口径，无代拍 |
| ③思维记录 | 部分 | `@reasoning` 内嵌注释但 **hook 完全不检查其存在/覆盖**（`validate-prd-l0.sh` 不查）→ 命中方法论失效模式「混在一起→推理被省略」；缺显式「推测」态、缺取舍轴字段 |
| ④强化对抗 | 部分 | `@reasoning` 内联在 draft，reviewer 读的正是该文件（`prd-reviewer.md`+`draft-pipeline SKILL.md:99`）→ 推理层未隔离，有被带偏风险；clean-context 打穿只在记忆手动做，未写进 pipeline |
| ⑤先定形状 | 良好 | §0.6 蓝图是最干净的投影却没被数；用户场景/边界/异常是自由填散文→质量飘忽风险最高 |
| 元教训 | 部分·**有硬洞** | hook matcher 只挂 `Write`（`hooks.json:18,50`）→ 先 Write 合规版再 Edit/MultiEdit 注入可绕过；`validate-prd-l0.sh:33` 只 gate 最新目录，多 PRD 会话旧目录零拦截；`__tests__/` 无一条绕过测试 |

---

## 二、优化项清单（按优先级）

### ⚠️ 实测发现（2026-07-27，比原审计更严重）

主 agent 亲自实测 + claude-code-guide 查官方文档确认：**现有 PreWrite 术语门禁在真实环境里从未生效过**，不是「Edit 能绕过」而是「门从没锁上」。

> **2026-08-16 落地状态**：P0-1 已修复。`hooks/lib-hook-input.sh` 统一兼容真实 stdin JSON 与旧测试输入；`validate-prd-write.sh` 支持 Write 的 `content` 与 Edit 的 `old_string/new_string` 合成后内容；`hooks/hooks.json` 已把 PRD 术语门禁接入 PreToolUse/Edit，PostToolUse/Edit 也接入溯源和需求类型结构反馈。新增 JSON payload 与 Edit 注入回归用例，见 `tests/test-validate-prd-write.sh`、`tests/test-hooks-integration.sh`、`hooks/__tests__/test-reasoning-strip.sh`。

- **根因**：`validate-prd-write.sh:7` 用 `FILE_PATH="${CLAUDE_FILE_PATH:-}"` 取路径，但 **Claude Code 根本没有 `CLAUDE_FILE_PATH` 这个环境变量**（官方 hook 变量只有 `CLAUDE_PROJECT_DIR`/`CLAUDE_PLUGIN_ROOT` 等）。真实 hook 输入是 **stdin 一段 JSON**：`{"tool_name":"Write","tool_input":{"file_path":"...","content":"..."}}`。
- **后果**：`FILE_PATH` 恒空 → `docs/prd` 路径判断失败 → 脚本第 10 行直接 `exit 0` 放行。实测 E2（喂真实 JSON 含 `queryVirtualCard`）→ **exit 0，未拦截**。
- **假安全感**：`test-reasoning-strip.sh:6` 自己 `export CLAUDE_FILE_PATH=...` 造了个真实环境不存在的变量，把坏脚本测成绿的——这是方法论「敌意测试缺失」的活案例。
- **失效范围**：`validate-prd-write.sh`（唯一硬拦 exit 2，失效）、`validate-prd-source-coverage.sh:7`（软提醒，同样失效但影响小）。**`validate-prd-l0.sh` 不受影响**（Stop hook，靠扫 `docs/prd/*` 目录定位，是目前唯一真正在工作的确定性门禁）。hooks.json 里 prompt 型 hook（LLM 读 tool_input）不受 shell 变量影响，正常。
- **新约束**：本机 `jq` 是坏的 npm 包（缺 commander 模块），**脚本改造不能依赖 jq**，用 grep/sed 从 stdin JSON 抠 `file_path`/`content`。

### P0 — 硬洞（能让违规产出溜过执行层门禁）

**P0-1｜修复失效的 hook 接口 + 四维②③补全**（升级：从「补 Edit」变「修根本失效」）
- **2026-08-16 落地状态**：已修复。`hooks/lib-hook-input.sh` 统一兼容真实 stdin JSON 与旧测试输入；`validate-prd-write.sh` 支持 Write 的 `content` 与 Edit 的 `old_string/new_string` 合成后内容；`hooks/hooks.json` 已把 PRD 术语门禁接入 PreToolUse/Edit，PostToolUse/Edit 也接入溯源和需求类型结构反馈。新增 JSON payload 与 Edit 注入回归用例，见 `tests/test-validate-prd-write.sh`、`tests/test-hooks-integration.sh`、`hooks/__tests__/test-reasoning-strip.sh`。
- 现状：见上「实测发现」——`validate-prd-write.sh`/`validate-prd-source-coverage.sh` 靠不存在的环境变量，真实环境失效。
- 改动：
  - 两脚本改为从 **stdin JSON 解析** `tool_input.file_path`（不用 jq，用 grep/sed）；Write 场景从 `tool_input.content` 取内容，Edit 场景先解析出 `file_path` 再直接 `cat` 该文件拿全文（PreEdit 时文件是编辑前状态，但 old_string/new_string 也在 JSON 里可拼查）。
  - PreToolUse matcher `Write` → `Write|Edit`（术语门禁+职责边界门禁对 Edit 也跑；**官方无 MultiEdit 工具，不处理**）。
  - PostToolUse matcher `Write` → `Write|Edit`（此时文件已落盘，直接 cat 最终全文，最可靠）。
  - **修 `test-reasoning-strip.sh`**：删掉 `export CLAUDE_FILE_PATH`，改喂真实 JSON stdin，让测试反映真实调用。
- 验收：喂真实 JSON（含 `queryVirtualCard`）→ exit 2；构造「Write 合规 v1 → Edit 注入类名」→ PreEdit exit 2。

**P0-2｜hook 四维①补全：l0.sh 不再只 gate 全局最新目录**
- **2026-08-16 落地状态**：已修复。`hooks/validate-prd-l0.sh` 默认改为扫描近期触碰过的每个 PRD 目录的最新产物；若没有近期目标则回退检查全局最新产物，避免空跑。显式 `PRD_L0_TARGET` 仍保留给单文件测试。新增敌意回归 `hooks/__tests__/test-l0-multi-dir.sh`，覆盖“旧 PRD 目录被编辑注入技术术语，但另一个新 PRD 文件更新时间更晚”的绕过场景。
- 现状：`validate-prd-l0.sh:33` `ls -t docs/prd/*/draft/v*.md | head -1` 只取全局最新一个文件。多 PRD 会话时，旧目录的 Edit 注入不被 Stop 门禁看见。
- 改动：Stop 时对**本会话所有被触碰过的 PRD 目录的最新产物**逐个校验（用 `git diff --name-only` 或近 N 分钟 mtime 圈定「本轮动过的」PRD 文件集合，逐个跑 l0 逻辑），不再 head -1。
- 验收：两个 PRD 目录并存，对旧目录 Edit 注入类名，Stop l0 exit 2。

**P0-3｜自决闸提升到每会话必加载 + 改 question-router 判据**（机制2 教训A）
- **2026-08-16 落地状态**：已修复，并与 P1-2 的「代拍+附依据+留否决」一起落地。`CLAUDE.md`/`AGENTS.md`/`knowledge/process/prd-rules-detail.md` 已把第0关提升为问 PM 前的强制动作；`skills/card-question-router/SKILL.md` 已把第0步改为自决判定，不再用「Can PM answer alone」；`commands/extract.md` 与 `skills/card-extract-pipeline/SKILL.md` 已同步执行约束。新增 `tests/test-question-routing-rules.sh` 防旧规则回潮。
- 现状：四问自决闸内容优秀（`reality-grounding.md:98-109`）但锁在 Phase1 专用文件；`CLAUDE.md:36-45` 追问路由节无自决闸；`question-router.md:31` 第1关用被否定的判据。
- 改动：
  - `CLAUDE.md` 追问路由节前**加「自决优先闸（第0关）」**，写成动作（「问之前先自检属于哪一类」），指向 `reality-grounding.md` 四问为单一真相源（不双写机制细节）。
  - `question-router.md` Decision Logic **加第0关**：判据从「Can PM answer alone?」改为「**是否只有人的主观意图/业务取舍/外部优先级能定**」——UX/交互自己拍、有代码事实去查、KB 已有定论直接用，三关过不了才路由。

### P1 — 命中方法论失效模式（高性价比）

**P1-1｜@reasoning 覆盖门禁**（机制3：把「独立文件强制写全」的强制力用门禁补回内嵌方案）
- **2026-08-16 落地状态**：已修复。新增 `hooks/validate-prd-reasoning-coverage.sh` 作为 PostToolUse 软提醒，覆盖 §0.6 功能点蓝图拆分/类型判定注释，以及每个 §3.N 功能点的需求类型/拆分决策注释；已接入 `hooks/hooks.json` 的 Write/Edit。新增 `tests/test-validate-prd-reasoning-coverage.sh`，并在 `tests/test-hooks-integration.sh` 校验 Hook 接线。
- 现状：agent 省略 @reasoning，PRD 照过全部 hook。
- 改动：PostToolUse（draft）加软提醒——扫 §0.6 拆分决策 + §3.N 需求类型判定是否配 @reasoning 块，缺失列出功能点号提醒补。**软提醒不阻塞**（避免机器判「决策点该不该注」误杀，anti-Goodhart）。
- 验收：写一份 §3.2 无 @reasoning 的 draft，PostWrite 提醒「§3.2 缺决策注释」。

**P1-2｜提问模式转「代拍+附依据+留否决」**（机制2 补丁3，PM 决策②）
- **2026-08-16 落地状态**：已随 P0-3 一并落地。能自决的口径写 `⚠️ [代拍:基于{依据}，不对请改]`，不进入阻塞问题清单；真正不可自决的 `[产品]` 问题改为按破坏半径优先、同类成套追问。
- 现状：`CLAUDE.md:40` 曾使用旧阻塞式 `[产品]` 追问口径。
- 改动：追问路由节改写协作模式——
  - 能自决的（过了第0关自决闸）→ **AI 代拍 + 附一句依据 + 标「⚠️代拍:不对请改」**，写入产出物，不阻塞、不事前问。
  - 真过不了自决闸的（只有 PM 主观意图能定）→ 才当场追问；**要问就同类成套问全，单拎一个孤立问题 = 没扫全的警报**。
  - 不再硬性「≤5」，改为「破坏半径最大×最不可自决」的少数关键问题当场问，其余全代拍。
- 边界（对抗性提示，PM 可否决）：北极星是「压缩发现链路」，代拍降低单轮打断次数但把纠错后置。若某类代拍错误率高（如金额档位），应回退为当场问。

**P1-3｜clean-context 对抗闸写进 draft-pipeline**（机制4 治法B）
- **2026-08-16 落地状态**：已修复。`skills/card-draft-pipeline/SKILL.md` 新增 Phase 2b.5，在 Writer-Reviewer 收敛到 L1 后、PM 审阅前执行最多 1 轮 clean-context 对抗复核；复用 `card-reality-gap-checker`，按「致命/中等/小」分级，致命洞回退 Writer。`tests/test-parallel-skills.sh` 已增加流程接线回归。
- 现状：clean-context 打穿只在记忆（`clean_context_verification_for_prd.md`）手动做，未固化进 pipeline。
- 改动：draft-pipeline 在 PM 交付前加一道**可选对抗闸**——起 clean-context subagent（默认「方案有错」、带 Grep/Glob 代码工具），产「致命/中等/小」洞分级，致命洞→回退 writer。**接入 reality-gap-checker 已有的原始码 grep 能力，不新建 agent**（奥卡姆）。
- 边界：设为 draft loop 收敛后、deliver 前触发；MAX 1 轮（已有 3 轮 writer-reviewer loop，不叠加过多）。

### P2 — 增量完善

**P2-1｜§0.6 蓝图→§3.N 投影数数**（机制5）
- **2026-08-16 落地状态**：已修复。`hooks/validate-prd-l0.sh` 在 draft L0 软提醒中增加 §0.6 功能点蓝图数量 vs §3.N 功能点数量的投影检查；仅当 §0.6 存在时提醒，避免历史草稿噪音；新增 `tests/fixtures/prd-l0-draft-blueprint-mismatch.md` 与 `tests/test-validate-prd-l0.sh` 回归。
- 改动：l0.sh 加软提醒——§0.6 蓝图行数 vs §3.N 章节数，差异>0 提醒（蓝图每行应有对应功能点）。最干净的投影却没被数，低成本。

**P2-2｜@reasoning 补「取舍轴」字段 + 证据补「推测」态**（机制3）
- **2026-08-16 落地状态**：已修复。`knowledge/templates/draft-template.md` 与 `skills/card-prd-writer/SKILL.md` 的 @reasoning 结构从旧结构升级为 5 字段，新增 `trade-off` 取舍轴；`hooks/validate-prd-reasoning-coverage.sh` 已软提醒缺失固定字段；`knowledge/templates/source-annotations.md` 增加 `[推测:基于X推,未验证]`；`hooks/validate-prd-source-coverage.sh` 已将推测态视为合法待验证标注。`tests/test-template-consistency.sh`、`tests/test-validate-prd-reasoning-coverage.sh` 与 `tests/test-validate-prd-source-coverage.sh` 已覆盖。
- 改动：`draft-template.md` @reasoning 旧字段集增第5位「取舍轴（成本/体验/风险/工作量）」；证据三态在 `reality-grounding.md:73-75` 已有 `[推测:基于X推,未验证]`，但 `source-annotations.md` 未同步——补齐正文标注规范的推测态。

**P2-3｜深查铁律补「查全部代码来源」+ 穷举补「被篡改/安全」**（机制1）
- **2026-08-16 落地状态**：已修复。`knowledge/process/reality-grounding.md` 深查铁律新增「查全部代码来源」动作；`knowledge/domain/thinking-factors.md` 异常类新增 E8「被篡改/越权」，并将相关 writer/reviewer/extract/spines/checklist 引用同步到 E1-E8/E3-E8。新增 `tests/test-thinking-factor-rules.sh` 防引用回退。
- 改动：`reality-grounding.md:66-70` 深查动作加第4点「查全部代码来源（本项目单仓 virtual-card-sdk，但新老架构/多模块可能藏同功能异名能力）」；`thinking-factors.md` 异常类补「被篡改/越权」因子（资损场景适用）。

**P2-4｜资损高危显式标记**（机制1，PM 拍板：只覆盖产品范围）
- **2026-08-16 落地状态**：已修复。`knowledge/domain/thinking-factors.md` 增加涉金额/额度/权益计量的「资损高危」产品块规范；`knowledge/process/requirement-type-spines.md` 与 `skills/card-prd-writer/SKILL.md` 已要求决策类/消费写类涉金额权益时写「资损高危 + 对照基准 + 产品可定义出错场景」；`hooks/validate-prd-l0.sh` 增加软提醒，不阻断。新增 `tests/fixtures/prd-l0-draft-risk-missing.md` 与 `tests/test-thinking-factor-rules.sh`/`tests/test-validate-prd-l0.sh` 覆盖。
- **落地边界（PM 2026-07-27 确认）：只覆盖产品能验证的部分，不碰研发**。金额/额度/权益计量类功能点，draft 强制显式标「资损高危」+ 给对照基准（如「上浮后金额 vs 原价，应 ≥ 原价」）+ 穷举**产品可定义**的金额出错场景（档位设错/公式算错/精度口径）。研发侧机制（幂等/对账/并发写）仍归 🔧 待产研讨论，不纳入产品硬校验（与核心原则「只产品级 PRD 不碰研发」+ 记忆「联调=不做改造」一致）。
- 落地：`thinking-factors.md` + `requirement-type-spines.md` 消费写类，把「资损高危显式标记」设为消费写/决策类涉金额功能点的**必填块**；l0.sh 对涉金额功能点软提醒是否标了高危块。

**P2-5｜补敌意测试**（元教训 深化1）
- **2026-08-16 落地状态**：已修复。新增 `tests/test-adversarial-bypass-cases.sh`，集中覆盖 Write→Edit 技术术语注入、非最新 PRD 目录 Stop L0 漏检、假 `[from:]` 属语义层真伪判断边界；已接入 `tests/run-all.sh`。其中假来源不做确定性硬拦，确认由 Stop agent 的「溯源标注真伪」步骤检查。
- 改动：`hooks/__tests__/` 加 3 类绕过用例：Write-then-Edit 注入类名、假 `[from:]` 来源、非最新 PRD 目录 Edit 注入。把「能不能绕过」变回归用例。

---

## 三、不照搬方法论的对抗性判断（PM 可否决）

1. **机制3「拆独立 reasoning.md 文件」→ 不拆**：真 gap 是「没门禁强制写全」不是「该不该独立文件」。P1-1 加覆盖门禁即可，不必大动 template+writer+reviewer+strip 逻辑（奥卡姆）。
2. **机制4「下游前端/后端/测试多视角反推标准」→ 部分不适用**：RealPRD 只产品级 PRD 不碰研发，前端/后端视角不适用；保留「研发能否据此评审」+「验收可机器验证」的适配，已由 prd-quality-standard 部分覆盖，本次不新增。
3. **机制2「硬砍到只问1个」→ 改模式而非死磕数字**：落地为「代拍+留否决」协作翻转（P1-2），比硬砍数字1 更稳、更契合北极星。

---

## 四、实施顺序与验证

顺序：P0（堵洞）→ P1（失效模式）→ P2（完善）。每项改完派 clean-context 对抗 subagent 实测（尤其 P0 hook 用敌意输入实测能否绕过）。

**收敛信号**：新一轮对抗提不出「致命洞」，只剩口味分歧。

**回退设计**：
- 洞在单项改动 → 步内重做（MAX 2 轮）。
- 洞的根因在方案（如 P1-2 代拍破坏北极星）→ 回到本设计文档重议，PM 拍板。
- hook 改动引入误杀真实 PRD → 用现有金样本回归（`tests/` 已有），误杀即回退该维度。

---

## 五、影响文件清单

| 优先级 | 文件 | 改动 |
|------|------|------|
| P0-1 | `hooks/hooks.json` | matcher `Write`→`Write\|Edit`（Pre+Post；官方无 MultiEdit） |
| P0-1 | `hooks/validate-prd-write.sh` | 改从 stdin JSON 解析 file_path/content（不用 jq），修复根本失效 |
| P0-1 | `hooks/validate-prd-source-coverage.sh` | 同上，改从 stdin JSON 解析路径 |
| P0-1 | `hooks/__tests__/test-reasoning-strip.sh` | 删 export CLAUDE_FILE_PATH，改喂真实 JSON stdin |
| P0-2 | `hooks/validate-prd-l0.sh` | 圈定本轮动过的 PRD 集合逐个校验，不 head -1 |
| P0-3 | `CLAUDE.md` | 追问路由节加自决优先闸（第0关），指向 reality-grounding |
| P0-3 | `agents/question-router.md` | Decision Logic 加第0关，改判据 |
| P1-1 | `hooks/hooks.json` | PostWrite 加 @reasoning 覆盖软提醒 |
| P1-2 | `CLAUDE.md` | 追问路由节改「代拍+附依据+留否决」模式 |
| P1-3 | `skills/draft-pipeline/SKILL.md` | 加 clean-context 对抗闸（复用 reality-gap-checker 能力） |
| P2-1 | `hooks/validate-prd-l0.sh` | §0.6 蓝图 vs §3.N 数数软提醒 |
| P2-2 | `knowledge/templates/draft-template.md` + `source-annotations.md` | @reasoning 加取舍轴字段 + 推测态 |
| P2-3 | `reality-grounding.md` + `thinking-factors.md` | 深查补第4点 + 穷举补被篡改维度 |
| P2-4 | `thinking-factors.md` + `requirement-type-spines.md` + `l0.sh` | 资损高危显式标记必填块 |
| P2-5 | `hooks/__tests__/` | 加 3 类敌意绕过用例 |
