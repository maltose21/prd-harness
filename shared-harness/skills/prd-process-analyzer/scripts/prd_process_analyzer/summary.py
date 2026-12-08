"""Aggregation logic for scanned transcript results."""

from datetime import datetime, timezone

# 活跃时长的间隔阈值:相邻两条消息间隔超过这个数,视为人离开了,不计入工作时长。
# 为什么要有这个指标:日历跨度(首末时间差)不是耗时。026 真样本 L1-753 的跨度是
# 90.9 小时(3.8 天),而按 30 分钟阈值聚合的活跃时长只有 2.3 小时——差 40 倍。
# 把跨度当"耗时"写进报告第一行,等于告诉读者"这篇 PRD 花了 4 天",与事实相反。
ACTIVE_GAP_MINUTES = 30


def _parse_ts(value):
    try:
        parsed = datetime.fromisoformat(str(value).replace('Z', '+00:00'))
        # 无时区的旧日志按 UTC 处理,避免与带时区时间相减崩溃。
        return parsed.replace(tzinfo=timezone.utc) if parsed.tzinfo is None else parsed.astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None


def build_time_cost(results, gap_minutes=ACTIVE_GAP_MINUTES):
    """日历跨度 + 基于消息间隔的活跃时长估算。

    活跃时长 = 把相邻间隔 ≤ gap_minutes 的消息连成工作块,累加各块首末时长。
    不是精确人工工时或严格下限:短暂离开/等待可能计入,离线工作可能漏记。
    单条消息的块时长为0;乱序时间戳先排序,负间隔不累计。
    """
    stamps = [t for result in results for t in result.get('timestamps', []) if t]
    parsed = sorted(p for p in (_parse_ts(t) for t in stamps) if p)
    if not parsed:
        return {
            'calendar_span_hours': None, 'active_hours': None,
            'active_blocks': 0, 'active_gap_minutes': gap_minutes,
            'message_count': 0,
        }
    limit = gap_minutes * 60
    active_seconds, blocks = 0.0, 1
    for prev, cur in zip(parsed, parsed[1:]):
        gap = (cur - prev).total_seconds()
        if 0 <= gap <= limit:
            active_seconds += gap
        elif gap > limit:
            blocks += 1
    return {
        'calendar_span_hours': round((parsed[-1] - parsed[0]).total_seconds() / 3600, 2),
        'active_hours': round(active_seconds / 3600, 2),
        'active_blocks': blocks,
        'active_gap_minutes': gap_minutes,
        'message_count': len(parsed),
    }



def merge_counts(results, key):
    """Merge file-level counter dictionaries by count desc then key asc."""
    merged = {}
    for result in results:
        for item, count in result.get(key, {}).items():
            merged[item] = merged.get(item, 0) + count
    return dict(sorted(merged.items(), key=lambda item: (-item[1], item[0])))


def dedupe_subagent_metrics(results):
    """Dedupe repeated subagent metric callbacks by (tokens,duration_ms)."""
    seen = set()
    metrics = []
    for result in results:
        for metric in result.get('subagent_metrics', []):
            key = (metric.get('tokens'), metric.get('duration_ms'))
            if key in seen:
                continue
            seen.add(key)
            metrics.append(metric)
    return metrics


def event_sort_key(event):
    """Sort cross-transcript skill/agent events by timestamp with stable fallbacks."""
    parsed = _parse_ts(event.get('timestamp'))
    return (parsed is None, parsed or datetime.max.replace(tzinfo=timezone.utc),
            event.get('_file_order', 0), event.get('line', 0))


def build_skill_sequence(results):
    """Build global timestamp-sorted Skill/Agent sequence with file identifiers."""
    events = []
    for file_order, result in enumerate(results):
        file_basename = result['file'].split('/')[-1]
        for event in result.get('skill_events', []):
            events.append({
                **event,
                'file': result['file'],
                'file_basename': file_basename,
                '_file_order': file_order,
            })
    return [
        {key: value for key, value in event.items() if key != '_file_order'}
        for event in sorted(events, key=event_sort_key)
    ]


