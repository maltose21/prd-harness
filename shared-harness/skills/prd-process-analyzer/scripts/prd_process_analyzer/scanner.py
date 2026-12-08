"""Structured transcript scanner."""

import json
import hashlib
import io
from pathlib import Path
import re

from .patterns import (
    CODE_REPO_RE,
    CORRECTION_HINT,
    DECISION_HINT,
    GRAPH_RE,
    KB_FILE_RE,
    PHASE_MARKERS,
    READ_MANIFEST_RE,
    _EXTRA_CODE_RES,
    _EXTRA_GRAPH_RES,
    _EXTRA_KB_RES,
    SELF_SKILL_INJECTION_RE,
    SELF_REFERENCE_RE,
    looks_like_injected_doc,
)


def _kb_matches(text):
    """KB_FILE_RE + 环境变量注入的补充正则,合并去重返回命中列表。"""
    seen = []
    for match in KB_FILE_RE.findall(text):
        if match not in seen:
            seen.append(match)
    for rex in _EXTRA_KB_RES:
        for match in rex.findall(text):
            if match not in seen:
                seen.append(match)
    return seen


def _code_matches(text):
    seen = []
    for rex in [CODE_REPO_RE, *_EXTRA_CODE_RES]:
        for match in rex.findall(text):
            if match not in seen:
                seen.append(match)
    return seen


def _graph_matches(text):
    seen = []
    for rex in [GRAPH_RE, *_EXTRA_GRAPH_RES]:
        for match in rex.findall(text):
            if match not in seen:
                seen.append(match)
    return seen
from .summary import build_summary, _parse_ts
from .usage import observe_usage, finish_usage, aggregate_usage
from .retrieval import trace_records, retrieval_summary
from .utils import (
    add_memory_counts,
    add_subagent_metrics,
    count_image_blocks,
    extract_text,
    is_human_text,
    load_memory_slug_patterns,
    stringify_content,
    tool_result_failed,
)


def empty_file_result(path, from_line=1, until_line=None, exclude_contamination=False):
    """Return the file-level result shape used by JSON output."""
    return {
        'file': path,
        'from_line': from_line,
        'until_line': until_line,
        'exclude_contamination': exclude_contamination,
        'stopped_before_contamination_line': None,
        'askuserquestion_calls': [],
        'ai_question_events': [],
        'human_messages': [],
        'human_input_events': [],
        'decision_statements': [],
        'correction_candidates': [],
        'phases_seen': {},
        'total_lines': 0,
        'scan_diagnostics': {'malformed_lines': [], 'non_object_lines': [],
                             'message_records': 0, 'unsupported_message_lines': []},
        'first_ts': None,
        'last_ts': None,
        'timestamps': [],
        'input_tokens_fresh': 0,          # usage.input_tokens:未缓存输入,不是新增业务内容
        'input_tokens_cache_read': 0,     # 缓存读取输入,价格由供应商决定
        'input_tokens_cache_creation': 0, # 写缓存(含 cache_creation 嵌套)
        'thinking_tokens_total': 0,
        'input_tokens_total': 0,          # = 上面三项之和,向后兼容保留
        'output_tokens_total': 0,
        'usage_turns': 0,
        'subagent_metrics': [],
        'kb_files': {},
        'knowledge_mentions': [],
        'knowledge_accesses': [],
        'code_repo_hits': {},
        'graph_hits': {},
        'skill_calls': {},
        'subagent_types': {},
        'skill_events': [],
        'hooks_fired': {},
        'hook_blocks': 0,
        'hook_nonblocking_errors': 0,
        'hook_permission_decisions': {},
        'memory_files': {},
        'memory_slugs': {},
        'memory_slug_allowlist': [],
        'memory_slug_allowlist_size': 0,
        'read_manifest_seen': 0,
        'contamination_markers': [],
        # 自动重试落盘的紧邻重复真人消息:不计入互动次数,但要留痕可查
        'duplicate_human_messages': [],
        # 复盘触发语("评估这次 PRD 的生成质量"):属评估任务本身,不属被评估的生成过程
        'self_reference_messages': [],
        # 疑似注入到 user 角色的参考文档(长篇+markdown标题):只标不剔,等人确认
        'suspected_injected_docs': [],
    }


def infer_knowledge_mechanism(text):
    """Best-effort mechanism label for a knowledge path mention."""
    if 'Base directory for this skill:' in text and 'prd-process-analyzer' in text:
        return 'process_analyzer_self_context'
    if ('[读取清单]' in text or 'READ-MANIFEST:' in text) and 'tool_result' in text:
        return 'subagent_manifest'
    if any(marker in text for marker in ('Layer ', 'Layer 0', 'Layer 1', '知识接地', '流程必读', 'Phase 2a')):
        return 'pipeline_instruction'
    if any(marker in text for marker in ('grep', ' rg ', 'ripgrep', '关键词', '检索')):
        return 'keyword_search'
    if '"name":"Read"' in text or "'name': 'Read'" in text:
        return 'direct_read'
    return 'raw_mention'


