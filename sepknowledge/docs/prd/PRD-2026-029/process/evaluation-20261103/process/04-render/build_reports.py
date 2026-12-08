from pathlib import Path
from collections import Counter
import json
import sys

root = Path(sys.argv[1])
mode = sys.argv[2]
adopt = json.loads((root / '03-analyze/adoption-summary.json').read_text())
usage = json.loads((root / '02-clean/usage-dedup.json').read_text())['totals']
cp = json.loads((root / 'changepoint-score/scored.json').read_text())
ps = json.loads((root / 'process-scored.json').read_text())
kb = (root / '03-analyze/kb-inventory.md').read_text().split('## 完整路径')[0].split('| 检索词', 1)[1]
kb = '| 检索词' + kb.strip('\n')
knowledge = {item['alias']: item for item in json.loads((root / '03-analyze/kb-inventory.json').read_text())}
kb_lines = []
for line in kb.splitlines():
    cells = line.split('|')
    if len(cells) == 9 and cells[3].strip() in knowledge:
        item = knowledge[cells[3].strip()]
        cells[4] = ' ' + item['locations'][0] + ' '
        cells[5] = ' ' + item['findings'][0] + ' '
        line = '|'.join(cells)
    kb_lines.append(line)
kb = '\n'.join(kb_lines)
rec = (root / '03-analyze/recommendations.md').read_text()
metrics = '''| 指标 | 数值 | 怎么读 / 取数边界 |
|---|---:|---|
| 耗时 | **活跃1.69小时（日历跨度1.69小时）** | 1工作块；30分钟间隔估算，非人工工时 |
| token 消耗 | **未缓存输入60,349 / 输出74,014** | 缓存读10,992,204、写680,631；仅主会话去重账 |
| 对话次数 | **3** | 初始请求及2条自动摘要已排除；总=1+0+2 |
| 纠错次数 | **1** | 用户仅纠章节编号；不含机器独审内部修复 |
| 澄清次数 | **0** | 没有真实AI问答；网络错误问号已剔除 |
| 其他对话次数 | **2** | 用户问进度、要求交付 |
| 文本终版/初版采纳率 | **10.3%（3/29）** | 排除3个非内容单元；含2标题和1范围句 |
| 语义采纳率 | **93.1%（27/29）** | 同分母；换说法但原义保留，非准确率 |
'''
summary = '''- **耗时与消耗：**活跃时长1.69小时，未缓存输入60,349、输出74,014 token；缓存另列，仅主会话可见用量。
- **互动与留存：**后续互动3次，纠错1、澄清0、其他2；文本留存10.3%，语义留存93.1%。
- **主要返工：**用户纠了1轮编号才对；业务异常影响范围由机器独审指出后才补定，另有新增返回归属补证。
- **待核与边界：**可读双版已交，当前稿独立复审及语言、结构检查未完成；不能据此判断实测省时或全流程通过。
'''
input_text = '''原始慧记和职责纠偏已说明“只补商品查询的人群信息”，以及包ID、类型、文案、原兑换继续复用；
本轮没有补充新的业务需求。独立开关、两种相反方向和五项配置定义由本地代码补证。
完整包返回、关闭残留不生效、配置异常局部化和返回功能规划归属由AI依据范围自决。
配置就绪、实际查询入口、空值和异常表达、更新时效仍需要真实联调事实，不能靠猜数值补齐。
当前仅核到本地release，归档会议不是线上最新状态；这类前置不等于本方要新增配置或页面功能。
'''
questions = '''**AI提问：**弹窗0、正文真实澄清0；三个自动错误文本里的问号不是产品问题。
没有证据支持本期必须问却遗漏的主观业务选择，不为凑记录编“漏问”。

**用户互动：**
- “结果如何了”：主动问进度，未增加字段或规则；独立复审此前中断。
- “给我最终的版本吧”：要求先给文件，按待评审交付，不当作批准全部细则。
- “段落序号有问题，其他基本正确”：唯一纠偏，仅修三个标题编号并同步Word；业务正文未变。
'''
flow = '''| 时间/阶段 | skill 调用+次序 | PM 关键输入 | 产出/偏差 |
|---|---|---|---|
| 提取准备 | 真调提取/知识加载；主流程查证 | 重生成请求 | 5个知识助手停止 |
| 提取审核 | 真调清单Reviewer；补同次调用绑定 | 无新规则 | 有效清单审查，不是新一轮 |
| 撰稿首轮 | 真调Writer v3→Reviewer | 无新规则 | 严重1、一般1；未通过 |
| 修复 | 真调架构定位→Writer v4 | 无新规则 | 补异常裁决及规划归属 |
| 复审 | 真调Reviewer | 无新规则 | 连接中断，无有效报告 |
| 阅读交付 | 说明已加载；主流程裁剪/Pandoc | 问进度、要文件 | 语言/结构2任务均失败 |
| 编号修正 | 主流程改编号、重导与预览 | 指出跳号 | 只三处编号变化，仍待评审 |

```text
请求 -> 提取查证 -> 清单独审
  -> Writer v3 -> 独审未通过
  -> 归属补证 -> Writer v4
  -> 复审中断 -> 用户问进度/要文件
  -> 主流程双版导出 -> 两类独审失败
  -> 用户纠编号 -> 双版同步
  -> 可读文件；生成链路未通过
```

工具入口账中Writer与Reviewer各2次、一般Agent 7次均显示启动成功，
但实际Writer有2份稿、Reviewer一份未通过一份中断；7个Agent没有有效报告。
docx入口1次失败，后读内置说明，正式导出用项目既有Pandoc。
三个流程说明确曾加载；提取主体及阅读裁剪由主流程按说明执行，不能将加载说成步骤全跑完。
真实调用顺序、各技能入口成功率、所有循环和恢复候选见流程明细；说明提前加载只是准备。
'''
hooks = '''- hook生效记录321条，主要是常规工具前后检查；结构化真拦截0，非阻断错误0，收尾检查2条。
- 本扫描范围未取得用户输入注入的结构化记录；不能据“有hook”认定模型选择或编号错误已拦住。
- 扫描未见可归属的具体记忆显式提及；不代表记忆未在背景影响。编号反馈已由既有生成记录确认存储。
- 正文/版本检查与保留来源边界有帮助，但未替代独审，也未在首个阅读稿阻止跳号。
'''
boundaries = '''- **实际提效幅度不可测：**没有同类人工生成的工时、token和返工基线；活跃时长不是纯人工耗时。
- **用量仅可见部分：**173份用量去重为84个响应，89份完全相同的重复记录删除；子助手自报未能与主账对齐，不再相加。
- **输入处理量：**11,733,184，含缓存；思考38,377已在输出中，不另加。供应商费用未估算。
- **采纳不是准确率：**内部来源稿v3到精简阅读稿，6342变3839字节；表格合并与去来源造成低逐字率。
  逐单元核对后27条原义保留，异常规则及其验收2条实质改变；没有用体量比限制留存率。
- **版本链：**原扫描7个版本混入旧稿；本轮draft仅v3/v4。fork内部写入不在主日志，另用调用、报告和事件快照补账，保留原告警。
- **读取清单：**生成稿与原独审报告实际附清单，扫描未识别；停止/失败助手没有完整可用自报。
- **检索词/文件内定位：**38个知识路径汇总自实读及自报；范围有留痕，但逐文件独立检索词多未记录，表中缺口如实保留。
  “人群”快速索引检索和公开商品能力检索有证据；701次文件提及不等于701次查询。39个显式动作中2次复读有阶段用途。
- **未补审：**本评估为AI初判，不补v4独立复审、不证明联调或伊藤回归；Word全文/表格已核，但全纸张分页未验证。
- **本次评估执行：**一辅助任务因带未授权模型参数已停止，无有效结果；随后由当前主流程按技能核验并跑脚本，非独立Reviewer。
- **不外发：**旧报告与PRD保留，未上报JoySpace、未修改业务知识库、项目规则或全局记忆。
'''

