"""Render and validate the measurable part of the report's knowledge section."""
import re

HEADING = '知识库查了什么，哪些用到了'
PREFIX = '> 知识检索统计｜'
# Restrict this to count/percentage claims. Business thresholds and evidence
# locations (for example 48 小时 or L42) may appear in the qualitative review.
COUNT = r'(?:\d[\d,.，．]*|[零〇一二两三四五六七八九十百千万]+)\s*(?:次|条|项|份|个|[%％])'
OPERATION = r'(?:查询|查找|查库|查了|检索|搜索|调用|命中|零命中|直读|读取|读到|返回|采用|使用|吸收|复用)'
COUNT_CLAIM = re.compile(rf'{OPERATION}[^。！？；\n\d]{{0,15}}{COUNT}|{COUNT}[^。！？；\n]{{0,12}}{OPERATION}')
FULL_CLAIM = re.compile(r'(?:知识库|业务知识|知识检索|知识查询|知识采用|知识使用|知识条目|知识复用|知识命中)')


def summary_line(trace, reviewed):
    stats = trace['summary']['business_knowledge']
    outcomes, operations = stats['outcomes'], stats['operations']
    observed = trace['by_actor']
    main, sub = (observed.get(actor, {}).get('business_knowledge', {}).get('attempts', 0)
                 for actor in ('main', 'subagent'))
    uses = '已核对用途证据 %d 条' % reviewed['items'] if reviewed else '用途逐条复核未提供'
    counts = (stats['attempts'], main, sub, operations.get('search', 0), operations.get('read', 0),
              outcomes.get('content_returned', 0), outcomes.get('no_match', 0), outcomes.get('failed', 0),
              outcomes.get('missing_result', 0) + outcomes.get('pending', 0))
    return PREFIX + ('可见业务知识调用 %d 次（主会话 %d 次、子助手 %d 次） · 关键词检索 %d 次 · 正文读取尝试 %d 次 · 返回内容 %d 次 · '
                     '明确零命中 %d 次 · 失败 %d 次 · 无最终返回 %d 次 · ' % counts) + uses


def check_claims(text, expected):
    section, summaries = '', []
    clean = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    for line in clean.splitlines():
        if line.startswith('## '):
            section = line[3:].strip()
        if line.strip().startswith(PREFIX):
            summaries.append((section, line.strip()))
            continue
        visible = re.sub(r'\]\([^\n]*?\)', ']', line)
        if (section == HEADING or FULL_CLAIM.search(visible)) and COUNT_CLAIM.search(visible):
            raise ValueError('知识统计须使用台账生成的摘要行。采用或排除的正文请给出具体证据及落点')
    if expected and summaries != [(HEADING, expected)]:
        raise ValueError('知识摘要缺失、重复或与日志台账不一致。请从 knowledge_trace.py --verify --report-summary 复制当前摘要行')
    if not expected and summaries:
        raise ValueError('未取得可重放的知识台账，不能展示量化摘要')