def add_knowledge_mention(result, path, line_no, timestamp, mechanism, context):
    """Record a path mention with enough evidence to explain how it was found."""
    result['knowledge_mentions'].append({
        'path': path,
        'line': line_no,
        'timestamp': timestamp,
        'mechanism': mechanism,
        'context': context.replace('\n', ' ')[:300],
    })


def count_path_mentions(line, result, line_no, timestamp):
    """Collect knowledge/code/graph mentions from a raw transcript line."""
    mechanism = infer_knowledge_mechanism(line)
    for match in _kb_matches(line):
        result['kb_files'][match] = result['kb_files'].get(match, 0) + 1
        add_knowledge_mention(result, match, line_no, timestamp, mechanism, line)
    for match in _code_matches(line):
        result['code_repo_hits'][match] = result['code_repo_hits'].get(match, 0) + 1
    for match in _graph_matches(line):
        result['graph_hits'][match] = result['graph_hits'].get(match, 0) + 1


def detect_contamination(line, record, result, line_no, timestamp):
    """Mark lines where the process-analyzer run itself starts polluting the transcript.

    注入判定必须紧邻匹配到技能目录本身:`Base directory for this skill: <...>/prd-process-analyzer`。
    原来用的是"全行同时含 'Base directory for this skill:' 和 'prd-process-analyzer'",
    026 真样本上坐实误杀——L322 注入的是 sep-draft-pipeline,但它的 SKILL.md 正文里
    提过下游复盘用 prd-process-analyzer,两个关键词在同一行就被判成污染起点,
    于是整个 PRD 生成过程(L322 之后的 5 次真实纠偏)被整段砍掉:真人互动 10 条 → 2 条。
    """
    hit = None
    if SELF_SKILL_INJECTION_RE.search(line):
        hit = 'prd_process_analyzer_skill_injection'
    elif record.get('attributionSkill') == 'prd-process-analyzer':
        hit = 'prd_process_analyzer_attribution'
    if hit:
        marker = {
            'line': line_no,
            'timestamp': timestamp,
            'type': hit,
            'suggested_until_line': max(1, line_no - 1),
        }
        result['contamination_markers'].append(marker)
        return marker
    return None


def count_phase_markers(line, phase_counts):
    """Count phase marker regex hits from a raw transcript line."""
    for name, pattern in PHASE_MARKERS.items():
        if pattern.search(line):
            phase_counts[name] += 1


def handle_attachment(record, result):
    """Count structured hook/task-notification attachment signals."""
    attachment = record.get('attachment') if isinstance(record, dict) else None
    if not isinstance(attachment, dict):
        return
    attachment_type = attachment.get('type')
    if not isinstance(attachment_type, str):
        return
    if attachment_type in ('hook_success', 'hook_additional_context'):
        hook_name = attachment.get('hookName')
        if hook_name:
            result['hooks_fired'][hook_name] = result['hooks_fired'].get(hook_name, 0) + 1
    elif attachment_type.startswith('hook_block') or attachment_type == 'hook_error':
        result['hook_blocks'] += 1
    elif attachment_type == 'hook_permission_decision':
        decision = attachment.get('decision', '<missing>')
        result['hook_permission_decisions'][decision] = (
            result['hook_permission_decisions'].get(decision, 0) + 1)
        if decision == 'deny':
            result['hook_blocks'] += 1
    elif attachment_type == 'hook_non_blocking_error':
        result['hook_nonblocking_errors'] += 1
    elif attachment_type == 'queued_command' and attachment.get('commandMode') == 'task-notification':
        add_subagent_metrics(attachment.get('prompt', ''), result)
    elif (attachment_type == 'queued_command' and attachment.get('commandMode') == 'prompt'
          and (attachment.get('origin') or {}).get('kind') == 'human'):
        # 用户在后台排队提交的真实人话（humanTurn=true），例如生成中途的域归属纠正。
        # 这类消息 type=attachment 而非 message.role=user，但内容等同真人输入，
        # 不能漏进互动计数与分轮。
        prompt = attachment.get('prompt')
        if isinstance(prompt, list):
            prompt = ' '.join(
                block.get('text', '') for block in prompt
                if isinstance(block, dict) and block.get('type') == 'text')
        return prompt if isinstance(prompt, str) and prompt.strip() else None


