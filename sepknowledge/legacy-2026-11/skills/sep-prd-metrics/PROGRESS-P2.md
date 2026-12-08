# PRD-Metrics 二期（通用可扩展）— 进度

> 断了/换会话先读本文件续做，别重做。每完成一项即更新。一期进度见 PROGRESS.md（勿动一期指标值）。

## 目标 / 顺序 / 最大风险（≤10 行）
- **目标**：把一期"写死读哪些文件"的 prd-metrics 改成**通用可扩展**——①用前先 probe 探测数据源(OTEL/review/metrics.md/meta/git/deliver)，缺的诚实标 skipped 不假装；②指标做成**插件**(scripts/metrics/*.py 各声明 REQUIRES + collect(ctx))。再抄三样业界实践：Sentry 重复坑指纹 / LLM-as-Judge 质量打分契约 / SonarQube 分级密度+门禁。
- **顺序**：任务0(基线21✅)→任务1(probe+插件契约+迁移,内核先做)→任务2(三实践模块)→任务3(渲染自适应+fix_suggestion)→终检。
- **死规矩**：迁移后一期 21 篇 correction_count/quality_level/cost_usd 逐字节等于 /tmp/m0.json；每模块缺源=null+计数不吞0；框架层不许写死"积分商城/PRD-2026/deliver/final"(grep 必空)；禁标准库外依赖。
- **最大风险**：① 迁移 collect.py 内部逻辑时不小心改了指标值(用 /tmp/m0.json diff 断言防)；② 通用性——归一化/门禁阈值若写死业务词就破功(走可配词表)；③ 空目录假根必须 probe 报 0 源、collect 不崩全 skipped(反向验证)。

## 任务 0 — 基线 ✅ (2026-07-31)
- `collect.py>/tmp/m0.json && len` = **21** ✅ 对上（会话起始捕获时刻）。环境实测：OTEL 未开(env/settings 均无)、git 存在、21 PRD/17 review/14 metrics.md/12 meta.yaml/20 final.md。
- **⚠️ 会话中途外部变更（非我所为，透明记录）**：`docs/prd/PRD-2026-012/` 于 12:23 出现（空子目录，无 review-report/final.md），疑似并行批处理产生。此后 live collect 返回 22。类比一期"68 vs 67 jsonl"先例（董事会已放行"继续未停"），**不停**。/tmp/m0.json 冻结在 21 当基线。
- **零回归口径修正**：diff 断言按 m0 与 m1 的 **prd_id 交集**（=21 篇基线）逐篇比 correction_count/quality_level/cost_usd 一致；新增空目录 012 是新数据不算回归。这正是死规矩"一期 21 篇逐字节一致"的精确落地。**我不碰 012（非我创建）**，git status 会显示其为他人的 untracked。

## 任务 1 — 能力探测 + 指标插件契约 ✅ (2026-07-31)
- **probe.py** ✅：扫根探 8 源(review_report/process_metrics/meta/deliver/prd_dirs/git/otel/transcripts)，出"源清单+命中数"。实测真根 7/8 可用(otel 诚实标 not enabled→fallback transcripts)；空目录 /tmp/fakeroot → **0 源可用**+显式"这不是空指标是诚实报告"。`--json` 供 collect 消费。
- **_lib.py** ✅：把一期 collect.py 全部解析/定价/transcript 逻辑 **verbatim 抽出**（构造上保证行为不变），metric 模块调它。
- **metrics/ 注册式插件** ✅：`__init__.py` 文件系统发现(NAME/REQUIRES/FIELDS/collect)，缺源→null+`_skipped`计数不吞0。迁 5 模块：quality/attribution/rounds/adoption/efficiency，行为不变。加新指标=丢个文件，零改 collect/render。
- **collect.py 重写为编排器** ✅：probe→build_ctx(解析一次)→run_all(只跑齐源的)→组装记录(保持一期顶层 shape，render+acceptance grep 不破)。错根/无源 exit 2 不静默。
- **零回归证明（死规矩·三重锁）** ✅：
  1. **静态源字段逐字节一致**：correction_count / quality_level 对 /tmp/m0.json 的 21 篇 **NONE 不一致**（源是静态 md，铁证）。
  2. **cost_usd 冻结输入等价**：唯一 live 差异 PRD-2026-004(233.86→250.14)经诊断=**会话文件漂移**（本会话 Claude/Codex jsonl 自身增长且频繁提及 004；实测同一逻辑连跑得 233.86→250.14→251.38→251.79 随时钟单调升）。用**冻结快照**让新旧逻辑吃同一输入：scan 层 11 base_id 的 cost/token/session 差异 **NONE**；端到端假根 old-vs-new collect **PASS 全 22 篇** 三字段一致。
  3. 断言脚本 `scripts/assert_no_regression.py`（按 prd_id 交集比，外部新增 012 不算回归）。
- 关键设计：ctx 预解析一次共享给所有模块（省重复 IO）；efficiency 模块保留 canonical_owner 去重防 N 倍虚高；ORDER 属性定渲染/输出顺序，未来 otel_efficiency 可高 ORDER 覆盖文件解析兜底。

## 任务 2 — 三样业界实践 ✅ (2026-07-31)
- **repeat_error.py（Sentry 指纹）** ✅：关键洞察——Sentry 指纹的是错误**类型/栈**不是人类文案；Reviewer finding 文案跨版本重写严重（实测最明显重现 char-Jaccard 仅 0.15，噪声 0.10，模糊匹配不可靠）。故**主指纹=结构信号**：`sorted(维度码)+归因类别`（如 D5|planning_weak = 一类完整性规划缺陷），跨同 base_id 多轮 `review-report-v*.md` 重现=闸门反复漏的那类。副指纹=归一化文本 hashlib（catch 逐字重复），无码 finding 优雅降级为文本 hash 不丢。**003 家族真数**：6 轮评审 17 active finding，repeat_rate=0.0588，regression_rate=0.0625，1 类重现(D7)；008 家族 repeat_rate=0.25。业务词/停用词全在 references/repeat-error-normalize.json（框架层 grep 干净）。
- **quality_score.py（LLM-as-Judge 契约）** ✅：rubric 4 维(来源标注率0.30/字段覆盖0.25/业务语言0.25/风险闭环0.20)写 references/quality-judge-rubric.md 单一真相源，权重从 md 表解析(sum=1.0)。**硬规矩：judge 必须换模型**——同模型自评偏差，validate 检出 `invalid:same-model`（已实测触发）。本期不真跑判(执行者无稳定判模型)，造 references/quality-judge-sample.json 一条 grounded 样例(PRD-004,overall=89 L2)证数据流通；overall **重算不信 fixture**(实测 fixture 撒谎 claimed=99→重算=10)；其余 24 篇 honest null(status=judge_not_wired)不吞 0。registry 标 `runtime_status=contract_only`，HTML 用 ⚠️ 标明“模块可跑但真 Judge 未接”，不再冒充绿色可用。留 `_judge()` 调用位待接。
- **severity_density.py（SonarQube 密度+门禁）** ✅：density=加权纠错(🔴×3+🟡×1+🟢×0.3)/final.md 行数×100；gate=任意🔴→FAIL / 密度>warn→WARN / else PASS。阈值在 references/severity-gate.json（实测改阈值→PRD-001 WARN→PASS，证配置 live 非硬编码）。**全corpus真数**：003 FAIL(2🔴)/004/008 FAIL(1🔴)/多篇 WARN；无 final.md 的篇 density=null+reason 不假装 0。
- 通用性：三模块 + probe.py grep 业务专有名 = 空（业务词全在 references/*.json 词表/fixture，框架层零硬编码）。

### 2026-08 后续校正
- `review-report` 解析补强：标准 Findings 表不再把复查表 `| ID | 严重度 | 上轮问题 | v2 落点 | 结论 |` 的"✅修好"计成新纠错；`结论/结果` 列只有同时具备维度+位置锚时才按 finding 解析。PRD-2026-015 复审从误计 9 条修正为真实 2 条提醒。
- `review-report` active finding 过滤：`非缺陷`、severity=`已修复`、`无 severe finding` 这类审计/汇总行不计入 correction_count/repeat_error；`must-fix（已修）` 仍计，因为它记录了本轮真实纠错。
- `repeat_error` 版本口径从"PRD 变体目录"修正为"`PRD目录/review-report-vN.md` 评审轮次"，同一 PRD 的 v1/v2 复发不再漏算。
- `kb_gap` 归因补上"过期 KB 记录/KB 不一致"，避免把知识库陈旧误归为规划弱。
- `deliver_validation.py` 接入第 9 个指标模块：逐篇重放当前 `common/hooks/validate-prd-write.sh`，把历史 `deliver/final.md` 不符合当前硬闸的假绿显式标成 FAIL/SKIP；HTML 新增"交付闸门"专属块，测试 `test-prd-metrics-deliver-validation.sh` 覆盖 pass/fail/missing_final。
- `adoption` 依赖从 `meta` 改为 `prd_dirs`：`deliver/final.md` 作为已产出交付版的代理证据，meta 只是可选增强信号；实测当前 corpus 从 19 个 unknown 降到 1 个（仅无 final 的 PRD-2026-014），测试 `test-prd-metrics-adoption.sh` 覆盖无 meta 但有 final 的场景。
- collect 错根守卫从“必须有 review-report 或 transcripts”放宽为“review/process/meta/deliver/transcripts 任一指标源即可”：只有交付版归档的项目也能输出 adoption/deliver_validation/severity_density，不再误报 0 源；测试同样覆盖 deliver-only 根。
- deliver §3A PNG 硬闸从“存在且为有效 PNG”升级为“存在、有效 PNG、且路径归属当前 PRD 的 `prototypes/<id>/`”：防跨 PRD 借图骗过真图闸；测试 `test-validate-prd-write.sh` 新增跨 PRD 借图负例，`_meta/gate-design-principles.md` 与 deliver 契约同步口径。
- `deliver_validation` 从只重放 `final.md` hook 扩展为 `final.md + final.docx` 交付完整性：有 final.md 必须有 final.docx；§3A 有图时 docx 必须含 `word/media/*`。当前 corpus 暴露多篇旧交付版缺 Word 双版，不再在监控里假绿。
- **2026-08-18 续审 false-green 修正**：`attribution` 增加逐篇 `attribution_report_missing`，单篇缺 review-report 不再以 `{}`/0 finding 进入 6 类归因；HTML 明细显示“缺报告”，实测当前 corpus 12 篇未知。`repeat_error` 增加 base 级 `coverage_status=missing_report`，同 base 全变体缺 review-report 时 rate=null 而非 0；HTML 显示覆盖告警，实测 5 个 base owner 缺复发信号。新增 `test-prd-metrics-attribution.sh` / `test-prd-metrics-repeat-error.sh` 断言该口径。
- **2026-08-18 续审 parse-zero 修正**：`parse_review_report` 把 0 finding 拆为 `no_active_findings`（明确无新增/表格全为非缺陷或已修复）与 `findings_unparsed/no_findings_parsed`（未可信解析）。`quality` 遇解析告警时 `correction_count=null`，`attribution/severity_density/repeat_error` 均不把该样本计作 0/PASS；HTML 显示“解析告警”。真实 corpus 当前 20 份报告=17 ok + 3 no_active，0 解析告警；合成测试覆盖解析失败路径。
- **2026-08-18 续审 deliver hard-hook 修正**：模板已声明“每张 PNG 要同名 HTML 存证且过不了 hook”，但 `validate-prd-write.sh` 只硬拦 PNG 存在/有效/归属，缺 HTML 只在 metrics 暴露。已把同名 `.html` 存证纳入 Check9 exit2：§3A 引用的每张有效 PNG 必须同路径同名 HTML；`deliver_validation` 分类补 `prototype_html_missing`；deliver/prototype 契约与 metrics-spec 同步为“hook + metrics 双兜底”。`test-validate-prd-write.sh` 新增缺同名 HTML 负例。
- **2026-08-18 续审 deliver metric parity 修正**：`deliver_validation` 原先全文扫描 `prototypes/*.png`，会把 §3A 外附录图误计入 Word/HTML 存证判据；hook Check9 只检查 §3A 章节。已新增 `_section_3a()`，PNG/同名 HTML/docx media 均只按 §3A 截取文本计算；`test-prd-metrics-deliver-validation.sh` 新增 §3A 外图片不触发失败的回归样本。
- **2026-08-18 续审 source-marker alias 修正**：交付版来源残留原只拦 `[from:]/[来源:]/[ref:]`，漏 `[source:]`、`[出处:]`、`[依据:]`、`[参考:]`。已同步扩展 `validate-prd-write.sh` 与 `deliver_validation._final_text_marker_failures`，并补 validator/metrics 回归样本。
- **2026-08-18 续审 quality-level freshness 修正**：collect 原逻辑“最后一个非空 level wins”，若最新 `review-report-vN.md` 漏写 Lx，会沿用旧报告层级形成假绿。已改为自然版本序最新报告绝对口径：最新缺 Lx 则 `quality_level=null`；`test-prd-metrics-adoption.sh` 的版本排序样本补了 v1=L2/v2缺层级回归。
- **2026-08-18 续审 fullwidth-marker 修正**：交付版残留标记原主要匹配半角 `[]`，漏 `【来源：】/【依据：】/【推断：】/【需确认：产品】`。已同步扩展 `validate-prd-write.sh` 与 `deliver_validation`，模板/metrics-spec 同步禁止；validator 和 metrics 测试加入全角括号样本。
- **2026-08-18 续审 review-report 表格变体修正**：标准 finding 表原只认英文 `ID` 表头与字母开头 ID，漏 `| 编号 | 等级 | 维度 | 问题 | 建议 |`、数字/中文编号和 `高/中/低/P0-P3/S0-S3` 严重度别名。已抽 `_findings_table_columns` 统一识别表头，`_has_only_nonfinding_table` 同步复用；单独 `建议` 列并入 `fix_suggestion`。`test-prd-metrics-parser.sh` 新增中文表头+数字/中文 ID+P级严重度回归。
## 任务 3 — 渲染自适应 + fix_suggestion ✅ (2026-07-31)
- **render_html.py 按 probe 自适应** ✅：读 meta 里 probe manifest + registry。新增"数据源探测"面板(7/8可用,OTEL诚实标 not enabled→fallback)+"指标模块登记表"面板(每个被发现模块自动列,新模块零改渲染即出现)。每个指标块 gate 在可用性上——缺源显式"本项目无 X，此指标跳过"不留空不假装。三新指标各一块(Sentry重复坑/LLM判分/SonarQube密度门禁)。实测：部分根(2/8源)→quality/attribution 渲染、其余 4 指标显示 skip 卡；全根→全渲染 54KB headless 截图确认布局正常。
- **插件价值实证** ✅：丢 finding_length.py 新模块 → 自动进 registry meta+HTML登记表+records，**零改 collect/render**；删文件→回 8 指标。
- **fix_suggestion 完整改法** ✅：`_lib.extract_fix_suggestion`——emoji 报告抽 `- **建议**：` 整条(cut 在下 bullet不串)、表格/散文抽 `建议：` 全文、无冒号退回 `建议<动词>` 内联(跳过标题词防误配)。覆盖 7→13 finding，最长 143 字**完整非截断**(一期只存120)，false-positive 守卫过。
- **零回归复验**（所有 _lib 编辑后）✅：冻结假根 old-vs-new PASS 全篇；21 静态字段仍 == m0。

## 完成条件核验
（见会话末终检，全绿）

## 终检签核（2026-07-31 全绿）
- **硬一(探测+插件)**：probe 列 7/8 源✅；metrics 模块=8(≥6)✅；删 adoption 模块 collect exit0 不崩✅；空根默认 exit2、`--allow-empty` n_available=0 全指标 skipped✅(反向验证红→绿)。
- **硬二(零回归)**：冻结输入 old-vs-new collect **PASS 全 24 篇** correction_count/quality_level/cost_usd 一致✅；静态字段对 m0 逐字节等值✅。live cost 漂移=会话文件自增(本会话)，已冻结证等价，非回归。
- **硬三(三实践+改法)**：003 家族重复出错率 5.88%/回归率 6.25%✅（仅 active finding，非缺陷/已修复审计行不计）；quality_score 样例 overall=89 L2 换模型判✅；severity_density 003=FAIL/005=PASS✅；fix_suggestion 最长 143 字非截断✅；通用性 grep 空✅。
- **防作弊**：无 `|| true`、无 mock、纯 stdlib、迁移未改一期指标值✅。
- **通用性铁证(防过拟合)**：合成异项目 /tmp/otherproj(PRD-**2099**-042 支付网关业务,与积分商城无关)开箱即用——probe 4/8、correction=3/L1/severity1-1-1/rounds=3/密度FAIL/fix"加幂等键去重"✅。框架不认死本仓。
- **git**：仅 `common/skills/sep-prd-metrics/` 新增；我未改任何已跟踪 docs/prd 文件✅。BLOCKED-P2.md 已交付(内容"无")✅。
- **止损**：未触发(无连败 3 次换项、未跑满 6 轮)。
