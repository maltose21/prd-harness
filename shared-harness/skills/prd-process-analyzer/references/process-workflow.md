# 四阶段过程复盘工作流

适用于 process/full。单项能力按 [能力契约](capabilities.md) 执行：process 保留四阶段的过程分析部分，但跳过回流接续、反馈受管理区、确认清单；feedback/handoff/apply-selected/render/publish 不要求先完成本四阶段。

路径占位符以实际路径替换并加引号。相对路径均以本次 process 工作区为基准;先明确工作目录,不要直接复制未替换的示例。

## 四阶段硬流程(必须严格执行)

process/full 的分析按以下顺序留证: **采集数据 → 加工/清洗数据 → 分析数据 → 渲染报告**。先固定采集口径再分析;分析中发现漏采时回到对应阶段补采集并重跑受影响的校验。每阶段都要在本次实际过程目录（例如 `docs/prd/<id>/process/`）下留下子文件夹和处理记录,方便后续纠错、复算和优化。

先初始化工作区(已有目录不会覆盖；process单项在命令后加 `--mode process`，默认full):

```bash
python3 "<本技能目录>/scripts/init_process_workspace.py" docs/prd/<id>/process --prd-id <id>
```

标准目录:

```text
process/
  README.md
  01-collect/   # 采集数据:来源清单、原始扫描、产物清单
  02-clean/     # 加工/清洗:截断、去重、剔除、收敛后的事实
  03-analyze/   # 分析数据:互动根因、纠错归因、流程偏差、证据映射
  04-render/    # 渲染报告:标准格式、自检、md/html 一致性与自动上报记录
    joyspace-upload.json  # 上报脚本生成:结果、目标位置和重试依据
  feedback.json  # 阶段3:共用原证据的回流及卡片定位清单
  process-report.md
  process-report.html
```

### 阶段1:采集数据(01-collect)

先按 [环境适配](environment-adaptation.md) 记录实际宿主能力、会话来源、知识正文/原生格式、读写及校验方式；写入01-collect/environment-adaptation.md。不能因客户端品牌相同而跳过；能力不足时按明确降级范围执行。

先按 [多客户端记录接入](client-records.md) 确认实际结构；转换器输出与原始记录同时保留，扫描前读取映射和覆盖边界。One库必须限定会话导出，不扫描所有人的会话。

1. **数据可得性体检(必做)**:见 [analysis-guide.md](analysis-guide.md)「数据可得性体检」。先检查格式、文件存在性与生成范围,再跑扫描脚本看此次能取到什么、缺什么——提问/token/skill/agent/hooks/memory/subagent自报/知识库,逐项标 ✅取得到 / ❌缺。
2. **锁定范围**:确认要复盘哪次 PRD(编号/主题)。找齐它跨越的所有 transcript + 落盘产物目录。排除"当前正在做复盘"的会话;若同一个 session 里先生成 PRD、后面又继续复盘/修 skill,记录 PRD 生成结束行。**transcript 文件名到手先验存在**:`ls ~/.claude/projects/<本项目目录>/<session-id>.jsonl` 确认在盘——不在盘(会话被清理/在别的 cwd 跑)就当场报告并降级到"落盘产物还原"路径,别等到阶段3.5 扫描时才炸(2026-09-24 坐实:027 的 source-inventory 记了 3027425f…jsonl 但全机已无此文件,发现于复盘远期)。
3. **冻结与客观扫描**。确认实际日志结束行，对每段主会话重复传 --main。输入为原生 Claude 或按接入说明转换的记录。自动收集能核对子助手身份及归属的原生子日志。不能关联、缺日志或明确失败均留在清单。**快照默认落系统临时区（不进仓库），manifest 存绝对路径**；需把快照长期留档在指定目录时加 `--snapshot-dir <目录>`。
   ```bash
   python3 "<本技能目录>/scripts/capture_transcripts.py" --main "<主会话JSONL>" <结束行> --out-dir "<process>/01-collect"
   ```
   已冻结但缺派生产物时，用相同目录和知识根参数加 --resume。已有合法精确范围、原始快照及扫描账可以沿用，用 verify_collection.py 重放。旧采集记录里存相对路径 `source-snapshots/...` 的仍按原目录读回，向后兼容。若客户端不能导出结构化日志，保留查证、手工范围判断及原始资料。