def add_usage(message, result, line_no=None):
    """累计 Anthropic 风格的 usage:未缓存输入、缓存读、缓存写分开。

    fresh 指 usage.input_tokens,不是新增业务内容;三项合计是输入处理量而非费用。
    供应商口径不同须在采集层确认,不能套固定缓存价格比例。
    """
    usage = message.get('usage') if isinstance(message, dict) else None
    if usage is None:
        return False

    def invalid(reason):
        result.setdefault('invalid_usage_lines', []).append(line_no)
        result.setdefault('conversion_warnings', []).append(
            '源第%s行 usage 无效（%s）；保留消息，未计入token' % (line_no, reason))
        return False

    if not isinstance(usage, dict):
        return invalid('不是对象')
    fields = ('input_tokens', 'output_tokens', 'cache_read_input_tokens',
              'cache_creation_input_tokens')
    if not any(k in usage for k in fields):
        return invalid('没有支持的token字段')
    for field in fields:
        if field in usage and (type(usage[field]) is not int or usage[field] < 0):
            return invalid('%s须为非负整数' % field)
    nested = usage.get('cache_creation')
    if 'cache_creation' in usage and nested is not None:
        if not isinstance(nested, dict):
            return invalid('cache_creation不是对象')
        for field in ('ephemeral_1h_input_tokens', 'ephemeral_5m_input_tokens'):
            if field in nested and (type(nested[field]) is not int or nested[field] < 0):
                return invalid('cache_creation.%s须为非负整数' % field)
    details = usage.get('output_tokens_details')
    if 'output_tokens_details' in usage and details is not None:
        if not isinstance(details, dict):
            return invalid('output_tokens_details不是对象')
        if ('thinking_tokens' in details and
                (type(details['thinking_tokens']) is not int or details['thinking_tokens'] < 0)):
            return invalid('thinking_tokens须为非负整数')
    fresh = usage.get('input_tokens', 0)
    cache_read = usage.get('cache_read_input_tokens', 0)
    cache_create = usage.get('cache_creation_input_tokens')
    if cache_create is None:
        # 平铺值是缓存写入总数,嵌套值是细分,不能重复相加;仅总数缺失时用细分兜底。
        cache_create = sum(nested.get(k, 0) for k in (
            'ephemeral_1h_input_tokens', 'ephemeral_5m_input_tokens')) if isinstance(nested, dict) else 0
    result['input_tokens_fresh'] += fresh
    result['input_tokens_cache_read'] += cache_read
    result['input_tokens_cache_creation'] += cache_create
    result['input_tokens_total'] += fresh + cache_read + cache_create
    result['output_tokens_total'] += usage.get('output_tokens', 0)
    if isinstance(details, dict):
        result['thinking_tokens_total'] += details.get('thinking_tokens', 0)
    result['usage_turns'] += 1
    if 'input_tokens' not in usage or 'output_tokens' not in usage:
        result.setdefault('partial_usage_lines', []).append(line_no)
        result.setdefault('conversion_warnings', []).append(
            '源第%s行 usage 缺少输入或输出总数；仅累计已观察字段，不将缺失分项当实测0' % line_no)
    return True


def read_conversion_metadata(record, result):
    """Carry source coverage even when scanning starts after the first line."""
    if isinstance(record.get('conversion_warnings'), list):
        result.setdefault('conversion_warnings', []).extend(record['conversion_warnings'])
    metrics = record.get('conversion_metrics')
    if isinstance(metrics, dict) and metrics.get('token_usage_incomplete') is True:
        result['token_usage_incomplete'] = True


def add_tool_event(event_by_id, result, tool_id, timestamp, line_no, kind, name):
    """Append a Skill/Agent event and register it for tool_result backfill."""
    event = {
        'line': line_no,
        'timestamp': timestamp,
        'kind': kind,
        'name': name,
        'ok': None,
        'error': None,
    }
    result['skill_events'].append(event)
    if tool_id:
        event_by_id[tool_id] = len(result['skill_events']) - 1


def handle_tool_result(block, result, event_by_id, subagent_tool_ids, read_manifest_tool_ids):
    """Backfill tool success/failure and collect subagent result signals."""
    tool_use_id = block.get('tool_use_id')
    if tool_use_id in event_by_id:
        event = result['skill_events'][event_by_id[tool_use_id]]
        is_error = tool_result_failed(block)
        event['ok'] = not is_error
        if is_error:
            event['error'] = stringify_content(block.get('content'))[:120]
    if tool_use_id not in subagent_tool_ids:
        return
    tool_result_text = stringify_content(block.get('content'))
    add_subagent_metrics(tool_result_text, result)
    if READ_MANIFEST_RE.search(tool_result_text) and tool_use_id not in read_manifest_tool_ids:
        result['read_manifest_seen'] += 1
        read_manifest_tool_ids.add(tool_use_id)


