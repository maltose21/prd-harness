"""Human-readable report rendering for raw scan signals."""

from .patterns import KB_SCOPE_NOTE


def format_success_rate(stats):
    """Return display text for a nullable success rate."""
    return f"{int(stats['success_rate'] * 100)}%" if stats['success_rate'] is not None else 'N/A'


def print_call_stats(title, stats):
    """Print per-skill/per-agent stats in a consistent format."""
    if not stats:
        return
    print(f"  {title}:")
    for name, item in stats.items():
        print(
            f"     {name}: 调用{item['calls']} 成功{item['ok']} 失败{item['fail']} "
            f"未配到结果{item['unknown']} → 成功率{format_success_rate(item)}")


def print_skill_sequence(summary):
    """Print timestamp-sorted Skill/Agent sequence and success rates."""
    skill_events = summary['skill_sequence']
    if not skill_events:
        return
    print(f"\n【skill/agent 执行序列 · 按实际顺序(判流程/成功率)】")
    print(f"  ⚠️ 这是'真 invoke'的序列;流程里手写执行(读 SKILL.md 不调 Skill 工具)的阶段不会出现在此")
    for event in skill_events:
        mark = '✅' if event['ok'] is True else ('❌' if event['ok'] is False else '·')
        error = f"  ← {event['error']}" if event.get('error') else ''
        print(f"     {mark} [{event['file']} L{event['line']}] {event['kind']}:{event['name']}{error}")
    print_call_stats('per-skill 成功率(只算 Skill、判到结果的)', summary['skill_stats'])
    print_call_stats('per-agent 成功率(子助手/Task/Agent)', summary['agent_stats'])
    print(f"  ⚠️ 失败(❌)常是名字写错/skill不存在等,失败后往往紧跟一次重试或改走手写——结合序列看返工")


def print_energy(summary):
    """Print time/token/subagent metric signals."""
    tc = summary.get('time_cost') or {}
    print(f"\n【耗时与消耗 · 有硬记录=准】")
    print(f"  时间跨度       : {summary['first_timestamp']}  →  {summary['last_timestamp']}")
    if tc.get('active_hours') is None or summary.get('message_time_availability') == 'unavailable':
        print(f"  ⚠️ 没有可用时间戳,活跃时长不可得")
    else:
        print(f"  日历跨度       : {tc['calendar_span_hours']} 小时"
              f"(含隔夜/等回话,**不是**耗时,别当工作时长报)")
        print(f"  活跃时长(估算) : {tc['active_hours']} 小时 "
              f"= {tc['active_blocks']} 个工作块(相邻间隔≤{tc['active_gap_minutes']}分钟算同一块)")
        print(f"  ⚠️ 报告第一行写活跃时长,日历跨度放括注——跨度当耗时会把提效说成拖延")
        if summary.get('message_time_availability') == 'partial':
            print('  ⚠️ 时间戳覆盖不全：上述仅为已观测片段估算，不是完整过程耗时')
    if summary.get('token_usage_availability') == 'unavailable':
        print('  token消耗       : 不可得（没有usage记录，零累计值不是实测0消耗）')
    else:
        if summary.get('token_usage_availability') == 'partial':
            print('  ⚠️ usage覆盖不全：以下仅为已观测小计，全流程消耗不可据此确定')
        fresh = summary.get('input_tokens_fresh', 0)
        cread = summary.get('input_tokens_cache_read', 0)
        ccreate = summary.get('input_tokens_cache_creation', 0)
        tot_in = summary['input_tokens_total']
        print(f"  未缓存输入 token : {fresh:,}  (usage.input_tokens,不代表新增业务内容)")
        print(f"  缓存读取 token   : {cread:,}  (缓存仍参与输入处理;费用按供应商口径)")
        print(f"  缓存写入 token   : {ccreate:,}")
        print(f"  输入处理量合计   : {tot_in:,}  (三类之和,不是费用,也不是全部新增输入)")
        if tot_in and cread:
            print(f"  缓存读取占比     : {100.0*cread/tot_in:.1f}%")
        print(f"  output token 累计: {summary['output_tokens_total']:,}")
        if summary.get('thinking_tokens_total'):
            print(f"  其中思考 token   : {summary['thinking_tokens_total']:,}")
    print(f"  Skill 工具调用 : {summary['skill_calls'] or '无(可能直接读SKILL.md手动执行)'}")
    print(f"  subagent 类型  : {summary['subagent_types'] or '无'}")
    print_skill_sequence(summary)
    if summary['subagent_metrics']:
        print(f"  subagent 回传指标({len(summary['subagent_metrics'])} 条,NaN=无token计量):")
        for metric in summary['subagent_metrics']:
            duration = int(metric['duration_ms']) // 1000 if metric['duration_ms'] else '?'
            print(f"     token={metric['tokens']}  耗时≈{duration}s")
    print(f"  ⚠️ 分步(每阶段)单独耗时/token:主流程无计量→拿不到,严禁编")


