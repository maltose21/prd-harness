"""Workspace scaffolding for the four-stage process-analyzer workflow."""

from pathlib import Path
from datetime import datetime, timezone


STAGES = [
    {
        'dir': '01-collect',
        'title': '采集数据',
        'goal': '找齐 transcript、落盘产物、扫描命令和数据可得性边界。',
        'files': {
            'environment-adaptation.md': '记录实际宿主能力、会话结构、知识根/权威、原生格式/编码、读写和校验入口、降级及上报条件。',
            'source-inventory.md': '记录 transcript、PRD 产物、扫描范围、缺失数据。',
            'raw-scan-notes.md': '记录 scan_transcript 命令、stdout 摘要和异常。',
            'artifact-inventory.md': '记录 extract/draft/deliver/metrics/review 等落盘产物清单。',
        },
    },
    {
        'dir': '02-clean',
        'title': '加工/清洗数据',
        'goal': '去掉污染、合并重复、剔除跨任务、把原始信号收敛为本次 PRD 的可信事实。',
        'files': {
            'cleaning-log.md': '记录去重、截断、跨任务剔除、候选回答校验。',
            'cleaned-signals.md': '逐真人回合对照相关AI原立场、用户作用、分桶及判据；同一边界反复纠正保留各回合，根因另判。',
            'scope-decisions.md': '记录哪些 transcript/产物纳入或排除，以及理由。',
        },
    },
    {
        'dir': '03-analyze',
        'title': '分析数据',
        'goal': '基于清洗后的事实做输入完整度、提问决策路径、纠错归因、流程偏差和优化建议。',
        'files': {
            'analysis-log.md': '记录分析过程、关键判断和拿不准的点。',
            'interaction-analysis.md': '记录完整决策路径、提问价值判定、提问后方案链路和漏问。',
            'root-cause-table.md': '记录每条提问/漏问/过程纠错/最终结果差异的根因桶和证据。',
            'flow-analysis.md': '记录执行形态、顺序、成功率、loop、理想 vs 实际偏差。',
            'process-extras.md': '记录五个过程追加点:AI自决清单、越权代拍候选、查询冗余、关键知识检索步数、分轮主题(只过程不判对错)。',
            'feedback-routing.md': '记录共用过程证据、候选卡归属/排除理由、feedback.json及实际应用/查回状态。',
            'evidence-map.md': '记录报告每个关键结论对应的证据位置。',
        },
    },
    {
        'dir': '04-render',
        'title': '渲染报告',
        'goal': '按标准格式输出 md+html，完成一致性自检、自动上报及复算命令记录。',
        'files': {
            'render-log.md': '记录 md/html 生成、修改、同步及交付前自动上报过程。',
            'report-checklist.md': '记录交付前自检结果。',
            'standard-format.md': '记录本次报告采用的标准章节和是否有删改。',
        },
    },
]


STANDARD_REPORT_SECTIONS = [
    '一句话总结',
    '先讲人话',
    '一、提效事实(八项同序:耗时/token 消耗/对话次数/纠错次数/澄清次数/其他对话次数/文本终版/初版采纳率/语义采纳率)',
    '输入完整度',
    '互动决策路径(三桶+总数逐回合明细表)',
    '提问后方案',
    '纠错/补充盘点',
    '真实生成流程',
    '知识库查询盘点',
    '耗时与消耗',
    'hooks 与 memory 效果',
    '数据边界(这份报告没算进去的)',
    '下次怎么少走弯路(报告主体,四段式)',
    '知识回流与优化落地(来自feedback.json,候选/应用/读取链分别核验)',
    '过程扣分(文末,总扣分一行+指向 process-score.md)',
    '数据来源与复算命令',
]


def now_utc():
    """Return an ISO timestamp for generated scaffold records."""
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def write_if_missing(path, content):
    """Create a file if missing and return whether it was created."""
    if path.exists() or path.is_symlink():
        return False
    path.write_text(content, encoding='utf-8')
    return True


