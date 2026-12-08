from pathlib import Path
import json
import re
import sys

prd, out = map(Path, sys.argv[1:3])
scan = json.loads((out / '01-collect/scan.json').read_text())['summary']
usage = json.loads((out / '02-clean/usage-dedup.json').read_text())
adoption = json.loads((out / '03-analyze/adoption-summary.json').read_text())

def save(name, text):
    (out / name).write_text(text.strip() + '\n')

save('01-collect/source-inventory.md', '''# 本轮采集范围

- 需求：PRD-2026-029，2026-11-03按优化后流程重生成。
- 原需求根：''' + str(prd) + '''。
- 主会话：/Users/cuizhaoming1/.claude/projects/-Users-cuizhaoming1-Desktop/d45da294-4dd1-4db3-bf77-f3a8e0de633d.jsonl。
- 范围：1665—2661；终点为编号修正版交付消息，评估请求2668及后续不纳入。
- 初稿：draft/v3.md；终稿：deliver/final.md；均已实际读取并核哈希。
- 材料：extract/original-input.md、已归档慧记及附件。没有重新远程拉取。
- 未使用新的collector真人确认清单，自行核认实际文件、调用及scope.json；不伪称人核。
- 单主会话扫描，fork执行仅通过返回、报告与自报清单交叉还原；未另取得后台完整token明细。
- 旧10月27日评估只查格式，不复用数字、不覆盖文件。
''')
save('01-collect/artifact-inventory.md', '''# 产物识别与用途

| 文件 | 本轮用途 | 边界 |
|---|---|---|
| extract/v2.md | 本轮更新的需求清单 | 不是PRD初稿 |
| draft/v3.md | 本轮首份完整Writer稿 | 6342字节；初稿比较基准 |
| draft/v4.md | 两项独审问题的修复稿 | 6872字节；不覆盖v3 |
| deliver/final.md | 编号修正后的阅读稿 | 3839字节；最终比较基准 |
| deliver/final.docx | 当前Word | 13030字节；编号修正双版一致 |
| numbering-fix/before.md、before.docx | 编号修改前快照 | 只对照格式纠偏 |
| review-report-v3.md | 独立业务审查原报告 | 严重1、一般1，未通过 |
| review-report-v4.md | 执行失败留痕 | 不是有效业务复审 |
| deliver/validation-report.md | 主流程交付检查 | 不替代独立审查 |
| process/events.jsonl、snapshots | 本地事件与历史快照 | 旧首次交付不得重设 |
| 旧v1/v2及旧评估 | 历史背景 | 不计本轮稿数/采纳/耗时 |

哈希及存在性见artifact-hashes.json。其两项根规则探测的相对路径层级用错，探测未命中不表示规则缺失；正确根为需求目录向上三级，AGENTS.md已直接读取，正确根规则保护哈希另见protected-baseline.json。

process/knowledge-reads.md和process/revision-20261103/knowledge-load.md当前不存在，不用扫描里的文本提及假装文件已落地。知识明细由本轮主调用及Writer/Reviewer实际自报还原，写入新评估的kb-inventory.md。
''')
save('01-collect/raw-scan-notes.md', '''# 原始扫描与限制

- 当前过程分析技能1.6.0自检168项通过；不是数据语义正确证明。
- 扫描：scan_transcript.py --from-line 1665 --until-line 2661 <主JSONL> --json。
- Python -I运行入口时须明确加入可信技能scripts目录，以runpy执行，未修改技能代码。
- 原始回合6、活跃时长1.69小时、日历跨度1.69小时、1工作块、795条带时戳消息。
- 原始文本问号事件3，均为网络错误URL，不是产品问题。
- 原始输入处理量24391633、输出199734存在同响应重复累计，不能直接报成消耗。
- 清洗173条usage为84个唯一响应，删除89份完全相同的重复usage，无冲突和缺ID。
- 原始rework_trace全需求目录扫7个版本，包含旧稿；不得写成此次4份draft。
- 外层工具成功率不能代表内部任务有效或审核通过；见flow-analysis.md。
- 原始scan.json、rework-trace.json原样保留，不为了准入修改扫描真值。
''')
save('02-clean/cleaning-log.md', '''# 清洗动作

1. 原回合1是本期初始请求，回合2/3是平台自动续接摘要，全部进excluded；不计真人后续互动。
2. 原回合4/5/6逐条归其他/其他/纠偏；dialogue_check覆盖6回合且退出0。总3=纠偏1+澄清0+其他2。
3. 三个网络错误问号事件排除，AI弹窗0、正文真实澄清0；不把用户问进度当回答。
4. Tool loaded、技能正文、重试提醒、后台通知不属于真人业务输入或审批。
5. usage按message.id去重，组内字段完全一致，只取最后一份；缓存写平铺与嵌套不重复；思考包含输出。
6. 主会话可见后台自报3份，响应归属不明，不与主usage相加；没有声称完整全链路token。
7. rework_trace旧v1/v2剔本轮计数，fork内部Write在主日志不可见不能直接叫暗账；真实Skill、events、快照补账，原告警保留。
8. Writer/Reviewer自报读取清单虽存在，扫描器read_manifest_seen=0；记录为解析未识别，不声称后台没查知识。
9. 当前评估启动辅助Agent携带未授权模型后即停止，无有效结果；不采用、不计入已冻结PRD生成扫描。
''')
save('02-clean/cleaned-signals.md', '''# 可引用的清洗事实

- 后续互动3，纠偏1，澄清0，其他2；初始需求不计。
- 真实AI澄清问题0、交互弹窗0；进度询问与交付请求由用户主动发起。
- 活跃时长1.69小时，日历跨度1.69小时，1块；这是30分钟间隔规则估算，不是精确人工工时。
- 未缓存输入60349；缓存读取10992204；缓存写入680631；输入处理量合计11733184。
- 输出74014，内含可见思考38377；不重复相加，不估计费用。
- 初版29个有效单元，排除3个非内容单元；终版39个有效单元。
- 文本留存3/29=10.3%；语义留存27/29=93.1%；两处实质变化是异常规则及其验收镜像。
- 本轮draft完整稿2份（v3/v4），实际draft审核尝试2次；一个未通过，一个中断，无当前稿独审通过。
- 七个一般Agent入口都返回启动成功，但5个停止、2个模型错误，实际有效报告0。
- 321条hook生效记录，结构化真拦截0，非阻断错误0；Stop2，未取得本范围UserPromptSubmit结构化记录。
- 不宣称独审通过、用户逐项接受、产研通过、业务实现或实测省时。
''')
save('02-clean/scope-decisions.md', '''# 纳入与排除

纳入：本期重生成、内部v3独审与v4修复、用户催进度/要求交付、编号纠偏、当前双版交付。
排除：旧10月27日v1/v2生成及旧评估、当前评估请求后的消息和工具、平台自动载荷、旧design的已撤销范围。

版本用途：v3是带逐项来源的内部稿，final是给人读的去来源短稿；不能用低逐字率说成准确率低。6342→3839字节是体量变化，不是留存率上限。逐单元已核，27条保留原义，2条失败范围及对应验收实质改变；没有判定业务规则被错误删掉。

rework_trace两类原告警逐一处置：extract v1/v2混入旧版本且本轮更新v2，不冒充PRD两份初稿；draft v1/v2是旧，v3/v4有实际fork调用、返回和本地事件快照，主日志不见子上下文Write不等于无留痕。保留告警与fork用量/逐文件动作不完整的边界。
''')
save('03-analyze/analysis-log.md', '''# 八项指标对账

| 顺序 | 指标 | 来源与口径 | 数值 |
|---|---|---|---|
| 1 | 耗时 | scan.summary.time_cost.active_hours，30分钟间隔估算 | 1.69小时；跨度1.69小时；1块 |
| 2 | token | usage-dedup.json，message.id去重；平铺缓存总数 | 新输入60349/缓存读10992204/缓存写680631/输出74014 |
| 3 | 对话 | dialogue_check已覆盖全部原回合 | 3 |
| 4 | 纠偏 | correction互斥桶 | 1 |
| 5 | 澄清 | clarification互斥桶 | 0 |
| 6 | 其他 | other互斥桶 | 2 |
| 7 | 文本初终稿留存 | adoption-summary v2，units-2026-10-24 | 3/29，10.3%；排除3 |
| 8 | 语义留存 | 同分母，逐字加意思保留 | 27/29，93.1% |

脚本只数信号，语义已逐条核；两个changed有difference并再读初终原文确认。三条逐字命中含两个标题和一句范围否定，不夸成大量正文逐字采用。

对话总数3=1+0+2。首次请求与两条自动摘要已经在分桶排除，不二次扣减。主usage去重值替代原始重复累计，raw scan不改。后台自报tokens与主usage不能证明互斥，不另累计。

没有人工生成同类PRD的工时/token基线；实际提效幅度不可测。过程噪声和产物账由各自技能脚本计算，不能给主流程手填分。
''')
save('03-analyze/interaction-analysis.md', '''# 互动与自决分析

| 回合 | 分类 | 原话 | 作用 | 证据 |
|---|---|---|---|---|
| 4 | 其他 | 结果如何了 | 用户主动询问进度，未补业务规则 | 主会话2351 |
| 5 | 其他 | 给我最终的版本吧 | 要求先交可读文件，不批准审查通过 | 主会话2364 |
| 6 | 纠偏 | 很好，除了段落序号有问题，其他基本正确 | 只修三个标题编号并同步Word | 主会话2570；numbering-fix/verification.json |

## AI问题与价值

弹窗0，正文真实产品问题0；原始3个问号都是网络错误。没有实际问答批次，不伪造九列提問链。未找到本期必须由PM当场主观裁定却没问导致业务返工的证据；因此必问、风险提问、多余提问及漏问均无已证事件，不靠0弹窗证明过程完美。

## 三次互动的完整链路

- 进度：输入已有职责和材料→已取得v3/v4→复审网络中断→恢复不依赖新业务回答→AI未提问→用户主动问进度→解释未通过/未复审状态→随后用户要文件。等待存在，不将整个跨度断言为可避免人工作业。
- 交付：职责与稿已给→v3审查和v4修复有留痕→当前独审缺有效结果→按用户要求先出待评审文件、不能代其批准→用户主动要求最终版→产出MD/Word→交付独立语言和结构检查失败，如实记录。
- 编号：连续阅读结构无需业务输入→初始阅读稿留模板1/3/4→不是知识或主观选择缺失→AI应自己校号→用户指出序号问题→仅三个标题改1/2/3及2.1→逐字检查、双版对齐和预览证实，不修改其他正文。

## 自决清单（只记录过程，不判业务对错）

1. 全部已配置包返回，不按外部5包预算裁剪。
2. 独立开关决定启停，关闭残留旧包不生效。
3. 新增配置异常局部化，原查询自身失败保持。
4. 本期新增返回规划归jd-sep soa及共享消费契约。

四项在v4.reasoning D1—D4留有依据、默认与可撤回边界，拍时未再问PM。依据性质可支持内部自决，不是只有PM主观意图才能决定的新运营策略，未判越权业务代拍；对错由内容侧核验。未经批准选模型属于执行越界，另列根因和过程账，不能用产品自决授权覆盖。

## 方案变化

用户本期没有新补字段或业务规则；六项返回及原检查复用来自已有材料与职责。内部Reviewer提出异常结果和归属两项修复，v4吸收；编号反馈只改变标题。总体基本正确不等于每条细则人核。
''')
save('03-analyze/root-cause-table.md', '''# 根因与差异

| 事实 | 根因 | 不是哪些原因 | 修复/边界 | 证据 |
|---|---|---|---|---|
| 用户1轮纠章节跳号 | 模型处理/格式检查失效 | 非输入缺失、非知识缺失 | 仅三编号改变，双版一致 | 2570；verification.json |
| 五次加载、两次交付显式选未授权模型 | 模型执行问题，重复违反约束 | 不能全归环境失败 | 七次独立错误单列；无有效报告 | invocation-metadata.json |
| v3异常范围交研发 | 模型未遵守已有自决职责 | 非PM反复或新业务补充 | v4定点修复，映射内容账避免双扣 | v3 F01；CP1-R10 |
| v3新增返回归属未定位 | 接地不足，混配置来源与新增归属 | 不是仓库完全无知识 | 双仓release补证，规划与线上分开 | v3 F02；architecture-evidence-v4.md |
| v4复审中断、三次网络错误 | 其他：工具/环境故障 | 不是业务方案错误 | 不冒充通过，按用户要求交待评审稿 | review-report-v4.md；2309/2320/2327 |
| 正常去来源和表格合并 | 阅读用途变化 | 不算错误删除或啰嗦纠偏 | 27/29原义保留，2条实质修复 | adoption-judgements.json |
| 原扫描token重复及摘要/问号误命中 | 统计清洗不足 | 不能把原始值当总成本/真人问题 | 同响应去重、覆盖分桶 | usage-dedup、dialogue-summary |
| 知识状态汇总与明细冲突 | 知识库新鲜度/维护缺口 | 不证明本期某字段错误 | 只导航，实时代码补证 | v3/v4读取清单 |

用户纠偏只有编号1轮；机器独审内部修复不是PM纠偏。没有证据表明用户先定业务结论又推翻，不归产品反复。
''')

