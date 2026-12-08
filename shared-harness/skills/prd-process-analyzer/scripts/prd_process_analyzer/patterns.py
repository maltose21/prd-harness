"""Regex patterns and constants for transcript scanning."""

import re


# 纠错信号词:命中只是"候选",不是判定。宽召回,由模型精确判定。
# 2026-10-22 补"手写重写/多轮精简"信号:026 复盘坐实三轮精简不进采集轨迹(用户反复说
# "太啰嗦/还是啰嗦/太长了"但旧词表只有"啰嗦被纠"类间接信号,手写重写产物零候选)。
CORRECTION_HINT = re.compile(
    r'(不对|不是这样|不是这个|重做|别这样|别这么|错了|搞错|理解错|不应该|'
    r'我说的是|不要|说错|返工|推倒|重来|重新做|漏了|少了|漏掉|缺了|缺失|'
    r'没看到|没有看到|没做|没加|忘了|改一下|改成|调整|不行|这不|怎么又|又错|'
    r'重新生成|重新输出|'
    r'太啰嗦|还是啰嗦|太长|精简|再裁|再精简|压到|浓缩|'
    r'应该是|其实是|redo|wrong|not what|missing|should be)'
)

# AI 决策断言词:命中只是"候选",表示 AI 在陈述一条自己拍的板(判断/选择/设定/默认)。
# 宽召回,过程信号——只表示"AI 说了这句决策",绝不代表该决策对错。由模型层剔除误召回。
DECISION_HINT = re.compile(
    r'(我决定|我判断|我认为|我理解为|我先按|我倾向|我选|我采用|我用|我把|'
    r'采用|采取|选用|沿用|复用|新增|只做|只覆盖|只处理|只返|只露|仅做|仅处理|不做|不返|不露|不过滤|'
    r'默认|暂定|暂按|先按|统一按|统一用|固定为|定为|设为|置为|'
    r'以.{1,12}为准|按.{1,14}(?:排序|处理|计算|过滤|展示|透传|归|来做|执行)|'
    r'不单独追问|不再追问|不追问|无需追问|不问|直接(?:用|按|做|走|生成|输出|落))'
)

# 阶段标记:默认按通用多阶段 PRD 流水线词根匹配;具体项目可补正则。
PHASE_MARKERS = {
    'extract': re.compile(r'/extract\b|extract[-_]?pipeline|sep-extract'),
    'design': re.compile(r'/design\b|solution[-_]?design|sep-solution-design'),
    'draft': re.compile(r'/draft\b|draft[-_]?pipeline|sep-draft'),
    'prototype': re.compile(r'/prototype\b|prototype[-_]?generate|sep-prototype'),
    'deliver': re.compile(r'/deliver\b|deliver[-_]?pipeline|sep-deliver'),
}

# 知识库/代码仓/能力图命中:宽召回的"提及下限",不判定查得对不对。
# 取舍:宽召回优先——误纳少数假阳性(如 mydocs/kb/ 的 kb 段)代价小,
# 漏掉整个知识库导致计数静默归零的代价大;报告侧挂口径说明兜底。
# 默认正则覆盖常见布局(knowledge/kb/wiki/docs、src/repos/code 等);
# 目标系统布局不同时,用环境变量注入自己的正则(分号分隔多段,逐段编译,坏段报错不静默跳过):
#   PRD_EVAL_KB_RE      知识库文件提及,如 '(?:product-kb|mywiki)/[\\w./-]+\\.md'
#   PRD_EVAL_CODE_RE    代码仓根提及,如 'src/[A-Za-z0-9_.-]+'
#   PRD_EVAL_GRAPH_RE   能力图/代码摘要产物名
import os


def _build_extra(source, name):
    parts = [p for p in (source or '').split(';') if p.strip()]
    compiled = []
    for p in parts:
        try:
            compiled.append(re.compile(p))
        except re.error as exc:
            raise SystemExit(
                f'环境变量 {name} 的正则无效: {p!r} ({exc})。'
                f'修正该环境变量后重跑,不静默跳过坏段。')
    return compiled


_EXTRA_KB_RES = _build_extra(os.environ.get('PRD_EVAL_KB_RE'), 'PRD_EVAL_KB_RE')
_EXTRA_CODE_RES = _build_extra(os.environ.get('PRD_EVAL_CODE_RE'), 'PRD_EVAL_CODE_RE')
_EXTRA_GRAPH_RES = _build_extra(os.environ.get('PRD_EVAL_GRAPH_RE'), 'PRD_EVAL_GRAPH_RE')

# 路径体用宽容字符类(非空白非引号,止于空白):中文目录/文件名合法(他系统实测
# 'knowledge/规则中心/枚举清单.md' 曾全漏)。锚段目录名仍用负向后行拦"连写"。
KB_FILE_RE = re.compile(
    r'((?:'
    r'(?:domains/[a-z-]+|common|applications)/[^"\']+?(?:knowledge|templates)[^"\']*?\.md'
    r'|(?<![A-Za-z0-9_.-])(?:knowledge|知识库|kb|wiki|docs|product[-_ ]?kb)/[^"\s]+?\.md'
    r'))')