def print_human_interactions(summary):
    """Print human follow-up discussions and supplemental input events."""
    print(f"\n【互动原料 · 问题/回答/补充要分开看】")
    print(
        f"  AI问题候选: {summary.get('ai_question_event_count', 0)} 轮 / "
        f"{summary.get('ai_question_item_count', 0)} 个问题；其中弹窗 "
        f"{summary['askuserquestion_call_count']} 次，文字追问 "
        f"{summary.get('ai_text_question_event_count', 0)} 轮")
    print(f"  真人输入事件: {summary['human_input_event_count']} 条；其中用户追问/讨论 {summary['user_question_event_count']} 条，业务/规则/现状补充 {summary['user_supplement_event_count']} 条，方向/决策 {summary['user_direction_event_count']} 条")
    print("  ⚠️ AskUserQuestion=0 只代表 AI 没弹窗打断；文字追问仍要写'问了什么/为什么非问不可/用户怎么答'")
    for event in summary.get('ai_question_events', [])[:12]:
        source = '弹窗' if event.get('source') == 'AskUserQuestion' else '文字追问'
        kind = event.get('question_kind', 'raw_question')
        questions = '；'.join(event.get('questions', []))[:180]
        answer = ''
        if event.get('answer_line'):
            answer = f" → 候选回答[L{event['answer_line']}]: {event.get('answer_text', '')[:100]}"
        print(f"     [{event['file']} L{event['line']}] {source}/{kind}: {questions}{answer}")
    for event in summary['human_input_events'][:20]:
        tags = ','.join(event.get('categories', []))
        image_note = f" 图片{event['image_count']}张" if event.get('image_count') else ''
        print(f"     [{event['file']} L{event['line']}] {tags}{image_note}: {event['text'][:140]}")


def print_autonomy(summary):
    """Print AI self-decision list and no-confirmation (over-reach) candidates."""
    overview = summary.get('autonomy_overview')
    if not overview:
        return
    print(f"\n【AI 自决清单 · 过程事实,只列不判对错】")
    print(
        f"  决策断言 {overview['decision_count']} 条(像定口径/规则的 "
        f"{overview.get('content_scope_count', 0)} 条、像操作工具/驱动流程的 "
        f"{overview.get('tool_or_process_count', 0)} 条)")
    print(
        f"  其中'陈述时附近没提问/没真人确认'(越权代拍候选): "
        f"{overview['no_confirmation_count']} 条(原始上限,含同一决策多轮复述→模型层须先按语义并成不同决策再看)")
    print("  ⚠️ 这里只说'AI 自己拍了哪些板、拍时走没走确认';是否越权/拍得对不对,由人/模型层按决策性质判,脚本不判")
    decisions = summary.get('decision_statements', [])
    content_decisions = [
        item for item in decisions if item.get('decision_scope') != 'tool_or_process']
    print(f"  自决条目(定口径/规则类) top:")
    for item in content_decisions[:12]:
        mark = '未确认' if item.get('asked_nearby') is False else '附近有确认'
        print(f"     [{item['file']} L{item['line']}] {mark}/{item.get('trigger', '')}: {item['text'][:90]}")
    over_reach = overview.get('over_reach_candidates', [])
    if over_reach:
        print(f"  越权代拍候选(没走确认就落的口径,需模型层按'是否本该只有人能定'确认):")
        for item in over_reach[:10]:
            print(f"     [{item['file']} L{item['line']}] {item.get('trigger', '')}: {item['text'][:90]}")