def handle_tool_use(block, result, event_by_id, subagent_tool_ids, timestamp, line_no):
    """Collect AskUserQuestion, Skill and Task/Agent tool_use blocks."""
    name = block.get('name', '')
    tool_input = block.get('input', {}) or {}
    record_knowledge_tool_use(name, tool_input, result, timestamp, line_no)
    if name == 'Skill':
        skill_name = tool_input.get('skill', '')
        if skill_name:
            result['skill_calls'][skill_name] = result['skill_calls'].get(skill_name, 0) + 1
            add_tool_event(
                event_by_id, result, block.get('id'), timestamp, line_no, 'Skill', skill_name)
    elif name in ('Task', 'Agent'):
        tool_id = block.get('id')
        if tool_id:
            subagent_tool_ids.add(tool_id)
        subagent_type = tool_input.get('subagent_type', '')
        if subagent_type:
            result['subagent_types'][subagent_type] = (
                result['subagent_types'].get(subagent_type, 0) + 1)
        add_tool_event(
            event_by_id, result, tool_id, timestamp, line_no, 'Agent',
            subagent_type or '(default)')
    if name == 'AskUserQuestion':
        questions = []
        for question in tool_input.get('questions', []):
            if not isinstance(question, dict):
                continue
            questions.append({
                'question': question.get('question', ''),
                'header': question.get('header', ''),
                'options': [
                    option.get('label', '') if isinstance(option, dict) else str(option)
                    for option in question.get('options', [])
                ],
            })
        result['askuserquestion_calls'].append({
            'line': line_no,
            'sub_questions': questions,
            'sub_question_count': len(questions),
        })
        if questions:
            add_ai_question_event(
                result, 'AskUserQuestion', line_no, timestamp,
                [question.get('question', '') for question in questions],
                'AskUserQuestion tool_use')


QUESTION_SENTENCE_RE = re.compile(r'[^\n。！？!?]*[？?]')


def normalize_question_text(text):
    """Trim markdown bullets/formatting from a candidate question sentence."""
    text = re.sub(r'^\s*(?:[-*+]\s+|\d+[.、]\s*)', '', text).strip()
    text = text.replace('**', '').replace('__', '').replace('`', '')
    return re.sub(r'\s+', ' ', text).strip()


def extract_assistant_questions(text):
    """Extract explicit assistant text questions as raw candidates."""
    if not text or ('?' not in text and '？' not in text):
        return []
    questions = []
    for line in text.splitlines():
        if '?' not in line and '？' not in line:
            continue
        for match in QUESTION_SENTENCE_RE.findall(line):
            question = normalize_question_text(match)
            if len(question) < 4:
                continue
            questions.append(question[:240])
            if len(questions) >= 8:
                return questions
    return questions


def add_ai_question_event(result, source, line_no, timestamp, questions, context):
    """Record an AI question candidate with enough context for model-level attribution."""
    clean_questions = [normalize_question_text(question) for question in questions if question]
    clean_questions = [question for question in clean_questions if question]
    if not clean_questions:
        return
    result['ai_question_events'].append({
        'line': line_no,
        'timestamp': timestamp,
        'source': source,
        'question_kind': classify_ai_question_kind(context, clean_questions),
        'questions': clean_questions[:8],
        'question_count': len(clean_questions[:8]),
        'context': context.replace('\n', ' ')[:500],
        'answer_line': None,
        'answer_text': None,
        'answer_categories': [],
        'answer_pairing': None,
    })


def classify_ai_question_kind(context, questions):
    """Classify question candidates so reports can separate product questions from flow offers."""
    question_text = ' '.join(questions).lower()
    full_text = f"{context} {' '.join(questions)}".lower()
    if any(marker.lower() in full_text for marker in ('artifact', 'word', '可分享', '转 word', '整理成')):
        return 'handoff_offer'
    if any(marker in question_text for marker in ('口径', '返回内容', '返回粒度', '拍板', '锁严', '可用', '余额')):
        return 'product_decision'
    if any(marker.lower() in question_text for marker in ('/deliver', '交付版', 'deliver', '跑 /deliver', '现在跑')):
        return 'process_permission'
    if any(marker in full_text for marker in ('聊天内容', '截图', '需求信息', '哪个需求', '倾向哪个', '原文')):
        return 'input_evidence_request'
    return 'raw_question'