def build_call_stats(events, kind):
    """Calculate calls/ok/fail/unknown/success_rate for Skill or Agent events."""
    stats = {}
    for event in events:
        if event['kind'] != kind:
            continue
        item = stats.setdefault(
            event['name'], {'calls': 0, 'ok': 0, 'fail': 0, 'unknown': 0})
        item['calls'] += 1
        if event['ok'] is True:
            item['ok'] += 1
        elif event['ok'] is False:
            item['fail'] += 1
        else:
            item['unknown'] += 1
    for item in stats.values():
        judged = item['ok'] + item['fail']
        item['success_rate'] = round(item['ok'] / judged, 2) if judged else None
    return dict(sorted(stats.items(), key=lambda pair: (-pair[1]['calls'], pair[0])))


def infer_stage_from_name(name):
    """Infer pipeline stage from a skill/tool name."""
    lowered = (name or '').lower()
    if 'extract' in lowered:
        return 'extract'
    if 'design' in lowered or 'solution' in lowered:
        return 'design'
    if 'draft' in lowered or 'writer' in lowered or 'reviewer' in lowered:
        return 'draft'
    if 'prototype' in lowered:
        return 'prototype'
    if 'deliver' in lowered:
        return 'deliver'
    return None


def build_flow_analysis(skill_sequence):
    """Build stage-level flow summary and loop/retry candidates."""
    steps = []
    stage_summaries = []
    stage_by_name = {}
    current_stage = None
    calls_by_name = {}

    for index, event in enumerate(skill_sequence, 1):
        inferred_stage = infer_stage_from_name(event.get('name'))
        if event.get('kind') == 'Skill' and inferred_stage:
            current_stage = inferred_stage
        stage = inferred_stage or current_stage or 'unknown'
        step = {**event, 'step': index, 'stage': stage}
        steps.append(step)

        summary = stage_by_name.get(stage)
        if summary is None:
            summary = {
                'stage': stage,
                'events': 0,
                'skills': [],
                'agents': [],
                'ok': 0,
                'fail': 0,
                'unknown': 0,
            }
            stage_by_name[stage] = summary
            stage_summaries.append(summary)
        summary['events'] += 1
        bucket = 'skills' if event.get('kind') == 'Skill' else 'agents'
        if event.get('name') not in summary[bucket]:
            summary[bucket].append(event.get('name'))
        if event.get('ok') is True:
            summary['ok'] += 1
        elif event.get('ok') is False:
            summary['fail'] += 1
        else:
            summary['unknown'] += 1
        calls_by_name[event.get('name')] = calls_by_name.get(event.get('name'), 0) + 1

    loop_candidates = []
    for name, count in sorted(calls_by_name.items(), key=lambda pair: (-pair[1], pair[0] or '')):
        if count > 1:
            loop_candidates.append({
                'type': 'repeated_tool',
                'name': name,
                'count': count,
                'reason': '同一 skill/agent 多次出现,需判断是正常多轮、拆小任务还是返工 loop',
            })
    for index, step in enumerate(steps[:-1]):
        if step.get('ok') is False:
            next_step = steps[index + 1]
            loop_candidates.append({
                'type': 'failure_recovery',
                'name': step.get('name'),
                'line': step.get('line'),
                'next_name': next_step.get('name'),
                'next_line': next_step.get('line'),
                'reason': '失败后紧跟后续调用/改道,报告必须说明是否为重试或绕行',
            })

    return {
        'steps': steps,
        'stage_summaries': stage_summaries,
        'loop_candidates': loop_candidates,
        'all_tools': sorted({event.get('name') for event in skill_sequence if event.get('name')}),
    }


def merge_human_input_events(results):
    """Merge human input events across files with stable timestamp ordering."""
    events = []
    for file_order, result in enumerate(results):
        file_basename = result['file'].split('/')[-1]
        for event in result.get('human_input_events', []):
            events.append({
                **event,
                'file': result['file'],
                'file_basename': file_basename,
                '_file_order': file_order,
            })
    sorted_events = sorted(events, key=event_sort_key)
    initial_seen = False
    normalized = []
    for event in sorted_events:
        clean_event = {key: value for key, value in event.items() if key != '_file_order'}
        categories = list(clean_event.get('categories', []))
        if 'initial_request' in categories:
            if initial_seen:
                categories = [category for category in categories if category != 'initial_request']
                if not categories:
                    categories = ['other_human_input']
            else:
                initial_seen = True
        clean_event['categories'] = categories
        normalized.append(clean_event)
    return normalized


def merge_ai_question_events(results):
    """Merge AI question candidates across files with stable timestamp ordering."""
    events = []
    for file_order, result in enumerate(results):
        file_basename = result['file'].split('/')[-1]
        for event in result.get('ai_question_events', []):
            events.append({
                **event,
                'file': result['file'],
                'file_basename': file_basename,
                '_file_order': file_order,
            })
    return [
        {key: value for key, value in event.items() if key != '_file_order'}
        for event in sorted(events, key=event_sort_key)
    ]


