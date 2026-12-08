# PRD-Metrics — 指标与归因规范

> 本文件是 sep-prd-metrics skill 的口径真相源：指标定义 + 6 类归因判据 + 价目表。
> collect.py 依此产出 metrics.json，render_html.py 依此渲染。未来跨产品线复用，不写死单一业务线。

## 1. 三类指标

### 质量（Quality）
| 指标 | 定义 | 来源 |
|------|------|------|
| `quality_level` | L0/L1/L2 质量层级 | review-report 顶部"质量层级/质量层级判定/层级判定/Quality Judgment/Verdict/Level"标记后紧邻的 Lx（取自然版本序最新版本，v2 < v10；最新版本缺 Lx 时为 `null`，不得沿用旧版本层级） |
| `correction_count` | 该 PRD 全部 review-report 的纠错 finding 总数 | 6 类结构解析后求和 |
| `quality_report_missing` | 单篇 PRD 是否缺 review-report | 项目全局有 review-report 不代表每篇都有；缺单篇报告时 `correction_count=null`，渲染为“缺报告”，不能算 0 纠错 |
| `quality_report_parse_issue` | 单篇 PRD 的 review-report 是否存在但 finding 未可信解析 | `parse_status` 不在 `ok/no_active_findings` 时为 true；`correction_count=null`，渲染为“解析告警”，不能算 0 纠错 |
| `severity` | 🔴red / 🟡yellow / 🟢green / unknown 计数 | 严重度列/emoji/【重中轻】/高低/P0-P3/S0-S3/[SEVERE/MEDIUM/LOW] 标签，均归三档 |
| `writer_reviewer_rounds` | Writer↔Reviewer 收敛轮数 | process/metrics.md「Writer-Reviewer 轮次」 |

> 纠错 finding 六类结构：① `| ID/编号/序号 | …严重度/等级/级别/优先级… | …Finding/发现/问题/缺陷 |` 标准 Findings 表（行 ID 可为字母、数字或中文编号；单独 `建议` 列并入 `fix_suggestion`；`结论/结果` 列只有同时具备维度+位置锚时才视为 finding，避免复核表的"✅修好"误计）；② `| 维度 | 结论 |` 维度结论表（只抽含 must-fix/should/[严重]/[一般]/[提醒] 的行）；③ `### 🔴 HIGH-1 —` emoji 标题；④ `### 必须修复`/`### 建议修复`/`必修问题`/`建议问题`/`## Must-fix`/`## Nits` 段落编号项；⑤ `**严重**：无 / **一般**： / **提醒**：` 粗体标签（仅 Findings 段内，防散文误配）；⑥ 正文内联 `**[一般] ...**` / `**[提醒] ...**` 标签（忽略 `## 总判` 后的汇总复述）。解析器按 标准表→维度结论表→emoji→段落→粗体标签→内联标签 顺序取首个非空。
> 维度归因兜底：先读表格 Dimension/标题中的 D/L/STK/LIM/CN/SM 等结构码；若旧报告未写维度，才按通用关键词补 D2(语言/措辞/file:line)、D4(维度分解/类型)、D9(页面/字段/控件/按钮)、D6(知识库变更/衔接)、D5(遗漏/边界)。兜底只服务 metrics 聚类，不回写原报告；目标是 `blank_dims=0`，避免高频问题落入空桶。
> 只计 active finding：`非缺陷`、severity=`已修复`、`无 severe finding` 等审计/汇总行不计；`must-fix（已修）`/`should（已修）` 仍计，因为它们记录了本轮真实纠错。
> 增量复查报告允许只有 `quality_level`、无新增 finding；此时 `correction_count` 不新增，但质量层级仍必须被解析出来。
> 单篇缺 `review-report-v*.md` 时，`quality_level=null`、`correction_count=null`、`quality_report_missing=true`；报告存在但 parser 只能判 `findings_unparsed/no_findings_parsed/unreadable` 时，`quality_report_parse_issue=true`、`correction_count=null`。两者都是“未知”，不是 0 纠错。`severity_density` 遇缺报告或解析告警都 SKIP，不把未知样本算 PASS。
> Reviewer 报告里 D8/D9 专表只作审计明细，不作为 metrics 主数据源；凡是 D8/D9 判 ❌，必须同步进入 `### Findings` 表且 `Dimension` 标 `D8`/`D9`，否则 correction_count/severity 会漏算。

