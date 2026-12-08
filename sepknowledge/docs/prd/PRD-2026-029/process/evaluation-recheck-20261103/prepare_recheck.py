from pathlib import Path
from collections import Counter
import json, shutil, sys, hashlib, re

out, first_source, second_source, first_log, second_log = map(Path, sys.argv[1:6])
root1, root2 = out / 'first/process', out / 'second/process'
project = first_source.parents[3]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def put(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n' if not isinstance(value, str) else value)
def records(p, end, start=1):
    return [(n, json.loads(s)) for n, s in enumerate(p.read_text().splitlines(), 1) if start <= n <= end]
def text(o):
    c = o.get('message', {}).get('content', [])
    s = c if isinstance(c, str) else '\n'.join(b.get('text', '') for b in c if b.get('type') == 'text')
    return re.sub(r'<system-reminder>.*?</system-reminder>', '', s, flags=re.S).strip()

protected = [project / 'AGENTS.md', project / 'CLAUDE.md']
protected += [p for p in first_source.rglob('*') if p.is_file()]
protected += [p for p in second_source.rglob('*') if p.is_file()]
prd2 = second_source.parents[2]
protected += [prd2 / 'deliver/final.md', prd2 / 'deliver/final.docx']
protected += [prd2 / 'process' / n for n in ['eval-report.md', 'eval-report.html', 'process-report.md']]
put(out / 'protected-baseline.json', {str(p): sha(p) for p in protected if p.exists()})
for src, dst in [(first_source, root1), (second_source, root2)]:
    for stage in ['01-collect', '02-clean', '03-analyze']:
        for p in (src / stage).rglob('*'):
            if not p.is_file(): continue
            rel = p.relative_to(src)
            if p.name.startswith('adoption-') or p.name == 'scan.json': continue
            if p.name == 'README.md' or p.suffix == '.py': continue
            target = dst / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, target)
    (dst / 'changepoint-score').mkdir(exist_ok=True)
    shutil.copy2(src / 'changepoint-score/changepoints.json', dst / 'changepoint-score/changepoints.json')
    shutil.copy2(src / 'process-judgements.json', dst / 'process-judgements.json')
# The second scan already isolates the same generation period; its adoption baseline changes, not its process period.
shutil.copy2(second_source / '01-collect/scan.json', root2 / '01-collect/scan.json')
# Semantic decisions are rechecked against complete initial and final texts; compare rerun must preserve IDs/snippets.
shutil.copy2(first_source / '03-analyze/adoption-judgements.json', root1 / '03-analyze/adoption-judgements.json')
r1, r2 = dict(records(first_log, 1933, 3)), dict(records(second_log, 2661, 1665))
first_initial = first_source / '01-collect/recovered-prd/feba85f08032.md'
first_final = Path(json.loads((first_source / 'changepoint-score/changepoints.json').read_text())['final_path'])
for source, name in [(first_initial, 'first-visible.md'), (first_final, 'last-delivered.md')]:
    shutil.copy2(source, root1 / '01-collect' / name)