def merge_knowledge_records(results, key):
    """Merge knowledge evidence records across files with file identifiers."""
    records = []
    for file_order, result in enumerate(results):
        file_basename = result['file'].split('/')[-1]
        for record in result.get(key, []):
            records.append({
                **record,
                'file': result['file'],
                'file_basename': file_basename,
                '_file_order': file_order,
            })
    return [
        {item_key: value for item_key, value in record.items() if item_key != '_file_order'}
        for record in sorted(records, key=event_sort_key)
    ]


def merge_contamination_markers(results):
    """Merge transcript self-contamination markers across files."""
    markers = merge_knowledge_records(results, 'contamination_markers')
    suggested = [marker['suggested_until_line'] for marker in markers if marker.get('suggested_until_line')]
    return markers, (min(suggested) if suggested else None)


def build_suggested_scan_ranges(results):
    """Return per-transcript contamination cutoffs; line numbers are file-local."""
    ranges = []
    for result in results:
        markers = sorted(
            result.get('contamination_markers', []),
            key=lambda marker: marker.get('line', 0))
        if not markers:
            continue
        marker = markers[0]
        file_basename = result['file'].split('/')[-1]
        ranges.append({
            'file': result['file'],
            'file_basename': file_basename,
            'from_line': result.get('from_line', 1),
            'until_line': marker.get('suggested_until_line'),
            'contamination_line': marker.get('line'),
            'type': marker.get('type'),
            'note': 'line numbers are local to this transcript; do not apply this cutoff to other files',
        })
    return ranges


def merge_decision_statements(results):
    """Merge AI self-decision statement candidates with stable ordering."""
    records = []
    for file_order, result in enumerate(results):
        file_basename = result['file'].split('/')[-1]
        for record in result.get('decision_statements', []):
            records.append({
                **record,
                'file': result['file'],
                'file_basename': file_basename,
                '_file_order': file_order,
            })
    return [
        {key: value for key, value in record.items() if key != '_file_order'}
        for record in sorted(records, key=event_sort_key)
    ]


def annotate_decision_confirmation(decisions, ai_question_events, human_events,
                                   window_lines=8):
    """Flag whether each decision statement had a nearby confirmation channel.

    Pure process signal: for each AI decision statement, look for an AI question
    or a human input within ±window_lines (same transcript). `asked_nearby=True`
    means the decision sits next to a confirmation exchange; `False` means the AI
    stated it with no adjacent question/human turn — a candidate for "settled
    without confirmation". This never judges whether the decision is correct; the
    model layer decides which no-confirmation decisions were the human's to make.
    """
    def anchors(events):
        by_file = {}
        for event in events:
            by_file.setdefault(event.get('file'), []).append(event.get('line', 0))
        return by_file

    def confirmation_human_anchors(events):
        # The initial request precedes every decision and confirms none of them;
        # exclude any turn tagged as the opening ask so "AI decided right after
        # being handed the brief" reads as no-confirmation, not confirmed.
        by_file = {}
        for event in events:
            if 'initial_request' in event.get('categories', []):
                continue
            by_file.setdefault(event.get('file'), []).append(event.get('line', 0))
        return by_file

    question_anchors = anchors(ai_question_events)
    human_anchors = confirmation_human_anchors(human_events)
    annotated = []
    for decision in decisions:
        file_key = decision.get('file')
        line = decision.get('line', 0)
        near_question = any(
            abs(anchor - line) <= window_lines
            for anchor in question_anchors.get(file_key, []))
        near_human = any(
            abs(anchor - line) <= window_lines
            for anchor in human_anchors.get(file_key, []))
        annotated.append({
            **decision,
            'asked_nearby': bool(near_question or near_human),
            'near_ai_question': near_question,
            'near_human_turn': near_human,
        })
    return annotated


