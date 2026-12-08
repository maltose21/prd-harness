from pathlib import Path
from html.parser import HTMLParser
import json, sys, hashlib, re, subprocess

base, skills = map(Path, sys.argv[1:3])
load=lambda p:json.loads(p.read_text())
norm=lambda s:re.sub(r'\s+','',s).replace('`','').replace('**','').replace('\\|','|')
class Page(HTMLParser):
    def __init__(self):
        super().__init__();self.skip=0;self.text=[];self.ids=set();self.anchors=[];self.remote=[];self.folds=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag in ['style','script']:self.skip+=1
        if 'id' in a:self.ids.add(a['id'])
        if tag=='a' and a.get('href','').startswith('#'):self.anchors.append(a['href'][1:])
        if tag in ['script','img','link','iframe']:
            u=a.get('src',a.get('href',''))
            if u.startswith(('http:','https:','//')):self.remote.append(u)
        if tag=='details':self.folds+=1
    def handle_endtag(self,tag):
        if tag in ['style','script']:self.skip-=1
    def handle_data(self,data):
        if not self.skip:self.text.append(data)
results={}
for name,expected in [('first',(5,3,1,1,60,2,16)),('second',(3,1,0,2,39,36,39))]:
    r=base/name/'process';d=load(r/'02-clean/dialogue-summary.json')['counts'];a=load(r/'03-analyze/adoption-summary.json');u=load(r/'03-analyze/adoption-units.json');j=load(r/'03-analyze/adoption-judgements.json')['judgements']
    count=u['unit_count'];exact=sum(x['verbatim'] for x in u['units']);meaning=exact+sum(x['semantic']=='kept' for x in j)
    actual=tuple(d[k] for k in ['对话总次数','纠偏次数','澄清次数','其他对话次数'])+(count,exact,meaning)
    assert actual==expected,(name,actual)
    assert abs(a['文本采纳率']-exact/count)<0.0001 and abs(a['语义采纳率']-meaning/count)<0.0001
    assert a['schema'].endswith('/v2') and a['rule_version']=='units-2026-10-24'
    buckets=load(r/'02-clean/dialogue-buckets.json');scan=load(r/'01-collect/scan.json')['summary']
    assert {x['round'] for x in buckets['rounds']+buckets['excluded']}=={x['round'] for x in scan['round_topics']['rounds']}
    cp=load(r/'changepoint-score/scored.json');ps=load(r/'process-scored.json');merge=load(r/'04-render/merge-check.json')
    assert merge['source_product_net']==cp['independent_gross'] and merge['source_process_deduction']==ps['total_deduction']
    if name=='first':
        assert cp['independent_gross']==25 and ps['total_deduction']==59 and merge['net_efficiency_reference'] is None
        assert load(r/'02-clean/correction-issues.json')['issue_count']==9
        assert load(r/'01-collect/baseline-provenance.json')['final_is_explicitly_accepted'] is False
        expected_kb=45
    else:
        assert cp['independent_gross']==-15 and ps['total_deduction']==61 and merge['net_efficiency_reference']==-76
        p=load(r/'01-collect/baseline-provenance.json');assert p['body_verbatim_equal'] and [x[0] for x in p['changes']]==[9,11,33]
        expected_kb=38
    pages={}
    for doc in ['process-report','eval-report']:
        md=(r/(doc+'.md')).read_text();html=(r/(doc+'.html')).read_text();page=Page();page.feed(html);body=norm(''.join(page.text))
        assert not page.remote and not set(page.anchors)-page.ids
        assert max(map(len,md.splitlines()))<=200
        assert '合理对话' not in md
        assert norm(f'{exact/count:.1%}（{exact}/{count}）') in body
        assert norm(f'{meaning/count:.1%}（{meaning}/{count}）') in body
        assert norm(f"活跃{scan['time_cost']['active_hours']:.2f}小时") in body
        assert sum(len(line.split('|'))==9 and not line.startswith(('|---','| 检索词')) for line in md.splitlines())==expected_kb
        if doc=='eval-report':
            assert page.folds>=2
            for row in cp['rows']:
                assert norm(row['title']) in body,row['title']
                assert norm(row['evidence']) in body,row['id']
            assert all(norm(h) in body for h in ['一、提效事实','二、提效参考','三、实际生成过程','四、优化建议'])
            assert '100/100' not in md and '75/100' not in md
        assert '@media print' in html and 'overflow' in html
        pages[doc]={'bytes':len(html.encode()),'anchors_valid':True,'remote_resources':False,'folds':page.folds,'max_md_line_chars':max(map(len,md.splitlines()))}
    for cmd in [['prd-process-analyzer/scripts/dialogue_check.py',str(r/'02-clean/dialogue-buckets.json'),'--scan-json',str(r/'01-collect/scan.json')],['prd-eval/scripts/check_process_report.py',str(r.parent)]]:
        x=subprocess.run(['python3','-I',str(skills/cmd[0]),*cmd[1:]],capture_output=True,text=True);print(name,x.stdout.strip());assert x.returncode==0,x.stderr
    result={'interaction_counts':actual[:4],'adoption_counts':actual[4:],'kb_rows':expected_kb,'net_reference':merge['net_efficiency_reference'],'pages':pages,'gate_and_dialogue_exit':0}
    (r/'04-render/static-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');results[name]=result
protected=load(base/'protected-baseline.json')
assert all(Path(p).exists() and hashlib.sha256(Path(p).read_bytes()).hexdigest()==h for p,h in protected.items())
results['protected_files_unchanged']=len(protected)
(base/'verification-summary.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('PASS: both reports, exact baselines, all human rounds, semantic judgements, source accounting and',len(protected),'protected files')