sequence = ['# 真实执行明细\n\n按原始时间顺序，工具入口成功和有效产出分别列。\n', '| 时点 | 形态 | 名称 | 入口 | 证据 |', '|---|---|---|---|---|']
for e in scan['skill_sequence']:
    sequence.append(f"| {e['timestamp'][11:19]} UTC | {e['kind']} | {e['name']} | {'成功' if e['ok'] else '失败'} | 主会话{e['line']} |")
sequence += ['\n## 入口统计与有效结果\n', '| 名称 | 次数 | 入口成功/失败 | 入口成功率 | 实际有效结果 |', '|---|---:|---|---|---|']
for name, x in scan['skill_stats'].items():
    effective = '仅说明加载，阶段动作须看落盘'
    if name == 'sep-prd-writer': effective = '2份完整稿；不是审核通过'
    if name == 'sep-prd-reviewer': effective = '1份业务审查未通过，1次中断；有效当前通过0'
    if name == 'sep-extract-reviewer': effective = '1份业务审查；同次调用绑定后有效通过'
    if name == 'docx': effective = '入口未知；后读说明，以Pandoc导出'
    sequence.append(f"| {name} | {x['calls']} | {x['ok']}/{x['fail']} | {x['success_rate'] * 100:g}% | {effective} |")