assert 'prd-pending-review.md' in text(r1[994]) and 'prd-pending-review.md' in text(r1[1931])
child = first_log.with_suffix('') / 'subagents/agent-a9df46bc6299ee1fe.jsonl'
child_record = dict(records(child, 26))[26]
body = next(b['input']['content'] for b in child_record['message']['content'] if b.get('name') == 'Write')
assert hashlib.sha256(body.encode()).hexdigest() == sha(first_initial)
second_initial = prd2 / 'process/revision-20261103/numbering-fix/before.md'
second_final = prd2 / 'deliver/final.md'
body = next(b['input']['content'] for b in r2[2410]['message']['content'] if b.get('name') == 'Write')
assert body == second_initial.read_text()
assert 'final.md' in text(r2[2563]) and '其他基本正确' in text(r2[2570]) and '其他内容未变' in text(r2[2661])
a, b = second_initial.read_text().splitlines(), second_final.read_text().splitlines()
changes = [(i + 1, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]
assert len(a) == len(b) and [n for n, _, _ in changes] == [9, 11, 33]
for x, y in [(second_initial, root2 / '01-collect/first-visible.md'), (second_final, root2 / '01-collect/accepted-numbering-fix.md')]: shutil.copy2(x, y)
put(root2 / '01-collect/baseline-provenance.json', {'initial_write_line':2410,'first_user_delivery_line':2563,'user_recognition_line':2570,'last_delivery_line':2661,'initial_sha256':sha(second_initial),'final_sha256':sha(second_final),'changes':changes,'body_verbatim_equal':True,'warning':'旧events的first-delivery混入10月27日803行，不能作为本轮首交付依据；本次按真实Write和交付消息核定。'})
put(root1 / '01-collect/baseline-provenance.json', {'initial_write_source':str(child)+':26','first_user_delivery_line':994,'last_delivery_line':1931,'generation_end_line':1933,'excluded_tail':'1934—1937为交付后的自动收尾等待；1938为评估请求','initial_sha256':sha(first_initial),'final_sha256':sha(first_final),'final_is_explicitly_accepted':False,'warning':'最终比较对象是最后交付的待审核稿；没有取得明确内容接受消息，不把1938评估请求当作接受。'})
# Keep each genuine correction round and its individual issues separately.
issues = [
    (1001, '调用场景未讲清'),
    (1139, '必填配置却假设已开启未填写'), (1139, '据假异常新增整次查询失败'),
    (1271, '未核实的商户查询条件'), (1271, '自行扩写商品编号合并规则'),
    (1271, '全量、分页和全部入口等泛化承诺'), (1271, '六个人群包及数量边界验收'),
    (1271, '文案长度等既有校验被写成本期验收'), (1271, 'shop配置、开通和兑换流程越界验收')]
put(root1 / '02-clean/correction-issues.json', {'counting_rule':'一条真人消息算一轮；同轮问题点另列，问题点不是独立回合或计分事件。','correction_round_count':3,'issue_count':len(issues),'issues':[{'id':f'P{i:02d}','source_line':n,'title':s} for i,(n,s) in enumerate(issues,1)]})
put(root1 / '01-collect/human-audit.json', [{'source_line':n,'uuid':r1[n].get('uuid'),'timestamp':r1[n].get('timestamp'),'text':text(r1[n])} for n in [3,212,1001,1139,1271,1695]])
# Independent quantity and copy-length errors are not combined; same root-cause overlap remains disclosed.
p = root1 / 'process-judgements.json'
j = json.loads(p.read_text()); old = next(x for x in j['judgements'] if x['id']=='W5')
old['summary']='配置数量验收'; old['evidence']='首稿验收2擅加6包等本期数量边界；主会话1271行问“咋能配到6个”，要求仅验新增查询返回。'
idx = j['judgements'].index(old)
j['judgements'].insert(idx+1, {'id':'W5B','kind':'wrong_decision','timestamp':old['timestamp'],'summary':'文案长度验收','evidence':'首稿验收4把既有20/40位校验列成本期验收；主会话1271行问“文字长短为什么会变”，要求仅验新增返回。'})
put(p,j)
# Fresh response-ID dedup, only the main generation range; nested thinking is a subset of output.
def dedup(rs):
    raw=[]
    for n,o in rs.items():
        m=o.get('message',{}); u=m.get('usage')
        if o.get('type')=='assistant' and isinstance(u,dict):raw.append({'line':n,'response_id':m.get('id'),'usage':u})
    groups={}
    for r in raw:
        if r['response_id']:groups.setdefault(r['response_id'],[]).append(r)
    unique=[v[-1] for v in groups.values()]
    conflicts=[k for k,v in groups.items() if len({json.dumps(x['usage'],sort_keys=True) for x in v})>1]
    totals={k:sum(x['usage'].get(k,0) or 0 for x in unique) for k in ['input_tokens','cache_read_input_tokens','cache_creation_input_tokens','output_tokens']}
    return {'raw_usage_records':len(raw),'unique_responses':len(unique),'removed_duplicate_records':len(raw)-len(unique),'missing_response_ids':sum(not x['response_id'] for x in raw),'conflicting_response_groups':conflicts,'totals':totals,'rows':unique}
u=dedup(r1); assert not u['missing_response_ids'] and not u['conflicting_response_groups']
assert u['totals']==json.loads((first_source/'01-collect/usage-audit.json').read_text())['totals']
put(root1/'02-clean/usage-dedup.json',u)
for dst, period, log, bounds, initial, final in [(root1,'2026-10-28—29',first_log,[3,1933],root1/'01-collect/first-visible.md',root1/'01-collect/last-delivered.md'),(root2,'2026-11-03',second_log,[1665,2661],second_initial,second_final)]:
    put(dst/'01-collect/scope-recheck.json',{'period':period,'transcript':str(log),'lines':bounds,'initial':str(initial),'final':str(final),'primary_adoption_basis':'首次给用户的阅读稿 → 同周期最后交付/确认稿','excluded_other_cycles':['2026-10-12—15 PRD-2026-026','2026-10-27 PRD-2026-029','其他周期及当前评估执行']})
    put(dst/'01-collect/source-inventory.md',f'# 本次更正来源\n\n周期：{period}。主会话：`{log}`，行范围{bounds[0]}—{bounds[1]}。\n\n主初稿：`{initial}`。终稿：`{final}`。实际交付与消息哈希见baseline-provenance.json。\n\n复用同周期的知识/流程分析源账；当前评估执行不计入生成用量。不同周期不合并，旧文件不覆盖。\n')
    put(dst/'02-clean/scope-decisions.md',f'# 范围裁决\n\n仅纳入{period}生成。首条需求排除；自动摘要、skill注入、任务回传不是真人反馈。\n\n逐条真人分类由dialogue-buckets.json记录，按scan覆盖校验；问题点另列不冒充回合。\n')
    put(dst/'02-clean/cleaning-log.md','# 清洗记录\n\n剥离自动标签但保留长选区中的真人正文；回合逐条核对主日志。主用量按响应ID去重，不二次扣已去重真人消息，不把机器问号计作澄清。\n\n首次阅读稿与终稿用真实交付消息、工具保存和哈希绑定；不按文件名或错误历史first-delivery角色猜基线。\n')
# Internal v3 → final is a separate supporting ledger, never the primary adoption denominator.
internal=root2/'03-analyze/internal-evolution';internal.mkdir(exist_ok=True)
for n in ['adoption-units.json','adoption-judgements.json','adoption-summary.json','adoption-summary.md']:shutil.copy2(second_source/'03-analyze'/n,internal/n)
put(out/'source-map.json',{'first':str(first_source),'second':str(second_source),'protected_files':len(protected),'cloud_publish':False,'business_edits':False,'memory_edits':False})
print('Prepared source ledgers; first usage',u['raw_usage_records'],u['unique_responses'],'first correction rounds 3; separate issues',len(issues))