### 采纳（Adoption）
历史 PRD 无机器可读采纳字段 → 用代理信号近似（领导已拍板）：
| label | 触发 |
|-------|------|
| `delivered` | 存在 `deliver/final.md`，或 meta.yaml `status` 含 "deliver" |
| `finalized_rerun` | 存在同名 `<PRD>-final/` 目录（终版重跑已产出） |
| `in_progress` | status 含 "progress"/"extract" |
| `unknown` | 无 final.md、无 status 且无 -final |
> 二版建议：meta.yaml 加机器可读 `adoption: adopted|rejected|partial` 字段，供精确统计。

### 效率（Efficiency）
| 指标 | 定义 | 来源 |
|------|------|------|
| `tokens.{input,output,cache_read,cache_creation}` | 归属该 PRD 的全部 session 累加 | Claude `message.usage`；Codex `token_count.info.last_token_usage` |
| `elapsed_seconds` | session 内首末 timestamp 跨度 | 会话文件 `timestamp` |
| `cost_usd` | model×token×价目表 | 见 §3 |

> session 归属：grep 会话文件里 `PRD-\d{4}-\d{3}` 命中最高者（attributionSkill 不可靠，实测 25 turn 仅 13 有且值为阶段无关串）。
> Codex `input_tokens` 已包含 cached/cache_write 子集；采集时先拆成「未命中缓存 input + cache_read + cache_creation」，避免 token 与成本双计。
> 报表必须显示效率覆盖率：有 session 的 PRD 数 / PRD 总数、无独立 session 归属数、可计价 PRD 数。总 token/耗时/成本只覆盖有 session 的样本；无 session 或变体被 canonical owner 去重的样本不能按 0 成本/0 token 解读。

## 2. 六类归因（每 finding 归且仅归一类）

> 死规矩：每条归因点到具体 finding 原文（`source_quote`），不许空泛判断。分类器按「维度码 + 关键词」双信号判，命中优先级 ⑤>⑥>③>①>②>④（先排"非 AI 错"和"重犯"，再排具体成因，最后兜底到最常见的规划/完整性）。

| # | category | 含义 | 判据信号（finding 文本/维度码） | 扣分 |
|---|----------|------|------------------------------|------|
| ① | `input_inaccurate` | 输入不准：上游输入（PM 需求表述 / extract 产出喂给 draft）本身错或缺，导致 finding | "extract 自称/漏采"、把代码已知项当 `[需确认]` 甩出、需求表述矛盾 | 扣 |
| ② | `skill_harness_weak` | skill/harness 弱：生成 skill 自身推理/读码出错，本可避免 | D1 溯源类 + "误读/误attribution/造假/code-fact/矛盾/过度声明" | 扣 |
| ③ | `kb_gap` | 知识库缺/旧：KB 缺该信息或已有记录过期/不一致，非 skill 之过 | "KB 未表态/无记录/未收录"、"过期 KB 记录"、"知识库不一致"、"待补" | 扣 |
| ④ | `planning_weak` | 规划弱：分解/规划漏项（完整性/遗漏/穷尽性） | D4/D5 + "未穷尽/漏/未覆盖/缺失/不穷尽/未枚举" | 扣 |
| ⑤ | `pm_preference` | PM 偏好变化：因 PM 主观改主意，非 AI 错 | "PM 定/改/偏好"、纯主观 `[需确认:产品]` 且无代码可依 | **不扣** |
| ⑥ | `gate_uncovered` | 闸门未覆盖致同类错重犯 | "重犯/第 N 次/同类/闸未触发/gate/again" | 扣 |

> `source_quote` = 该 finding 从 review-report 抽出的原文片段（表格 Finding 列 / emoji 标题 / 段落项文字），本身即"点到原文"。分类命中的关键词记入 `category_signal` 备查。
> 单篇缺 `review-report-v*.md` 时，`attribution_report_missing=true`；报告存在但 finding 未可信解析时，`attribution_report_parse_issue=true`。两类 PRD 都不进入 6 类归因分布；报表显示“缺报告/解析告警”，不能用 `{}` 误读为“0 个归因问题”。

## 3. 价目表（成本自算，无成本字段）

来源：`claude-api` skill，cached 2026-06-24，单位 $/1M tokens。

| model 族 | input | output |
|----------|-------|--------|
| opus (4.8/5/4.7/4.6) | $5 | $25 |
| sonnet (5/4.6) | $3 | $15 |
| haiku (4.5) | $1 | $5 |

- cache_read = input_rate × 0.10；cache_write = input_rate × 1.25（5 分钟 TTL，会话文件不记 TTL 取默认）。
- 单 turn 成本 = (input×in + cache_read×in×0.1 + cache_creation×in×1.25 + output×out) / 1e6。
- **未知 model（如 `GPT-5.5`、`mco-6`、`<synthetic>`）**：不匹配任何族 → 该 turn 成本排除，`cost_flag` 标注排除数，`_meta.unpriced_models` 列出。**假设未验证，不瞎填**。