def attach_answer_to_pending_question(result, human_event):
    """Attach the next human message as a candidate answer to the nearest pending question."""
    if not human_event:
        return
    for event in reversed(result.get('ai_question_events', [])):
        if event.get('answer_line') is not None:
            continue
        if event.get('line', 0) >= human_event.get('line', 0):
            continue
        if (event.get('question_kind') == 'handoff_offer'
                and 'correction_candidate' in human_event.get('categories', [])):
            continue
        event['answer_line'] = human_event.get('line')
        event['answer_text'] = human_event.get('text')
        event['answer_categories'] = list(human_event.get('categories', []))
        event['answer_pairing'] = 'nearest_next_human_candidate; verify semantic match'
        return


def record_knowledge_tool_use(name, tool_input, result, timestamp, line_no):
    """Record explicit Read/Grep/Bash knowledge discovery actions."""
    if name == 'Read':
        raw_path = tool_input.get('file_path') or tool_input.get('path') or ''
        for match in _kb_matches(raw_path.replace('\\', '/')):
            result['knowledge_accesses'].append({
                'path': match,
                'line': line_no,
                'timestamp': timestamp,
                'tool': 'Read',
                'mechanism': 'direct_read',
                'query': raw_path,
            })
    elif name in ('Grep', 'Glob'):
        query = ' '.join(str(tool_input.get(key, '')) for key in ('pattern', 'path', 'glob'))
        result['knowledge_accesses'].append({
            'path': None,
            'line': line_no,
            'timestamp': timestamp,
            'tool': name,
            'mechanism': 'keyword_search',
            'query': query[:300],
        })
    elif name == 'Bash':
        command = tool_input.get('command') or tool_input.get('cmd') or ''
        if any(marker in command for marker in ('grep', 'rg ', 'find ')):
            result['knowledge_accesses'].append({
                'path': None,
                'line': line_no,
                'timestamp': timestamp,
                'tool': 'Bash',
                'mechanism': 'keyword_search',
                'query': command[:300],
            })


def handle_content_blocks(content, result, event_by_id, subagent_tool_ids,
                          read_manifest_tool_ids, timestamp, line_no):
    """Scan message content list for tool_use/tool_result blocks."""
    if not isinstance(content, list):
        return
    for block in content:
        if not isinstance(block, dict):
            continue
        if block.get('type') == 'tool_result':
            handle_tool_result(
                block, result, event_by_id, subagent_tool_ids, read_manifest_tool_ids)
            continue
        if block.get('type') == 'tool_use':
            handle_tool_use(block, result, event_by_id, subagent_tool_ids, timestamp, line_no)


def classify_human_input(clean_text, image_count, is_initial):
    """Classify a human message into process-relevant dialogue categories."""
    categories = []
    if is_initial:
        categories.append('initial_request')
    if image_count:
        categories.append('external_evidence_or_screenshot')
    if any(marker in clean_text for marker in ('什么', '怎么', '怎做', '如何', '为什么', '是否', '?', '？')):
        categories.append('user_question_to_ai')
    if any(marker in clean_text for marker in ('业务', '确认', '变更', '变化', '规则', '现状', '基于', '补充', '截图', '图片')):
        categories.append('business_context_or_rule_update')
    if any(marker in clean_text for marker in ('先', '起草', '继续', '生成', '输出', '按', '改成', '调整')):
        categories.append('direction_or_decision')
    if CORRECTION_HINT.search(clean_text):
        categories.append('correction_candidate')
    if not categories:
        categories.append('other_human_input')
    return categories