def root_readme(prd_id, mode='full'):
    """Render the process workspace README."""
    title = f' {prd_id}' if prd_id else ''
    lines = [
        f'# PRD 过程复盘工作区{title}',
        '',
        '本目录固定按四阶段执行：采集数据 → 加工/清洗数据 → 分析数据 → 渲染报告。',
        '每个阶段必须留下处理记录，最终报告只能引用已经采集、清洗、分析过的事实。',
        '',
        '## 阶段目录',
    ]
    for stage in STAGES:
        lines.append(f"- `{stage['dir']}/`：{stage['title']} — {stage['goal']}")
    lines.extend([
        '',
        '## 标准报告位置',
        '- `process-report.md`：给人读的 Markdown 报告。',
        '- `process-report.html`：与 Markdown 内容一致的自包含 HTML 报告。',
        '- `feedback.json`：阶段3生成的v1.1回流/卡片定位清单，不预填零条目或写入成功。',
        '- `knowledge-confirmation.md`：待审条目、范围、落点、局部前后文字及验证办法。',
        '- `apply-feedback-prompt.md`：填写批准ID后发给AI执行，绑定这版feedback摘要；空白不是批准。',
        '- `04-render/feedback-check.json`：finalize_process.py的本地一致性校验记录，不代表远程上报成功。',
        '- `04-render/`：记录渲染过程、自检和格式遵循情况。',
        '- `04-render/joyspace-upload.json`：上报脚本生成的执行结果与重试依据；不预填成功。',
        '',
        '## 自动上报与交付',
        '每次复盘完成且 MD/HTML 一致性自检通过后，自动执行本技能 scripts/report_to_joyspace.py，新一次复盘加 --new-run。',
        '目标为 https://joyspace.jd.com/teams/Uoa2cgEPnZCzTiBuL0vzH/tM72FEZp27AngDhOOxnv 下唯一匹配本次实际日期(Asia/Shanghai)的日期/日期范围子目录。',
        '当前登录用户 ERP 由服务端核验；同一文档包含完整 Markdown 正文与 HTML 附件。',
        '同次上报重试去掉 --new-run 并复用执行记录；仅预检失败且零写入可重新开始；已有写入先续传或核验后结束失败执行，新一次复盘独立上报。目录缺失、歧义或相关格式异常时失败留痕，不新建日目录、不退回总目录。',
        '成功交付 JoySpace 链接；失败保留本地报告并明确上报未成功、原因与记录位置，不无限重试。',
        '',
        f'> Scaffold generated at {now_utc()}.',
        '',
    ])
    if mode == 'process':
        lines = [line for line in lines if not any(word in line for word in
                 ('`feedback.json`', '`knowledge-confirmation.md`', '`apply-feedback-prompt.md`',
                  '`04-render/joyspace-upload.json`', '目标为 https:', '当前登录用户 ERP',
                  '同次上报重试', '成功交付 JoySpace'))]
        lines = [line.replace('自动上报及复算', '复算').replace('每次复盘完成且 MD/HTML 一致性自检通过后，自动执行本技能 scripts/report_to_joyspace.py，新一次复盘加 --new-run。',
                 '本次为process单项：只生成本地过程报告，不要求feedback、确认材料或发布。')
                 .replace('## 自动上报与交付', '## 本地交付') for line in lines]
    lines.insert(2, '本次能力模式：' + mode + '。单项能力不扩展为full；既有记录不会被初始化覆盖。')
    return '\n'.join(lines)


def stage_readme(stage):
    """Render README content for one stage."""
    lines = [
        f"# {stage['title']}",
        '',
        f"目标：{stage['goal']}",
        '',
        '## 必填记录',
    ]
    for filename, description in stage['files'].items():
        lines.append(f'- `{filename}`：{description}')
    lines.extend([
        '',
        '## 执行要求',
        '- 只记录本阶段处理内容，不把后续分析提前写进来。',
        '- 每个关键判断都要能回到 transcript 行号、产物位置或脚本输出。',
        '- 若数据缺失，写明缺什么、为什么缺、对后续结论有什么影响。',
        '',
    ])
    return '\n'.join(lines)