## 4. 数据源清单
- `docs/prd/*/draft/review-report-v*.md` — 纠错 findings + L 等级
- `docs/prd/*/process/metrics.md` — Writer-Reviewer 轮次
- `docs/prd/*/meta.yaml` — 采纳 status
- `~/.claude/projects/<slug>/*.jsonl` — Claude transcript token/耗时/成本（slug = 项目绝对路径所有非字母数字换 `-`）
- `~/.codex/sessions/**/*.jsonl` — Codex session token/耗时；按 `session_meta`/`turn_context` 的 `cwd` 或 `workspace_roots` 匹配项目根，未知模型不估成本

---

# 二期：通用可扩展（探测 + 插件契约）

> 二期把"写死读哪些文件"改成"用前先扫描 + 指标插件化"。核心：换个没有 deliver/harvest 的项目也能用——探测到哪些源就算哪些指标，缺的**诚实标 skipped 不假装**。

## 5. 能力探测（probe）—— 用前先扫描

`scripts/probe.py <根> [--json]` 扫项目根，探测 8 类数据源，输出"源清单 + 每源命中数"：

| 源名 | 探测方式 | 缺失时 |
|------|---------|--------|
| `review_report` | `docs/prd/*/draft/review-report-v*.md` 计数 | quality/attribution/repeat_error/severity_density 跳过 |
| `process_metrics` | `docs/prd/*/process/metrics.md` 计数 | rounds 跳过 |
| `meta` | `docs/prd/*/meta.yaml` 计数 | adoption 的可选增强信号；缺 meta 不应跳过 adoption |
| `deliver` | `docs/prd/*/deliver/` 目录数（+final.md 数） | quality_score/severity_density/deliver_validation 跳过 |
| `prd_dirs` | `docs/prd/*` 目录数 | 错根守卫（0 则 exit 2）；存在 review/process/meta/deliver/transcripts 任一指标源即为有效根 |
| `git` | 根下有无 `.git` | git 类指标（预留）跳过 |
| `otel` | ① env `OTEL_*`/`CLAUDE_CODE_ENABLE_TELEMETRY` ② settings.json 开关/OTLP endpoint ③ 落地 `otel*.json(l)` 文件 | **退回会话文件解析**（fallback） |
| `transcripts` | Claude：由根路径派生 slug → `~/.claude/projects/<slug>/*.jsonl`；Codex：扫描 `~/.codex/sessions/**/*.jsonl` 并匹配 cwd/workspace_roots | efficiency 跳过 |

- **OTEL 探测到就用、没有就退回一期文件解析**（领导拍板）。本机实测未开 OTEL（env/settings/落地文件均无），probe 诚实标 `not enabled → falls back to transcripts`，不假装有真数据。OTEL 字段规格（`claude_code.cost.usage`/`token.usage` 按 model/skill/agent 归因、`api_request` 含 cost_usd/duration_ms/token）见 Claude Code 官方 monitoring-usage 文档，待接真源时消费。
- **0 源可用是合法答案**：空目录 → probe 报"0 源可用，这不是空指标是诚实报告"，collect `--allow-empty` 全标 skipped（反向验证：证明缺源不静默算 0）。

## 6. 指标插件契约（最重要交付）

**加一个新指标 = 在 `scripts/metrics/` 丢一个 `<name>.py`**，零改 collect.py / render_html.py。

一个指标模块必须暴露 4 个名字：

```python
NAME     = "my_metric"          # 唯一键
REQUIRES = ["review_report"]    # 依赖的 probe 源名（见 §5 表）；全齐才跑
FIELDS   = ["my_field"]          # 写入 record 的键；缺源时这些键填 null
ORDER    = 55                    # 可选，定输出/渲染顺序（默认 100）
def collect(ctx) -> dict:        # 返回 {prd_id: {field: value, ...}, ...}
    ...
```

**发现机制**：`metrics/__init__.py` 扫本目录所有非 `_` 开头的 `.py`，`exec_module` 后检查是否具备 `NAME/REQUIRES/collect`，有则纳入，按 `(ORDER, NAME)` 排序。一个 broken 插件只告警不拖垮全局。