def build_autonomy_overview(decisions):
    """Summarise the self-decision list and the no-confirmation subset (over-reach candidates).

    Counts only. The no-confirmation subset is where the AI stated a decision with
    no adjacent question or human turn — a process signal, NOT a verdict. Which of
    these were "only a human could decide" is left to the model layer to judge from
    the decision's nature; this function never touches decision correctness.
    """
    content_decisions = [
        decision for decision in decisions
        if decision.get('decision_scope') != 'tool_or_process']
    no_confirmation = [
        decision for decision in content_decisions if decision.get('asked_nearby') is False]
    return {
        'decision_count': len(decisions),
        'content_scope_count': len(content_decisions),
        'tool_or_process_count': len(decisions) - len(content_decisions),
        'no_confirmation_count': len(no_confirmation),
        'confirmed_nearby_count': len(content_decisions) - len(no_confirmation),
        'over_reach_candidates': no_confirmation,
        'note': (
            'decision_count=全部决策断言(原始信号,同一决策多轮复述会各记一条,是上限);'
            'content_scope=像在定PRD口径/规则的那些,tool_or_process=像在操作工具/驱动流程的那些'
            '(仅按句子形态粗分,不判对错)。over_reach_candidates 是"content_scope 里陈述时'
            '附近没提问/真人确认"的过程信号——模型层须先按语义把同一决策的多次复述并成一条,'
            '再看剩下几个不同的自决;是否越权/对错由模型按决策性质判,脚本不判、不硬去重'),
    }


def build_query_redundancy(results, kb_files, knowledge_accesses):
    """Report retrieval verbosity: repeated files and repeated explicit queries.

    Pure process/volume signal — says nothing about whether a query was right or
    the retrieved content correct. Only surfaces "how noisy was the searching".
    """
    repeated_files = [
        {'path': path, 'count': count}
        for path, count in kb_files.items() if count > 1]
    query_counts = {}
    for access in knowledge_accesses:
        key = (access.get('tool'), (access.get('query') or access.get('path') or '').strip())
        if not key[1]:
            continue
        entry = query_counts.setdefault(key, {
            'tool': key[0], 'query': key[1][:200], 'count': 0, 'lines': []})
        entry['count'] += 1
        entry['lines'].append(access.get('line'))
    repeated_queries = sorted(
        (entry for entry in query_counts.values() if entry['count'] > 1),
        key=lambda entry: (-entry['count'], entry['query']))
    distinct_files = len(kb_files)
    total_file_hits = sum(kb_files.values())
    return {
        'total_file_hits': total_file_hits,
        'distinct_files': distinct_files,
        'repeated_file_count': len(repeated_files),
        'repeated_files': sorted(
            repeated_files, key=lambda item: (-item['count'], item['path']))[:20],
        'explicit_query_count': len(knowledge_accesses),
        'distinct_query_count': len(query_counts),
        'repeated_queries': repeated_queries[:20],
        'redundancy_ratio': (
            round(1 - distinct_files / total_file_hits, 2) if total_file_hits else 0.0),
        'note': (
            '重复=同一文件/同一检索被多次触发的过程量,只反映检索啰不啰嗦,'
            '不判查得对不对;命中含正文引用,是提及下限'),
    }


def build_key_knowledge_steps(knowledge_accesses, kb_files=None):
    """For each explicitly-read knowledge file, record which retrieval step first hit it.

    "step" = position in the global explicit-retrieval-action sequence. "hit_count"
    = how many explicit actions touched that file. "mention_count" = how many times
    the path appears across the transcript (explicit reads + body references), a
    proxy for "how much the run circled back to it". All three are process facts.
    "Key knowledge" is identified by the model layer from these counts / decision
    reliance (repeatedly circled or explicitly relied on), NOT by this function
    ranking importance. We only expose objective steps-to-first-hit and counts.
    """
    kb_files = kb_files or {}
    steps = []
    for index, access in enumerate(knowledge_accesses, 1):
        steps.append({**access, 'retrieval_step': index})
    first_hit = {}
    hit_count = {}
    for step in steps:
        path = step.get('path')
        if not path:
            continue
        hit_count[path] = hit_count.get(path, 0) + 1
        if path not in first_hit:
            first_hit[path] = step['retrieval_step']
    files = [
        {
            'path': path,
            'steps_to_first_hit': first_hit[path],
            'hit_count': hit_count[path],
            'mention_count': kb_files.get(path, hit_count[path]),
        }
        for path in first_hit
    ]
    files.sort(key=lambda item: (
        -item['mention_count'], -item['hit_count'], item['steps_to_first_hit'], item['path']))
    return {
        'total_explicit_retrieval_actions': len(steps),
        'files_first_hit': files[:25],
        'note': (
            'steps_to_first_hit=该文件首次被显式检索动作命中时的动作序号(检索效率的过程量);'
            'hit_count=被显式动作触碰次数;mention_count=全程被提及次数(含正文引用,反映反复围绕程度)。'
            '"哪条算关键知识"由模型按被反复查(mention_count高)/被决策引用识别,不由脚本判重要性;'
            '主对话常只 Read 模板,subagent 逐文件读取多不留痕,故为下限'),
    }


