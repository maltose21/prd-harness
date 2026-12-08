"""Real client schema contracts, with synthetic messages and no credentials."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from client_adapters import read_records
from convert_transcript import convert
import export_one
from prd_process_analyzer.scanner import scan_paths
from prd_process_analyzer.report import print_energy


def scan(records, family='auto'):
    normalized, manifest = convert(list(enumerate(records, 1)), Path('source'), family)
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / 'normalized.jsonl'
        p.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in normalized), encoding='utf-8')
        result = scan_paths([str(p)])
    return result['summary'], normalized, manifest


class ClientContracts(unittest.TestCase):
    def test_claude_metadata_does_not_make_native_messages_one_roles(self):
        records = [
            {'type': 'system', 'content': 'startup metadata', 'parentUuid': None, 'isSidechain': False},
            {'type': 'queue-operation', 'operation': 'enqueue', 'content': 'background only'},
            {'type': 'file-history-snapshot', 'snapshot': {'trackedFileBackups': {}}},
            {'type': 'user', 'parentUuid': 'p', 'promptId': 'q',
             'message': {'role': 'user', 'content': '真实需求'}},
            {'type': 'assistant', 'parentUuid': 'q',
             'message': {'role': 'assistant', 'content': '完成'}}]
        summary, rows, manifest = scan(records)
        self.assertEqual(manifest['detected_format'], 'claude')
        self.assertEqual(summary['human_message_count'], 1)
        self.assertEqual(len(rows), len(records))
        self.assertEqual(rows[1], records[1])
        self.assertEqual(rows[2], records[2])
        self.assertEqual([m['source_line'] for m in manifest['line_map']], [1, 2, 3, 4, 5])
        self.assertTrue(any('queue-operation' in note for note in manifest['notes']))
        self.assertTrue(any('file-history-snapshot' in note for note in manifest['notes']))

    def test_claude_unknown_side_event_is_preserved_and_warned(self):
        side = {'type': 'future-side-event', 'content': 'do not silently discard'}
        records = [{'message': {'role': 'user', 'content': '真实需求'}}, side]
        _, rows, manifest = scan(records)
        self.assertEqual(manifest['detected_format'], 'claude')
        self.assertEqual(rows[1], side)
        self.assertTrue(any('future-side-event' in note for note in manifest['notes']))

    def test_one_flat_messages_and_explicit_one_still_detect_as_one(self):
        for records in [
            [{'type': 'user', 'content': '需求', 'promptId': 'generic-not-claude'},
             {'type': 'assistant', 'content': '完成'}],
            [{'client': 'one', 'role': 'user', 'content': '需求'},
             {'client': 'one', 'role': 'assistant', 'content': '完成'}],
        ]:
            with self.subTest(records=records):
                summary, _, manifest = scan(records)
                self.assertEqual(manifest['detected_format'], 'one')
                self.assertEqual(summary['human_message_count'], 1)

    def test_zero_roles_tools_and_scheduled_prompts(self):
        def event(kind, content, metadata, n):
            return {'id': str(n), 'type': kind, 'content': content, 'metadata': metadata,
                    'timestamp': 1793750000000 + n * 1000, 'sequence': n}
        records = [event('user', '自动触发任务', {'isScheduledTaskMessageSend': True}, 1),
                   event('user', '真实需求', {}, 2),
                   event('assistant', '应不应该这样？', {'isThinking': True}, 3),
                   event('tool_use', 'Read', {'toolName': 'Read', 'toolInput': {'file_path': 'docs/rules.md'}, 'toolUseId': 'r'}, 4),
                   event('tool_result', 'rules', {'toolName': 'Read', 'toolUseId': 'r', 'isError': False}, 5),
                   event('assistant', '完成', {}, 6),
                   event('user', '后台通知不是真人补充', {'hidden': True, 'systemSubtype': 'task_notification'}, 7)]
        summary, rows, manifest = scan(records)
        self.assertEqual(manifest['detected_format'], 'zero')
        self.assertEqual(summary['human_message_count'], 1)
        self.assertEqual(summary['ai_question_event_count'], 0)
        self.assertEqual(summary['token_usage_availability'], 'unavailable')
        self.assertTrue(summary['conversion_warnings'])
        self.assertEqual(rows[3]['message']['content'][0]['id'], 'r')

    def test_zero_repeated_event_id_is_one_snapshot_not_two_turns(self):
        records = [{'id': 'u', 'type': 'user', 'content': v, 'metadata': {}, 'timestamp': 1, 'sequence': i}
                   for i, v in enumerate(('draft text', 'final text'))]
        summary, rows, manifest = scan(records)
        self.assertEqual(summary['human_message_count'], 1)
        self.assertEqual(rows[0]['message']['content'][0]['text'], 'final text')
        self.assertIn('旧快照', ''.join(manifest['notes']))

    def test_joyclaw_usage_and_agent_result_are_preserved(self):
        records = [{'type': 'session', 'version': 3},
                   {'type': 'message', 'timestamp': '2026-11-04T01:00:00Z', 'message': {'role': 'user', 'content': [{'type': 'text', 'text': '写PRD'}]}},
                   {'type': 'message', 'message': {'role': 'assistant', 'content': [
                       {'type': 'toolCall', 'id': 'a', 'name': 'sessions_spawn', 'arguments': {'task': 'review'}}],
                       'usage': {'input': 60, 'output': 10, 'cacheRead': 40, 'cacheWrite': 0, 'totalTokens': 110}}},
                   {'type': 'message', 'message': {'role': 'toolResult', 'toolCallId': 'a', 'toolName': 'sessions_spawn',
                       'content': [{'type': 'text', 'text': 'done'}], 'isError': False}}]
        summary, _, manifest = scan(records)
        self.assertEqual(manifest['detected_format'], 'joyclaw')
        self.assertEqual(summary['human_message_count'], 1)
        self.assertEqual(summary['input_tokens_fresh'], 60)
        self.assertEqual(summary['input_tokens_cache_read'], 40)
        self.assertEqual(sum(s['calls'] for s in summary['agent_stats'].values()), 1)
        self.assertEqual(sum(s['ok'] for s in summary['agent_stats'].values()), 1)

    def test_joyclaw_usage_conflicts_are_not_guessed(self):
        records = [{'type': 'message', 'message': {'role': 'assistant', 'content': 'x', 'usage':
                   {'input': 50, 'output': 10, 'cacheRead': 50, 'cacheWrite': 0, 'totalTokens': 60}}}]
        with self.assertRaises(ValueError):
            scan(records)

    def test_joycode_api_array_tool_results_are_not_human_turns(self):
        records = [{'role': 'user', 'content': [{'type': 'text', 'text': '写PRD'}]},
                   {'role': 'assistant', 'content': None, 'tool_calls': [{'id': 'c', 'type': 'function', 'function':
                    {'name': 'read_file', 'arguments': '{"files":[{"path":"docs/rules.md"}]}'}}]},
                   {'role': 'tool', 'tool_call_id': 'c', 'name': 'read_file', 'content': 'rules'},
                   {'role': 'assistant', 'content': '完成'}]
        summary, rows, manifest = scan(records)
        self.assertEqual(manifest['detected_format'], 'joycode')
        self.assertEqual(summary['human_message_count'], 1)
        self.assertEqual(rows[1]['message']['content'][0]['name'], 'Read')
        self.assertEqual(summary['token_usage_availability'], 'unavailable')
        self.assertIsNone(summary['time_cost']['active_hours'])

    def test_openai_prompt_cache_is_subtracted_once(self):
        summary, _, _ = scan([{'role': 'assistant', 'content': 'done', 'usage': {
            'prompt_tokens': 100, 'completion_tokens': 10, 'prompt_tokens_details': {'cached_tokens': 40}}}])
        self.assertEqual(summary['input_tokens_total'], 100)
        self.assertEqual(summary['input_tokens_fresh'], 60)

    def test_nested_anthropic_cache_and_thinking_are_not_lost_or_double_counted(self):
        base = {'input_tokens': 10, 'output_tokens': 5,
                'cache_creation': {'ephemeral_1h_input_tokens': 20, 'ephemeral_5m_input_tokens': 30},
                'output_tokens_details': {'thinking_tokens': 3}}
        summary, _, _ = scan([{'role': 'assistant', 'content': 'done', 'usage': base}])
        self.assertEqual(summary['input_tokens_total'], 60)
        self.assertEqual(summary['thinking_tokens_total'], 3)
        base['cache_creation_input_tokens'] = 50
        summary, _, _ = scan([{'role': 'assistant', 'content': 'done', 'usage': base}])
        self.assertEqual(summary['input_tokens_total'], 60)

    def test_xml_and_literal_tool_words_are_human_input(self):
        texts = ['<requirements>允许查账单</requirements>', 'tool_result 字段需要返回失败原因',
                 '[Image需求] 请增加截图上传', '请解释 <tool_result> 标签']
        summary, _, _ = scan([{'role': 'user', 'content': text} for text in texts])
        self.assertEqual(summary['human_message_count'], 4)

    def test_partial_token_and_timestamp_coverage_is_explicit(self):
        records = [{'role': 'user', 'content': '需求', 'timestamp': '2026-11-04T01:00:00Z'},
                   {'role': 'assistant', 'content': 'draft', 'usage': {'input_tokens': 10, 'output_tokens': 2}},
                   {'role': 'assistant', 'content': 'done', 'timestamp': '2026-11-04T01:10:00Z'}]
        summary, _, _ = scan(records)
        self.assertEqual(summary['token_usage_availability'], 'partial')
        self.assertEqual(summary['message_time_availability'], 'partial')
        self.assertEqual(summary['metric_record_coverage']['message_records_with_time'], 2)
        self.assertTrue(summary['conversion_warnings'])

    def test_windows_structured_read_path_keeps_original_query_and_matches_knowledge(self):
        path = 'C:\\Users\\alice\\project\\knowledge\\rules.md'
        summary, _, _ = scan([{'role': 'assistant', 'content': None, 'tool_calls': [
            {'id': 'r', 'type': 'function', 'function': {'name': 'read_file', 'arguments':
             json.dumps({'files': [{'path': path}]})}}]}])
        reads = [v for v in summary['knowledge_accesses'] if v['mechanism'] == 'direct_read']
        self.assertEqual(reads[0]['path'], 'knowledge/rules.md')
        self.assertEqual(reads[0]['query'], path)

    def test_claude_non_message_hook_records_survive_conversion(self):
        attachment = {'type': 'attachment', 'attachment': {'type': 'hook_success', 'hookName': 'x'}}
        records = [{'message': {'role': 'user', 'content': '需求'}}, attachment]
        _, rows, manifest = scan(records)
        self.assertEqual(manifest['detected_format'], 'claude')
        self.assertEqual(rows[1], attachment)

    def test_json_array_has_precise_pointer_not_fake_message_line(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'api_history.json'
            p.write_text(json.dumps([{'role': 'user', 'content': 'hello'}, {'role': 'assistant', 'content': 'done'}], indent=2), encoding='utf-8')
            rows, manifest = convert(read_records(p), p)
        self.assertEqual(manifest['line_map'][1]['source_locator']['json_pointer'], '/1')
        self.assertTrue(manifest['line_map'][1]['source_line_is_container_start'])

    def test_direct_scanner_rejects_native_zero_and_joyclaw_instead_of_zero_usage(self):
        samples = [[{'id': 'u', 'type': 'user', 'content': 'hello', 'sequence': 1, 'metadata': {}}],
                   [{'message': {'role': 'user', 'content': 'hello'}}, {'message': {'role': 'assistant', 'content': 'done',
                     'usage': {'input': 10, 'output': 2, 'cacheRead': 0, 'cacheWrite': 0}}}]]
        for records in samples:
            with self.subTest(records=records), tempfile.TemporaryDirectory() as td:
                p = Path(td) / 'raw.jsonl'
                p.write_text(''.join(json.dumps(r) + '\n' for r in records), encoding='utf-8')
                with self.assertRaises(ValueError):
                    scan_paths([str(p)])

    def test_missing_usage_human_output_says_unavailable(self):
        summary, _, _ = scan([{'role': 'user', 'content': 'hello'}])
        captured = io.StringIO()
        with contextlib.redirect_stdout(captured):
            print_energy(summary)
        self.assertIn('不可得', captured.getvalue())
        self.assertNotIn('未缓存输入 token : 0', captured.getvalue())

    def test_codex_developer_is_not_human_and_notes_reach_scan_summary(self):
        rows = [{'type': 'response_item', 'payload': {'type': 'message', 'role': 'developer', 'content': 'policy'}},
                {'type': 'response_item', 'payload': {'type': 'message', 'role': 'user', 'content': '需求'}}]
        summary, normalized, _ = scan(rows)
        self.assertEqual(summary['human_message_count'], 1)
        self.assertEqual(normalized[0]['message']['role'], 'system')
        self.assertTrue(summary['conversion_warnings'])


class OneExport(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.db = Path(self.temp.name) / 'o2_agent.db'
        with sqlite3.connect(str(self.db)) as db:
            db.execute('CREATE TABLE agent_session_message(session_id TEXT,round_no INTEGER,round_id TEXT,role TEXT,content TEXT,result_meta TEXT,created_at TEXT)')
            db.executemany('INSERT INTO agent_session_message VALUES (?,?,?,?,?,?,?)', [
                ('mine', 1, 'r1', 'user', '需求', None, '2026-11-04T00:00:00Z'),
                ('mine', 1, 'r1', 'assistant', json.dumps([{'type': 'text', 'text': '完成'}]), None, '2026-11-04T00:00:00Z'),
                ('other', 1, 'r2', 'user', '另一会话', None, '2026-11-04T00:00:00Z')])

    def test_only_selected_session_exported_without_mutating_database(self):
        before = hashlib.sha256(self.db.read_bytes()).hexdigest()
        rows = export_one.read_session(self.db, 'mine')
        summary, normalized, manifest = scan(rows)
        self.assertEqual(hashlib.sha256(self.db.read_bytes()).hexdigest(), before)
        self.assertEqual(len(rows), 2)
        self.assertEqual(summary['human_message_count'], 1)
        self.assertEqual(manifest['detected_format'], 'one')
        self.assertIsNone(summary['time_cost']['active_hours'])
        self.assertEqual(normalized[0]['_origin']['session_id'], 'mine')

    def test_empty_or_unknown_session_is_not_zero_interaction(self):
        with self.assertRaises(ValueError):
            export_one.read_session(self.db, 'missing')

    def test_session_list_does_not_include_conversation_text(self):
        sessions = export_one.read_session(self.db)
        self.assertEqual({r['session_id'] for r in sessions}, {'mine', 'other'})
        self.assertTrue(all(set(row) == {'session_id', 'message_rows'} for row in sessions))


if __name__ == '__main__':
    unittest.main()