def print_query_redundancy(summary):
    """Print retrieval verbosity signals (repeated files / repeated queries)."""
    redundancy = summary.get('query_redundancy')
    if not redundancy:
        return
    print(f"\n【查询冗余/过多 · 查得啰不啰嗦,不判查得对不对】")
    print(
        f"  文件命中总数 {redundancy['total_file_hits']} / 去重后 "
        f"{redundancy['distinct_files']} 个文件 → 冗余比 {redundancy['redundancy_ratio']}"
        f"(越高=同文件被反复提及越多)")
    print(
        f"  显式检索动作 {redundancy['explicit_query_count']} 次 / 去重 "
        f"{redundancy['distinct_query_count']} 种查询;重复查询 "
        f"{len(redundancy['repeated_queries'])} 种")
    print("  ⚠️ 命中含正文引用(提及下限),不全是真 Read;这里只反映检索量/重复度,不评查得对不对")
    if redundancy['repeated_files']:
        print(f"  被反复提及的文件 top(文件: 次数):")
        for item in redundancy['repeated_files'][:8]:
            print(f"     {item['count']:>3}  {item['path']}")
    if redundancy['repeated_queries']:
        print(f"  被重复触发的显式查询 top:")
        for item in redundancy['repeated_queries'][:6]:
            print(f"     x{item['count']} [{item['tool']}] {item['query'][:80]}")


def print_key_knowledge_steps(summary):
    """Print steps-to-first-hit and hit counts for explicitly retrieved knowledge."""
    steps = summary.get('key_knowledge_steps')
    if not steps:
        return
    print(f"\n【关键知识检索步数 · 绕了几步查到,检索效率的过程量】")
    print(f"  显式检索动作总数: {steps['total_explicit_retrieval_actions']}")
    print("  ⚠️ 步数=该文件在'显式检索动作序列'里第几个被命中;'哪条算关键知识'看被反复查/被决策引用,由模型层识别,脚本不判重要性")
    if steps['files_first_hit']:
        print(f"  各知识文件:第几步首次命中 / 被显式动作触碰次数 / 全程被提及次数(反复围绕程度):")
        for item in steps['files_first_hit'][:12]:
            mention = item.get('mention_count', item['hit_count'])
            print(
                f"     第{item['steps_to_first_hit']:>2}步首命中  显式{item['hit_count']}次  "
                f"提及{mention}次  {item['path']}")
    else:
        print("  无显式知识检索动作(可能都由 subagent 在独立上下文完成,主记录不留逐文件读取)")


def print_round_topics(summary):
    """Print per-round process skeleton (topic label filled by model layer)."""
    topics = summary.get('round_topics')
    if not topics:
        return
    print(f"\n【分轮主题 · 每轮聊了什么(骨架),主题标签由模型层填】")
    print(f"  按真人消息切分为 {topics['round_count']} 轮")
    print("  ⚠️ 脚本只给每轮的过程事实(谁开的头/本轮AI问了几次/调了哪些skill/几条决策/查了几次库/几条纠错);主题一句话由模型据本轮内容填")
    for item in topics.get('rounds', []):
        skills = ('、'.join(item['skill_agent_calls']) if item['skill_agent_calls'] else '无')
        print(
            f"     轮{item['round']} [{item.get('file', '')} L{item['start_line']}] "
            f"提问{item['ai_question_count']}·决策{item['decision_count']}·查库"
            f"{item['knowledge_lookup_count']}·纠错{item['correction_signal_count']}")
        print(f"        人开头: {item['human_opening'][:60]}")
        print(f"        本轮skill/agent: {skills}")


def print_contamination_warning(summary):
    """Print warning when the scanner sees process-analyzer self-contamination."""
    if not summary.get('contamination_markers'):
        return
    print(f"\n【⚠️ transcript 自污染风险】")
    if summary.get('line_filter', {}).get('exclude_contamination'):
        print("  已启用 `--exclude-contamination`:污染起点及后续内容未纳入过程计数。")
    elif summary.get('suggested_until_line_scope') == 'unsafe_multi_file_min':
        print("  发现 prd-process-analyzer 自己的复盘上下文进入 transcript；多文件扫描时不要把某个 `--until-line` 全局套到所有文件。建议重扫加 `--exclude-contamination`,或按下方每个文件的建议范围单独扫。")
    else:
        print(f"  发现 prd-process-analyzer 自己的复盘上下文进入同一 transcript；建议重扫时加 `--until-line {summary['suggested_until_line']}` 或 `--exclude-contamination`，否则知识库/纠错/流程计数会被复盘文本污染。")
    for marker in summary['contamination_markers'][:5]:
        print(f"     [{marker['file']} L{marker['line']}] {marker['type']} → 建议截到 L{marker['suggested_until_line']}")
    ranges = summary.get('suggested_scan_ranges') or []
    if ranges:
        print("  每文件安全扫描范围:")
        for item in ranges[:8]:
            print(f"     {item['file_basename']}: L{item['from_line']} → L{item['until_line']} (污染从 L{item['contamination_line']} 开始)")