sequence.append('| general-purpose Agent | 7 | 7/0 | 100% | 5停止、2模型错误，有效报告0 |')
sequence.append('''
## 循环与实际落点

- 三个原始repeated_tool候选逐一解释：一般Agent七次不是七份知识/审查成果；Writer两次为首稿和定点修复；Reviewer两次为v3未通过和v4执行中断。
- docx失败后紧邻的Agent属于并行知识加载，并非Word复审；后实际读内置文档，最终用既有Pandoc能力。临时依赖安装未用于正式导出，不扩大成项目依赖修改。
- 提取/撰稿/交付的pipeline确有Skill调用，但加载说明不等于各步骤已执行。extract主体和final裁剪是主流程按说明写；Writer/Reviewer确为fork执行。
- 交付说明提前加载是准备，不算已跳过提取审查后交付。提取Reviewer同次调用ID绑定补充不是新业务审查。
- 新增归属在v3审查后才补证，导致v4修复。阅读版没有本方UI，design/prototype跳过为正确范围分支，不算漏阶段。
- 用户仅编号纠偏1轮，内部业务修复1轮；两者不能合报“被PM纠2轮”。
- 真实draft尝试2次，无有效当前稿复审；交付语言/结构两任务均失败。主流程静态/预览不替代独审。
- completion-check.json completed=false，保持待评审；不修改原报告元数据洗成通过。

## 阶段链

重生成请求
  -> 提取说明加载 + 主流程资料/代码查证
  -> 五个知识加载助手停止
  -> 清单独立审查 + 同次绑定
  -> Writer v3 -> Reviewer未通过
  -> 双仓归属补证 -> Writer v4
  -> Reviewer连接中断 + 网络错误
  -> 用户问进度 / 要文件
  -> 主流程裁剪 + Pandoc -> 两独立检查失败
  -> 用户纠编号 -> 双版同步及预览
  -> 待评审文件交付；生成链路未通过

## 查询与读取边界

原始701次文件提及、343个路径、重复度0.51仅是文本量，不是执行了701次检索，也混有原材料和PRD路径。显式查询39、独立37；两条重复Read分别为聚焦契约和纠偏记录，发生于撰稿准备与交付裁剪，职责/版本转换有用途，不能自动判白查。可减少重复倾倒，但没有可分离的浪费token基线。

关键检索链：Writer记载L0“人群”只命中错误码及权限合并节点，未得完整六字段契约，回退模块小档和release；架构补证发生在v3审查之后。first_hit的序位是显式动作序号，不是获得真答案的步数，不拿其自动值证明有效知识命中。

扫描器未识别自报清单，不代表没自报；v3/v4 reasoning及v3 Reviewer附逐文件范围。七个停止/失败的Agent没有可用完整清单。主知识台账路径缺文件，建议补同版本可复用记录，而非重建全库。
''')
save('03-analyze/flow-analysis.md', '\n'.join(sequence))