def build_round_topics(human_events, skill_sequence, ai_question_events,
                       decision_statements, knowledge_accesses, correction_lines):
    """Split the conversation into rounds by human turn and aggregate per-round events.

    Each round starts at a human message and runs until the next one. We attach the
    AI questions, skill/agent calls, decisions, knowledge lookups and correction
    signals that fall inside the round. The topic *label* is left for the model
    layer to fill — this only builds the per-round skeleton of process facts, so a
    report can say "round talked about X" without the script guessing content.
    """
    boundaries = list(
        ({'file_basename': event.get('file_basename'), 'line': event.get('line', 0),
          'text': event.get('text', ''), 'categories': event.get('categories', []),
          'file': event.get('file')}
         for event in human_events))
    if not boundaries:
        return {'round_count': 0, 'rounds': [],
                'note': '无真人消息切分点,无法分轮(可能是纯自动生成或范围截断)'}

    def in_round(record, start, nxt):
        if record.get('file') != start['file']:
            return False
        line = record.get('line', 0)
        if line < start['line']:
            return False
        if nxt:
            return line < nxt['line']
        return True

    rounds = []
    for index, start in enumerate(boundaries):
        nxt = next((b for b in boundaries[index + 1:] if b['file'] == start['file']), None)
        round_questions = [
            event for event in ai_question_events if in_round(event, start, nxt)]
        round_skills = [
            event for event in skill_sequence if in_round(event, start, nxt)]
        round_decisions = [
            event for event in decision_statements if in_round(event, start, nxt)]
        round_knowledge = [
            access for access in knowledge_accesses if in_round(access, start, nxt)]
        round_corrections = [
            line for fb, line in correction_lines
            if fb == start['file'] and start['line'] <= line
            and (not nxt or line < nxt['line'])]
        rounds.append({
            'round': index + 1,
            'file': start.get('file'),
            'start_line': start['line'],
            'human_opening': start['text'][:160],
            'human_categories': start['categories'],
            'ai_question_count': len(round_questions),
            'ai_questions': [
                '；'.join(event.get('questions', []))[:120] for event in round_questions][:5],
            'skill_agent_calls': [
                f"{event['kind']}:{event['name']}" for event in round_skills][:12],
            'decision_count': len(round_decisions),
            'knowledge_lookup_count': len(round_knowledge),
            'correction_signal_count': len(round_corrections),
            'topic_label': None,
        })
    return {
        'round_count': len(rounds),
        'rounds': rounds,
        'note': (
            '按真人消息切轮;每轮列本轮 AI 提问/skill调用/决策数/知识查询数/纠错信号数等过程事实。'
            'topic_label 留空由模型层按本轮内容填,脚本不猜主题'),
    }