4. **记录来源和范围**。01-collect/source-manifest.json、scan.json、knowledge-trace.json 分别存冻结范围、主日志指标和主/子知识调用。source-inventory.md 写纳入和缺失原因。artifact-inventory.md 写实际生成链。转换来源同时保留原文件和行号映射。

4.7. **版本链清点(必跑)**:执行 `rework_trace.py "<PRD目录>" --scan-json "<process目录>/01-collect/scan.json"`。
   输出 `02-clean/rework-trace.json/.md`。脚本只识别固定阶段目录的 Markdown 版本,其他布局在产物清单中人工补齐。
   文件提及不等于写入或纠错证明;未匹配、同名歧义、无扫描数据都只作待复核缺口,禁止断言“AI改版未留痕”。
   `--out` 可指定结果JSON位置;没有 transcript 时省略 `--scan-json`,结果标未知。

### 阶段2:加工/清洗数据(02-clean)

5. **语义收敛**:按上面"四个坑"去重、剔除跨任务、区分子问题——得到服务本次 PRD 的真实 AI 提问数、用户主动互动数、纠错/补充轮次。正文文字追问必须用 `ai_question_events` 补齐,不能因为 `AskUserQuestion=0` 就写成"没问问题"。
5.5. **对话分桶(必做)**：先读 [纠偏与澄清判据](dialogue-classification.md)，对每个实质真人回合核对相关AI原判断、用户作用及未结束的问题链。先判互动类型，再判根因；纠正已采用的系统边界/错误前提优先于问答形式。根因是输入或知识缺口也不能据此把纠偏降为澄清。
   写 `02-clean/dialogue-buckets.json`，顶层仍为 `{"prd_id":"PRD-xxxx","rounds":[...],"excluded":[...]}`。每个round保留round/bucket/summary/evidence，并按判据页写classification；首条需求进excluded并说明。逐条复查拟归clarification者，不能只沿扫描器的问答配对/补充标签照抄；同一边界反复纠正的各真人回合计数，根因建议再合并。
   ```bash
   python3 "<本技能目录>/scripts/dialogue_check.py" 02-clean/dialogue-buckets.json --scan-json <阶段1的 scan --json 输出> --require-classification
   # 产出: dialogue-summary.json/.md；统计及可审阅的原立场/用户作用/判定依据
   ```
   新报告须用严格参数；复用旧分桶时先按新判据补classification并重跑，不能只搬旧summary。校验器核字段、声明与桶的一致性，以及rounds+excluded覆盖扫描全部轮次；不替模型判断业务语义或原话真实性。旧账不加参数可复算原标注，但输出标明未提供前后依据，不能据此声称分类已复核。无对话数据标不可得并跳过分桶；证据不足的轮次补上下文/待复核，不写空桶冒充零。
6. **污染处理**:若脚本输出 `suggested_scan_ranges`,必须用 `--exclude-contamination` 或按每文件建议范围重扫;多文件不能把一个 `--until-line` 套全局。
7. **必须落盘记录**:`02-clean/cleaning-log.md` 写每个清洗动作和理由;`02-clean/cleaned-signals.md` 写收敛后的可信信号;`02-clean/scope-decisions.md` 写纳入/剔除哪些 session/产物;`02-clean/dialogue-buckets.json`+`dialogue-summary.md` 写对话分桶与三桶+总数表。

### 阶段3:分析数据(03-analyze)