def handle_natural_text(role, content, result, memory_slug_patterns, line_no, timestamp):
    """Collect human messages, correction candidates and visible memory mentions."""
    if role == 'user':
        text = extract_text(content)
        image_count = count_image_blocks(content)
        is_human, clean_text = is_human_text(text)
        if not text.strip() and image_count:
            is_human, clean_text = True, '[仅图片消息]'
        if not is_human:
            if text.strip():
                result.setdefault('excluded_user_text_candidates', []).append({
                    'line': line_no, 'text': text[:200], 'reason': '系统/工具注入候选；需按原始来源复核'})
            return
        add_memory_counts(clean_text, result, memory_slug_patterns)
        one_line = clean_text.replace('\n', ' ')
        # 自动重试会把同一条真人消息重复落盘(026 坐实 L732/L742 完全相同),
        # 算两次互动就把对话次数抬高了。只去重**紧邻**重复,隔开的同样内容
        # 可能是真人又说了一遍(那是真实互动),不动。
        # 比完整 content(含图片),不拿截断的前300字判断重复;助手已回复后用户重说算新互动。
        signature = json.dumps(content, ensure_ascii=False, sort_keys=True)
        prev = result.get('_last_human_signature')
        if prev and prev['signature'] == signature:
            result['duplicate_human_messages'].append(
                {'line': line_no, 'same_as_line': prev['line'], 'text': one_line[:120]})
            return
        result['_last_human_signature'] = {'line': line_no, 'signature': signature}
        # 复盘触发语("评估这次 PRD 的生成质量")属于评估任务本身,不是被评估
        # 那次生成过程的互动。单列出来由人判,不静默计入也不静默丢弃。
        if SELF_REFERENCE_RE.search(clean_text):
            result['self_reference_messages'].append(
                {'line': line_no, 'text': one_line[:200]})
        if looks_like_injected_doc(clean_text):
            result['suspected_injected_docs'].append(
                {'line': line_no, 'chars': len(clean_text), 'text': one_line[:120]})
        result['human_messages'].append({'line': line_no, 'text': one_line[:300]})
        categories = classify_human_input(
            clean_text, image_count,
            is_initial=(
                result.get('from_line', 1) == 1
                and len(result['human_input_events']) == 0))
        human_event = {
            'line': line_no,
            'timestamp': timestamp,
            'text': one_line[:300],
            'image_count': image_count,
            'categories': categories,
        }
        result['human_input_events'].append(human_event)
        if CORRECTION_HINT.search(clean_text):
            result['correction_candidates'].append({'line': line_no, 'text': one_line[:300]})
        return human_event
    elif role == 'assistant':
        result.pop('_last_human_signature', None)
        text = extract_text(content)
        add_memory_counts(text, result, memory_slug_patterns)
        questions = extract_assistant_questions(text)
        if questions:
            add_ai_question_event(
                result, 'assistant_text', line_no, timestamp,
                questions, text[:500])
        for statement in extract_decision_statements(text):
            result['decision_statements'].append({
                'line': line_no,
                'timestamp': timestamp,
                **statement,
            })
    return None


def classify_decision_scope(text):
    """Label a decision statement by its surface form, not its correctness.

    Purely linguistic triage so the model layer can separate "the AI operated a
    tool / drove the process" (tool_or_process) from "the AI settled a
    spec/rule/scope statement" (content_scope). This never says a decision is
    right or wrong, nor what the spec should be — only which kind of sentence it
    reads as. Default content_scope keeps genuine product decisions in view.
    """
    tool_markers = (
        'Read', 'Grep', 'grep', 'Bash', 'python', 'Write', 'Edit', 'Agent',
        'skill', 'Skill', '工具', 'PDF', '脚本', '命令', '重新走', '跑一遍')
    if any(marker in text for marker in tool_markers):
        return 'tool_or_process'
    return 'content_scope'


def extract_decision_statements(text):
    """Extract AI self-decision statement candidates from assistant text.

    A candidate is a sentence where the AI asserts a judgement/choice/default it
    settled on. This is a raw process signal — it only says "the AI stated this
    decision", never whether the decision content is right or wrong. The model
    layer drops false hits (e.g. tooling choices) and judges over-reach.
    """
    if not text:
        return []
    statements = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if len(line) < 6:
            continue
        for sentence in re.split(r'(?<=[。！？!?；;])', line):
            candidate = sentence.strip()
            if len(candidate) < 6 or len(candidate) > 200:
                continue
            match = DECISION_HINT.search(candidate)
            if not match:
                continue
            clean = normalize_question_text(candidate)[:200]
            statements.append({
                'text': clean,
                'trigger': match.group(0),
                'decision_scope': classify_decision_scope(clean),
                'asked_nearby': None,
            })
            if len(statements) >= 40:
                return statements
    return statements


def update_time_span(result, timestamp):
    """Update file-level first/last timestamp and keep all stamps for active-time math."""
    if not timestamp:
        return
    if result['first_ts'] is None:
        result['first_ts'] = timestamp
    result['last_ts'] = timestamp
    result['timestamps'].append(timestamp)


