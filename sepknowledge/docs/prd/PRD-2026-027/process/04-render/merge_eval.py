"""只搬组件结果；唯一计分运算是产物侧净分减过程净扣。"""
import argparse
import json
import textwrap
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('process_dir')
a = ap.parse_args()
p = Path(a.process_dir)
content = json.loads((p/'changepoint-score/scored.json').read_text())
process = json.loads((p/'process-scored.json').read_text())
assert content['independent_gross'] is not None
net = content['independent_gross'] - process['total_deduction']
nd = content['net_detail']

body = (p/'04-render/eval-body.md').read_text()
report = (p/'process-report.md').read_text()
metric_section = report.split('## 一、提效事实')[1].split('\n## ')[0]
metrics = '\n'.join(l for l in metric_section.splitlines() if l.startswith('|'))
ledger = '| 账目 | 分 | 为什么 |\n|---|---:|---|\n'
ledger += f"| 它一次就做对的 | +{nd['earn']:g} | 核心改造1个；多余大块仍占分母 |\n"
ledger += f"| 你纠了才对的 | −{nd['rescue']:g} | 无改错值收费；有2轮删除/表达返工 |\n"
ledger += f"| 它多做你收拾的 | −{nd['defect']:g} | 额外处置块与多SKU假设 |\n"
ledger += f"| 过程失误 | −{process['total_deduction']:g} | 表述、跳号、专属故障 |\n"
ledger += f"| **净提效分** | **{net:+g}** | 仅两侧账本相减；非实测省时 |"
rows = ['| 改造点 | 判定·怎么来的·把握 | 分 | 一句话依据 | 谁判的 |', '|---|---|---:|---|---|']
evidence = []
for r in content['rows']:
    prefix = '└ ' if r['level']=='rule' else ''
    status = {'correct':'对','redundant':'多余','needs_human':'待核'}[r['status']]
    evolution = {'once_right':'一次识别对','pm_added':'后补','fixed_later':'纠后改对',None:'—'}[r['evolution']]
    confidence = {'high':'大','medium':'中','low':'小'}[r['confidence']]
    points = nd['earn'] if r['level']=='big' and r['evolution']=='once_right' else -r['deduction']
    rows.append(f"| {prefix}{r['title']} | {status}·{evolution}·{confidence} | {points:+g} | 见证据{r['id']} | AI先判 |")
    evidence.append(f"- {r['id']}（{r['level']}·{status}）：{r['evidence']}")
proc_rows = ['| 失误 | 扣分 | 说明 |','|---|---:|---|']
labels = {'ai_expression_corrected':'表述被纠','structure_wrong':'章节跳号','env_failure':'专属修订环境故障'}
for kind, v in process['per_kind'].items():
    proc_rows.append(f"| {labels[kind]} | −{v['applied']:g} | {v['count']}项；{'按类别封顶' if v['capped'] else '独立事件'} |")
kb = (p/'03-analyze/kb-inventory.md').read_text()
kbt = []
for section in [kb.split('## 两次索引查询')[0],kb.split('## 两次索引查询')[1].split('原命令')[0]]:
    kbt.append('\n'.join(l for l in section.splitlines() if l.startswith('|')))
replacements = {'METRICS':metrics,'LEDGER':ledger,'ROWS':'\n'.join(rows),'EVIDENCE':'\n'.join(evidence),'PROCESS_ROWS':'\n'.join(proc_rows),'KB':'\n\n'.join(kbt),'IMPROVEMENTS':report.split('## 下次怎么少走弯路\n')[1].split('\n## 提效参考')[0].strip()}
for key,value in replacements.items():
    body = body.replace('<!--'+key+'-->',value)
lines=[]
for line in body.splitlines():
    if len(line.encode())>200 and not line.startswith(('|','#','<')):
        lines.extend(textwrap.wrap(line,width=66,subsequent_indent='  ' if line.lstrip().startswith('- ') else '',break_long_words=True,break_on_hyphens=False))
    else:lines.append(line)
assert all(len(l.encode())<=200 for l in lines), [(n,len(l.encode())) for n,l in enumerate(lines,1) if len(l.encode())>200]
assert '<!--' not in '\n'.join(lines)
(p/'eval-report.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({'content_net':content['independent_gross'],'process_deduction':process['total_deduction'],'net_reference':net,'rows':len(content['rows']),'kb_rows':32,'human_reviewed':content['all_human_reviewed']},ensure_ascii=False))