7.9. **采纳率(初版→终版,必做)**:先从阶段1 `artifact-inventory.md` 认初版/终版——认法:结合产物类型、时间与对话确认**首份完整 PRD 初稿**和最终交付 PRD;文件名只是线索,extract/BRD 是输入材料,不能冒充 PRD 初稿。**无独立初版**(如 011 只有终版)→ 两率标"不可算",不硬凑。初终版都存在且用途确认后跑对比(切法:句/条级,标题/表行/`<!-- -->` 注释块整块):
   ```bash
   python3 "<本技能目录>/scripts/adoption_rate.py" --initial <初版> --final <终版> --out-dir 03-analyze/
   ```
   出带 `schema=prd-process-analyzer/adoption-units/v2` 的 `adoption-units.json`(纯分隔线、表格对齐行、代码围栏等排版单元,以及整段只有 `[from:…]` 这类方括号溯源标注、括号外无一字的单元,都从分母排除;字段表内容、有文字的标题、标注前后带正文的句子仍计入)。compare账绑定初终稿原始字节摘要及相对账本路径；aggregate重新读源核验，源已变或旧账无绑定时先重跑compare。非逐字判定还须绑定当前单元账本的units_sha256，不能按相同ID复用其他版本判定。已有采纳率账先核 schema 和 rule_version;异口径横向比较前必须重跑,不能直接搬旧率。新旧单元 ID 可能变化,旧判定不能按 ID 照搬。
   遇到Claim Ledger/来源表等脚手架候选，先按 [分母复核协议](evidence-and-metrics.md) 显式审查排除profile，不得整表删除。compare声明初终版用途与same/cross/unknown；分母待复核须明确展示。然后**模型层重审每个非逐字单元**并写 `03-analyze/adoption-judgements.json`:顶层 `{"units_sha256":"当前adoption-units.json原始字节的SHA256","judgements":[{"id":"U012","semantic":"kept|changed|dropped","note":"终版对应位置及依据"}]}`。`kept`=文字变化但业务含义仍在(合并、缩写、换标题也算);`changed`=终版含义实质变化,**还要写 `difference` 说明初版到终版究竟哪条规则/条件/边界变了**,不能只写"并入/承接/压缩";`dropped`=终版无对应含义。对所有 changed 再看一轮初版单元与终版原文,逐条纠正把"承接"误写成 changed 的判定;不得把所有 changed 一键改 kept,也不能只依据摘要改判。脚本拒绝 changed 缺 `difference`、旧 schema、非法单元数以及逐字/语义判定冲突。注意顶层要包 `judgements` 键,裸列表会被脚本拒绝。再跑:
   ```bash
   python3 "<本技能目录>/scripts/adoption_rate.py" --aggregate 03-analyze/adoption-units.json 03-analyze/adoption-judgements.json
   ```
   出 `adoption-summary.json/.md`(新版 schema=v2,文本采纳率+语义采纳率+逐单元表)。判错代价小,改判定重跑即改。两率必须分别展示,标注**初版有效内容单元为分母、终版保留为分子**,并报排除的无业务内容单元数(排版 + `[from:…]`/`[待确认]` 这类溯源标注与标记词;方括号里是正经需求的仍计入分母——靠剔分母抬率是作弊);文本=逐字匹配(归一后短于 8 字的单元只认整行相等,否则 "P0"/"是" 会白送采纳率),语义=逐字+意思保留,不是"终版字数÷初版字数"或耗时节省率。若排除之外仍有不含业务含义的重复标题/注释,在分析记录中解释统计边界,不要把它夸为正文采纳。draft 底稿→deliver 精简版跨层比较时,同时解释低率是预期裁剪还是返工,不能直接据低率认定生成失败。**版本体量与用途一起说明**:`comparison_scale.unit_count_ratio` 记录终版/初版有效单元数比,`large_contraction=true` 仅表示体量收缩超过一半,不是跨层或返工判定。**体量比不是采纳率上限**:终版一个表行可承接多个初版单元,体量比33.3%时采纳率也可100%。逐单元依据对话与终版全文判合并压缩、设计性裁剪、错误删除或实质改动;不得自动把低率归为正常裁剪。026 的23/308=7.5%只说明体量比。两率衡量初稿内容留存,不是用户接受了多少AI建议,也不是终版准确性。分母保持不变;若补充同层版本对比,单独注明用途,不能替换用户要求的初终版对比。缺独立初版时两率均写"不可算"并标明原因,不得隐藏整行。