def scan_file(path, from_line=1, until_line=None, exclude_contamination=False):
    """Scan one Claude Code JSONL transcript for objective process signals."""
    result = empty_file_result(
        path, from_line=from_line, until_line=until_line,
        exclude_contamination=exclude_contamination)
    phase_counts = {name: 0 for name in PHASE_MARKERS}
    subagent_tool_ids = set()
    event_by_id = {}
    read_manifest_tool_ids = set()
    memory_slug_patterns = load_memory_slug_patterns(path)
    result['memory_slug_allowlist'] = sorted(memory_slug_patterns.keys())
    result['memory_slug_allowlist_size'] = len(result['memory_slug_allowlist'])
    snapshot = Path(path).read_bytes()
    snapshot_lines = snapshot.splitlines(keepends=True)
    with io.StringIO(snapshot.decode('utf-8')) as handle:
        for line_no, line in enumerate(handle, 1):
            if until_line is not None and line_no > until_line:
                break
            result['total_lines'] = line_no
            if line_no < from_line:
                if line_no == 1:
                    try:
                        header = json.loads(line)
                        if isinstance(header, dict):
                            read_conversion_metadata(header, result)
                    except ValueError:
                        pass
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                if line.strip():
                    result['scan_diagnostics']['malformed_lines'].append(line_no)
                continue
            if not isinstance(record, dict):
                result['scan_diagnostics']['non_object_lines'].append(line_no)
                continue

            read_conversion_metadata(record, result)

            timestamp = record.get('timestamp')
            marker = detect_contamination(line, record, result, line_no, timestamp)
            if exclude_contamination and marker:
                result['stopped_before_contamination_line'] = marker['line']
                result['total_lines'] = marker['suggested_until_line']
                break
            update_time_span(result, timestamp)
            count_phase_markers(line, phase_counts)
            count_path_mentions(line, result, line_no, timestamp)
            human_turn_text = handle_attachment(record, result)
            if (record.get('type') == 'queue-operation'
                    and '<task-notification>' in str(record.get('content', ''))):
                add_subagent_metrics(record.get('content', ''), result)

            message = record.get('message')
            if not isinstance(message, dict):
                if human_turn_text:
                    # 后台排队的真人消息（queued_command humanTurn），message 字段为空，
                    # 但内容等同 user 文本，须计入互动与分轮。
                    human_event = handle_natural_text(
                        'user', human_turn_text, result, memory_slug_patterns, line_no, timestamp)
                    attach_answer_to_pending_question(result, human_event)
                if ('message' in record or 'role' in record or record.get('client') == 'one' or
                        record.get('type') in ('response_item', 'event_msg', 'user', 'assistant', 'tool_use', 'tool_result')):
                    result['scan_diagnostics']['unsupported_message_lines'].append(line_no)
                continue
            content = message.get('content')
            raw_usage = message.get('usage')
            if (message.get('role') == 'toolResult' or
                    (isinstance(raw_usage, dict) and 'cacheRead' in raw_usage) or
                    any(isinstance(b, dict) and b.get('type') == 'toolCall'
                        for b in (content if isinstance(content, list) else []))):
                result.setdefault('requires_conversion_lines', []).append(line_no)
                continue
            role = message.get('role', '')
            if role not in ('assistant', 'user', 'system'):
                result['scan_diagnostics']['unsupported_message_lines'].append(line_no)
                continue
            result['scan_diagnostics']['message_records'] += 1
            content = message.get('content', '')
            result['message_records_with_time'] = result.get('message_records_with_time', 0) + (_parse_ts(timestamp) is not None)
            if role == 'assistant' and not message.get('usage_record_only'):
                result['assistant_record_count'] = result.get('assistant_record_count', 0) + 1
            if message.get('usage_record_only'):
                result['usage_snapshot_count'] = result.get('usage_snapshot_count', 0) + 1
            valid_usage = observe_usage(message, result, line_no, add_usage)
            if role == 'assistant' and not message.get('usage_record_only') and valid_usage:
                result['assistant_records_with_usage'] = result.get('assistant_records_with_usage', 0) + 1
            handle_content_blocks(
                content, result, event_by_id, subagent_tool_ids,
                read_manifest_tool_ids, timestamp, line_no)
            human_event = handle_natural_text(
                role, content, result, memory_slug_patterns, line_no, timestamp)
            attach_answer_to_pending_question(result, human_event)

    finish_usage(result)
    frozen_until = result['total_lines']
    selected = b''.join(snapshot_lines[from_line - 1:frozen_until])
    structured = []
    for number, raw in enumerate(snapshot_lines[from_line - 1:frozen_until], from_line):
        try:
            obj = json.loads(raw)
        except ValueError:
            continue
        if isinstance(obj, dict):
            structured.append((number, obj))
    result['retrieval_events'] = trace_records(structured, str(Path(path).resolve()))
    result.update(source_path=str(Path(path).resolve()), requested_until_line=until_line,
                  until_line=frozen_until, range_sha256=hashlib.sha256(selected).hexdigest(),
                  source_binding_schema='prd-process-analyzer/transcript-range/v1')
    if from_line > 1 and snapshot_lines:
        result.update(metadata_line=1, metadata_sha256=hashlib.sha256(snapshot_lines[0]).hexdigest())
    current_lines = Path(path).read_bytes().splitlines(keepends=True)
    if (b''.join(current_lines[from_line - 1:frozen_until]) != selected or
            (from_line > 1 and snapshot_lines and (not current_lines or current_lines[0] != snapshot_lines[0]))):
        raise ValueError('扫描期间来源范围已变更，请冻结原始片段后重试: ' + str(path))
    result['phases_seen'] = {name: count for name, count in phase_counts.items() if count > 0}
    result.pop('_last_human_signature', None)
    return result