# 从已读的实际自报清单和主Read动作汇总；缺检索词必须保留缺口。
kb = {}
for name in ['draft/v3.reasoning.md', 'draft/v4.reasoning.md', 'draft/review-report-v3.md']:
    for n, line in enumerate((prd / name).read_text().splitlines(), 1):
        if not line.startswith('|'): continue
        m = re.search(r'(/Users/[^|`]+?\.(?:md|yaml))', line)
        if not m: continue
        path = m[1].strip()
        if not any(z in path for z in ['/knowledge/', '/templates/', '/_meta/kb-status.md']): continue
        cells = [c.strip() for c in line.split('|')[1:-1]]
        a = kb.setdefault(path, {'path': path, 'locations': [], 'findings': [], 'sources': []})
        a['locations'].append(cells[1])
        a['findings'].append(cells[2] if len(cells) > 2 else '本轮自报读取；影响未逐项说明')
        a['sources'].append(f'{name}:{n}')
for e in scan['knowledge_accesses']:
    if e['tool'] != 'Read': continue
    path = e['query']
    if '/knowledge/' not in path: continue
    a = kb.setdefault(path, {'path': path, 'locations': [], 'findings': [], 'sources': []})
    a['sources'].append(f"主会话{e['line']}直接Read")
    if not a['locations']: a['locations'].append('全文件通读（主流程请求；未分节）')
    if not a['findings']: a['findings'].append('风险与不变范围参考；非新增功能')