7.10. **提效事实八项对账(必做)**:在 `03-analyze/analysis-log.md` 依次记录来源、计算口径、数值或不可得原因。
   - ①耗时:主数为 `time_cost.active_hours`(相邻消息间隔≤30分钟连块累加的活跃时长估算),另注工作块数;日历跨度 `calendar_span_hours` 只进括注。它不是精确人工工时,无时间戳写不可得。
   - ②token 消耗:按当前供应商 usage 口径,分列未缓存输入 `input_tokens_fresh`、缓存读取 `input_tokens_cache_read`、缓存写入 `input_tokens_cache_creation`、输出。三类之和可写“输入处理量合计”,不称全部新增输入或费用;缓存仍有处理量,价格须据供应商/模型确认,不套固定1/10。
     缓存写入平铺总数与嵌套细分是同账,只在总数缺失时用细分兜底。脚本按 Anthropic 风格拆分;其他格式先确认字段含义,不得重复算缓存。思考token若可得只作输出括注,子助手未回传的缺口注明,不额外估算。
   - ③对话次数:来自已校验的 dialogue-summary。首条需求及确认不属本次生成的消息进 excluded;`duplicate_human_message_count` 已不在原始真人计数,不得再扣。紧邻同内容去重不等于证实自动重试,真是用户连发则恢复并留证。
     `self_reference_messages` 按上下文确认是否为本次复盘触发语后排除;`suspected_injected_docs` 只标记,用户粘贴材料要保留,确为系统注入才排除。同一条命中多类只处理一次,excluded写回合及原因,不在分桶后直接减数字。
   - ④纠错次数:纠偏桶;⑤澄清次数:澄清桶;⑥其他对话次数:其他桶。分类靠逐回合语义判定,脚本检查覆盖和算术,不是纯机器判定。纠偏>澄清>其他的互斥优先级不变。
   - ⑦文本初终版采纳率、⑧语义采纳率:分别搬 adoption-summary,说明初终版用途与体量变化;体量比不是采纳率上限。语义率含模型判断,低率不能单独证明终版不可用或生成失败。
   校验③=④+⑤+⑥。固定八行不插“合理对话”;数据不可得也保留行写原因,不因扫描已有信号而省略正文。
8. **输入完整度**:读最初输入和终版 PRD,列出"最终用到但初始没给、靠追问/自决补的"关键信息。
9. **逐条溯源+归因**:每个真实提问、每轮纠错,按铁律二判桶,挂证据。互动分析必须写完整链路:输入状态→已查证据→缺口/冲突→自决边界→提问判定→用户回答→方案落点→后续纠错验证。
10. **生成流程重建**:读 `skill_sequence` + `flow_analysis` + `skill_stats/agent_stats`,结合实际来源、动作、产物版本与校验结果还原流程。有可观测调用才报次数/成功率；读取说明后执行也算技能执行。解释循环、失败恢复及本次要求的缺失，不把空调用序列判偏差。
11. **知识库/hooks/memory/耗时盘点**：按 [知识检索证据](knowledge-evidence.md) 对齐工具调用、实际返回、原文与方案落点。直接读取不需要关键词，按路径和读取范围记录；真正的关键词查询有输入才记原词。正文用少量已核例子解释查到什么、如何采用或有何缺口，明细留阶段附件。没有 hook 事件只说明本次日志未观测到；结合当时版本、配置和运行结果判断实际执行。
12. **必须落盘记录**:`03-analyze/interaction-analysis.md`、`root-cause-table.md`、`flow-analysis.md`、`evidence-map.md`、`analysis-log.md`、**知识库查询明细表(命名 `kb-inventory.md`,或并入 evidence-map.md 的独立节)**——明细表每条含查询词或直接读取入口、实际范围、返回状态和用途边界+命中文件+查到什么+影响+缺口,这是下游 prd-eval 七列表的唯一数据源,缺列下游没法内联。

### 阶段3.5:过程评分(判定→脚本算分,报告只搬)

> 基准第二节第2点:"该问的问了是加分项,不该问的问了是减分项"。此前只定性不落数——这一步把它变成可复算的扣分。**判定靠语义(你做),算分靠脚本(查权重表+单类封顶),不许手填数字。**

12.4. 新报告先按 [原文证据与指标契约](evidence-and-metrics.md) 建sources/evidence、反馈前后引用和support_review绑定。该校验只证明定位与版本，语义支持仍须复核。