# 模板限制每物理行200字符；软折行不能拆开代码名称或行内代码。
def wrap(text):
    result = []
    for line in text.splitlines():
        if line.startswith('|'):
            assert len(line) <= 200, line
            result.append(line)
            continue
        while len(line) > 200:
            cut = 190
            if line[:cut].count('`') % 2:
                cut = line.rfind('`', 0, cut)
            while cut > 0 and line[cut - 1].isascii() and not line[cut - 1].isspace():
                cut -= 1
            assert cut > 0, line
            result.append(line[:cut])
            line = ('  ' if line.startswith('- ') else '') + line[cut:]
        result.append(line)
    return '\n'.join(result) + '\n'

if mode == 'process':
    report = '# 这次PRD是怎么做出来的 — 汪贝抵钱人群信息返回\n\n'
    report += '## 一句话总结\n\n' + summary
    report += '\n## 先讲人话\n\n文稿更聚焦，但流程不顺。只评本轮重生成和编号修正，不混旧版评估。\n'
    report += '\n## 一、提效事实：先看过程数据\n\n' + metrics
    report += '\n## 最初需求哪些说清了、哪些没有\n\n' + input_text
    report += '\n## 互动决策路径：我为什么问、该不该问、问完方案怎么变\n\n'
    report += '| 回合 | 桶 | 一句话 |\n|---|---|---|\n| 4 | 其他 | 用户主动问进度 |\n| 5 | 其他 | 用户要求先拿文件 |\n| 6 | 纠偏 | 仅章节编号问题 |\n\n' + questions
    report += '\n完整链路及四项自决留在互动分析台账；无真实AI问答，不伪造问答批次。\n'
    report += '\n## 提问后方案：问完之后我实际做成了什么\n\n'
    report += '本期没有AI澄清回答。用户交付请求落为待评审双版，编号反馈落为连续标题；\n业务默认由AI自决，异常和归属由内部独审发现后修复，不称用户追加需求。\n'
    report += '\n## 纠错/补充盘点（纠偏1轮）\n\n“编号有问题”：模板裁剪未重排号，不是输入缺失；\n只改1/3/4到1/2/3及小节2.1，两版全文一致，其他业务文字未改。\n'
    report += '\n## 这次实际怎么走的（生成流程）\n\n' + flow
    report += '\n## 查了哪些知识库\n\n知识确定职责与验证方向，真实字段和新增归属用代码补证；过期档案只导航。\n\n' + kb
    report += '\n完整路径、检索机制、采用边界与源码清单在知识明细，缺检索词没有回溯编造。\n'
    report += '\n## 耗时与消耗\n\n主会话用量先按响应去重。不能把每个内容块的累计用量相加，也不能将缓存当新增输入。\n阶段精确耗时和全部后台用量不可得，不编“省下多少”。\n'
    report += '\n## hooks 与 memory 效果\n\n' + hooks
    report += '\n## 这份报告没算进去的\n\n' + boundaries
    report += '\n## 下次怎么少走弯路\n\n' + rec
    report += f'\n## 提效参考：过程扣分\n\n参考扣分：{ps["total_deduction"]:g}，不是省时测量。明细见`process-score.md`；已映射异常修复不重复扣。\n'
    report += '\n## 数据来源\n\n**复算与证据**\n\n'
    report += '01-collect保存原始scan与范围，02-clean保存分桶和用量去重，03-analyze保存逐单元判定、根因及知识明细。\n'
    report += '本轮脚本：dialogue_check.py、adoption_rate.py、process_score.py、score.py，均实际执行。\n'
    report += '初终稿：draft/v3.md与deliver/final.md。生成终点2661，评估请求2668不计入。\n'
    (root / 'process-report.md').write_text(wrap(report))
    print('已生成过程报告')
