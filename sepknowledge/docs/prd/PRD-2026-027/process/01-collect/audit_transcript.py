"""只读JSONL，复算原生响应去重账、实际读取和API故障；不改技能或原会话。"""
import argparse
import collections
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('transcript')
parser.add_argument('output')
parser.add_argument('--until-line', type=int, required=True)
a = parser.parse_args()
responses = {}
errors = []
reads = []
queries = []
agents = []
raw_usage_rows = 0
selected_lines = []
for n, line in enumerate(Path(a.transcript).open(), 1):
    if n > a.until_line:
        break
    selected_lines.append(line)
    o = json.loads(line)
    m = o.get('message', {})
    content = m.get('content', [])
    blocks = content if isinstance(content, list) else [{'type': 'text', 'text': content}]
    if o.get('type') == 'assistant' and m.get('usage'):
        raw_usage_rows += 1
        identity = m.get('id')
        if not identity:
            raise ValueError(f'usage没有响应身份：行{n}')
        if identity in responses:
            if responses[identity]['usage'] != m['usage']:
                raise ValueError(f'同响应usage不一致：{identity}')
            responses[identity]['lines'].append(n)
        else:
            responses[identity] = {'id': identity, 'model': m.get('model'), 'lines': [n], 'usage': m['usage']}
    for b in blocks:
        if o.get('type') == 'assistant' and b.get('type') == 'text' and b.get('text', '').startswith('API Error:'):
            errors.append({'line': n, 'timestamp': o.get('timestamp'), 'uuid': o.get('uuid'), 'text': b['text']})
        if b.get('type') != 'tool_use':
            continue
        name = b.get('name', '').split('.')[-1]
        inp = b.get('input', {})
        if name == 'Read' and ('/knowledge/' in inp.get('file_path', '') or '/_meta/' in inp.get('file_path', '')):
            reads.append({'line': n, 'path': inp['file_path'], 'offset': inp.get('offset'), 'limit': inp.get('limit')})
        if name == 'Bash' and 'query-cards.sh' in inp.get('command', ''):
            queries.append({'line': n, 'command': inp['command']})
        if name == 'Agent':
            agents.append({'line': n, 'call_id': b.get('id'), 'timestamp': o.get('timestamp'), 'description': inp.get('description'), 'subagent_type': inp.get('subagent_type'), 'isolation': inp.get('isolation')})

def totals(items):
    result = collections.Counter()
    for r in items:
        u = r['usage']
        result['input_tokens_fresh'] += u.get('input_tokens', 0)
        result['input_tokens_cache_read'] += u.get('cache_read_input_tokens', 0)
        creation = u.get('cache_creation_input_tokens')
        if creation is None:
            creation = sum(u.get('cache_creation', {}).values())
        result['input_tokens_cache_creation'] += creation
        result['output_tokens'] += u.get('output_tokens', 0)
        result['thinking_tokens'] += (u.get('output_tokens_details') or {}).get('thinking_tokens', 0)
    result['input_processing_total'] = sum(result[k] for k in ('input_tokens_fresh', 'input_tokens_cache_read', 'input_tokens_cache_creation'))
    return dict(result)

out = {'source': str(Path(a.transcript).resolve()), 'until_line': a.until_line,
       'selected_prefix_sha256': hashlib.sha256(''.join(selected_lines).encode()).hexdigest(),
       'raw_usage_rows': raw_usage_rows, 'distinct_responses': len(responses),
       'duplicate_usage_rows_removed': raw_usage_rows - len(responses),
       'supplier_usage_format': '代理返回Anthropic风格字段；按resp身份去重；平铺缓存写优先，不叠加嵌套项；不估费用',
       'scope': '027/028相关会话主线程共享成本，非027完整独占成本；不含子线程独立usage',
       'totals': totals(responses.values()),
       'v12_only_main_thread': totals(r for r in responses.values() if min(r['lines']) >= 1391),
       'responses': list(responses.values()), 'main_api_errors': errors,
       'actual_knowledge_reads': reads, 'index_queries': queries, 'agent_launches': agents}
Path(a.output).write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({k: out[k] for k in ('raw_usage_rows','distinct_responses','duplicate_usage_rows_removed','totals','v12_only_main_thread')}, ensure_ascii=False))
print('知识直接读取', len(reads), '索引查询命令', len(queries), 'Agent启动', len(agents), '主线程API报错', len(errors))