12.5. **写 `process/process-judgements.json`**:把过程侧减分事件逐条判进 JSON——每条 `{id, kind, evidence}`。kind 七种扣分:`should_not_ask`(不该问:输入/知识库/代码足够仍问)/`missed_ask`(该问没问)/`wrong_decision`(AI 判断错:方向/口径/定性反了)/`ai_expression_corrected`(表述错被 PM 纠:内容对但绕/歧义/反向)/`verbose_after_correction`(PM 纠"啰嗦"后才裁)/`structure_wrong`(交付结构不符模板)/`env_failure`(环境故障,非 AI 可控,轻扣);一种记录:`must_ask_credit`(必问加分,只记不折分)。**判定判据**——不该问=问的事知识库/代码/已给输入里已有答案;漏问=证据显示该产品决策点存在但全程没碰;表述被纠=PM 原话里有"不对/重新说/看不懂"类纠正且根因是 AI 表达而非内容错。**已有分析只作索引；扣分前须回到反馈前的原件与历史版本复核，不能继承未经核验的假设**;每条 evidence 必须挂 transcript 行号或文件位置,无依据脚本拒绝。**过程干净(0 扣分)也要产出空 judgements 跑一遍**,别跳过——0 扣分和"没评"是两回事。

   **死规矩(违一条脚本会算错账)**:
   - **每个独立错误事件单列一条,禁止把多次错误合并成一条判定**——合并=藏复发。同一 kind 的每次出现都按时间先后各占一条(如三版方向错就三条 wrong_decision,不是一条"三连方向错");把 v1/v2/v3 三次被 PM 打回写成一条,递增计价就只扣第 1 次的钱,等于给灾难打折。
   - **judgements 列表必须按时间先后排条目**(旧在前新在后)——递增计价按列表顺序给同类第 N 次定价(第 N 次扣 per×N),乱序会把递增序号挂错事件。
   - **计价递增,单类封顶**:同类 kind 第 N 次出现扣 per×N,适用全部七类,不只方向错——同类重复犯错越多次,单次越贵;单类仍封顶(cap),过程缺陷不淹没产物对错。
   - **归因三档(2026-09-23 加,判 wrong_decision/missed_ask 前先过)**:AI 出错的根因按输入与知识库状态分三档——
     ①**输入有答案没接住**(原始输入/群聊记录里明明写着,AI 没读进去或没采用)→ 扣 AI;
     ②**输入无、知识库有,没查到**(输入没提但知识库/代码里有现成答案,AI 没查或查漏)→ 扣 AI;
     ③**输入无、知识库也没有**(这信息当时任何途径都拿不到,只能 PM 事后给)→ **不扣**,记"KB 缺口"进报告(这是补知识库的信号,不是 AI 的错)。
   - **可选合并报告查重(wrong_decision/missed_ask)**:单技能复盘不填 `mapped_to`,直接计算过程扣分。只有配套产物账真实存在时才启用映射。先查这条错误的根因是否已映射到某个改造点的 `evolution=fixed_later/incomplete_later`(即③产物账已按"后来改对"收过救援费)——是则给该条判定加 `mapped_to: "<改造点id>"`(如 `mapped_to: "CP3"`),脚本只记录不扣分(根因折进③救援费),同一根因不许两本账都扣;没映射的照旧递增计价。判定入口:同目录或 changepoint-score/ 下 changepoints.json 中演进=fixed_later/incomplete_later 的 CP 及其纠错过程证据。缺文件、空集合、目标不存在或非 fixed_later/incomplete_later 均拒绝跳过扣分。

   然后跑:
   ```bash
   python3 "<本技能目录>/scripts/process_score.py" process/process-judgements.json --require-evidence
   # 产出: process/process-scored.json + process/process-score.md
   ```
   **注意归因边界(防冤枉/防过拟合)**:`env_failure` 非AI可控,权重最轻,别把环境的账算到模型头上;`wrong_decision` 只判"事后被证实的真错",不拿事后诸葛亮重审当时合理的判断;`verbose_after_correction` 只在 PM 明确表达过形态/粒度反馈后才计——PM 没说过"啰嗦"却主动裁了,不计。改判定/改权重后重跑脚本即可,单测在 `scripts/test_process_score.py`。

### 阶段3的接续：知识回流与优化落地

仅 full 或本次明确组合 feedback 时，按 [集成回流流程](feedback-integration.md) 从既有根因/纠偏证据生成process/feedback.json（v1.1），完成卡片正文比较、具体章节及局部更新建议。已授权项才按项目约定落地；同一事实不重扫、不另算分或重复写一份报告。

### 阶段4:渲染报告(04-render)

