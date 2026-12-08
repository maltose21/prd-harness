from pathlib import Path
from collections import Counter
import json, sys, ast, re

base, old_second_builder = map(Path, sys.argv[1:3])
mode = sys.argv[3]
load = lambda p: json.loads(p.read_text())
static = {n.targets[0].id: ast.literal_eval(n.value) for n in ast.parse(old_second_builder.read_text()).body if isinstance(n, ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and isinstance(n.value,ast.Constant) and isinstance(n.value.value,str)}

def wrap(text):
    result=[]
    for line in text.splitlines():
        if line.startswith('|'):
            assert len(line)<=200,line
            result.append(line);continue
        while len(line)>200:
            cut=190
            if line[:cut].count('`')%2:cut=line.rfind('`',0,cut)
            while cut>0 and line[cut-1].isascii() and not line[cut-1].isspace():cut-=1
            assert cut>0,line
            result.append(line[:cut]);line=('  ' if line.startswith('- ') else '')+line[cut:]
        result.append(line)
    return '\n'.join(result)+'\n'

formula='''**计分口径**（公式全文）

```text
净提效分 S = P − Z；仅当两源分可用且同根因没有重复扣分时计算。
P = 产物侧净分 = 做对赚 A − 救援费 R − 终版缺陷 D（真四舍五入取整，可为负）。
A = once_right大改造点数 × (100 ÷ B)，B为全部大改造点数；漏/多余/需人核/PM后补占坑计0。
R = fixed_later大改造点数 × 10 + fixed_later细规则数 × 5。
D = 终版错/漏/多余按权重：big 30/40/10，rule 10/10/5，minor 5；missed且input_gap不计。
细规则只付救援费不赚份额；演进未判全则P不可算，不用终版产物分替代。权重改后须重跑全部校准样本。
Z = 七类min(同类递增累计，单类封顶)，同类第N次扣per×N。
不该问5/15；漏问10/30；判断错5/50；表述被纠3/9；啰嗦被纠3/9；结构不符5/15；环境故障2/6。
带mapped_to项只记录不扣，目标须是真实fixed_later；同一根因两本账不双扣。必问加分只记录不折分。
第一份4项删除型根因重合，现有映射仅支持真实fixed_later，故不合算参考分；不虚造映射或改权重。
```
'''
for label in ['first','second']:
    r=base/label/'process'; first=label=='first'
    scope=load(r/'01-collect/scope-recheck.json'); d=load(r/'02-clean/dialogue-summary.json')
    a=load(r/'03-analyze/adoption-summary.json'); units=load(r/'03-analyze/adoption-units.json')
    judgements=load(r/'03-analyze/adoption-judgements.json')['judgements']
    count=units['unit_count']; exact=sum(x['verbatim'] for x in units['units']); meaning=exact+sum(x['semantic']=='kept' for x in judgements)
    assert abs(a['文本采纳率']-exact/count)<0.0001 and abs(a['语义采纳率']-meaning/count)<0.0001
    s=load(r/'01-collect/scan.json')['summary']; tc=s['time_cost']
    u=load(r/'02-clean/usage-dedup.json'); t=u['totals']
    fresh=t.get('input_tokens',t.get('input_tokens_fresh')); cr=t.get('cache_read_input_tokens',t.get('input_tokens_cache_read')); cw=t.get('cache_creation_input_tokens',t.get('input_tokens_cache_creation')); output=t.get('output_tokens',t.get('output_tokens_total'))
    assert all(isinstance(x,(int,float)) for x in [fresh,cr,cw,output])
    n,c,q,o=[d['counts'][k] for k in ['对话总次数','纠偏次数','澄清次数','其他对话次数']]; assert n==c+q+o
    metrics=f'''| 指标 | 数值 | 怎么读 / 取数边界 |
|---|---:|---|
| 耗时 | **活跃{tc['active_hours']:.2f}小时（日历跨度{tc['calendar_span_hours']:.2f}小时）** | {tc['active_blocks']}工作块；30分钟间隔估算，非人工工时 |
| token 消耗 | **未缓存输入{fresh:,} / 输出{output:,}** | 缓存读{cr:,}、写{cw:,}；主会话响应去重 |
| 对话次数 | **{n}** | 已排除首条需求及自动摘要；{n}={c}+{q}+{o} |
| 纠错次数 | **{c}** | 真人纠偏回合，不是同轮问题数或机器修订数 |
| 澄清次数 | **{q}** | {'补准确慧记引用，回应资料追问' if first else '无真实AI澄清问答；错误文本问号不算'} |
| 其他对话次数 | **{o}** | {'补研发评估与性能受限备选方式' if first else '问进度、要求拿最终文件'} |
| 文本终版/初版采纳率 | **{exact/count:.1%}（{exact}/{count}）** | 初次用户阅读稿为分母；剔除{units['excluded_non_content_count']}个非内容单元 |
| 语义采纳率 | **{meaning/count:.1%}（{meaning}/{count}）** | 同分母；逐字及原义保留，不是准确率 |
'''
    cp=load(r/'changepoint-score/scored.json'); ps=load(r/'process-scored.json')
    if first:
        f=load(r/'03-analyze/report-fragments.json')
        summary=f'''- **耗时与消耗：**活跃{tc['active_hours']:.2f}小时（日历跨度{tc['calendar_span_hours']:.2f}小时），未缓存输入{fresh:,}、输出{output:,} token；缓存另列。
- **互动与采纳：**5轮后续互动，纠偏3、澄清1、其他1；文本留存{exact/count:.1%}，语义留存{meaning/count:.1%}。
- **主要返工：**3轮纠偏涉及9个问题点：场景未讲清、已知必填却造异常、商户条件及越界验收等；不是只纠了一次。
- **待核与边界：**最后交付稿已收敛，但没有明确内容接受或完整独审通过证据；留存低不等于核心字段全错。
'''
        comparison='''本份对应2026-10-28—29全新生成，不是10月27日仅一轮职责反馈的记录；更早PRD-2026-026也不混算。
主比较是首次给用户的阅读稿到同周期最后交付稿；后者仍待审核，没有把评估请求当作确认。
初稿5336字节、60个有效单元，最后稿1337字节、23个单元，体量比38.3%；不是用体量比算采纳率。
主要删除假异常、无依据扩写和跨端验收；来源与审核细节移到过程文件。核心五字段保留不代表整条规格全部保留。
'''
        corrections='''**纠偏逐轮列明：**

| 真人反馈 | 纠偏主题 | 为什么算纠偏 |
|---|---|---|
| “得讲清楚调用场景” | 原有活动列表查询场景没接住 | 原材料已有，不是新增业务目标 |
| “会存在开启配置没填写吗？不是都必填吗？” | 假异常及整次查询失败 | 已知必填仍推演不成立场景 |
| “这些都不准……都是胡编乱造” | 商户条件、合并、全量和越界验收 | 把推演及旧功能写成本期规格 |

三条是真实不同的真人消息，分别计1轮。第二、三条直接否定逻辑与验收；第一条纠调用场景。
长反馈不是一个小问题：本次另列9个问题点，但不把它们报成9轮纠偏。

| 所属反馈 | 问题点 |
|---|---|
| 第1轮纠偏 | 调用场景未讲清 |
| 第2轮纠偏 | 必填配置却假设已开启未填写；据此新增整次查询失败 |
| 第3轮纠偏 | 未核商户条件；商品编号合并；全量、分页和全部入口承诺 |
| 第3轮纠偏 | 六包及数量边界验收；文案长度验收；shop配置、开通和兑换越界验收 |

**另外两轮不算纠偏：**补慧记引用是回应资料追问，计澄清1；补研发评估与性能备选要求，计其他1。
配置数量与文案长度两个独立问题已分开列入过程账；不再合成一个错误事件。问题点、根因、回合各自记账。
'''
        input_text=f['input']; questions=f['question']+'\n\n'+corrections
        flow=f['flow_table']+'\n\n'+f['flow_diagram']+'\n\n'+f['flow_note']
        kb=f['kb_table']; kb_note=f['kb_note']; hooks=f['hooks']; boundaries=f['boundaries']
        boundaries+='\n- 本份为10月28—29周期，旧10月27日的一轮反馈不属于本份；不把其他生成试验累加成纠偏。\n- 最后交付不等于接受稿；本次只核留存，没有补做原PRD独审。\n- 标准版本脚本只找到1个extract版本，不覆盖工作树阅读稿；首稿与最后稿另按真实交付恢复，不能把脚本0缺口说成版本链完整。\n'
        rec=f['recommendations']; paths=re.sub(r'</?(?:details|summary)[^>]*>','',f['kb_paths'])
        evolution='1个保留的大功能初稿就抓到核心；另1块假异常整块删除。7条细规则首稿已有、1条研发提供方式由用户后来补充，3条额外规格被删。\n用户纠偏3轮、涉及9个问题点；全稿不是一次写对。各项均为AI初判，不是已人核。\n'
        issue_note='同根因4项在两账重合，参考分降级为不可算；两份源账保留，没有把删除改成“后来改对”。'
    else:
        summary=f'''- **耗时与消耗：**活跃{tc['active_hours']:.2f}小时（日历跨度{tc['calendar_span_hours']:.2f}小时），未缓存输入{fresh:,}、输出{output:,} token；缓存另列。
- **互动与采纳：**后续互动3轮，纠偏1、澄清0、其他2；文本留存{exact/count:.1%}，语义留存{meaning/count:.1%}。
- **主要返工：**首次给用户的阅读稿只修三处标题编号，业务正文完全一致；内部稿的业务修复单独记，不混主采纳率。
- **待核与边界：**用户表示除编号外基本正确，但独立复审及语言、结构检查仍未完成；实际提效幅度不可测。
'''
        comparison='''本份对应2026-11-03重生成。主比较严格使用首次给用户的阅读稿到编号修正后的最终稿。
两稿均3839字节、39个有效内容单元；只有三个标题编号改变，全部业务正文逐字一致。
因此严格逐字留存是36/39，语义留存是39/39。不是有7.7%的业务内容被否定。
用户“除段落序号外其他基本正确”是内容认可，不是逐项人核或独立审核通过。

**内部成稿补充（不计入主采纳率）：**内部v3到阅读稿文本10.3%（3/29）、语义93.1%（27/29）。
这个补充反映写作裁剪和机器审查后的异常范围修复，不代表用户只采纳了10.3%。
'''
        input_text=static['input_text']; questions=static['questions']
        corrections='用户仅纠偏1轮，涉及三处编号：3→2、3.1→2.1、4→3。其他业务正文没有变化。\n'
        flow=static['flow']; hooks=static['hooks']; boundaries=static['boundaries']
        boundaries=boundaries.replace('- **采纳不是准确率：**内部来源稿v3到精简阅读稿，6342变3839字节；表格合并与去来源造成低逐字率。','- **内部演进不是主采纳率：**内部v3到阅读稿6342变3839字节，旧10.3%/93.1%只作补充。')
        boundaries+='\n- 主阅读稿留存已按首次交付到最终编号稿重算，排除2个排版单元；39个有效单元没有业务实质变化。\n- 历史events的first-delivery角色混入10月27日，已按真实保存和交付消息重核，不沿用错误角色。\n'
        rec=(r/'03-analyze/recommendations.md').read_text(); knowledge=load(r/'03-analyze/kb-inventory.json')
        raw=(r/'03-analyze/kb-inventory.md').read_text().split('## 完整路径')[0].split('| 检索词',1)[1];kb='| 检索词'+raw.strip('\n')
        by_alias={x['alias']:x for x in knowledge}; lines=[]
        for line in kb.splitlines():
            cells=line.split('|')
            if len(cells)==9 and cells[3].strip() in by_alias:
                item=by_alias[cells[3].strip()];cells[4]=' '+item['locations'][0]+' ';cells[5]=' '+item['findings'][0]+' ';line='|'.join(cells)
            lines.append(line)
        kb='\n'.join(lines);kb_note='38个知识路径来自实读及自报，未记录的检索词不补造；完整范围与机制见知识台账。'
        paths='\n'.join(f'- {x["alias"]}：`{x["path"]}`' for x in knowledge)
        evolution='1个大功能经内部修正；12条细规则中11条初稿已有、1条异常范围后来补定，用户没有新增业务要求。\n用户仅纠1轮编号；阅读稿业务内容全部保留，不代表内部生成零返工或当前独审通过。\n'
        issue_note='内部异常修复已计内容账，过程不重复扣；模型选择、工具故障和编号问题仍保留。'
    # Save analysis before rendering; the merge stage only copies these process conclusions.
    if mode=='process':
        for name,body in [('comparison-note.md',comparison),('interaction-analysis-recheck.md',questions),('evolution-note.md',evolution),('recommendations.md',rec)]: (r/'03-analyze'/name).write_text(wrap(body))
        (r/'03-analyze/analysis-log.md').write_text(wrap('# 八项指标更正对账\n\n'+metrics+'\n'+comparison+'\n用量去重、真人回合覆盖和采纳聚合均实际执行；语义逐条复核，分母不手删。\n'))
        report='# 这次PRD是怎么做出来的 — 汪贝抵钱人群信息返回\n\n## 一句话总结\n\n'+summary+'\n## 先讲人话\n\n只比较同周期首次阅读稿与最终稿，逐条核真人纠偏；内部工作稿另外记账。\n'
        report+='\n## 一、提效事实：先看过程数据\n\n'+metrics+'\n'+comparison
        report+='\n## 最初需求哪些说清了、哪些没有\n\n'+input_text
        report+='\n## 互动决策路径：我为什么问、该不该问、问完方案怎么变\n\n'+questions
        report+='\n## 提问后方案：问完之后我实际做成了什么\n\n'+evolution
        report+='\n## 纠错/补充盘点\n\n'+corrections
        report+='\n## 这次实际怎么走的（生成流程）\n\n'+flow
        report+='\n## 查了哪些知识库\n\n'+kb_note+'\n\n'+kb
        report+='\n## 耗时与消耗\n\n仅主会话可见用量，先按响应去重。缓存仍有处理量，思考是输出子集；子助手未对齐部分不另加。\n无人工工时与费用基线，不编节省比例。\n'
        report+='\n## hooks 与 memory 效果\n\n'+hooks
        report+='\n## 这份报告没算进去的\n\n'+boundaries
        report+='\n## 下次怎么少走弯路\n\n'+rec
        report+=f'\n## 提效参考：过程扣分\n\n参考扣分：{ps["total_deduction"]:g}，不是实测省时。明细见`process-score.md`。{issue_note}\n'
        report+='\n## 数据来源\n\n原始范围、交付哈希、逐条真人消息、分桶和语义判定均在四阶段目录。\n本次dialogue_check、adoption_rate、rework_trace、score和process_score均已实际执行。\n'
        (r/'process-report.md').write_text(wrap(report));print(label,'process report built');continue
    assert mode=='merge' and (r/'04-render/process-gate.txt').read_text().startswith('EXIT=0')
    report=f'# {load(r/"changepoint-score/changepoints.json")["prd_id"]} 生成质量评估\n\n> {scope["period"]}生成；主采纳率只比较用户首次阅读稿和同周期最终稿。\n\n## 总评\n\n'+summary
    report+='\n## 一、提效事实\n\n### 过程指标\n\n'+metrics+'\n'+comparison
    nd=cp['net_detail'];net=None if first else cp['independent_gross']-ps['total_deduction']
    rows=[('它一次就做对的',nd['earn'],'核心能力的实际内部演进'),('你纠了才对的',-nd['rescue'],'内部修正或真人修正，据源账区分'),('它多做你收拾的',-nd['defect'],'被删多余规格及终版缺陷'),('过程失误','未去重（原账59）' if first else -ps['total_deduction'],issue_note),('**净提效分**','**不可算**' if first else f'**{net:g}**','同根因不双扣；无人工基线，实际提效幅度不可测')]
    report+='\n## 二、提效参考\n\n### 账本\n\n| 账目 | 分 | 为什么 |\n|---|---:|---|\n'
    for name,val,why in rows:report+=f'| {name} | {val:g} | {why} |\n' if isinstance(val,(int,float)) else f'| {name} | {val} | {why} |\n'
    report+='\n全部内容判定为AI初判，不是用户逐项人核；参考分不是准确率或工时改善。\n'+evolution+'\n'+formula
    report+='\n### 逐条判定\n\n| 改造点 | 判定·怎么来的·把握 | 分 | 一句话依据 | 谁判的 |\n|---|---|---:|---|---|\n'
    for row in cp['rows']:
        title=('└ ' if row['parent'] else '')+row['title']; evo={'once_right':'初稿已有','fixed_later':'内部修正','pm_added':'你后来补的'}.get(row['evolution'],'删去' if row['status']=='redundant' else '待核')
        verdict={'correct':'对','redundant':'多余','wrong':'错','missed':'漏','needs_human':'待核'}[row['status']]
        report+=f'| {title} | {verdict}·{evo}·把握{"大" if row["confidence"]=="high" else "中"} | {row["deduction"]:g} | 需求、初终稿与来源逐项核对 | AI初判 |\n'
    report+='\n该列是源账的终版缺陷扣分；修复费及一次做对贡献另在账本列出，不能把单行0读成零返工。\n\n### 证据备查\n\n'
    for row in cp['rows']:report+=f'- {row["id"]}（{row["title"]}）：{row["evidence"]}\n'
    report+='\n### 怎么走到终版的\n\n'+evolution
    report+='\n### 过程失误\n\n| 失误 | 扣分 | 说明 |\n|---|---:|---|\n'
    names={'wrong_decision':'判断错误','env_failure':'工具/环境故障','structure_wrong':'交付编号错误','ai_expression_corrected':'调用场景表述被纠'}
    for kind,item in ps['per_kind'].items():report+=f'| {names.get(kind,kind)} | {item["applied"]:g} | {item["count"]}项；递增计价并封顶，不是纠偏回合数 |\n'
    report+='\n'+issue_note+'\n'
    report+='\n## 三、实际生成过程\n\n### 输入完整度\n\n'+input_text+'\n### 我问了什么 / 你纠正了什么\n\n'+questions
    report+='\n### 流程还原\n\n'+flow+'\n### 查了哪些知识库\n\n'+kb_note+'\n\n'+kb+'\n\n### 知识文件完整路径（备查）\n\n'+paths
    report+='\n### hooks 与 memory\n\n'+hooks+'\n### 这份报告没算进去的\n\n'+boundaries+'\n## 四、优化建议\n\n'+rec
    (r/'eval-report.md').write_text(wrap(report))
    (r/'04-render/merge-check.json').write_text(json.dumps({'source_product_net':cp['independent_gross'],'source_process_deduction':ps['total_deduction'],'net_efficiency_reference':net,'reason':issue_note,'all_human_reviewed':cp['all_human_reviewed'],'primary_adoption':'first-user-visible-to-final','correction_rounds':c},ensure_ascii=False,indent=2)+'\n')
    print(label,'merged report built; reference',net)