def print_knowledge_signals(summary):
    """Print knowledge/code mention raw signals."""
    print(f"\n【知识库查询原料 · 逐条四列由模型聚合】")
    print(f"  ⚠️ 命中是'提及下限'(含正文引用,不全是真Read);模型据此聚合成'为解决什么问题而查→结果→采纳'")
    print(f"  知识库/模板文件命中 top(文件: 次数):")
    for path, count in list(summary['kb_files'].items())[:15]:
        print(f"     {count:>3}  {path}")
    print(f"  代码仓查询: {summary['code_repo_hits'] or '无'}")
    print(f"  能力图/代码摘要/前端档案: {summary['graph_hits'] or '无'}")
    if summary.get('knowledge_accesses'):
        print("  显式查找动作 top:")
        for access in summary['knowledge_accesses'][:8]:
            print(f"     [{access['file']} L{access['line']}] {access['tool']} / {access['mechanism']}: {access.get('query') or access.get('path')}")
    if summary.get('knowledge_mentions'):
        print("  路径命中证据 top:")
        for mention in summary['knowledge_mentions'][:8]:
            print(f"     [{mention['file']} L{mention['line']}] {mention['mechanism']}: {mention['path']}")


def print_hooks_and_memory(summary):
    """Print hook and memory raw signals."""
    print(f"\n【hooks 生效 · 硬信号=准】")
    if summary['hooks_fired']:
        for hook_name, count in list(summary['hooks_fired'].items())[:20]:
            print(f"     {count:>4}  {hook_name}")
        print(f"  真拦截次数(block/deny): {summary['hook_blocks']}(只按结构化 hook block/deny 事件计)")
        if summary['hook_permission_decisions']:
            print(f"  permission decision: {summary['hook_permission_decisions']}(allow=放行,deny=拒绝才算拦截)")
        print(f"  非阻断 hook 错误次数: {summary['hook_nonblocking_errors']}(不等于拦截,通常是环境/辅助脚本问题)")
    else:
        print("  无 hook 生效记录(可能该项目没配 hooks,或此 transcript 格式不带 hook_success/additional_context)")

    print(f"\n【memory 显式提及 · 下限,可能有静默生效未点名】")
    print("  ⚠️ 只扫 assistant/user 自然文本,不扫 tool_result/skill_listing/Edit diff/报告模板")
    print(f"  slug 白名单: {summary['memory_slug_allowlist_size']} 个(memory/*.md;为0时才用兜底正则)")
    print(f"  记忆文件被提及: {summary['memory_files'] or '无显式提及(MEMORY.md 可能未注入,也可能静默生效未点名)'}")
    if summary['memory_slugs']:
        print(f"  具体记忆 slug 被点名 top:")
        for slug, count in list(summary['memory_slugs'].items())[:12]:
            print(f"     {count:>3}  {slug}")


def data_availability_checks(summary):
    """Return data availability check tuples for report rendering."""
    return [
        ("提问(AskUserQuestion 工具调用)",
         summary['askuserquestion_call_count'] > 0 or summary['human_message_count'] > 0, "准"),
        ("真人输入候选(human_input_events)",
         summary['human_input_event_count'] > 0,
         "候选(须确认真人输入和任务范围)" if summary['human_input_event_count'] > 0 else "缺"),
        ("AI文字追问(ai_question_events)",
         summary.get('ai_question_event_count', 0) > 0,
         "候选(需语义剔除客套/收尾问题)" if summary.get('ai_question_event_count', 0) > 0 else "缺"),
        ("token/耗时(usage+timestamp)",
         summary['output_tokens_total'] > 0, "准" if summary['output_tokens_total'] > 0 else "缺"),
        ("skill/subagent 调用", bool(summary['skill_calls'] or summary['subagent_types']), "准"),
        ("hooks 生效记录(hook_success/additional_context)",
         bool(summary['hooks_fired']), "准" if summary['hooks_fired'] else "缺(此格式无hook痕迹)"),
        ("memory 显式提及(MEMORY.md+slug)",
         bool(summary['memory_files'] or summary['memory_slugs']),
         "下限(文本提及)" if (summary['memory_files'] or summary['memory_slugs']) else "缺(无显式提及≠未生效)"),
        ("subagent 自报读取清单(公共约定)",
         summary['read_manifest_seen'] > 0,
         "已落地" if summary['read_manifest_seen'] > 0 else "缺(subagent未自报→知识库文件只能还原+待确认)"),
        ("知识库文件命中(提及下限)",
         bool(summary['kb_files']),
         ("下限;" + KB_SCOPE_NOTE) if summary['kb_files'] else KB_SCOPE_NOTE),
    ]