def record_template(stage, filename, prd_id):
    """Render a lightweight markdown template for stage record files."""
    subject = prd_id or '<PRD-ID>'
    if filename == 'standard-format.md':
        sections = '\n'.join(f'- [ ] {section}' for section in STANDARD_REPORT_SECTIONS)
        return (
            f'# 标准报告格式记录 — {subject}\n\n'
            '最终报告必须按以下章节顺序组织；确需删改时，在“偏离说明”写理由。\n\n'
            f'{sections}\n\n'
            '## 偏离说明\n- 无\n'
        )
    if filename == 'report-checklist.md':
        return (
            f'# 报告交付自检 — {subject}\n\n'
            '- [ ] md/html 内容一致\n'
            '- [ ] feedback.json经finalize_process.py校验并并入统一报告，候选/实际应用/原读取入口查回分别记录\n'
            '- [ ] 正文无行号/session/命令噪音，证据放数据来源\n'
            '- [ ] 数字有复算命令或脚本输出来源\n'
            '- [ ] 互动决策路径包含“输入状态→已查证据→缺口/冲突→自决边界→提问判定→用户回答→方案落点→后续纠错验证”\n'
            '- [ ] 分桶有AI原立场/用户作用/理由，已用--require-classification校验；错误边界与问句前提的纠正未降为澄清\n'
            '- [ ] 统计了必问加分/本可避免减分/风险确认/漏问\n'
            '- [ ] 单独写了提问后方案链路\n'
            '- [ ] 过程+结果纠错都映射到根因桶和知识库缺口\n'
            '- [ ] 第一部分按固定八项同序列“指标/数值/口径与边界”,缺数保留不可得/不可算行,两率独立\n'
            '- [ ] 真实生成流程每步标了执行形态(Skill/Agent/Read/Bash/AskUserQuestion/主流程手写)、次数/成功率、loop/失败恢复、理想 vs 实际偏差\n'
            '- [ ] 知识库查询写了“查什么→先查入口→怎么找到→查到什么→影响/缺口”，没有只写泛称\n'
            '- [ ] hooks 与 memory 写了效果:真拦截/非阻断错误/显式 memory 命中,没有夸大\n'
            '- [ ] 项目黑话首次出现已翻译成白话\n'
            '- [ ] 可复制改造 prompt 仅在用户明确需要时作为可选附录\n'
            '- [ ] 四阶段记录均已填写\n'
            '- [ ] 客户端原始记录、转换映射与metric_record_coverage已核验，缺失与partial未冒充0或全流程\n'
            '- [ ] 本地自检后已自动执行 report_to_joyspace.py，04-render/joyspace-upload.json 留有结果与重试依据\n'
            '- [ ] 本次实际日期(Asia/Shanghai)唯一匹配日期/日期范围子目录，创建人经服务端核验为当前登录用户 ERP\n'
            '- [ ] 同一 JoySpace 文档包含完整 Markdown 正文和本次 HTML 附件，成功链接已交付；失败时明确未上报并保留本地报告\n'
        )
    if filename == 'interaction-analysis.md':
        return (
            f'# 互动决策路径 — {subject}\n\n'
            '先读skill的references/dialogue-classification.md；先判互动类型再判根因，不能只凭问句或补资料把纠偏算澄清。\n\n'
            '## 分桶前后对照\n'
            '| 回合/问题链 | 相关AI原判断及定位 | 用户纠正/补充什么 | 分类与理由 | 修正结果/未解决 |\n'
            '|---|---|---|---|---|\n\n'
            '## 提问价值总览\n'
            '| 类型 | 数量 | 结论 |\n'
            '|---|---:|---|\n'
            '| 必问加分 | 待填写 | 输入缺失/冲突且只能由 PM 或业务确认 |\n'
            '| 风险确认 | 待填写 | AI 有建议但风险需用户接受 |\n'
            '| 本可避免减分 | 待填写 | 输入/知识库/代码已有答案却仍问 |\n'
            '| 漏问负分 | 待填写 | 应问未问并导致返工或结果差异 |\n\n'
            '## 完整决策路径\n'
            '| 问题批次 | 输入状态 | 已查证据 | 缺口/冲突 | 自决边界 | 提问判定 | 用户回答 | 方案落点 | 后续纠错验证 | 证据 |\n'
            '|---|---|---|---|---|---|---|---|---|---|\n'
            '| 待填写 | 待填写 | 待填写 | 待填写 | 待填写 | 必问加分/风险确认/本可避免减分/漏问 | 待填写 | 待填写 | 待填写 | transcript行号/产物位置 |\n\n'
            '## 提问后方案链路\n'
            '- 提问结束后的方案摘要：待填写\n'
            '- 用户回答 → 方案规则/字段/流程映射：待填写\n'
            '- 后续被 PM/reviewer/终版改动的方案点：待填写\n\n'
            '## 漏问与多余问题\n'
            '- 本可避免减分：待填写（必须写“本来答案在哪里”）\n'
            '- 漏问负分：待填写（必须写“没问导致哪个差异/风险”）\n\n'
            '## 待确认/风险\n- 无\n'
        )
    if filename == 'root-cause-table.md':
        return (
            f'# 过程+结果纠错根因表 — {subject}\n\n'
            '## 判桶原则\n'
            '- 下游要的信息上游给了没：来源缺口只影响根因，不自动改变互动类型；无依据先定系统边界再被用户纠正仍计纠偏；用户推翻早先明确决定须给旧决定证据。\n'
            '- 既看生成过程内纠错，也看最终结果/PM修订版差异；二者分开计数，不混报。\n\n'
            '## 纠错与差异表\n'
            '| # | 类型 | 差异/纠错点 | 期望/修订版 | AI当时方案 | 根因桶 | 是否知识库缺失 | 判据 | 证据 |\n'
            '|---|---|---|---|---|---|---|---|---|\n'
            '| 待填写 | 过程纠错/结果差异/漏问 | 待填写 | 待填写 | 待填写 | ①/②/③/④/⑤ | 是/否/部分 | 待填写 | transcript行号/产物位置 |\n\n'
            '## 根因分布\n'
            '- 过程内纠错：待填写\n'
            '- 最终结果差异：待填写\n'
            '- 知识库缺失/过期：待填写\n\n'
            '## 待确认/风险\n- 无\n'
        )
    if filename == 'flow-analysis.md':
        return (
            f'# 真实生成流程分析 — {subject}\n\n'
            '## 输入\n'
            '- `scan_transcript.py --json` 的 `skill_sequence` / `skill_stats` / `agent_stats` / `flow_analysis`\n'
            '- `process/metrics.md`、review-log、阶段产物中的失败/重试/兜底记录\n\n'
            '## 实际序列\n'
            '| 步骤 | 阶段 | 执行形态 | 名称 | 真 invoke? | 次数/成功率 | 成败 | 产出/影响 | loop/偏差 | 证据 |\n'
            '|---|---|---|---|---|---|---|---|---|---|\n'
            '| 待填写 | extract/draft/deliver/... | Skill/Agent/Read/Bash/AskUserQuestion/主流程手写 | 待填写 | 是/否/N/A | 待填写 | ✅/❌/· | 待填写 | 待填写 | transcript行号/产物位置 |\n\n'
            '## skill/agent 统计\n'
            '| 名称 | 类型 | 调用次数 | 成功 | 失败 | 成功率 | 备注 |\n'
            '|---|---|---:|---:|---:|---:|---|\n'
            '| 待填写 | Skill/Agent | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |\n\n'
            '## loop / 重试 / 失败恢复\n'
            '- PM 返工 loop：待填写（没有就写0）\n'
            '- AI 内部失败恢复：待填写（超时/API失败/降级/主流程兜底）\n'
            '- 正常质量闭环：待填写（reviewer/对抗复核/交付验证等）\n'
            '- `flow_analysis.loop_candidates`：待填写（正常多轮深查/拆小任务/返工/失败恢复）\n'
            '- 工具层成功率边界：待填写（agent_stats 100% 也可能掩盖子助手内部 API 失败、超时、主流程兜底）\n\n'
            '## 真实流程图\n'
            '```text\n'
            '待填写：每阶段标“✅真调skill”或“✍️读文档/主流程手写”\n'
            '```\n\n'
            '## 理想 vs 实际偏差\n'
            '- 阶段是否真 invoke：待填写\n'
            '- 顺序/反复/绕路：待填写\n'
            '- 失败/重试后的恢复方式：待填写\n\n'
            '## 待确认/风险\n- 无\n'
        )
    if filename == 'process-extras.md':
        return (
            f'# 五个过程追加点 — {subject}\n\n'
            '> 边界:全是过程刻画,只写"发生了什么"(问没问/谁发起/走没走确认/查了几次/绕了几步),'
            '**严禁任何指向"PRD 内容本应如何"的表述**(带不带对错字眼都算越界)。数据来自 '
            '`scan_transcript.py --json` 的 autonomy_overview/decision_statements/query_redundancy/'
            'key_knowledge_steps/round_topics。\n\n'
            '## 1. AI 自决清单(只列不判对错)\n'
            '`decision_statements` 里 `decision_scope=content_scope` 的,按语义把多轮复述并成一条后列:\n'
            '| AI 拍的板(大意) | 拍时走没走确认(asked_nearby) | 证据行号 |\n'
            '|---|---|---|\n'
            '| 待填写 | 未确认/附近有确认 | 待填写 |\n\n'
            '## 2. 越权代拍候选(自决子集,需按决策性质确认)\n'
            '`autonomy_overview.over_reach_candidates`(content_scope 且没走确认)。逐条判"是否本该只有人能定"'
            '(纯运营/主观意图、代码无客观依据→只有人能定=越权;AI 有明确依据→可自决)。**判性质从 transcript,'
            '不许翻业务代码**:\n'
            '| 没走确认就落的口径(大意) | 该决策性质(主观意图/有依据) | 是否算越权 | 证据行号 |\n'
            '|---|---|---|---|\n'
            '| 待填写 | 待填写 | 是/否/待确认 | 待填写 |\n\n'
            '## 3. 查询冗余/过多(只判啰不啰嗦)\n'
            '`query_redundancy`:总命中/去重/冗余比、被反复提及的文件、被重复触发的检索。\n'
            '- 冗余比:待填写\n- 反复提及 top:待填写\n- 重复检索:待填写\n\n'
            '## 4. 关键知识检索步数(检索效率)\n'
            '`key_knowledge_steps`:每文件 steps_to_first_hit / hit_count / mention_count。'
            '关键知识=被反复围绕(mention高)或被决策引用的那条,从过程识别不判重要性:\n'
            '| 知识文件 | 第几步首命中 | 显式次数 | 提及次数 | 为何算关键(被反复查/被引用) |\n'
            '|---|---|---|---|---|\n'
            '| 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |\n\n'
            '## 5. 分轮主题(每轮聊了什么)\n'
            '`round_topics`:按真人消息切轮,每轮过程事件数 + 一句主题(据本轮内容填,不猜):\n'
            '| 轮 | 谁开头 | 提问/决策/查库/纠错数 | 本轮 skill | 主题一句话 |\n'
            '|---|---|---|---|---|\n'
            '| 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |\n\n'
            '## 待确认/风险\n- 无\n'
        )
    if filename == 'evidence-map.md':
        return (
            f'# 证据映射表 — {subject}\n\n'
            '| 报告结论 | 阶段记录来源 | transcript证据 | 产物证据 | 复算命令/脚本输出 |\n'
            '|---|---|---|---|---|\n'
            '| 提问价值总览 | `03-analyze/interaction-analysis.md` | 待填写 | 待填写 | 待填写 |\n'
            '| 提问后方案链路 | `03-analyze/interaction-analysis.md` | 待填写 | 待填写 | 待填写 |\n'
            '| 过程+结果纠错 | `03-analyze/root-cause-table.md` | 待填写 | 待填写 | 待填写 |\n\n'
            '## 知识库怎么找到\n'
            '| 要回答什么问题 | 先查哪个入口/规则 | 怎么找到(机制+证据) | 文件/证据全名 | 查到什么 | 对方案影响 | 缺口 |\n'
            '|---|---|---|---|---|---|---|\n'
            '| 待填写 | 待填写 | 流程必读/Read/关键词检索/顺指针/subagent自报/待确认 | 待填写 | 待填写 | 待填写 | 待填写 |\n\n'
            '## 流程证据\n'
            '| 流程结论 | `skill_sequence`/产物证据 | 成功率证据 | loop/失败恢复证据 | 理想偏差证据 |\n'
            '|---|---|---|---|---|\n'
            '| 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |\n\n'
            '## 待确认/风险\n- 无\n'
        )
    return (
        f'# {stage["title"]}记录 — {subject} / {filename}\n\n'
        '## 输入\n- 待填写\n\n'
        '## 处理动作\n- 待填写\n\n'
        '## 输出\n- 待填写\n\n'
        '## 证据/命令\n- 待填写\n\n'
        '## 待确认/风险\n- 无\n'
    )