13. **按报告模板交付**。过程报告使用 [简洁模板](report-template.md)。读者先看到覆盖范围、知识对方案的影响、关键返工、终稿风险和下次验收。保留八项同序指标，逐轮判断、明细用量、运行序列、渲染和回流材料链接到相应文件。评分只给已复算的参考数。
    单项改进写对应事实、触发条件、实施位置和下一次可观察的结果。交付前从反馈前稿件反向复核主要归因，避免把文字补强、必要追问或业务拍板归为规则改错。
    ```bash
    python3 "<本技能目录>/scripts/verify_collection.py" "<process>/01-collect/scan.json" --dialogue "<process>/02-clean/dialogue-summary.json"
    ```
    未留存日志时将相应指标和分类标为不可得或覆盖有限。主要知识用途按 [知识证据契约](knowledge-evidence.md) 复核。
14. **双格式一致与视觉渲染**:先完成标准 Markdown，再用本技能自包含渲染器出 HTML，不手拼或临时覆盖 CSS：
    ```bash
    python3 "<本技能目录>/scripts/finalize_process.py" "<产物目录>/process/process-report.md"
    # 仅美化已有报告：追加一个新的输出.html 路径，保留原文件。
    ```
    上例为 full；process 单独执行时加 `--mode process`，无需feedback，也不生成确认材料。full收尾器先验证并同步回流区，再调用原渲染器，不重算统计或根因；生成04-render/feedback-check.json。独立美化旧报告仍可用render_html.py。沿用 HTML 模板的暖白底、墨色标题、青绿重点；八项指标仍为同序三列账，只以卡片呈现，⑦⑧独立突出、0和不可算也保留。耗时主数与跨度括注区分字号；token输入/输出及备注不隐去。长目录使用短标签，完整正文标题保留；正文按空行分段，建议按根因分卡，事实/原因/改法/验收完整保留；宽表局部滚动，不能带着整页横向溢出。证据与公式可折叠，不能为了好看删除。
    HTML 自包含、只用系统字体，无脚本/CDN/远程字体；内容与 md 一致，注释不漏进正文。交付前实际检查桌面和窄屏的标题、八项指标、建议与宽表，并检查打印规则；未完成的视觉检查如实说明。正文说人话，证据/命令放文末或阶段记录；首次出现的项目黑话、旧方案名、内部简称就地翻译成白话。
15. **必须落盘记录**:`04-render/standard-format.md` 写章节遵循情况;`04-render/render-log.md` 写渲染过程;`04-render/report-checklist.md` 写交付前自检。
16. **自检后自动上报并交付**:先过 `references/report-template.md` 末尾清单的本地内容自检项;发现前序记录缺失时,回到对应阶段补记录,不能直接在报告里补编。上报结果产生后再填写上报检查项。
    full/process报告收尾默认按保存的配置同步；沿用既有用户/团队授权，不要求本次重说发布。综合入口子任务加--local-only，由eval负责完整或明确缺项的阶段性结果。缺配置/同步失败不当已交付。
    ```bash
    python3 "<本技能目录>/scripts/finalize_process.py" "<产物目录>/process/process-report.md" --mode full
    ```
    配置与失败恢复见[交付契约](report-delivery.md)，仅本地显式传--local-only；此命令已含同步，不额外再跑一次创建命令。
    读取指定总目录,按本次实际日期(Asia/Shanghai)唯一匹配日期/日期范围子文件夹;缺失、歧义或相关日期格式异常则失败留痕,不自行建日目录或上传总目录。
    `04-render/joyspace-upload.json` 由脚本生成,保留执行身份、目录、远程文档及重试依据;不在脚手架里预填成功结果。
    新一次复盘用 `--new-run`;同一次上报重试去掉该参数并复用执行记录,不得靠删记录重新创建。仅预检失败且零写入可修订后重新开始;已有写入先续传或核验后用 --abandon-run 结束已知未创建报告的执行,创建结果未知不得绕过。
    成功交付本地报告和 JoySpace 链接;失败交付本地报告,明确上报未成功、原因和记录位置。部分上传/未核验不是成功,不无限重试。
    首次使用先按 SKILL.md 安装随包登录组件的桌面依赖并运行 setup_reporting.py --preflight;本地自检不等于远程就绪。上报属于交付动作,不改变四阶段分析口径。独立render_html、自检和测试不触发上报；finalize_process的full/process默认同步;未完成或未通过一致性自检的报告不上传。