else:
    assert mode == 'merge'
    assert (root / '04-render/process-gate.txt').read_text().startswith('EXIT=0')
    # 唯一允许的总账减法；不重新判断或重算源账。
    net = cp['independent_gross'] - ps['total_deduction']
    report = '# PRD-2026-029 生成质量评估\n\n> 只评2026-11-03重生成；先看客观指标，参考分不是实测省时。\n\n'
    report += '## 总评\n\n' + summary
    report += '\n## 一、提效事实\n\n### 过程指标\n\n' + metrics
    report += '\n内部首稿v3到精简阅读稿；留存率不是准确率。两条变化分别是异常范围及其验收，来源和表形正常裁剪。\n'
    report += '\n## 二、提效参考\n\n### 账本\n\n| 账目 | 分 | 为什么 |\n|---|---:|---|\n'
    nd = cp['net_detail']
    for label, value, why in [
        ('它一次就做对的', nd['earn'], '1个大功能后来修正，不赚一次做对份额'),
        ('你纠了才对的', -nd['rescue'], '本轮指机器独审修复，不是PM纠业务'),
        ('它多做你收拾的', -nd['defect'], '本评估范围未发现终版错/漏/多余'),
        ('过程失误', -ps['total_deduction'], '模型选择重复失误、故障和编号'),
        ('**净提效分**', net, '权重账本，实际提效幅度不可测')]:
        report += f'| {label} | {value:g} | {why} |\n'
    report += '\n判定均为AI初判。一个大功能后来修正，12条细规则中11条初稿已有、1条后补定；\nPM新补业务0，已判需人核项0，但实际入口、配置就绪、表达格式和时效仍待联调。\n'
    report += '只有一个大功能时，规则修复会影响整个功能的一次成型记账，分数对粒度敏感；\n负分不等于终版不可用，也不代表实际浪费了相应工时。\n'
    report += '\n**计分口径**（公式全文）\n\n```text\n净提效分 S = P − Z\n'
    report += 'P = 产物侧净分 = 做对赚 A − 救援费 R − 终版缺陷 D（真四舍五入取整，可为负）\n'
    report += 'A = once_right大改造点数 × (100 ÷ B)，B=全部大改造点数；漏/多余/需人核/PM后补占坑计0。\n'
    report += 'R = fixed_later大改造点数 × 10 + fixed_later细规则数 × 5。\n'
    report += 'D = 终版错/漏/多余按权重：big 30/40/10，rule 10/10/5，minor 5；missed且input_gap不计。\n'
    report += '细规则只付救援费不赚份额；演进未判全则P不可算，不用终版产物分替代。权重改后须重跑校准样本。\n'
    report += 'Z = 七类min(同类递增累计，单类封顶)，同类第N次扣per×N。\n'
    report += '不该问5/15；漏问10/30；判断错5/50；表述被纠3/9；啰嗦被纠3/9；结构不符5/15；环境故障2/6。\n'
    report += '带mapped_to项只记录不扣，同一根因两本账不双扣；必问加分只记录不折分。\n```\n'
    report += '\n### 逐条判定\n\n| 改造点 | 判定·怎么来的·把握 | 分 | 一句话依据 | 谁判的 |\n|---|---|---:|---|---|\n'
    proof = ['职责与字段一致', '活动商品关联已核', '开关独立已核', '格式有据，全量默认', '两仓枚举一致', '两方向不可混', '既有标题原样', '两文案独立', '完整条件一致', '关闭语义保留', '独审后补异常范围', '不失限底线保留', '限定增量范围']
    for row, why in zip(cp['rows'], proof):
        title = row['title']
        if row['parent']: title = '└ ' + title
        evo = '内部修正' if row['evolution'] == 'fixed_later' else '初稿已有'
        confidence = '大' if row['confidence'] == 'high' else '中'
        report += f'| {title} | 对·{evo}·把握{confidence} | {row["deduction"]:g} | {why} | AI初判 |\n'
    report += '\n逐条分列是脚本输出的终版缺陷扣分；修复费已在总账单列，不能把此列0读成没有返工。\n'
    report += '\n### 证据备查\n\n'
    for row in cp['rows']:
        report += f'- {row["id"]}（{row["title"]}）：{row["evidence"]}\n'
    report += '\n### 怎么走到终版的\n\n用户仅纠1轮编号；机器独审发现1条业务失败范围未定和1条归属缺口，v4定点补证修复。\n一个大功能不是初稿一次闭合，11条细规则初稿已有、1条异常影响裁决后来补定；\nPM没有后加业务需求。修复不等于当前稿复审通过。\n'
    report += '\n### 过程失误\n\n| 失误 | 扣分 | 说明 |\n|---|---:|---|\n'
    labels = {'wrong_decision': '执行判断错误', 'env_failure': '工具/环境故障', 'structure_wrong': '交付编号错误'}
    for kind, item in ps['per_kind'].items():
        report += f'| {labels[kind]} | {item["applied"]:g} | {item["count"]}次；同类递增及封顶后的实扣 |\n'
    report += '| 异常范围内部修复 | 0 | 已计内容修复账，过程不双扣 |\n'
    report += '\n七次未经允许的模型选择和新增归属接地不足归执行错误；模型不存在不再另算环境故障。\n工具/环境项含技能入口未知、复审断流、三次网络错误。每次原始记录单列，封顶后不能按单次原始价再相加。\n完整事件依据见过程评分明细。\n'
    report += '\n## 三、实际生成过程\n\n### 输入完整度\n\n' + input_text
    report += '\n### 我问了什么 / 你纠正了什么\n\n' + questions
    report += '\n### 流程还原\n\n' + flow
    report += '\n### 查了哪些知识库\n\n知识提供职责与审查导航，字段事实和新增归属用release补证；不把过期摘要当线上事实。\n\n' + kb
    report += '\n38个别名的完整路径、全部读取范围、来源与采用边界均在`03-analyze/kb-inventory.md`；上表展示首项实读/自报记录，不代替完整台账。\n\n### 知识文件完整路径（备查）\n\n'
    for item in json.loads((root / '03-analyze/kb-inventory.json').read_text()):
        report += f'- {item["alias"]}：`{item["path"]}`\n'
    report += '\n### hooks 与 memory\n\n' + hooks
    report += '\n### 这份报告没算进去的\n\n' + boundaries
    report += '\n## 四、优化建议\n\n' + rec
    (root / 'eval-report.md').write_text(wrap(report))
    (root / '04-render/merge-check.json').write_text(json.dumps({'source_product_net': cp['independent_gross'], 'source_process_deduction': ps['total_deduction'], 'net_efficiency_reference': net, 'all_human_reviewed': cp['all_human_reviewed'], 'business_big_count': cp['counts']['big_total'], 'rule_evolution_counts': dict(Counter(r['evolution'] for r in cp['rows'] if r['level'] == 'rule')), 'old_reports_reused': False}, ensure_ascii=False, indent=2) + '\n')
    print('已搬入两源分账；参考净分', net)
