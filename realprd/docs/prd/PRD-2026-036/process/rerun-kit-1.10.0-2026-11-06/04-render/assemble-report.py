#!/usr/bin/env python3
"""只拼装已核验的阶段3记录；不评分、不改业务稿或旧报告。"""
import json
import re
import sys
from pathlib import Path


run = Path(sys.argv[1]).resolve()
a = run / '03-analyze'
k = json.loads((a / 'kb-inventory-completed.json').read_text())
e = json.loads((a / 'process-extras-completed.json').read_text())
score = json.loads((run / 'process-scored.json').read_text())
by_file = {row['project_relative_file']: row for row in k['knowledge_table'] + k['code_table']}
read_rows = {row['project_relative_file']: row for row in k['rows']}


def cell(value):
    return str(value).replace('&#124;', '|').replace('|', '\\|').replace('\n', ' ')


def locator(row):
    text = row['locator']
    if text.startswith('Read请求'):
        observations = read_rows[row['project_relative_file']]['observations']
        ranges = sorted({(o['offset'], o['limit']) for o in observations})
        return 'Read请求：' + '、'.join('起点%s/最多%s行' % pair for pair in ranges) + '；未据此认定实返全文'
    return text.split('；Read请求')[0]


def table(rows):
    header = ['要回答什么问题', '怎么找到/证据机制', '检索词', '文件全名', '文件内定位', '查到什么', '采用/作用', '缺口']
    out = ['| ' + ' | '.join(header) + ' |', '|' + '|'.join(['---'] * 8) + '|']
    for summary in rows:
        row = by_file[summary['project_relative_file']]
        values = [summary['question'], row['mechanism'], summary['keyword'], summary['project_relative_file'],
                  locator(row), summary['result'], summary['adoption'], summary['gap']]
        out.append('| ' + ' | '.join(cell(value) for value in values) + ' |')
    return '\n'.join(out)


kb = [k['report_summary'],
      '文件路径以realprd项目根目录解析。下面各选7项明确结果，不把14项小结当完整文件量；全部83项查询记录保留在文末折叠证据及阶段分表。',
      '### 知识、规则与模板查询', table(k['report_knowledge_table']),
      '### 本地代码核查', table(k['report_code_table']),
      '索引和判断卡确实帮助导航，已有原则被草稿引用；新系统契约、生产调用及正式独审仍有缺口。',
      '检索词未留痕涉及79个分表行；不回溯编造。源码快照和自报都不能替代生产验证。']
kb_fragment = '\n\n'.join(kb) + '\n'
(a / 'kb-report-fragment.md').write_text(kb_fragment, encoding='utf-8')
extras_text = (a / 'process-extras-completed.md').read_text(encoding='utf-8')
extras = extras_text.split('## 1. AI自行处理了哪些事', 1)[1].split('## 证据附录：六组判断的来源', 1)[0]
extras = '### 1. AI自行处理了哪些事' + extras
extras = re.sub(r'^## ([1-5]\. )', r'### \1', extras, flags=re.M)
key_rows = ['| 历史文件 | 首次触碰序号 | 显式触碰次数 | 提及次数 |', '|---|---:|---:|---:|']
for row in e['report_key_steps']:
    key_rows.append('| %s | %s | %s | %s |' % (row['path'], row['steps_to_first_hit'], row['hit_count'], row['mention_count']))
key_table = '\n'.join(key_rows)
extras = extras.replace('原始序号和次数放在证据附录。', '下表列序号和次数；这是全局动作位置，不是围绕单个疑问的检索步数。\n\n' + key_table)
extras_fragment = extras.strip() + '\n'
(a / 'extras-report-fragment.md').write_text(extras_fragment, encoding='utf-8')
flow = '\n'.join(line for line in (a / 'flow-statistics.md').read_text().splitlines() if line.startswith('|'))
actions = (a / 'improvement-actions.md').read_text().splitlines()
actions = '\n'.join(line for line in actions if not line.startswith('# ') and not line.startswith('来源：')).strip()
core = (a / 'report-core.md').read_text()
replacements = {
    '<!-- INSERT_FLOW_STATISTICS -->': flow,
    '<!-- INSERT_KB_FROM_COMPLETED_AGENT -->': kb_fragment.strip(),
    '<!-- INSERT_EXTRAS_FROM_COMPLETED_AGENT -->': extras_fragment.strip(),
    '<!-- INSERT_RECORDED_IMPROVEMENTS -->': actions,
    '<!-- INSERT_PROCESS_DEDUCTION -->': '%g' % score['total_deduction'],
}
for marker, content in replacements.items():
    assert core.count(marker) == 1, marker
    core = core.replace(marker, content)
core = core.replace('7个工作块；日历跨度65.38小时，仅作括注', '7个工作块（日历跨度65.38小时，含隔夜等待）')
core = core.replace('| 知识检索 | 有历史读取/自报 | 精确关键词没留的写未留痕 |',
                    '| 知识检索 | 有历史读取/自报 | 79个分表行未留检索词；不等于未检索 |')
source_addition = [
    '- [完整知识/代码分表](03-analyze/kb-inventory-completed.md)；[逐次读取底账](03-analyze/kb-inventory-completed.json)。',
    '- [五项过程观察及29候选逐项复核](03-analyze/process-extras-completed.md)；[原文与JSON底账](03-analyze/process-extras-completed.json)。',
    '- [主流程278次读取及29候选证据核验](03-analyze/independent-evidence-check.json)；[证据映射](03-analyze/evidence-map.md)。',
    '- [建议原始分析记录](03-analyze/improvement-actions.md)；[渲染静态检查](04-render/check-results.json)。',
    '\n### 证据备查：全部83项知识与代码查询',
]
for row in k['knowledge_table'] + k['code_table']:
    source_addition.append('- %s｜%s｜疑问：%s；机制：%s；检索词：%s；定位：%s；结果：%s；作用：%s；缺口：%s。' % (
        row['id'], row['project_relative_file'], row['question'], row['mechanism'], row['keyword'].replace('&#124;', '|'),
        row['locator'], row['result'], row['adoption'], row['gap']))
source_addition.append('\n### 证据备查：29条无近邻确认候选原文')
for row in e['candidate_reviews']:
    source_addition.append('- 候选%s｜转换行%s｜原文：%s｜性质：%s｜依据：%s' % (
        row['index'], row['line'], row['text'].replace('\n', ' '), row['assessment'], row['reason']))
core = core.replace('\n本轮只交付本地报告。', '\n' + '\n'.join(source_addition) + '\n\n本轮只交付本地报告。')
assert not re.search(r'INSERT_|\{\{|待填写', core)
(run / 'process-report.md').write_text(core.rstrip() + '\n', encoding='utf-8')
print('已拼装:', run / 'process-report.md')
print('保留知识/代码证据条目:', len(k['knowledge_table']) + len(k['code_table']))
print('保留候选原文:', len(e['candidate_reviews']))