def print_data_availability(summary):
    """Print data availability diagnostics."""
    print(f"\n【数据可得性体检 · 这项目/这次 transcript 能取到什么】")
    for name, ok, note in data_availability_checks(summary):
        mark = "✅" if ok else "❌"
        print(f"  {mark} {name}: {note}")
    print("  ⚠️ 标'缺'的项:报告里如实标'拿不到',并给用户'强化溯源'的优化 prompt(见 SKILL.md)")


def print_file_details(files):
    """Print per-file line-level details."""
    for result in files:
        fname = result['file'].split('/')[-1]
        print(f"\n{'-' * 64}")
        print(f"文件: {fname}  (共 {result['total_lines']} 行)")
        if result.get('from_line') != 1 or result.get('until_line') is not None:
            end = 'L' + str(result['until_line']) if result.get('until_line') else '文件末尾'
            print(f"扫描范围: L{result.get('from_line', 1)} → {end}")
        print(f"阶段命中: {result['phases_seen'] or '无'}")
        print(f"\n  AskUserQuestion 调用 {len(result['askuserquestion_calls'])} 次:")
        for index, call in enumerate(result['askuserquestion_calls'], 1):
            print(f"    #{index} [L{call['line']}] {call['sub_question_count']} 个子问题:")
            for question in call['sub_questions']:
                text = question['question'][:100] or '(空问题文本——疑似失败重试)'
                print(f"        · [{question['header']}] {text}")
        if result['correction_candidates']:
            print(f"\n  纠错候选 {len(result['correction_candidates'])} 条:")
            for candidate in result['correction_candidates']:
                print(f"    [L{candidate['line']}] {candidate['text'][:120]}")
        else:
            print("\n  纠错候选: 0 条")


def print_human_report(payload):
    """Render the human-readable raw signal report."""
    summary = payload['summary']
    files = payload['files']
    print("=" * 64)
    print("PRD 过程原始信号扫描(客观计数,归因由模型层做)")
    print("=" * 64)
    print(f"\n【汇总 · 跨 {len(files)} 个 transcript】")
    if summary['line_filter']['from_line'] != 1 or summary['line_filter']['until_line'] is not None:
        end = ('L' + str(summary['line_filter']['until_line'])
               if summary['line_filter']['until_line'] else '文件末尾')
        print(f"  扫描行范围                 : L{summary['line_filter']['from_line']} → {end}")
    if summary['line_filter'].get('exclude_contamination'):
        print("  自污染截断                 : 已按每个 transcript 的污染起点自动排除")
    print(f"  AskUserQuestion 真实调用次数 : {summary['askuserquestion_call_count']}")
    print(f"  ├─ 展开子问题总数           : {summary['askuserquestion_subquestion_count']}")
    print(f"  纠错候选(待模型判定真伪)   : {summary['correction_candidate_count']}")
    print(f"  真人文本消息               : {summary['human_message_count']}")
    dup = summary.get('duplicate_human_message_count', 0)
    selfref = summary.get('self_reference_message_count', 0)
    inj = summary.get('suspected_injected_doc_count', 0)
    if dup:
        print(f"    已去重的紧邻重复落盘     : {dup} 条(未计入原始真人数,不要再扣;真是用户连发时复核恢复)")
    if selfref:
        print(f"    ⚠️ 复盘触发语             : {selfref} 条——属评估任务本身,"
              f"报对话次数时**要减掉**,别算成被评估那次生成的互动")
    if inj:
        print(f"    ⚠️ 疑似注入的参考文档     : {inj} 条(长篇+markdown标题,role=user 但可能不是人说的)"
              f"——逐条看一眼:真是用户粘的材料就留,是系统注入就减掉")
    print("\n  ⚠️ 计数是原始信号,不是最终结论:")
    print("     - 同一问题的失败重试会被算作多次调用 → 模型需按语义去重")
    print("     - 跨任务的提问(非本次PRD)需模型剔除 → 只认服务本PRD的")
    print("     - 纠错候选仅正则命中 → 引用/对别的事的不算,模型定性")
    print_contamination_warning(summary)
    print_human_interactions(summary)
    print_round_topics(summary)
    print_autonomy(summary)
    print_energy(summary)
    print_knowledge_signals(summary)
    print_query_redundancy(summary)
    print_key_knowledge_steps(summary)
    print_hooks_and_memory(summary)
    print_data_availability(summary)
    print_file_details(files)
