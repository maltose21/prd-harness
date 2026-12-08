#!/usr/bin/env python3
"""Hard-block PRD 正文写入: 《口径来源与查找记录》缺失或没真填就不许写正文。

依据 PRD 生成优化方案 v3 情况 A：规则不用再加，只加产出物——
把"查"的结果变成必须交出来的产出物，执行与否才看得见。

Direct: check_source_lookup.py docs/prd/<id>/draft/v1.md
        check_source_lookup.py --record docs/prd/<id>/process/source-lookup-record.md
Hook:   check_source_lookup.py --hook   (PreToolUse Write/Edit, stdin = hook JSON)

Exit 0 = pass, Exit 2 = block.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

ARTIFACT = re.compile(
    r'(?:^|/)docs/prd/[^/]+/(?:draft/v\d+(?:\.\d+)?\.md|deliver/final\.md)$')
PRD_ROOT = re.compile(r'^(.*docs/prd/[^/]+)/(?:draft|deliver)/')
RECORD_REL = 'process/source-lookup-record.md'
TEMPLATE_REL = 'product-prd-framework/06_prd_templates/source_lookup_record_template.md'

SECTION = re.compile(r'^##\s*第\s*([0123０１２３])\s*部分')
# 第 0 部分（需求成立性四问）的行并入第 1 部分桶，直接继承既有五层反编造校验
# （路径真实性/读取账本/内容对账/原话/漏列），不另立一套。
PREMISE_HEADING = re.compile(r'^##\s*第\s*[0０]\s*部分')
PREMISE_ANCHORS = ('成立性1', '成立性2', '成立性3', '成立性4')
PREMISE_LABELS = {
    '成立性1': '该能力是否已有现成接口（必须含其他端在用的）',
    '成立性2': '调用方能否直接调而不经本方',
    '成立性3': '「本方代码零引用」是否等于「必须新接」',
    '成立性4': '页面侧归谁',
}
PLACEHOLDER = re.compile(r'[{｛][^{}｛｝]*[}｝]')
SEPARATOR = re.compile(r'^[\s|:：\-–—]+$')
HEADERS = ('要确定的口径', '本次方案', '没查到的口径')
HIT = '查到'
MISS = '没查到'
SEC_DIGIT = {'１': '1', '２': '2', '３': '3', '０': '1', '0': '1'}

# 「在哪查的」里形如 knowledge/core/card.md、docs/prd/*/deliver/final.md 的路径 token。
# 只认「白名单顶层目录开头」或「已知扩展名结尾」的 token——否则「决策类/状态流转类」
# 「jd-sep/fin-point-mall」这类带斜杠的中文表述会被误判成路径。
PATH_TOKEN = re.compile(r'[^\s|，。；：、「」『』()（）\[\]【】]+/[^\s|，。；：、「」『』()（）\[\]【】]+')
PATH_EXT = ('.md', '.json', '.jsonl', '.yaml', '.yml', '.py', '.sh', '.txt', '.csv')
# 真实写法常省略 knowledge/ 前缀和 .md 后缀（如 `core/meal-card §8`），所以二级目录名
# 也要进白名单，否则门禁对真实引用大面积漏检。
PATH_ROOTS = ('knowledge/', 'docs/', 'hooks/', 'skills/', 'common/', 'domains/',
              'applications/', 'product-prd-framework/', 'capability-map/',
              'engine/', 'legacy/', 'prototypes/', 'system_facts/',
              'core/', 'modules/', 'product-facts/', 'domain/', 'process/',
              'templates/', 'judgment-cards/', '_aggregate/', '_index/',
              'code-context/', 'architecture/', 'golden_cases/', '05_golden_cases/',
              '03_domain_packs/', '06_prd_templates/')
LEDGER_REL = '.prd-runtime/read-ledger.jsonl'

# 第 4 层：内容级对账——抓「打开了文件但结论是编的」。
ANCHOR_SEC = re.compile(r'§\s*([0-9]+(?:\.[0-9]+)*)')
ANCHOR_LINE = re.compile(r'\bL(\d+)(?:\s*[-–~至]\s*(\d+))?')
# 从「结果」列里剔掉这些噪声后再抽数字，否则日期/版本号/规则编号会造成误报
NOISE = (
    re.compile(r'\d{4}-\d{1,2}-\d{1,2}'),
    re.compile(r'[vV]\d+(?:\.\d+)*'),
    re.compile(r'(?:PRD|GC|BRD|TRD)-[0-9A-Za-z-]+'),
    re.compile(r'§\s*[0-9.]+'),
    re.compile(r'\bL\d+(?:\s*[-–~至]\s*\d+)?'),
    re.compile(r'\b(?:XM|LR|CN|SM|STK|COMP|DISP|AM|OW|MG|TR|AUTH|MS|VT)-?\d+'),
    re.compile(r'\b[A-Z]\d+\b'),
)
NUMBER = re.compile(r'\d+(?:\.\d+)?')
# 结论是归纳或推算、不是原文照搬时的合法出路
EXEMPT = ('[推算]', '[归纳]', '[计算]', '[综合]', '（推算）', '（归纳）')
# 真实引用大量只写到目录级（`[from:core §4]`），没有具体文件名。这种情况下
# 在该目录的 md 里找节号——强度弱于文件级（any 命中即过、不做数字对账），
# 但至少能拦住编出来的节号，比整行跳过强。
DIR_HINTS = ('core', 'modules', 'product-facts', 'domain', 'system_facts',
             'knowledge', 'golden_cases', '05_golden_cases', '03_domain_packs')
FUZZY_LIMIT = 80


def fuzzy_targets(where, project_root):
    """来源只写到目录级时，把该目录（含一层子目录）下的 md 当候选。"""
    lowered = where.lower()
    found = []
    for hint in DIR_HINTS:
        if hint not in lowered:
            continue
        for pattern in (hint, '*/' + hint, '*/*/' + hint):
            try:
                for directory in project_root.glob(pattern):
                    if not directory.is_dir():
                        continue
                    found.extend(sorted(directory.glob('*.md')))
                    found.extend(sorted(directory.glob('*/*.md')))
            except (OSError, ValueError, NotImplementedError):
                continue
        if found:
            break
    return found[:FUZZY_LIMIT]


def result_numbers(cell):
    """「结果」列里真正需要对账的数字（剔掉日期/版本/编号等噪声）。"""
    cleaned = cell
    for pattern in NOISE:
        cleaned = pattern.sub(' ', cleaned)
    return [token for token in NUMBER.findall(cleaned)]


def section_span(lines, section):
    """定位 §x.y 这一节的行区间；找不到返回 None。

    真实标题多为 `## 8. 月卡…`（序号带点）或 `## 3.2 组套…`（层级号），
    所以 lookahead 只排除「后面紧跟数字」和「点后紧跟数字」，不排除 `8.` 这种序号点
    ——否则 §8 会匹配不到 `## 8. xxx`，在真实样本上造成大面积误拦。
    """
    tail = r'(?!\.?\d)'
    heading = re.compile(r'^#{1,6}\s*§?\s*' + re.escape(section) + tail)
    inline = re.compile(r'§\s*' + re.escape(section) + tail)
    start = None
    for index, line in enumerate(lines):
        stripped = line.strip()
        if heading.match(stripped) or inline.search(stripped):
            start = index
            break
    if start is None:
        return None
    for index in range(start + 1, len(lines)):
        if lines[index].lstrip().startswith('#'):
            return start, index
    return start, len(lines)


def check_content_evidence(text, project_root):
    """标「查到」的行：声称的位置要真的存在，结果里的数字要能在那段里找到。

    三件事，前两件是硬事实，第三件给了 [推算]/[归纳] 的合法出路：
    1. 写了 §x.y 但被引文件里都没有这一节 → 位置是编的
    2. 写了 Lm-n 但被引文件都没那么多行 → 行号是编的
    3. 「结果」里的数字在被引区间（没写区间则全文）里找不到 → 结论可能是编的

    一行引多个来源时用 any 语义（任一文件命中即过）——真实写法常把两个来源写在
    一格里、而锚点只对应其中一个，逐个强求会误拦。
    """
    problems = []
    rows, _ = _rows(text)
    for number, cells in rows['1']:
        if len(cells) < 4 or cells[2] != HIT:
            continue
        where, result = cells[1], cells[3]
        targets = []
        for token in claimed_paths(where):
            hit = resolve_claim(project_root, token)
            if hit is not None and hit.is_file():
                targets.append((token, hit))
        fuzzy = False
        if not targets:
            found_sec_only = ANCHOR_SEC.search(where)
            if found_sec_only:
                targets = [(path.name, path)
                           for path in fuzzy_targets(where, project_root)]
                fuzzy = bool(targets)
        if not targets:
            continue  # 非文件来源（BRD/慧记/口述）或路径问题（后者 check_claims 已报）

        found_line = ANCHOR_LINE.search(where)
        found_sec = ANCHOR_SEC.search(where)
        scopes, line_hits, sec_hits = [], 0, 0
        for _, target in targets:
            try:
                lines = target.read_text(encoding='utf-8', errors='ignore').splitlines()
            except OSError:
                continue
            span = None
            if found_line:
                begin = int(found_line.group(1))
                end = int(found_line.group(2) or begin)
                if end <= len(lines):
                    line_hits += 1
                    span = (max(begin - 1, 0), end)
            if span is None and found_sec:
                located = section_span(lines, found_sec.group(1))
                if located is not None:
                    sec_hits += 1
                    span = located
            scopes.append('\n'.join(lines[span[0]:span[1]]) if span
                          else '\n'.join(lines))

        names = '、'.join('`%s`' % token for token, _ in targets)
        if fuzzy:
            names = '来源只写到目录级，已在 %d 个候选文件里找' % len(targets)
        if found_line and line_hits == 0:
            problems.append(
                '第 1 部分 L%d 声称查的是 %s 的 L%s 一带，但这些文件都没那么多行'
                '——行号是编的' % (number, names, found_line.group(0)))
            continue
        if found_sec and sec_hits == 0 and line_hits == 0:
            if fuzzy:
                problems.append(
                    '第 1 部分 L%d 的来源只写到目录级，而该目录下 %d 个候选文件里'
                    '都没有 §%s 这一节——请把来源写到具体文件（如 core/xxx.md §%s）'
                    % (number, len(targets), found_sec.group(1), found_sec.group(1)))
            else:
                problems.append(
                    '第 1 部分 L%d 声称查的是 %s 的 §%s，但这些文件里都找不到这一节'
                    '——位置是编的，换成真实位置或改标 ⚠️ 无代码佐证'
                    % (number, names, found_sec.group(1)))
            continue

        # 目录级模糊来源下 scope 是几十个文件的合并文本，数字对账形同虚设，直接跳过
        if fuzzy or any(mark in result for mark in EXEMPT):
            continue
        scope = '\n'.join(scopes)
        missing = [value for value in result_numbers(result) if value not in scope]
        if missing:
            problems.append(
                '第 1 部分 L%d 的结果里有 %s，但在 %s%s 里找不到这些数——'
                '要么位置写错了，要么结论是编的；若确为推算/归纳请在结果里标 [推算]'
                % (number, '、'.join(missing), names,
                   '（声称的那一段）' if (sec_hits or line_hits) else '（全文）'))
    return problems


def claimed_paths(cell):
    """从一个单元格里抽出看起来像文件/目录路径的 token。"""
    found = []
    for token in PATH_TOKEN.findall(cell):
        token = token.strip('.,;:，。；：、')
        if token.endswith(PATH_EXT) or token.startswith(PATH_ROOTS):
            found.append(token)
    return found


def resolve_claim(project_root, token):
    """声称的路径在项目里真实存在吗 → 返回实际 Path，不存在返回 None。

    容忍三种真实写法：少写 knowledge/ 等前缀（最多向下两级搜）、
    少写 .md 后缀（`core/meal-card`）、glob 式写法（返回第一个匹配）。
    """
    token = token.lstrip('/').rstrip('/')
    if not token:
        return None
    candidates = [token]
    if not token.endswith(PATH_EXT):
        candidates.append(token + '.md')
    for candidate in candidates:
        if '*' in candidate or '?' in candidate:
            try:
                for hit in project_root.glob(candidate):
                    return hit
            except (OSError, ValueError, NotImplementedError):
                pass
            continue
        direct = project_root / candidate
        if direct.exists():
            return direct
        for pattern in ('*/' + candidate, '*/*/' + candidate):
            try:
                for hit in project_root.glob(pattern):
                    return hit
            except (OSError, ValueError, NotImplementedError):
                continue
    return None


def check_claims(text, project_root):
    """校验清单里声称查过的路径是否真实存在。编文件名就是在蒙。"""
    problems = []
    rows, _ = _rows(text)
    for number, cells in rows['1']:
        if len(cells) < 3:
            continue
        for token in claimed_paths(cells[1]):
            if not resolve_claim(project_root, token):
                problems.append(
                    '第 1 部分 L%d 声称查了 `%s`，但这个路径在项目里不存在——'
                    '编出来的来源比没查更坏' % (number, token))
    for number, cells in rows['2']:
        if len(cells) < 2:
            continue
        for token in claimed_paths(cells[1]):
            if not resolve_claim(project_root, token):
                problems.append(
                    '第 2 部分 L%d 对标的先例 `%s` 不存在' % (number, token))
    return problems


def _rows(text):
    """返回 (按部分收集的数据行, 出现过的部分编号)。"""
    out = {'1': [], '2': [], '3': []}
    seen = set()
    current, fenced = None, False
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if line.startswith(('```', '~~~')):
            fenced = not fenced
            continue
        if fenced:
            continue
        found = SECTION.match(line)
        if found:
            raw_sec = found.group(1)
            current = SEC_DIGIT.get(raw_sec, raw_sec)
            seen.add('0' if raw_sec in ('0', '０') else current)
            continue
        if line.startswith('##'):
            current = None
            continue
        if current is None or not line.startswith('|'):
            continue
        if SEPARATOR.match(line) or any(h in line for h in HEADERS):
            continue
        # 模板占位行（含 {...}）视为未填写，不计入有效行
        if PLACEHOLDER.search(line):
            continue
        cells = [c.strip() for c in line.strip('|').split('|')]
        if any(cells):
            out[current].append((number, cells))
    return out, seen


def check_premise(text):
    """第 0 部分·需求成立性四问：有标题却没填 → BLOCK；整节缺失 → WARN（历史稿豁免）。

    这道闸只查「四个固定口径行在不在、填没填」——可数、可 grep，绕它的唯一办法
    是真把四行连证据一起补上（证据真伪由既有五层校验管）。四问答得对不对属质量
    判断，按 _meta/gate-design-principles.md 不做硬闸，交 sep-prd-reviewer D-1
    独立取证复核。
    """
    lines = text.splitlines()
    start = None
    for idx, raw in enumerate(lines):
        if PREMISE_HEADING.match(raw.strip()):
            start = idx + 1
            break
    if start is None:
        return [], ('WARN: 清单缺「第 0 部分 · 需求成立性四问」——模板更新前创建的历史稿豁免，'
                    '新建清单请套 %s。四问未取证就开工是 PRD-2026-035 的根因：'
                    '默认「本方要改造」，4,846 行产物与三轮独立审核全部作废。' % TEMPLATE_REL)
    end = len(lines)
    for idx in range(start, len(lines)):
        if lines[idx].strip().startswith('##'):
            end = idx
            break
    filled, fenced = set(), False
    for raw in lines[start:end]:
        line = raw.strip()
        if line.startswith(('```', '~~~')):
            fenced = not fenced
            continue
        if fenced or not line.startswith('|'):
            continue
        if SEPARATOR.match(line) or any(h in line for h in HEADERS):
            continue
        if PLACEHOLDER.search(line):  # 模板占位行 = 没填
            continue
        cells = [c.strip() for c in line.strip('|').split('|')]
        if len(cells) < 4 or not cells[1] or cells[2] not in (HIT, MISS):
            continue
        if cells[2] == HIT and not cells[3]:
            continue
        for anchor in PREMISE_ANCHORS:
            if anchor in cells[0]:
                filled.add(anchor)
    missing = [a for a in PREMISE_ANCHORS if a not in filled]
    if missing:
        detail = '、'.join('%s %s' % (m, PREMISE_LABELS[m]) for m in missing)
        return ([
            '第 0 部分「需求成立性四问」有 %d 项没填：%s。'
            '每项都要写「在哪查的」+「%s/%s」+ 结果（带 file:line，或"已确认无现成接口 + 查了哪里"）。'
            '四问未取证不得起草——PRD-2026-035 正是默认「本方要改造」开工，'
            '该能力 C 端早已支持、调用方可直接调，交付版从 422 行压到 54 行。'
            % (len(missing), detail, HIT, MISS)], '')
    return [], ''



def analyze(text):
    """返回问题列表；空列表 = 放行。"""
    problems = []
    rows, seen = _rows(text)
    for name in ('1', '2', '3'):
        if name not in seen:
            problems.append('缺少「第 %s 部分」标题，清单结构不完整' % name)

    p1 = rows['1']
    if not p1:
        problems.append(
            '第 1 部分没有任何已填写的查找记录（模板占位行不算）。'
            '至少列出本次会改变流程主干的关键口径：判断粒度/放行条件/触发时机/金额由谁算/涉及渠道/异常处理')
    for number, cells in p1:
        if len(cells) < 4:
            problems.append('第 1 部分 L%d 列数不足 4（要确定的口径|在哪查的|查到了吗|结果）' % number)
            continue
        if not cells[1]:
            problems.append('第 1 部分 L%d「在哪查的」为空——空着就是没查，写具体文件+节锚点' % number)
        if cells[2] not in (HIT, MISS):
            problems.append(
                '第 1 部分 L%d「查到了吗」必须填「%s」或「%s」，当前为 %r'
                % (number, HIT, MISS, cells[2]))
        elif cells[2] == HIT and not cells[3]:
            problems.append('第 1 部分 L%d 标了「%s」但「结果」为空' % (number, HIT))

    if p1 and not rows['2']:
        problems.append(
            '第 2 部分为空：有先例要写比对；确实没有同类先例也要留一行'
            '「无同类先例 | 查了哪里（关键词） | — | 首次」，不许留空表')

    misses = [number for number, cells in p1 if len(cells) >= 3 and cells[2] == MISS]
    if len(rows['3']) < len(misses):
        problems.append(
            '第 1 部分有 %d 条「%s」，第 3 部分只有 %d 行处理记录——'
            '每条没查到的都要写「本期怎么定/谁来确认/阻塞排期吗」，并复制进 PRD 待确认清单'
            % (len(misses), MISS, len(rows['3'])))
    for number, cells in rows['3']:
        if len(cells) < 4:
            problems.append('第 3 部分 L%d 列数不足 4（没查到的口径|本期怎么定|谁来确认|阻塞排期吗）' % number)
            continue
        if not cells[1]:
            problems.append('第 3 部分 L%d「本期怎么定」为空——必须给可执行的暂定规则，不许「待讨论」了事' % number)
        if not cells[2]:
            problems.append('第 3 部分 L%d「谁来确认」为空' % number)
    return problems


def resolve(value):
    path = Path(value)
    if path.is_absolute():
        return path
    root = os.environ.get('CLAUDE_PROJECT_DIR')
    return (Path(root) / path if root else path).resolve()


# 第 5 层：从即将写入的正文反查清单有没有漏列口径。
# 真实 PRD 的关键口径大量没有数字（「最多露出一个」「额度上限」「按子单判断」），
# 所以按「规则信号词」挑行，再按中文词重叠判断清单有没有覆盖，而不是只对数字。
THRESHOLD_HINT = re.compile(
    r'上限|下限|不超过|不低于|至少|最多|最少|至多|唯一|择一|随机|'
    r'满\s*\d+\s*(?:元|减)|取整|保留\s*\d+\s*位|阈值|门槛|粒度|比例|占比|精度|额度|'
    r'超时|重试\s*\d|有效期|[≥≤]|[><]=?\s*\d')
EXAMPLE_HINT = re.compile(r'举例|例如|例：|示例|如：|比如|反例|＝|=')
# 「本次不改/沿用现状/显式不变」类行是声明不变，不是本次要查的新口径
UNCHANGED_HINT = re.compile(r'本次不改|不改动|不变|沿用|维持现状|保持现有|复用已有|无变化|不做')
# 依赖/协同表的行是「谁提供什么」，不是本期要定的业务口径
DEPENDENCY_ROW = re.compile(r'下游|上游|数据源|依赖方|调用方|提供方|负责方|执行系统')
BODY_SKIP = re.compile(r'^\s*(?:```|~~~|<!--|>)')
STOPWORDS = frozenset(
    '的是在和或不按从到由对这那个时等以及为与则若如并也都可要需应会能了把被将其'
    '中上下内外前后新旧有无同各每本次该说明情况问题内容方式进行以下如下')
CJK_RUN = re.compile(r'[一-鿿]+')


def keywords(text):
    """无 NLP 的中文关键词集合：整段词 + 2 字滑窗。

    滑窗必须在「整段连续汉字」上做，不能先按固定长度切词——否则长词尾部的
    bigram 会整批丢失（`赠金比例与精度取整` 被切成前 8 字后就再也匹配不到 `取整`），
    造成系统性漏匹配、进而系统性误报。
    """
    out = set()
    for run in CJK_RUN.findall(text):
        if 2 <= len(run) <= 8 and run not in STOPWORDS:
            out.add(run)
        for index in range(len(run) - 1):
            bigram = run[index:index + 2]
            if not (set(bigram) & STOPWORDS):
                out.add(bigram)
    return out


def body_rule_lines(body, limit=400):
    """正文里像「业务口径/阈值规则」的行（排除举例与计算过程）。"""
    found, fenced = [], False
    for raw in body.splitlines()[:limit * 4]:
        line = raw.strip()
        if line.startswith(('```', '~~~')):
            fenced = not fenced
            continue
        if fenced or len(line) < 6 or BODY_SKIP.match(raw):
            continue
        if line.startswith('#') or line.startswith('|---'):
            continue
        if EXAMPLE_HINT.search(line):
            continue  # 举例和算式是对规则的演示，不是新口径
        if UNCHANGED_HINT.search(line):
            continue  # 「本次不改 X」是边界声明，不是本次要查的口径
        if raw.lstrip().startswith('|') and DEPENDENCY_ROW.search(line):
            continue  # 依赖表行
        if not THRESHOLD_HINT.search(line):
            continue
        found.append(line)
        if len(found) >= limit:
            break
    return found


def check_body_coverage(record_text, body, limit=8):
    """正文里的业务口径，清单第 1/3 部分有没有对应条目。

    只给 WARN：中文词重叠是模糊判断，硬拦会把合法正文拦死。
    但「正文写了 12 条口径、清单只记了 2 条」必须可见——这是前四层唯一管不到的维度
    （前四层只管「列出来的那些有没有真查」，管不到「该列的没列」）。
    """
    if not body or not body.strip():
        return ''
    rows, _ = _rows(record_text)
    listed = set()
    for name in ('1', '3'):
        for _, cells in rows[name]:
            for cell in cells:
                listed |= keywords(cell)
                listed |= set(result_numbers(cell))
    if not listed:
        return ''
    uncovered = []
    for line in body_rule_lines(body):
        marks = keywords(line) | set(result_numbers(line))
        if not (marks & listed):
            uncovered.append(line[:95])
    if not uncovered:
        return ''
    shown = uncovered[:limit]
    more = ('' if len(uncovered) <= limit
            else '\n  - …另有 %d 条' % (len(uncovered) - limit))
    return ('WARN: 正文里有 %d 条业务口径在清单第 1/3 部分找不到对应条目——'
            '清单可能漏列了该查的东西（前四层只校验「列出来的有没有真查」，'
            '管不到「该列的没列」）。逐条确认要不要补进清单：\n  - %s%s'
            % (len(uncovered), '\n  - '.join(shown), more))


def record_for(artifact):
    found = PRD_ROOT.match(str(artifact).replace(os.sep, '/'))
    if not found:
        return None
    return Path(found.group(1)) / RECORD_REL


def hook_content(payload):
    """即将写入的正文：Write 给 content，Edit/MultiEdit 给新增片段。"""
    try:
        data = json.loads(payload)
    except Exception as exc:
        print('[ERROR] hook payload 解析失败（非法 JSON），拒绝放行: %s' % exc,
              file=sys.stderr)
        sys.exit(2)
    if not isinstance(data, dict):
        return ''
    tool_input = data.get('tool_input')
    if not isinstance(tool_input, dict):
        tool_input = data.get('toolInput')
    if not isinstance(tool_input, dict):
        return ''
    content = tool_input.get('content')
    if isinstance(content, str):
        return content
    pieces = []
    for key in ('new_string', 'newString'):
        value = tool_input.get(key)
        if isinstance(value, str):
            pieces.append(value)
    edits = tool_input.get('edits')
    if isinstance(edits, list):
        for edit in edits:
            if not isinstance(edit, dict):
                continue
            for key in ('new_string', 'newString'):
                value = edit.get(key)
                if isinstance(value, str):
                    pieces.append(value)
    return '\n'.join(pieces)


def hook_path(payload):
    try:
        data = json.loads(payload)
    except Exception as exc:
        print('[ERROR] hook payload 解析失败（非法 JSON），拒绝放行: %s' % exc,
              file=sys.stderr)
        sys.exit(2)
    if not isinstance(data, dict):
        return ''
    tool_input = data.get('tool_input')
    if not isinstance(tool_input, dict):
        tool_input = data.get('toolInput')
    if isinstance(tool_input, dict):
        for key in ('file_path', 'filePath', 'path'):
            if isinstance(tool_input.get(key), str):
                return tool_input[key]
    for key in ('file_path', 'filePath', 'path'):
        if isinstance(data.get(key), str):
            return data[key]
    return ''


# 第 6 层：verbatim 原话校验。
# 前几层核得了「文件存在」「真读过」「位置和数字对」，核不了「纯文字结论是不是编的」，
# 也核不了 BRD/慧记/口述这类项目外来源（占真实引用的大多数）。
# 解法是给一条强证据通道：在「结果」列用引号给出原话摘录，摘录必须逐字可查。
VERBATIM = re.compile(r'[「“"\'『]([^「」“”"\'『』]{6,120})[」”"\'』]')
OUTSIDE_SOURCE = re.compile(r'BRD|慧记|会议|纪要|逐字稿|访谈|PM\s*确认|口述|产品确认|'
                            r'需求方|业务方|主\s*PRD|旧\s*PRD|原始需求')
# 项目外来源的原话可能被落盘在这些地方，落了就能核
VERBATIM_HAYSTACK = ('process/*.md', 'extract/*.md', 'design/*.md', '*.md')


def verbatim_quotes(cell):
    return [match.group(1).strip() for match in VERBATIM.finditer(cell)]


def normalize_for_match(text):
    """逐字比对前的归一化：去空白与常见全角标点差异。"""
    cleaned = re.sub(r'\s+', '', text)
    table = str.maketrans('（）：，。；！？％～－—‘’“”【】', '():,.;!?%~--\'\'""[]')
    return cleaned.translate(table)


def check_verbatim(text, project_root, record):
    """「结果」列给了引号原话时，原话必须能逐字找到；给不了原话的要有提示。

    - 有引号摘录 → 在被引文件 / PRD 过程材料里逐字找，找不到就 BLOCK（零误报：
      逐字匹配只在作者自己声称是原话时才启用）
    - 项目外来源（BRD/慧记/口述）且没有任何引号摘录 → WARN，要求留原话，
      否则这一行永远没法复核
    """
    problems, soft = [], []
    rows, _ = _rows(text)
    prd_dir = record.parent.parent if record.parent.name == 'process' else record.parent
    for number, cells in rows['1']:
        if len(cells) < 4 or cells[2] != HIT:
            continue
        where, result = cells[1], cells[3]
        quotes = verbatim_quotes(result) or verbatim_quotes(where)
        if not quotes:
            if OUTSIDE_SOURCE.search(where) and not claimed_paths(where):
                soft.append(
                    '第 1 部分 L%d 的来源是 %s 这类项目外材料，又没留原话摘录——'
                    '这一行谁都没法复核。请在「结果」里用「」给出原话'
                    % (number, OUTSIDE_SOURCE.search(where).group(0)))
            continue
        haystacks = []
        for token in claimed_paths(where):
            target = resolve_claim(project_root, token)
            if target is not None and target.is_file():
                try:
                    haystacks.append(target.read_text(encoding='utf-8', errors='ignore'))
                except OSError:
                    continue
        for pattern in VERBATIM_HAYSTACK:
            for path in sorted(prd_dir.glob(pattern))[:40]:
                if path == record:
                    continue
                try:
                    haystacks.append(path.read_text(encoding='utf-8', errors='ignore'))
                except OSError:
                    continue
        blob = normalize_for_match('\n'.join(haystacks))
        for quote in quotes:
            if normalize_for_match(quote) not in blob:
                problems.append(
                    '第 1 部分 L%d 的原话摘录「%s」在被引文件和本 PRD 的过程材料里'
                    '都逐字找不到——摘录必须是原话，不能是改写；'
                    '若只是概括就别加引号' % (number, quote[:40]))
    return problems, soft


def read_ledger(project_root):
    """本机实际读过哪些文件（由 hooks/record_read.py 在 PostToolUse 记录）。"""
    ledger = project_root / LEDGER_REL
    if not ledger.is_file():
        return None
    seen = set()
    for line in ledger.read_text(encoding='utf-8', errors='ignore').splitlines():
        try:
            item = json.loads(line)
        except Exception:
            continue
        path = item.get('path')
        if isinstance(path, str) and path:
            seen.add(path)
    return seen or None


def ledger_covers(seen, token):
    """账本里有没有读过这个 token（容忍前缀简写与 glob 式写法）。"""
    token = token.lstrip('/').rstrip('/')
    if '*' in token or '?' in token:
        stem = token.split('*')[0].rstrip('/')
        return any(path.startswith(stem) for path in seen) if stem else True
    return any(path == token or path.endswith('/' + token) or
               path.startswith(token + '/') for path in seen)


def check_read_evidence(text, project_root):
    """标了「查到」的口径，账本里必须有对应读取记录——否则就是没查就写查到了。

    账本不存在（hook 未生效/新环境）时返回提示而不是拦，避免把人锁死；
    但这意味着这一层在该环境里没生效，必须让它可见，不能假装通过。
    """
    seen = read_ledger(project_root)
    rows, _ = _rows(text)
    claims = [(number, cells) for number, cells in rows['1']
              if len(cells) >= 3 and cells[2] == HIT]
    if seen is None:
        if claims:
            return [], ('WARN: 读取账本为空（%s 不存在或无记录），'
                        '「标了查到的口径是否真的读过」这一层未校验——'
                        '确认 PostToolUse 已挂 hooks/record_read.py' % LEDGER_REL)
        return [], ''
    problems = []
    for number, cells in claims:
        tokens = claimed_paths(cells[1])
        if not tokens:
            continue  # 非文件来源（BRD/慧记/PM 口述）无法用账本核，交 Reviewer
        if not any(ledger_covers(seen, token) for token in tokens):
            problems.append(
                '第 1 部分 L%d 标了「%s」并引用 %s，但读取账本里没有这些文件的访问记录'
                '——没打开过就写「查到」，这正是要拦的「自己蒙」'
                % (number, HIT, '/'.join(tokens)))
    return problems, ''


def project_root_for(record):
    """从清单路径反推项目根：<root>/docs/prd/<id>/process/source-lookup-record.md"""
    found = re.search(r'^(.*)/docs/prd/[^/]+/process/[^/]+$',
                      str(record).replace(os.sep, '/'))
    return Path(found.group(1)) if found else None


def check(record, body=''):
    """返回 (exit_code, message)。body 是即将写入的正文（hook 模式才有）。"""
    if not record.is_file():
        return 2, (
            'BLOCK: 缺少《口径来源与查找记录》，不许写 PRD 正文。\n'
            '  应产出：%s\n'
            '  模板：%s\n'
            '  三部分：1 查找记录（要确定的口径/在哪查的/查到了吗/结果，没查到也留行）'
            ' 2 比对记录（本次方案/对标先例/一致或不同/不同的理由）'
            ' 3 没查到的（本期怎么定/谁来确认/阻塞排期吗，复制进 PRD 待确认清单）'
            % (record, TEMPLATE_REL))
    try:
        text = record.read_text(encoding='utf-8', errors='ignore')
    except OSError as exc:
        return 2, 'BLOCK: 无法读取 %s: %s' % (record, exc)
    problems = analyze(text)
    premise_problems, premise_note = check_premise(text)
    problems += premise_problems
    root = project_root_for(record)
    note = ''
    soft = []
    if root is not None:
        problems += check_claims(text, root)
        problems += check_content_evidence(text, root)
        verbatim_problems, verbatim_soft = check_verbatim(text, root, record)
        problems += verbatim_problems
        soft += verbatim_soft
        evidence_problems, note = check_read_evidence(text, root)
        problems += evidence_problems
    if problems:
        return 2, ('BLOCK: 《口径来源与查找记录》没真填，不许写 PRD 正文：%s\n  - %s'
                   % (record, '\n  - '.join(problems)))
    if root is None:
        return 0, ('WARN: 清单内部检查通过，但这个路径推不出项目根'
                   '（要形如 <项目根>/docs/prd/<id>/process/source-lookup-record.md），'
                   '所以「声称查过的文件是否真实存在」这一项没校验：%s' % record)
    coverage = check_body_coverage(text, body)
    if soft:
        coverage = ('WARN: 有来源无法复核：\n  - ' + '\n  - '.join(soft)
                    + ('\n' + coverage if coverage else ''))
    notes = [item for item in (premise_note, note, coverage) if item]
    return 0, '\n'.join(notes)


def report(prd_root):
    """PRD 生成优化方案 v3 第五节的验收三个数。"""
    root = Path(prd_root)
    if not root.is_dir():
        print('WARN: 不是目录: %s' % root, file=sys.stderr)
        return 2
    prds = sorted(p for p in root.iterdir() if p.is_dir())
    with_record, pending_rows, exposed_rows = [], 0, 0
    lines = []
    for prd in prds:
        record = prd / RECORD_REL
        if not record.is_file():
            lines.append('  %-44s 无清单' % prd.name)
            continue
        statefile = prd/'process/run.json'
        if statefile.is_file():
            from prd_flow import evidence
            try:
                req, events = evidence(prd, json.loads(statefile.read_text()))
                lines.append(f'  {prd.name} 已核 {len(req)} 项，读取或问答 {len(events)} 条')
            except (ValueError, OSError, KeyError, TypeError) as exc:
                lines.append(f'  {prd.name} 本次证据未通过：{exc}')
            with_record.append(prd.name)
            continue
        text = record.read_text(encoding='utf-8', errors='ignore')
        problems = analyze(text)
        root = project_root_for(record)
        if root is not None:
            problems += check_claims(text, root)
        rows = _rows(text)[0]['3']
        body = ''
        for candidate in list(prd.glob('deliver/*.md')) + list(prd.glob('draft/v*.md')):
            if candidate.name.endswith('.reasoning.md'):
                continue
            body += candidate.read_text(encoding='utf-8', errors='ignore')
        hit = sum(1 for _, cells in rows if cells and cells[0] and cells[0] in body)
        with_record.append(prd.name)
        pending_rows += len(rows)
        exposed_rows += hit
        lines.append('  %-44s 清单%s 第3部分 %d 行，进正文 %d 行'
                     % (prd.name, 'OK' if not problems else '不合格', len(rows), hit))
    print('共 %d 个 PRD 目录' % len(prds))
    print('\n'.join(lines))
    print('1) 交了配套清单：%d / %d' % (len(with_record), len(prds)))
    print('2) 第 3 部分（没查到的）共 %d 行，其中 %d 行能在 PRD 正文中找到'
          % (pending_rows, exposed_rows))
    print('   ——第 2 条是关键；第 3 部分为 0 行要怀疑清单是补出来的，不是查出来的')
    print('3) 口径自决 / 没查先例 / 现状当目标 是否复发：人工看，脚本不判')
    return 0


def doctor(project_root):
    """门禁自己到底有没有生效——把「不可验证」变成「可观测」。

    PreToolUse 是否真被客户端执行，脚本自己无法直接证明；但 PostToolUse 写的
    读取账本是客观痕迹：会话里发生过 Read/Grep 却没有账本记录，就说明 hook 没跑。
    """
    if any((project_root/p/'prd_flow.py').is_file() for p in ('hooks','common/hooks')):
        ok = True
        for relative in ('.codex/hooks.json','.claude/settings.json'):
            path = project_root/relative
            config = json.loads(path.read_text()).get('hooks', {}) if path.is_file() else {}
            for event, phase in (('PreToolUse','pre'),('PostToolUse','post')):
                found = any('prd_flow.py' in cmd.get('command','') and ('hook '+phase) in cmd['command']
                            for group in config.get(event,[]) for cmd in group.get('hooks',[]))
                print(relative, event, '已配置' if found else '缺失')
                ok = ok and found
        receipts = list((project_root/'docs/prd').glob('*/process/hook-events.jsonl'))
        print('含原生写入事件回执的需求目录数',len(receipts),'。宿主实际执行须按本次会话核验。')
        return 0 if ok else 2
    print('门禁自检 @ %s' % project_root)
    ok = True

    configs = [project_root / 'hooks' / 'hooks.json',
               project_root / 'common' / 'hooks' / 'hooks.json',
               project_root / '.claude' / 'settings.json']
    registered = {'pre': None, 'post': None}
    for config in configs:
        if not config.is_file():
            continue
        try:
            data = json.loads(config.read_text(encoding='utf-8'))
        except Exception as exc:
            print('  [!] %s 解析失败: %s' % (config.name, exc))
            ok = False
            continue
        hooks = data.get('hooks') if isinstance(data.get('hooks'), dict) else data
        for event, key in (('PreToolUse', 'pre'), ('PostToolUse', 'post')):
            for matcher in hooks.get(event, []) or []:
                for entry in matcher.get('hooks', []) or []:
                    command = str(entry.get('command', ''))
                    if key == 'pre' and 'source_lookup' in command.replace('-', '_'):
                        registered['pre'] = '%s → %s' % (config.name, matcher.get('matcher'))
                    if key == 'post' and 'record_read' in command:
                        registered['post'] = '%s → %s' % (config.name, matcher.get('matcher'))
    for key, label in (('pre', 'PreToolUse 清单门禁'), ('post', 'PostToolUse 读取账本')):
        if registered[key]:
            print('  [ok] %s 已注册（%s）' % (label, registered[key]))
        else:
            print('  [!!] %s 未注册 —— 这一层不会生效' % label)
            ok = False

    for script in ('check_source_lookup.py', 'record_read.py'):
        for folder in ('hooks', 'common/hooks'):
            path = project_root / folder / script
            if path.is_file():
                print('  [ok] %s 存在（%s）' % (script, folder))
                break
        else:
            print('  [!!] 找不到 %s' % script)
            ok = False

    ledger = project_root / LEDGER_REL
    if not ledger.is_file():
        print('  [!!] 读取账本不存在：%s' % LEDGER_REL)
        print('       → 说明 PostToolUse 从未跑过。「标了查到的是否真读过」这层当前是空的。')
        ok = False
    else:
        lines = [line for line in ledger.read_text(encoding='utf-8',
                                                   errors='ignore').splitlines() if line.strip()]
        last = ''
        if lines:
            try:
                last = json.loads(lines[-1]).get('at', '')
            except Exception:
                last = ''
        print('  [ok] 读取账本有 %d 条记录，最后一条 %s' % (len(lines), last or '时间未知'))

    print('\n  PreToolUse 能否真拦住，脚本证明不了，手工验一次（10 秒）：')
    print('    在本项目的会话里让 AI 写 docs/prd/PRD-GATE-SELFTEST/draft/v1.md，')
    print('    应当被 BLOCK 并提示缺少《口径来源与查找记录》。没被拦就是 hook 没接上。')
    return 0 if ok else 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('path', nargs='?')
    ap.add_argument('--hook', action='store_true')
    ap.add_argument('--record', action='store_true',
                    help='path 直接就是 source-lookup-record.md')
    ap.add_argument('--report', action='store_true',
                    help='path 是 docs/prd 目录，输出验收三个数')
    ap.add_argument('--doctor', action='store_true',
                    help='自检门禁有没有真生效（hook 注册、脚本、读取账本）')
    args = ap.parse_args()

    if args.doctor:
        return doctor(resolve(args.path) if args.path else Path.cwd())

    if args.report:
        if not args.path:
            ap.error('--report 需要 docs/prd 目录路径')
        return report(resolve(args.path))

    body = ''
    if args.hook:
        payload = sys.stdin.read()
        target = hook_path(payload)
        if not target or not ARTIFACT.search(target.replace(os.sep, '/')):
            return 0
        body = hook_content(payload)
        resolved = resolve(target)
        record = record_for(resolved)
        if record is None:
            return 0
        # 门禁上线前就存在的历史稿：缺清单只提示，不拦（新建正文照常硬拦）。
        # 清单存在但没填好 → 照常拦，不因为是老稿就放水。
        if resolved.is_file() and not record.is_file():
            print('WARN: %s 没有配套《口径来源与查找记录》（历史稿豁免：新建 PRD 正文会被硬拦）。'
                  '继续改这份稿建议补 %s' % (target, record), file=sys.stderr)
            return 0
    else:
        if not args.path:
            ap.error('provide a PRD draft path, or --record with the record path')
        target = args.path
        record = resolve(target) if args.record else record_for(resolve(target))
        if record is None:
            print('WARN: 不是 docs/prd/<id>/draft|deliver 下的 PRD 正文，跳过: %s' % target,
                  file=sys.stderr)
            return 0

    if (record.parent / 'run.json').is_file():
        from prd_flow import evidence
        try:
            evidence(record.parent.parent, json.loads((record.parent/'run.json').read_text()))
        except (OSError, ValueError, KeyError, TypeError) as exc:
            print('BLOCK: '+str(exc), file=sys.stderr)
            return 2
        return 0
    code, message = check(record, body)
    if message:
        print(message, file=sys.stderr)
    return code


if __name__ == '__main__':
    sys.exit(main())