rows = ['| 检索词 | 入口/机制 | 命中文件 | 文件内定位 | 查到什么 | 影响 | 缺口 |', '|---|---|---|---|---|---|---|']
for i, a in enumerate(kb.values(), 1):
    a['alias'] = f'知识{i:02d}'
    loc = a['locations'][0].split('；')[0].replace('全文', '全文通读')
    loc = loc[:18]
    finding = a['findings'][0].split('，')[0][:15]
    # 这些是自报主题词，不冒充真实检索命令。
    rows.append(f"| 未留痕 | 实读/自报 | {a['alias']} | {loc} | {finding} | 边界/取证 | 检索词缺 |")
    a['query'] = '未留痕（主题词存在，但未逐文件记录独立检索命令）'
(out / '03-analyze/kb-inventory.json').write_text(json.dumps(list(kb.values()), ensure_ascii=False, indent=2) + '\n')
text = '# 知识读取明细\n\n知识提供职责、类型和验证导航；六字段与新返回归属最终依赖release补证。正常独立复审的复读不算冗余。\n\n'
text += '\n'.join(rows) + '\n\n## 完整路径、来源与范围\n'
for a in kb.values():
    text += f"\n### {a['alias']}\n\n文件：`{a['path']}`\n\n"
    text += '\n'.join('- ' + x for x in dict.fromkeys(a['sources'])) + '\n\n'
    text += '已记范围：' + '；'.join(dict.fromkeys(a['locations'])) + '\n\n'
    text += '查到/采用边界：' + '；'.join(dict.fromkeys(a['findings'])) + '\n'
