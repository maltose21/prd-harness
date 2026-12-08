import json
import hashlib
from pathlib import Path
import tempfile
import unittest

from knowledge_trace import build
from prd_process_analyzer.retrieval import trace_records, retrieval_summary, resource_kind
from prd_process_analyzer.scanner import scan_paths


def call(ident, name, args):
    return {'message': {'role': 'assistant', 'content': [
        {'type': 'tool_use', 'id': ident, 'name': name, 'input': args}]}}


def reply(ident, text, error=False):
    return {'message': {'role': 'user', 'content': [
        {'type': 'tool_result', 'tool_use_id': ident, 'content': text, 'is_error': error}]}}


def trace(*rows):
    return trace_records(list(enumerate(rows, 1)), 'fixture.jsonl')


class RetrievalIntegrity(unittest.TestCase):
    def test_mention_in_prompt_is_not_a_read(self):
        rows = trace({'message': {'role': 'user', 'content': '必须读取 knowledge/core/rules.md'}},
                     {'message': {'role': 'assistant', 'content': '已读 knowledge/core/rules.md'}})
        self.assertEqual(rows, [])

    def test_read_requires_result_and_keeps_actual_range(self):
        event, = trace(call('r1', 'Read', {'file_path': 'knowledge/core/rules.md', 'offset': 9, 'limit': 3}))
        self.assertEqual(event['outcome'], 'missing_result')
        self.assertEqual(event['read_locator'], {'offset': 9, 'limit': 3})
        self.assertIsNone(event['query'])  # Direct reads do not have a missing keyword.

    def test_failed_read_and_successful_retry_are_separate(self):
        events = trace(call('r1', 'Read', {'file_path': 'knowledge/core/rules.md'}),
                       reply('r1', 'denied', True),
                       call('r2', 'Read', {'file_path': 'knowledge/core/rules.md'}),
                       reply('r2', '暂停不补跑'))
        self.assertEqual([e['outcome'] for e in events], ['failed', 'content_returned'])
        self.assertEqual(events[1]['result_line'], 4)
        self.assertEqual(events[1]['use_status'], 'unreviewed')

    def test_zero_hit_is_observed_search_not_missing_search(self):
        events = trace(call('g', 'Grep', {'pattern': '暂停', 'path': 'knowledge/core'}),
                       reply('g', 'No matches found'))
        self.assertEqual(events[0]['outcome'], 'no_match')
        self.assertEqual(retrieval_summary(events)['business_knowledge']['attempts'], 1)

    def test_source_task_method_and_business_materials_do_not_mix(self):
        paths = ['docs/prd/P/draft/v1.md', 'hooks/check.py', 'knowledge/code-context/A.java',
                 'knowledge/process/rules.md', 'knowledge/core/rules.md']
        self.assertEqual([resource_kind(p) for p in paths],
                         ['task_material', 'method_or_tool', 'source_code',
                          'knowledge_method_or_index', 'business_knowledge'])

    def test_realprd_domain_writing_rules_are_not_business_hits(self):
        event, = trace(call('q', 'Read', {'file_path': 'knowledge/product-prd-framework/03_domain_packs/my-cards/writing_rules.md'}),
                       reply('q', '# 我的卡域写作规则'))
        self.assertEqual(event['resource_kinds'], ['knowledge_method_or_index'])
        self.assertEqual(retrieval_summary([event])['business_knowledge']['attempts'], 0)

    def test_codex_shell_error_is_not_a_read_even_when_result_has_text(self):
        event, = trace(call('q', 'Bash', {'command': 'cat knowledge/missing.md'}),
                       reply('q', 'Chunk ID: 00aa00\nWall time: 0.0001 seconds\nProcess exited with code 1\nOutput:\ncat: no such file'))
        self.assertEqual(event['outcome'], 'failed')
        self.assertEqual(retrieval_summary([event])['business_knowledge']['read_paths_with_returned_content'], [])

    def test_shell_search_outside_kb_is_not_kb_retrieval(self):
        events = trace(call('g', 'Bash', {'command': "rg -n 'knowledge' docs/prd/P/draft/v1.md"}),
                       reply('g', '4: knowledge/core/rules.md'))
        self.assertEqual(retrieval_summary(events)['business_knowledge']['attempts'], 0)

    def test_shell_read_is_counted_without_search_keyword(self):
        events = trace(call('s', 'Bash', {'command': "sed -n '5,19p' knowledge/core/rules.md"}),
                       reply('s', '暂停不补跑'))
        self.assertEqual(events[0]['operation'], 'read')
        self.assertEqual(retrieval_summary(events)['business_knowledge']['attempts'], 1)

    def test_index_query_returns_candidate_anchors_not_reads(self):
        event, = trace(call('q', 'Bash', {'command': 'bash hooks/query-cards.sh 余额'}),
                       reply('q', 'knowledge/core/my-cards.md\t64\t110\tC4\t余额'))
        self.assertEqual(event['resource_kinds'], ['knowledge_method_or_index'])
        self.assertEqual(event['returned_locators'], [
            {'path': 'knowledge/core/my-cards.md', 'line': 64, 'end_line': 110, 'card_id': 'C4'}])
        self.assertEqual(event['use_status'], 'unreviewed')

    def test_embedded_script_text_does_not_become_an_executed_read(self):
        self.assertEqual(trace(call('p', 'Bash', {'command': "python3 - <<'PY'\nprint('cat knowledge/core/rules.md')\nPY"})), [])

    def test_repeated_call_snapshot_is_one_call(self):
        c = call('r', 'Read', {'file_path': 'knowledge/core/rules.md'})
        events = trace(c, c, reply('r', '暂停不补跑'))
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]['result_line'], 3)

    def test_native_knowledge_tool_and_custom_root(self):
        rows = list(enumerate([call('r', 'knowledgeRead', {'path': '产品手册/导出#暂停'}),
                               reply('r', '仅创建人可暂停')], 1))
        events = trace_records(rows, 'fixture', ['产品手册'])
        self.assertEqual(events[0]['resource_kinds'], ['business_knowledge'])

    def test_manifest_rejects_stale_source_and_deduplicates_fork_observation(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            agent = 'a12345678'
            activity = [call('r', 'Read', {'file_path': 'knowledge/core/a.md'}), reply('r', '规则')]
            main = activity + [call('assigned', 'Agent', {}), reply('assigned', 'agentId: ' + agent)]
            child = [dict(row, agentId=agent, sessionId='a') for row in activity]
            raw = '\n'.join(json.dumps(row) for row in main)
            (root / 'a.jsonl').write_text(raw)
            child_path = root / 'b.jsonl'
            child_path.write_text('\n'.join(json.dumps(row) for row in child))
            manifest = root / 'sources.json'
            manifest.write_text(json.dumps({'sources': [
                {'path': 'a.jsonl', 'role': 'main', 'sha256': hashlib.sha256(raw.encode()).hexdigest()},
                {'path': 'b.jsonl', 'role': 'subagent', 'sha256': hashlib.sha256(child_path.read_bytes()).hexdigest(),
                 'parent_source': 'a.jsonl', 'parent_tool_id': 'assigned', 'parent_result_line': 4}]}))
            self.assertEqual(len(build(manifest)['events']), 1)
            payload = json.loads(manifest.read_text())
            unrelated = [dict(row, sessionId='foreign-session') for row in child]
            child_path.write_text('\n'.join(json.dumps(row) for row in unrelated))
            payload['sources'][1]['sha256'] = hashlib.sha256(child_path.read_bytes()).hexdigest()
            manifest.write_text(json.dumps(payload))
            with self.assertRaisesRegex(ValueError, '原始记录与本次会话'):
                build(manifest)
            payload['sources'][1]['parent_tool_id'] = 'nonexistent'
            manifest.write_text(json.dumps(payload))
            with self.assertRaisesRegex(ValueError, '冻结的父调用'):
                build(manifest)
            (root / 'a.jsonl').write_text(raw + '\n')
            with self.assertRaisesRegex(ValueError, '已变更'):
                build(manifest)


class UsageSnapshots(unittest.TestCase):
    def scan(self, messages):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 's.jsonl'
            path.write_text('\n'.join(json.dumps({'message': dict(role='assistant', content='x', **m)}) for m in messages))
            return scan_paths([str(path)])

    def test_same_message_id_counts_last_snapshot_once(self):
        d = self.scan([{'id': 'm1', 'usage': {'input_tokens': 100, 'output_tokens': 2}},
                       {'id': 'm1', 'usage': {'input_tokens': 100, 'output_tokens': 7}}])
        self.assertEqual(d['summary']['input_tokens_fresh'], 100)
        self.assertEqual(d['summary']['output_tokens_total'], 7)
        self.assertEqual(d['files'][0]['usage_deduplication']['duplicate_snapshots_excluded'], 1)

    def test_identical_numbers_without_identity_are_distinct(self):
        d = self.scan([{'usage': {'input_tokens': 100, 'output_tokens': 2}}] * 2)
        self.assertEqual(d['summary']['input_tokens_fresh'], 200)

    def test_nullable_optional_details_do_not_discard_real_usage(self):
        d = self.scan([{'id': 'm', 'usage': {'input_tokens': 100, 'output_tokens': 2,
                        'cache_creation': None, 'output_tokens_details': None}}])
        self.assertEqual(d['summary']['input_tokens_fresh'], 100)
        self.assertEqual(d['summary']['token_usage_availability'], 'observed')

    def test_synthetic_error_message_is_not_model_usage(self):
        d = self.scan([{'id': 'error', 'model': '<synthetic>', 'usage': {'input_tokens': 0, 'output_tokens': 0}}])
        self.assertEqual(d['summary']['token_usage_availability'], 'unavailable')
        self.assertEqual(d['files'][0]['synthetic_usage_records'], 1)


if __name__ == '__main__':
    unittest.main()