CODE_REPO_RE = re.compile(
    r'((?:'
    r'jd-repos/[A-Za-z0-9_.-]+'
    r'|(?<![A-Za-z0-9_.-])(?:repos|src|source|code|services?|modules?|packages?)/[^"\s,。;:、()]+'
    r'))')
GRAPH_RE = re.compile(r'capability-graph|code-context|frontend-context')

# 命中口径说明:进报告时如实标注"提及下限、正则口径",防止零命中被读成"没查知识库"。
KB_SCOPE_NOTE = (
    '知识库/代码仓命中为提及下限,由正则口径决定;'
    + ('含环境变量注入的补充正则。' if (_EXTRA_KB_RES or _EXTRA_CODE_RES or _EXTRA_GRAPH_RES)
       else '未配置 PRD_EVAL_KB_RE/CODE_RE/GRAPH_RE 环境变量,若命中为 0 且项目确有知识库,'
           '多半是布局不匹配——用环境变量注入本系统路径正则后重扫。'))

# subagent 回传 token/耗时。只在 Task/Agent tool_result 或 task-notification 结构里使用。
SUBAGENT_METRIC_RE = re.compile(
    r'subagent_tokens[>:\s]*([0-9]+|NaN).*?duration_ms[>:\s]*([0-9]+)')

# memory 显式提及。优先使用 transcript 同目录 memory/*.md 白名单;无白名单才用 slug 兜底。
MEMORY_FILE_RE = re.compile(r'memory/([A-Za-z0-9_-]+\.md)')
MEMORY_SLUG_RE = re.compile(
    r'\b((?:feedback|preference|project|sep|user|team|domain|prd|product|pm|biz|tech)'
    r'-[a-z0-9][a-z0-9-]{2,})\b')

READ_MANIFEST_RE = re.compile(r'\[读取清单\]|READ-MANIFEST:|已读取知识库文件[:：]')
TOOL_RESULT_ERROR_RE = re.compile(
    r'<tool_use_error>|</tool_use_error>|Unknown skill|Tool use failed|tool_use_error',
    re.I)

# 非真人消息前缀/特征:出现在 user 文本头部即判定为系统/工具消息。
STRIP_TAGS = re.compile(
    r'<(ide_opened_file|ide_selection|ide_diagnostics|system-reminder)>.*?</\1>',
    re.S)
NONHUMAN_HEAD = (
    'Your tool call was malformed', 'Base directory for this skill',
    'Caveat:', '[Request interrupted', '<task-notification', '<environment_context',
    '<environment_details', '<external_codex_apps_open_page',
)
NONHUMAN_CONTAINS_HEAD = (
    '<tool_result', '<command-message', '<system-reminder', '<command-name', '<local-command')

# 自指污染:只有**注入本技能自己**才算污染起点。必须紧邻匹配技能目录,
# 不能用"全行同时含两个关键词"——026 坐实误杀:L322 注入的是 sep-draft-pipeline,
# 但它的 SKILL.md 正文提过下游复盘用 prd-process-analyzer,于是整段生成过程被砍。
SELF_SKILL_INJECTION_RE = re.compile(
    r'Base directory for this skill:\s*\S*[/\\]prd-process-analyzer(?:[/\\\s"\']|$)')

# 复盘/评估触发语:这些是"要你去复盘"的指令,属于评估任务本身,
# 不是被评估的那次 PRD 生成过程的互动。计进去会把对话次数抬高(026 坐实多算 2 条)。
SELF_REFERENCE_RE = re.compile(
    r'(?:评估|评价|复盘|分析|评一下|评下)\s*(?:一下|下)?\s*(?:这次|这份|本次|上次|这个)?'
    r'\s*(?:的)?\s*(?:prd|PRD)?\s*(?:的)?\s*'
    r'(?:生成质量|生成过程|过程质量|生成结果|是怎么生成的|怎么做出来的|过程)'
    r'|复盘一下这次|这次\s*(?:prd|PRD)\s*(?:生成)?(?:质量|过程)')

# 疑似"注入到 user 角色的参考文档":长篇 + markdown 标题开头。
# 026 坐实:L14 是 16966 字符、零中文的 "# Workflow authoring reference",
# role=user 但不是人说的话,被当成一次真人互动(对话次数多算 1)。
# **只标记不剔除**:真人也会粘贴大段材料(需求文档/会议记录),机器分不清,
# 必须让人在复盘时确认——静默剔除会把真实的"用户补材料"抹掉。
INJECTED_DOC_MIN_CHARS = 1500
def looks_like_injected_doc(text):
    """长篇且以 markdown 标题开头 → 疑似注入文档,标出来让人判。"""
    t = text.strip()
    return len(t) >= INJECTED_DOC_MIN_CHARS and t.startswith("#")