**ctx 提供的共享上下文**（collect.py 预解析一次，避免各模块重复 IO）：
| key | 内容 |
|-----|------|
| `root` | 项目根绝对路径 |
| `prd_ids` | 全部 PRD 目录名（记录集） |
| `prd_dirs` | 全部 PRD 目录绝对路径（供按当前文件系统重放校验） |
| `base_of` | `{prd_id: base_id}`（剥 -final/-rerun/-iso 后缀） |
| `available` | 可用 probe 源名集合（判 REQUIRES 是否满足） |
| `reports_by_prd` | `{prd_id: {level, findings}}`（findings 已解析+attribution+fix_suggestion） |
| `tx_by_prd` / `canonical_owner` | 会话文件聚合 + 每 base_id 的规范归属目录 |

**缺源降级（死规矩）**：REQUIRES 未满足 → 该模块的每个 FIELD 填 `null`，并在 record 的 `_skipped[NAME] = "缺 <src>"` 记一笔。渲染层显示"本项目无 <源>，此指标跳过"。**绝不静默算 0。**

**渲染自适应**：render_html.py 读 meta 里的 probe manifest + registry，只渲染可用块、缺的显式标跳过；`指标模块登记表`面板自动列出每个被发现的模块——新模块无需改渲染代码就出现（插件价值验证）。注意区分两层状态：`available=true` 只代表 REQUIRES 数据源存在；模块还可声明 `runtime_status`。如 `quality_score.runtime_status=contract_only` 表示交付目录存在、契约模块可运行，但真 Judge 未接入，HTML 必须以 ⚠️ 标识，不得显示绿色“可用”。

**一期指标已迁为模块**（迁移期有冻结基线校验，后续真实语料发现 false green/false skip 时按测试+规范留痕修正）：quality / attribution / rounds / adoption / efficiency。解析/定价逻辑抽进 `scripts/_lib.py`，模块调它；后续口径修正须在本规范对应章节留痕（如 adoption 增加 final.md 代理证据、review-report 版本改自然排序）。

## 7. 指标模块（业界最佳实践 + 当前门禁重放）

### 7.1 repeat_error（Sentry 式重复坑指纹）
- **原理**：Sentry 指纹的是错误**类型/栈**（稳定信号），不是人类可读消息（易变）。实测 Reviewer finding 文案跨版本重写极重（最明显重现 char-Jaccard 仅 0.15，噪声 0.10，模糊文本匹配不可靠）。
- **主指纹 = 结构信号**：`sorted(维度/规则码) + 归因类别`，如 `s:D5|planning_weak`（一类完整性规划缺陷），跨同 base_id 多轮 `review-report-v*.md` 重现 = 闸门反复漏的那类。**副指纹**：归一化文本 hashlib（catch 逐字重复）；无码 finding 优雅降级为文本 hash 不丢。
- **归一化规则**（`references/repeat-error-normalize.json`，业务词不写死进代码）：去 index 前缀(HIGH-1/必修①) → 业务名词(`business_terms` 词表)→ `<BIZ>` → 通用易变 token(PRD 号/§/line/数字)→占位符 → 去停用词。词表可换产品线；文件缺失则退回通用归一化。
- **输出**：repeat_rate=重现数/总数、regression_rate=重现指纹/唯一指纹、clusters 明细。单轮 review-report 报 0 + note（无跨版本信号）；同 base_id 全部变体都缺 review-report 时 `coverage_status=missing_report`、rate=null + note；任一评审轮 finding 未可信解析时 `coverage_status=parse_issue`、rate=null + note。未知样本不能按 0 复发计算。

### 7.2 quality_score（LLM-as-Judge 质量打分契约）
- **rubric**（`references/quality-judge-rubric.md` 单一真相源，权重从 md 表解析）：来源标注率 0.30 / 字段覆盖 0.25 / 业务语言合规 0.25 / 风险闭环 0.20，各 0–100，overall=加权和。band：L2≥85 / L1 65–84 / L0<65。
- **硬要求：judge 必须换模型**（同模型自评有 self-enhancement bias）。每条判分记 `judge_model`/`generator_model`，相等 → 标 `invalid: same-model`（标记不丢弃）。
- **本期不真跑**（执行者无稳定判模型）：定 rubric + judge prompt 契约 + 留 `_judge()` 调用位；造 `references/quality-judge-sample.json` 一条样例判分证数据流通。`overall` 由权重**重算不信 fixture 自报**（防撒谎）。其余篇 honest null（status=judge_not_wired），不吞 0。模块 registry 声明 `runtime_status=contract_only`，渲染层必须显示 ⚠️ 而不是绿色可用。接真判时实现 `_judge()` 并把 runtime_status 改回 active。