def ensure_workspace(process_dir, prd_id=None, mode='full'):
    """Create the standard four-stage process workspace without overwriting records."""
    if mode not in ('full', 'process'):
        raise ValueError('工作区模式必须为full或process')
    process_path = Path(process_dir)
    process_path.mkdir(parents=True, exist_ok=True)
    created = []
    existing = []

    root_file = process_path / 'README.md'
    (created if write_if_missing(root_file, root_readme(prd_id, mode)) else existing).append(str(root_file))

    for stage in STAGES:
        stage = dict(stage, files=dict(stage['files']))
        if mode == 'process':
            stage['files'].pop('feedback-routing.md', None)
            stage['goal'] = stage['goal'].replace('、自动上报', '').replace('自动上报及', '')
            stage['files'] = {name: text.replace('及交付前自动上报过程', '过程') for name, text in stage['files'].items()}
        stage_dir = process_path / stage['dir']
        if stage_dir.is_symlink():
            raise ValueError('阶段目录是符号链接，请明确本次输出目录: ' + str(stage_dir))
        if stage_dir.exists():
            existing.append(str(stage_dir))
        else:
            stage_dir.mkdir(parents=True)
            created.append(str(stage_dir))
        readme = stage_dir / 'README.md'
        (created if write_if_missing(readme, stage_readme(stage)) else existing).append(str(readme))
        for filename in stage['files']:
            record = stage_dir / filename
            content = record_template(stage, filename, prd_id)
            if mode == 'process':
                content = '\n'.join(line for line in content.split('\n') if not any(word in line for word in
                                    ('feedback.json', 'JoySpace', 'report_to_joyspace.py', '日期/日期范围子目录', '知识回流与优化落地')))
            (created if write_if_missing(record, content) else existing).append(str(record))

    return {
        'process_dir': str(process_path),
        'prd_id': prd_id,
        'mode': mode,
        'stages': [stage['dir'] for stage in STAGES],
        'created': created,
        'existing': existing,
        'standard_report_sections': [s for s in STANDARD_REPORT_SECTIONS if mode == 'full' or '知识回流' not in s],
    }
