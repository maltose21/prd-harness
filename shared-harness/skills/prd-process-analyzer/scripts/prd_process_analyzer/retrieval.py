"""Evidence for lookup attempts and returned content, never semantic adoption.

Only structured calls/results count. Paths in prompts, task instructions, or
assistant narration are mentions, not reads. The caller reviews actual use.
"""
import hashlib
import json
import re
import shlex
from collections import Counter

from .utils import stringify_content

CODE = re.compile(r'\.(?:java|py|js|ts|tsx|go|rs|cpp|sh)$', re.I)
LOCATOR = re.compile(r'^(?:\s*\d+[:→\t -]+)?([^\s:]+\.(?:md|json|yaml|yml|java|py|ts|js)):(\d+)[: -]', re.M)
INDEX_LOCATOR = re.compile(r'^([^\t\r\n]+)\t(\d+)\t(\d+)\t([^\t\r\n]+)\t', re.M)


def resource_kind(path, roots=()):
    path = str(path).replace('\\', '/').strip('"\'')
    if re.search(r'(^|/)(?:docs/prd|input|materials|draft|deliver|process/run-\d+)(/|$)', path):
        return 'task_material'
    if re.search(r'(^|/)(?:skills|hooks|scripts|templates)(/|$)|(?:AGENTS|CLAUDE|SKILL|MODULE)\.md$', path):
        return 'method_or_tool'
    if re.search(r'(^|/)(?:code-context|src|repos|jd-repos)(/|$)', path) or CODE.search(path):
        return 'source_code'
    if re.search(r'(^|/)(?:knowledge|kb|wiki|知识库|product-kb)(/|$)', path):
        if (re.search(r'/(?:process|templates|_index)(/|$)', path) or
                re.search(r'/(?:readme|writing[-_]rules|review[-_]checklist|index)\.md$', path, re.I)):
            return 'knowledge_method_or_index'
        return 'business_knowledge'
    if any(path == root.rstrip('/') or path.startswith(root.rstrip('/') + '/') for root in roots):
        return 'business_knowledge'
    return 'unclassified'


def call_details(name, args):
    """Recognize simple native reads/searches. Complex shell remains unclassified."""
    if not isinstance(name, str):
        return None
    short = name.rsplit('__', 1)[-1].lower()
    if short in ('read', 'read_file', 'knowledgeread', 'knowledge_read'):
        path = args.get('file_path') or args.get('path') or args.get('uri') or args.get('document_id') or ''
        return 'read', [str(path)] if path else [], '', {
            k: args[k] for k in ('offset', 'limit', 'start_line', 'end_line', 'section') if k in args}
    if short in ('grep', 'glob', 'search', 'knowledge_search'):
        path = args.get('path') or args.get('directory') or ''
        return ('list' if short == 'glob' else 'search'), [str(path)] if path else [], str(
            args.get('pattern') or args.get('query') or ''), {'output_mode': args.get('output_mode')}
    if short not in ('bash', 'exec_command', 'shell'):
        return None
    command = args.get('command') or args.get('cmd') or ''
    if not isinstance(command, str):
        return None
    operations, paths, queries = [], [], []
    # Split only shell command boundaries; never interpret a Python/heredoc body
    # as executed reads just because it contains strings such as "cat ...".
    for segment in re.split(r'\n|&&|\|\||;', command.split('<<', 1)[0]):
        try:
            tokens = shlex.split(segment)
        except ValueError:
            continue
        if not tokens:
            continue
        executable = tokens[0].rsplit('/', 1)[-1]
        index_query = executable == 'query-cards.sh' or (
            executable in ('bash', 'sh') and len(tokens) > 1 and tokens[1].endswith('/query-cards.sh'))
        if index_query:
            operations.append('search')
            paths.append('knowledge/_index/cards.json')
            continue
        if executable not in ('cat', 'sed', 'head', 'tail', 'rg', 'grep', 'find', 'ls'):
            continue
        if any(t in ('>', '>>', '-i', '--in-place') for t in tokens):
            continue
        op = ('search' if executable in ('grep', 'rg') else
              'list' if executable in ('find', 'ls') else 'read')
        operations.append(op)
        queries.append(segment.strip())
        for token in tokens[1:]:
            # Shell patterns and quoted source code are not resource paths.
            if token.startswith('-') or '\n' in token or re.search(r'[<>*?]', token):
                continue
            if '/' in token or re.search(r'\.(?:md|json|yaml|java|py|js|ts)$', token):
                if token not in paths:
                    paths.append(token)
    if not operations:
        return None
    return (operations[0] if len(set(operations)) == 1 else 'mixed'), paths, command, {'shell_parse': 'simple_commands_only'}