### 7.3 severity_density（SonarQube 式密度 + 门禁）
- **加权密度** = (🔴×3 + 🟡×1 + 🟢×0.3) / final.md 行数 × 100（严重度加权，仿 SonarQube 技债权重）；规模用 final.md 行数，探测得到才算，无 final.md → density=null+reason，不假装 0。
- **门禁**（`references/severity-gate.json` 可配阈值）：任意🔴 → **FAIL**；有 final.md 时加权密度 > `fail_density` → FAIL，> `warn_density` → WARN，否则 PASS；无 final.md 且无🔴 → **SKIP**，不能把未交付样本算作 PASS。阈值改文件即生效（非硬编码）。

### 7.4 deliver_validation（当前交付硬闸重放）
- **目的**：历史 review-report 可能在旧 harness 下已绿，但 `deliver/final.md` 不符合当前 `common/hooks/validate-prd-write.sh`，或缺少交付评审需要的 `final.docx`；该指标重放当前交付闸门，显式暴露假绿。
- **输出**：`deliver_validation.status=pass|fail|missing_final|validator_missing`，`gate=PASS|FAIL|SKIP`，并保留首行摘要、截断 stderr、`docx_exists`、`docx_media_count`、`png_refs`、`unique_png_refs` 和 `failures[]`。失败不并入旧纠错数，避免篡改历史评审，只作为当前合规告警。
- **报告展示**：HTML 报表除逐篇失败明细外，必须汇总 `failures[].kind` 的失败类型分布；`validate-prd-write.sh` 失败需尽量细分为 `final_md_technical_terms` / `final_md_missing_3a` / `final_md_product_pending` 等可行动子类，并对来源/推断/代拍/产品待确认/半成品等可 grep 残留做独立共检。来源残留覆盖 `[from:]` / `[source:]` / `[来源:]` / `[出处:]` / `[依据:]` / `[参考:]` / `[ref:]`、对应 `【】` 全角括号写法及置信度字样；推断/产品待确认同样覆盖 `[]` 与 `【】`。多错误 PRD 不能只因 hook 首个摘要是 `final_md_*` 就把同篇其它 `final_md_*`、`prototype_html_missing`、`missing_docx` 等根因藏掉。
- **Word 双版判据**：有 `final.md` 就必须有 `deliver/final.docx`；若 §3A 章节内引用原型 PNG，则 `final.docx` 内必须存在 `word/media/*`，media 数不得少于唯一原型图数，且 media 内容哈希必须覆盖 §3A 引用的原型 PNG 文件内容。唯一图按解析后的物理路径去重（`docs/prototypes/...` 与 `../../../prototypes/...` 指向同一文件只算 1 张），否则说明 Word 评审版漏嵌图或嵌错图。§3A 外的附录图片不作为交互交付图计入该判据，保持与 `validate-prd-write.sh` Check9 范围一致。
- **HTML 存证判据**：若 §3A 章节内引用原型 PNG，则每张唯一原型图必须存在同名 `.html` 源文件（如 `frame-01.png` → `frame-01.html`）。当前 `validate-prd-write.sh` 已硬拦缺同名 HTML；`deliver_validation` 仍复检并标 `prototype_html_missing`，用于暴露历史产物或绕过 hook 的存证缺口，不回写历史评审结论。
- **缺 final 判据**：PRD 尚无 `deliver/` 目录 → `SKIP`（未进入交付）；`deliver/` 目录已存在但缺 `final.md` → `FAIL`（交付节点半成品）。

## 8. fix_suggestion —— finding 完整改法（非截断）
review-report 的"建议/改成什么"抽进 record 的 `findings[].fix_suggestion`：
- emoji 报告：finding block 内 `- **建议**：…` 整条（cut 在下一 bullet，不串到下条 finding 的位置/问题）。
- 表格/散文报告：Finding 文本内的 `建议：…` 标记后全文；无冒号时退回 `建议<动词>…` 内联子句（跳过"建议问题/建议修复"标题词防误配）。
- **完整不截断**（一期只存前 120 字）：实测最长 143 字完整抽出。

## 9. 迁移回归证明（历史基线）
`scripts/assert_no_regression.py <baseline> <current>` 曾按 **prd_id 交集**比 correction_count / quality_level / cost_usd 证明模块化迁移不改旧口径（外部新增目录不算回归）。后续真实语料暴露 false green/false skip 时，以新增测试和本规范留痕为准主动修正，不再把迁移期逐字节一致当成永久冻结。
- 静态源字段迁移期已对一期基线校验；后续已明确修正 review-report 最新版本排序为自然版本序。
- cost_usd 唯一 live 差异经诊断=**会话文件漂移**（本会话 .jsonl 自身增长）：用**冻结快照**让新旧逻辑吃同一输入 → scan 层 11 base_id cost/token/session 差异 NONE、端到端假根 old-vs-new PASS 全篇一致。