def scan_paths(paths, from_line=1, until_line=None, exclude_contamination=False):
    """Scan multiple transcripts and return the public JSON payload."""
    files = [
        scan_file(
            path, from_line=from_line, until_line=until_line,
            exclude_contamination=exclude_contamination)
        for path in paths
    ]
    return summarize_scans(files, from_line, until_line, exclude_contamination)


def summarize_scans(files, from_line=1, until_line=None, exclude_contamination=False):
    """Aggregate independently bounded transcript slices using the scanner's own policy."""
    for result in files:
        diagnostics = result['scan_diagnostics']
        if result.get('requires_conversion_lines'):
            raise ValueError('%s: 检测到未转换的客户端字段，请先运行 convert_transcript.py；不能将未识别工具和usage算成0'
                             % result['file'])
        if (not diagnostics['message_records']
                and (diagnostics['unsupported_message_lines'] or diagnostics['malformed_lines']
                     or diagnostics['non_object_lines'])):
            raise ValueError('%s: 扫描范围内没有可识别的 Claude Code message 记录;'
                             '请检查格式/损坏行或改用单源降级,不能将缺失数据报告为0'
                             % result['file'])
    summary = build_summary(
        files, from_line, until_line,
        exclude_contamination=exclude_contamination)
    summary.update(aggregate_usage(files))
    retrieval = [event for result in files for event in result['retrieval_events']]
    summary['retrieval_summary'] = retrieval_summary(retrieval)
    summary['knowledge_accesses_scope'] = 'legacy_unfiltered_candidates_not_verified_kb_usage'
    summary['conversion_warnings'] = list(dict.fromkeys(
        str(warning) for result in files for warning in result.get('conversion_warnings', [])))
    summary['token_usage_availability'] = 'observed' if sum(r.get('usage_turns', 0) for r in files) else 'unavailable'
    coverage = {
        'message_records': sum(r['scan_diagnostics']['message_records'] for r in files),
        'message_records_with_time': sum(r.get('message_records_with_time', 0) for r in files),
        'assistant_records': sum(r.get('assistant_record_count', 0) for r in files),
        'assistant_records_with_usage': sum(r.get('assistant_records_with_usage', 0) for r in files),
        'usage_snapshot_records': sum(r.get('usage_snapshot_count', 0) for r in files),
        'invalid_usage_records': sum(len(r.get('invalid_usage_lines', [])) for r in files),
        'partial_usage_records': sum(len(r.get('partial_usage_lines', [])) for r in files),
        'source_usage_incomplete_files': sum(bool(r.get('token_usage_incomplete')) for r in files),
    }
    summary['metric_record_coverage'] = coverage
    partial_usage = any(
        r.get('token_usage_incomplete') or r.get('invalid_usage_lines') or r.get('partial_usage_lines') or
        r['scan_diagnostics']['malformed_lines'] or r['scan_diagnostics']['non_object_lines'] or
        r['scan_diagnostics']['unsupported_message_lines'] or
        (r.get('assistant_record_count', 0) and
         (not r.get('usage_turns', 0) or
          (not r.get('usage_snapshot_count', 0) and
           r.get('assistant_records_with_usage', 0) < r.get('assistant_record_count', 0))))
        for r in files)
    if summary['token_usage_availability'] == 'observed' and partial_usage:
        summary['token_usage_availability'] = 'partial'
        summary['conversion_warnings'].append('usage或源记录覆盖不完整；累计数仅为已观测小计，不能声称覆盖全流程')
    timed = coverage['message_records_with_time']
    uncertain_lines = any(any(r['scan_diagnostics'][key] for key in
                             ('malformed_lines', 'non_object_lines', 'unsupported_message_lines')) for r in files)
    summary['message_time_availability'] = ('unavailable' if not timed else 'observed'
                                           if timed == coverage['message_records'] and not uncertain_lines else 'partial')
    if summary['message_time_availability'] == 'partial':
        summary['conversion_warnings'].append('只有部分消息有时间戳；耗时仅为已观测片段估算，不能代表完整过程')
    summary['excluded_user_text_candidates'] = [dict(event, file=r['file']) for r in files
                                                for event in r.get('excluded_user_text_candidates', [])]
    for file_result in files:
        # timestamps 是算活跃时长的中间数据(每文件几百条字符串),不进公开 payload
        file_result.pop('timestamps', None)
    return {
        'summary': summary,
        'files': files,
    }