def result_outcome(event, block):
    text = stringify_content(block.get('content'))
    mode = event['operation']
    shell_exit = (re.match(r'\s*(?:(?:Chunk ID: [^\n]+\n)?Wall time: [^\n]+\n)?'
                           r'(?:Process exited with code|Exit code)\s*:?\s*(\d+)(?:\n|$)', text)
                  if event.get('read_locator', {}).get('shell_parse') else None)
    if mode == 'search' and re.fullmatch(r'\s*(?:(?:Exit code|Process exited with code) 1\s*)?(?:No matches found\.?|0 matches)?\s*', text, re.I):
        # Native search exit 1 is a miss only for a simple, unpiped grep/rg.
        if not block.get('is_error') or (text.strip() and event['tool'] in ('Bash', 'exec_command')
                and re.search(r'(?:^|&&|\n)\s*(?:rg|grep|(?:bash\s+)?\S*/query-cards\.sh)\s', event.get('query') or '')
                and not re.search(r'\|\||>\s*[^&]', event.get('query') or '')):
            return 'no_match', text
    failed = (block.get('is_error') is True or
              (shell_exit is not None and int(shell_exit[1]) != 0) or
              bool(re.search(r'^\s*(?:<tool_use_error>|Error reading file|File does not exist|Error:)', text)))
    if failed:
        return 'failed', text
    if not text.strip() or re.search(r'^\s*(?:No matches found|No files found|0 matches)\s*[.!]?\s*$', text, re.I):
        return ('no_match' if mode in ('search', 'list') else 'empty_result'), text
    if re.search(r'(?:Process|Script) running with (?:session|cell)', text):
        return 'pending', text
    return 'content_returned', text


def trace_records(records, source, roots=()):
    calls, returns, events, seen_blocks = {}, {}, [], set()
    for line, record in records:
        message = record.get('message')
        if not isinstance(message, dict) or not isinstance(message.get('content'), list):
            continue
        for block in message['content']:
            if not isinstance(block, dict):
                continue
            if block.get('type') == 'tool_result':
                ident = block.get('tool_use_id')
                if isinstance(ident, str) and ident:
                    returns.setdefault(ident, []).append((line, block))
                continue
            if block.get('type') != 'tool_use':
                continue
            ident, name, args = block.get('id'), block.get('name', ''), block.get('input') or {}
            if not isinstance(args, dict):
                continue
            if not isinstance(ident, str):
                ident = None
            if ident and ident in seen_blocks:
                continue
            if ident:
                seen_blocks.add(ident)
            details = call_details(name, args)
            if details is None:
                continue
            op, paths, query, locator = details
            kinds = sorted(set(resource_kind(path, roots) for path in paths))
            event = {'id': ident or 'line-%s' % line, 'source': str(source), 'line': line,
                     'timestamp': record.get('timestamp'), 'tool': name, 'operation': op,
                     'paths': paths, 'resource_kinds': kinds or ['unclassified'],
                     'query': query if op != 'read' else None, 'read_locator': locator,
                     'outcome': 'missing_result', 'use_status': 'unreviewed'}
            events.append(event)
            if ident:
                calls[ident] = event
    for ident, event in calls.items():
        returned = returns.get(ident, [])
        if not returned:
            continue
        line, block = returned[-1]
        outcome, text = result_outcome(event, block)
        locators = [{'path': p, 'line': int(n)} for p, n in LOCATOR.findall(text)]
        if 'knowledge/_index/cards.json' in event['paths'] and event['operation'] == 'search':
            locators.extend({'path': path, 'line': int(start), 'end_line': int(end), 'card_id': card}
                            for path, start, end, card in INDEX_LOCATOR.findall(text))
        event.update(outcome=outcome, result_line=line,
                     result_sha256=hashlib.sha256(text.encode('utf-8')).hexdigest(),
                     result_excerpt=text[:1800], result_chars=len(text),
                     result_truncated=bool(re.search(r'truncat|output.*limit|截断', text, re.I)),
                     returned_locators=locators[:200])
    return events


def retrieval_summary(events):
    knowledge = [e for e in events if 'business_knowledge' in e['resource_kinds']]
    def summarize(rows):
        return {'attempts': len(rows), 'operations': dict(Counter(e['operation'] for e in rows)),
                'outcomes': dict(Counter(e['outcome'] for e in rows)),
                'read_paths_with_returned_content': sorted({p for e in rows if e['operation'] == 'read'
                    and e['outcome'] == 'content_returned' for p in e['paths']})}
    return {'schema': 'prd-process-analyzer/retrieval/v1', 'all_retrieval': summarize(events),
            'business_knowledge': summarize(knowledge),
            'resource_kinds': dict(Counter(k for e in events for k in e['resource_kinds'])),
            'usage_verified': None,
            'boundary': '尝试、返回与正文读取按工具配对；返回内容不等于使用，采用需另核原文到决策/产物证据。混合命令与未分类范围不可当完整知识库分母。'}