def build_summary(results, from_line=1, until_line=None, exclude_contamination=False):
    """Aggregate file-level scans into the stable public summary contract."""
    timestamp_values = [t for result in results for t in result.get('timestamps', [])
                        if _parse_ts(t) is not None]
    skill_sequence = build_skill_sequence(results)
    human_input_events = merge_human_input_events(results)
    ai_question_events = merge_ai_question_events(results)
    knowledge_accesses = merge_knowledge_records(results, 'knowledge_accesses')
    decision_statements = annotate_decision_confirmation(
        merge_decision_statements(results), ai_question_events, human_input_events)
    kb_files = merge_counts(results, 'kb_files')
    correction_lines = [
        (result['file'], candidate.get('line', 0))
        for result in results
        for candidate in result.get('correction_candidates', [])]
    contamination_markers, suggested_until_line = merge_contamination_markers(results)
    suggested_scan_ranges = build_suggested_scan_ranges(results)
    memory_slug_allowlist = sorted({
        slug for result in results for slug in result.get('memory_slug_allowlist', [])
    })
    human_categories = {}
    for event in human_input_events:
        for category in event.get('categories', []):
            human_categories[category] = human_categories.get(category, 0) + 1

    return {
        'askuserquestion_call_count': sum(
            len(result['askuserquestion_calls']) for result in results),
        'askuserquestion_subquestion_count': sum(
            call['sub_question_count']
            for result in results for call in result['askuserquestion_calls']),
        'ai_question_events': ai_question_events,
        'ai_question_event_count': len(ai_question_events),
        'ai_question_item_count': sum(
            event.get('question_count', len(event.get('questions', [])))
            for event in ai_question_events),
        'ai_text_question_event_count': sum(
            1 for event in ai_question_events if event.get('source') == 'assistant_text'),
        'correction_candidate_count': sum(
            len(result['correction_candidates']) for result in results),
        'human_message_count': sum(len(result['human_messages']) for result in results),
        # 对话次数的三类扣减项:都不该算进"被评估那次生成过程的真人互动"
        'duplicate_human_message_count': sum(
            len(result.get('duplicate_human_messages', [])) for result in results),
        'self_reference_message_count': sum(
            len(result.get('self_reference_messages', [])) for result in results),
        'suspected_injected_doc_count': sum(
            len(result.get('suspected_injected_docs', [])) for result in results),
        'human_input_events': human_input_events,
        'human_input_event_count': len(human_input_events),
        'human_input_category_counts': dict(sorted(human_categories.items())),
        'user_question_event_count': human_categories.get('user_question_to_ai', 0),
        'user_supplement_event_count': human_categories.get('business_context_or_rule_update', 0),
        'user_direction_event_count': human_categories.get('direction_or_decision', 0),
        'input_tokens_total': sum(result['input_tokens_total'] for result in results),
        'input_tokens_fresh': sum(result.get('input_tokens_fresh', 0) for result in results),
        'input_tokens_cache_read': sum(
            result.get('input_tokens_cache_read', 0) for result in results),
        'input_tokens_cache_creation': sum(
            result.get('input_tokens_cache_creation', 0) for result in results),
        'thinking_tokens_total': sum(
            result.get('thinking_tokens_total', 0) for result in results),
        'output_tokens_total': sum(result['output_tokens_total'] for result in results),
        'first_timestamp': min(timestamp_values, key=_parse_ts) if timestamp_values else None,
        'last_timestamp': max(timestamp_values, key=_parse_ts) if timestamp_values else None,
        'time_cost': build_time_cost(results),
        'line_filter': {
            'from_line': from_line,
            'until_line': until_line,
            'exclude_contamination': exclude_contamination,
        },
        'contamination_markers': contamination_markers,
        'suggested_until_line': suggested_until_line,
        'suggested_until_line_scope': 'single_file' if len(results) <= 1 else 'unsafe_multi_file_min',
        'suggested_scan_ranges': suggested_scan_ranges,
        'skill_calls': merge_counts(results, 'skill_calls'),
        'skill_stats': build_call_stats(skill_sequence, 'Skill'),
        'agent_stats': build_call_stats(skill_sequence, 'Agent'),
        'skill_sequence': skill_sequence,
        'flow_analysis': build_flow_analysis(skill_sequence),
        'subagent_types': merge_counts(results, 'subagent_types'),
        'subagent_metrics': dedupe_subagent_metrics(results),
        'kb_files': kb_files,
        'knowledge_mentions': merge_knowledge_records(results, 'knowledge_mentions'),
        'knowledge_accesses': knowledge_accesses,
        'decision_statements': decision_statements,
        'autonomy_overview': build_autonomy_overview(decision_statements),
        'query_redundancy': build_query_redundancy(results, kb_files, knowledge_accesses),
        'key_knowledge_steps': build_key_knowledge_steps(knowledge_accesses, kb_files),
        'round_topics': build_round_topics(
            human_input_events, skill_sequence, ai_question_events,
            decision_statements, knowledge_accesses, correction_lines),
        'code_repo_hits': merge_counts(results, 'code_repo_hits'),
        'graph_hits': merge_counts(results, 'graph_hits'),
        'hooks_fired': merge_counts(results, 'hooks_fired'),
        'hook_blocks': sum(result['hook_blocks'] for result in results),
        'hook_nonblocking_errors': sum(
            result.get('hook_nonblocking_errors', 0) for result in results),
        'hook_permission_decisions': merge_counts(results, 'hook_permission_decisions'),
        'memory_files': merge_counts(results, 'memory_files'),
        'memory_slugs': merge_counts(results, 'memory_slugs'),
        'memory_signal_scope': 'visible_text_mentions_only',
        'memory_slug_allowlist_size': len(memory_slug_allowlist),
        'read_manifest_seen': sum(result['read_manifest_seen'] for result in results),
    }