text += '''
## 显式关键检索（不冒充全部明细）

- v3读取清单明确L0检索词“人群”，仅命中P-1062和user-permission，完整六字段契约零命中；前者本轮未展开，后者只导航，回退模块和release。
- 主会话2192、2196用ActivityWare/activityWare及商品查询相关模式查公开能力清单，随后2210核读新仓真实声明。查配置源不能代替新增归属。
- 逐文件检索词多数未留独立命令；上表所有缺口行如实写未留痕，自报的主题词不冒充精确grep。

## 真实代码读取

生成时逐文件范围和用途见v3.reasoning C1—C7、v4.reasoning A4-01/A4-02及v3 Reviewer S1—S20。既有字段/保存/原资格检查只证明现状来源，新返回行为是规划。本次评分直接补核的10个文件见01-collect/content-code-inventory.json。

- ExchangeRestrictionDTO.java：五项配置来源；两仓类型/方向枚举：人群/预留及相反方向。
- ActivityWareFlagBitEnum.java、ActivityWareDto.java：独立启用位与配置扩展。
- ActivityWareExtInfoCheckUtil.java：原保存完整性、逗号及原10/20/40规格；不当新增保存需求。
- QueryActivityWareByActivityIdHandler.java：逐活动商品转换、原列表与总数；不证明商超实际入口。
- 新仓ActivityWareQueryApi.java：有真实方法但签名为订单列表，不能称空接口或已具完整目录。
- 更新/缓存/伊藤及原检查的生成证据只用于兼容和联调边界，未全量回归。

## 健康度

完整六字段消费查询契约未命中、知识汇总与明细状态冲突、主knowledge-reads台账文件缺失。本轮不补写知识库，只建议在授权的知识治理任务中核状态，并让查询阶段就记录已读范围与真实检索词。
'''
save('03-analyze/kb-inventory.md', text)
save('03-analyze/evidence-map.md', '''# 结论可回溯映射

| 结论 | 主要证据 | 可复算产物 |
|---|---|---|
| 互动3/纠偏1/澄清0/其他2 | 主会话2351、2364、2570 | dialogue-buckets、dialogue-summary |
| 活跃1.69小时 | 原始时戳、30分钟间隔 | scan.summary.time_cost |
| 主token去重 | 173份usage、84响应、0冲突 | usage-records、usage-dedup |
| 文本10.3%、语义93.1% | v3与final全文，逐条判定 | adoption-units、judgements、summary |
| 内部异常修复 | v3独审F01，v4 R03/AC4 | CP1-R10；score.py |
| 编号唯一变化 | 用户原话、修改前双版 | numbering-fix/verification.json |
| 当前独审未通过 | v3/v4报告、交付验证失败 | completion-check.json |
| 七次未授权模型选择 | 原始Agent输入逐调用 | invocation-metadata、process-judgements |
| 知识查询 | 主Read、Writer/Reviewer自报 | kb-inventory.json/md |
| 无实测提效结论 | 未取得人工对照基线 | analysis-log.md边界 |

过程判定来源为interaction、root-cause与flow分析；同根因异常修复已映射CP1-R10，不在过程账重复扣。内容初判与过程判定分别由对应技能脚本计算，合并只搬数字。
''')
print('阶段1—3记录已写入；知识路径', len(kb), '项；adoption schema', adoption.get('schema'))
