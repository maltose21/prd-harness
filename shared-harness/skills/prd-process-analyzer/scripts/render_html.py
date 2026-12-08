#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""报告 Markdown → 离线 HTML（标准库，无跨技能依赖）。

用法: python3 render_html.py <报告.md> [输出.html]
默认在源文件旁输出同名 .html；美化已有报告时指定新路径，不覆盖原报告。
保留正文和统计值，只合并软折行、修复表格续行及转义分隔符，使用本技能模板 CSS。
八项指标同序卡片化；建议逐根因分卡；证据与公式默认折叠。
"""
import html
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / 'references' / 'report-template.html'
METRICS = ['耗时', 'token 消耗', '对话次数', '纠错次数', '澄清次数',
           '其他对话次数', '文本终版/初版采纳率', '语义采纳率']


def extract_css(template_path):
    text = Path(template_path).read_text(encoding='utf-8')
    m = re.search(r'<style>.*?</style>', text, re.S)
    if not m:
        raise ValueError('模板里找不到 <style> 段: %s' % template_path)
    return m.group(0)


def inline_text(text):
    out = html.escape(text, quote=False)
    out = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', out, flags=re.S)
    out = out.replace('**', '')
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', out)


def inline_format(text):
    """Keep supporting evidence navigable in the same offline directory."""
    pieces, start = [], 0
    for match in re.finditer(r'`[^`]+`|(?<!!)\[([^\[\]\n]+)\]\((?:<([^<>\n]+)>|([^()\s]+))\)', text):
        if match.group(1) is None:
            continue
        target = match.group(2) or match.group(3)
        if (target != target.strip() or re.search(r'[\\\x00-\x1f\x7f]', target) or target.startswith('//')
                or (re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target) and not target.startswith(('https://', 'http://')))):
            continue
        pieces.append(inline_text(text[start:match.start()]))
        pieces.append('<a href="%s">%s</a>' % (html.escape(target, quote=True), inline_text(match.group(1))))
        start = match.end()
    pieces.append(inline_text(text[start:]))
    return ''.join(pieces)


def slug_anchor(heading):
    s = re.sub(r'[/·,。:(())]', '', heading)
    return re.sub(r'\s+', '-', s.strip())


def clean_lines(lines):
    """注释不进入正文；代码里的注释字面值不受影响。"""
    out, in_comment, in_fence = [], False, False
    for line in lines:
        if not in_comment and line.strip().startswith('```'):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        rest, parts = line, []
        while rest:
            if in_comment:
                end = rest.find('-->')
                if end < 0:
                    rest = ''
                else:
                    rest, in_comment = rest[end + 3:], False
            else:
                start = rest.find('<!--')
                if start < 0:
                    parts.append(rest)
                    rest = ''
                else:
                    parts.append(rest[:start])
                    rest, in_comment = rest[start + 4:], True
        out.append(''.join(parts))
    if in_comment:
        raise ValueError('HTML 注释未闭合，未写出报告')
    return out


def block_start(line):
    s = line.strip()
    return (not s or re.match(r'^#{1,6}\s', s) or s.startswith(('>', '|', '- ', '```'))
            or re.match(r'^\d+\. ', s) or bool(re.fullmatch(r'[-*_]{3,}', s)))


def parse_blocks(md_lines):
    lines = clean_lines(md_lines)
    blocks, i = [], 0
    while i < len(lines):
        line, s = lines[i], lines[i].strip()
        if not s:
            i += 1
        elif s.startswith('```'):
            code, i = [], i + 1
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code.append(lines[i].rstrip())
                i += 1
            if i == len(lines):
                raise ValueError('代码围栏未闭合，未写出报告')
            blocks.append(('code', code))
            i += 1
        elif re.fullmatch(r'[-*_]{3,}', s):
            blocks.append(('rule', None))
            i += 1
        elif re.match(r'^#{1,6}\s', s):
            level = len(s) - len(s.lstrip('#'))
            blocks.append(('heading', (level, s[level:].strip())))
            i += 1
        elif s.startswith('>'):
            quote = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                quote.append(lines[i].strip()[1:].strip())
                i += 1
            blocks.append(('quote', quote))
        elif s.startswith('- ') or re.match(r'^\d+\. ', s):
            items = []
            while i < len(lines) and (lines[i].strip().startswith('- ')
                                      or re.match(r'^\d+\. ', lines[i].strip())):
                raw = re.sub(r'^(- |\d+\. )', '', lines[i].strip())
                i += 1
                while i < len(lines) and not block_start(lines[i]) and lines[i].startswith(('  ', '\t')):
                    raw += ' ' + lines[i].strip()
                    i += 1
                items.append(raw)
            blocks.append(('list', items))
        elif s.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                row = lines[i].strip()
                i += 1
                # 兼容旧报告把一行表格在备注列内折成缩进续行。
                while i < len(lines) and not block_start(lines[i]) and lines[i].startswith(('  ', '\t')):
                    row += ' ' + lines[i].strip()
                    i += 1
                rows.append(row)
            blocks.append(('table', rows))
        else:
            para, i = [s], i + 1
            while i < len(lines) and not block_start(lines[i]):
                para.append(lines[i].strip())
                i += 1
            blocks.append(('para', ' '.join(para)))
    return blocks


def split_cells(row):
    """只有非转义、非代码中的竖线分列；不把 grep 的 \| 拆成新列。"""
    parts, buf, in_code = [], [], False
    i = 0
    row = row.strip()
    while i < len(row):
        ch = row[i]
        if ch == '\\' and i + 1 < len(row) and row[i + 1] in ('|', '\\'):
            buf.append(row[i + 1])
            i += 2
            continue
        if ch == '`':
            in_code = not in_code
        if ch == '|' and not in_code:
            parts.append(''.join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        i += 1
    parts.append(''.join(buf).strip())
    if row.startswith('|'):
        parts.pop(0)
    if row.endswith('|') and parts[-1] == '':
        parts.pop()
    return parts


def render_table(rows, current_h3=''):
    parsed = [split_cells(row) for row in rows]
    parsed = [r for r in parsed if not (r and all(re.fullmatch(r':?-{3,}:?', c) for c in r))]
    if not parsed:
        return ''
    head, body = parsed[0], parsed[1:]
    for idx, row in enumerate(body, 1):
        if len(row) != len(head):
            raise ValueError('表格第 %d 行有 %d 列，表头 %d 列；请核对转义或续行' % (idx, len(row), len(head)))
    metrics = head[:2] == ['指标', '数值']
    if metrics:
        labels = [r[0].replace('**', '') for r in body]
        normalized = [re.sub(r'文本.*采纳率', '文本终版/初版采纳率', label) for label in labels]
        if len(head) != 3 or normalized != METRICS:
            raise ValueError('过程指标必须是三列、固定八项且同序；缺数仍保留不可得/不可算行')
    ledger = current_h3.startswith('账本') and head[:2] == ['账目', '分']
    wrapper = 'scroll metrics-scroll' if metrics else 'scroll'
    cls = 'metrics-table' if metrics else 'data-table'
    if len(head) == 3 and head[0] == '要解决的问题' and '证据' in head[2]:
        cls += ' knowledge-evidence-table'
    out = ['<div class="%s"><table class="%s" data-columns="%d">' % (wrapper, cls, len(head)), '<thead><tr>']
    out.extend('<th>%s</th>' % inline_format(c) for c in head)
    out.append('</tr></thead><tbody>')
    for idx, row in enumerate(body):
        if metrics:
            cls = 'metric adoption' if idx >= 6 else 'metric'
            out.append('<tr class="%s" data-index="%02d">' % (cls, idx + 1))
        else:
            out.append('<tr>')
        for ci, c in enumerate(row):
            attrs = ''
            if metrics:
                attrs = ' class="%s"' % ['metric-label', 'metric-value', 'metric-note'][ci]
                if ci == 0:
                    attrs += ' data-index="%02d"' % (idx + 1)
            elif ledger and idx == len(body) - 1 and ci == 1:
                try:
                    color = 'var(--good)' if float(re.sub(r'[^\d.\-+]', '', c)) >= 0 else 'var(--bad)'
                except ValueError:
                    color = 'var(--accent)'
                attrs = ' class="net-big" style="color:%s"' % color
            formatted = inline_format(c)
            if metrics and ci == 1 and idx == 0:
                formatted = re.sub(r'([（(].*?[）)])', r'<span class="metric-secondary">\1</span>', formatted)
            elif metrics and ci == 1 and idx == 1:
                formatted = re.sub(r'([/／]\s*输出.*?)(</b>|$)', r'<span class="metric-secondary">\1</span>\2', formatted)
            out.append('<td%s>%s</td>' % (attrs, formatted))
        out.append('</tr>')
    out.append('</tbody></table></div>')
    return '\n'.join(out)


def nav_label(text):
    for key, label in [('提效事实', '过程数据'), ('提效参考', '提效参考'), ('实际生成过程', '生成过程'),
                       ('最初需求', '初始输入'), ('互动决策', '互动决策'), ('提问后方案', '方案落点'),
                       ('纠错/补充', '纠错盘点'), ('实际怎么走', '生成路径'), ('知识库', '知识查询'),
                       ('耗时与消耗', '耗时明细'), ('hooks', '自动检查'), ('没算进去', '数据边界'),
                       ('少走弯路', '改进建议'), ('优化建议', '改进建议'), ('下次优先改动', '改进验收'),
                       ('关键返工', '关键返工'), ('终稿未闭合', '终稿风险'), ('先讲人话', '术语说明')]:
        if key in text:
            return label
    return re.split(r'[（(:：]', text)[0]


def render(md_text, css):
    blocks = parse_blocks(md_text.splitlines())
    title = next((v[1] for k, v in blocks if k == 'heading' and v[0] == 1), 'PRD 过程报告')
    blocks = [(k, v) for k, v in blocks if not (k == 'heading' and v[0] == 1)]
    sub = ''
    if blocks and blocks[0][0] == 'quote':
        sub = inline_format(' '.join(blocks.pop(0)[1]))
    body, toc, formulas = [], [], []
    section, h2, h3, pending = False, '', '', False
    summary, summary_content = None, []
    recommendation_open = False

    def close_article():
        nonlocal recommendation_open
        if recommendation_open:
            body.append('</article>')
            recommendation_open = False

    for kind, payload in blocks:
        if kind == 'heading':
            level, text = payload
            pending = False
            if level == 2:
                close_article()
                if section:
                    body.append('</section>')
                    section = False
                h2, h3 = text, ''
                anchor = slug_anchor(text)
                toc.append('<a href="#%s">%s</a>' % (html.escape(anchor, quote=True), inline_format(nav_label(text))))
                if text.startswith(('总评', '一句话总结')):
                    summary = '<h2 id="%s">%s</h2>' % (html.escape(anchor, quote=True), inline_format(text))
                    continue
                cls = 'report-section metrics-section' if '提效事实' in text else 'report-section'
                body.append('<section class="%s">' % cls)
                section = True
            else:
                h3 = text if level == 3 else h3
            element = '<h%d id="%s">%s</h%d>' % (level, html.escape(slug_anchor(text), quote=True), inline_format(text), level)
        elif kind == 'quote':
            pending = False
            element = '<blockquote>%s</blockquote>' % inline_format(' '.join(payload))
        elif kind == 'list':
            items = '\n'.join('<li>%s</li>' % inline_format(it) for it in payload)
            element = '<ul>\n%s\n</ul>' % items
            if h3.startswith('证据备查'):
                element = '<details class="fold">\n<summary>证据备查 · %d 条(点击展开)</summary>\n%s\n</details>' % (len(payload), element)
            pending = any('计分口径' in it for it in payload)
        elif kind == 'table':
            pending = False
            element = render_table(payload, h3)
        elif kind == 'code':
            element = '<pre>%s</pre>' % html.escape('\n'.join(payload), quote=False)
            if pending or '计分口径' in h2:
                formulas.append('<details class="fold">\n<summary>公式全文(点击展开)</summary>\n%s\n</details>' % element)
                pending = False
                continue
        elif kind == 'rule':
            pending = False
            element = '<hr>'
        else:
            pending = '计分口径' in payload and '公式' in payload
            element = '<p>%s</p>' % inline_format(payload)
        if h2.startswith(('总评', '一句话总结')):
            summary_content.append(element)
        else:
            is_advice = any(name in h2 for name in ('少走弯路', '优化建议', '下次优先改动'))
            if is_advice and kind == 'para':
                close_article()
                body.append('<article class="recommendation">')
                recommendation_open = True
            elif is_advice and kind in ('heading', 'rule'):
                close_article()
            body.append(element)
    close_article()
    if section:
        body.append('</section>')
    tldr = '<div class="tldr">\n%s\n%s\n</div>' % (summary, '\n'.join(summary_content)) if summary else ''
    title_html = inline_format(title)
    if ' — ' in title:
        lead, subject = title.split(' — ', 1)
        title_html = inline_format(lead) + '<span class="report-subject"> — ' + inline_format(subject) + '</span>'
    nav = '<nav class="toc">\n%s\n</nav>' % '\n'.join(toc) if toc else ''
    return '''<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
%s
</head><body>
<main class="wrap">
<header class="rpt"><div class="eyebrow">PRD · 生成复盘</div><h1>%s</h1><div class="sub">%s</div></header>
%s
%s
%s
%s
<footer class="rpt"><span>PRD 生成复盘</span><span>过程事实 · 根因分析 · 改进建议</span></footer>
</main></body></html>
''' % (html.escape(title), css, title_html, sub, nav, tldr, '\n'.join(body), '\n'.join(formulas))


def main(argv):
    if len(argv) < 2 or any(a in ('--help', '-h') for a in argv[1:]):
        print(__doc__)
        return 0 if len(argv) >= 2 else 1
    source = Path(argv[1])
    try:
        from artifact_io import write_outputs, capture_inputs
        expected = capture_inputs([source, TEMPLATE])
        text = source.read_text(encoding='utf-8')
        if text.lstrip().lower().startswith(('<!doctype', '<html')):
            raise ValueError('输入已经是 html；本脚本吃 md 源，请提供报告 Markdown')
        output = Path(argv[2]) if len(argv) > 2 else source.with_suffix('.html')
        result = render(text, extract_css(TEMPLATE))
        write_outputs([(output, result)], inputs=[source, TEMPLATE], expected_inputs=expected)
    except (OSError, UnicodeError, ValueError) as exc:
        print('[错误] %s' % exc, file=sys.stderr)
        return 1
    print('渲染完成: %s' % output)
    return 0


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main(sys.argv))
