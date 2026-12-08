import json
from pathlib import Path
import tempfile
import unittest

import convert_transcript as converter
from prd_process_analyzer.scanner import scan_paths


class Converting(unittest.TestCase):
    def test_codex_messages_tools_and_images_keep_source_mapping(self):
        records = [
            (2, {'type': 'response_item', 'payload': {'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': '写PRD'}]}}),
            (3, {'type': 'response_item', 'payload': {'type': 'function_call', 'call_id': 'call1', 'name': 'Read', 'arguments': '{"file_path":"docs/rules.md"}'}}),
            (4, {'type': 'response_item', 'payload': {'type': 'function_call_output', 'call_id': 'call1', 'output': 'rules'}}),
            (5, {'type': 'response_item', 'payload': {'type': 'message', 'role': 'assistant', 'content': [{'type': 'output_text', 'text': '请确认截图？'}]}}),
            (6, {'type': 'response_item', 'payload': {'type': 'message', 'role': 'user', 'content': [{'type': 'input_image', 'image_url': 'data:image/png;test'}]}}),
        ]
        normalized, manifest = converter.convert(records, Path('source.jsonl'))
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'converted.jsonl'
            p.write_text(''.join(json.dumps(row) + '\n' for row in normalized), encoding='utf-8')
            scan = scan_paths([str(p)])['summary']
        self.assertEqual(scan['human_message_count'], 2)
        self.assertEqual(manifest['line_map'][-1]['source_line'], 6)
        self.assertEqual(normalized[1]['message']['content'][0]['input']['file_path'], 'docs/rules.md')

    def test_repeated_token_snapshots_are_not_double_counted(self):
        def usage(total, cached, output):
            return {'type': 'event_msg', 'payload': {'type': 'token_count', 'info': {'total_token_usage': {
                'input_tokens': total, 'cached_input_tokens': cached, 'output_tokens': output}}}}
        base = {'type': 'response_item', 'payload': {'type': 'message', 'role': 'user', 'content': '要求'}}
        records = [(1, base), (2, usage(100, 40, 20)), (3, usage(100, 40, 20)), (4, usage(160, 60, 30))]
        normalized, manifest = converter.convert(records, Path('s'))
        usages = [r['message']['usage'] for r in normalized if r['message'].get('usage')]
        self.assertEqual(sum(u['input_tokens'] for u in usages), 100)
        self.assertEqual(sum(u['cache_read_input_tokens'] for u in usages), 60)
        self.assertEqual(sum(u['output_tokens'] for u in usages), 30)
        self.assertTrue(manifest['notes'])

    def test_unknown_format_refused(self):
        with self.assertRaises(ValueError):
            converter.convert([(1, {'speaker': 'user', 'text': 'hello'})], Path('unknown'))

    def test_malformed_content_refused_with_a_validation_error(self):
        with self.assertRaises(ValueError):
            converter.convert([(1, {'type': 'response_item', 'payload': {
                'type': 'message', 'role': 'user', 'content': ['not a content block']}})], Path('bad'))

    def test_custom_tool_calls_are_preserved_and_unknown_call_types_refused(self):
        records = [(1, {'type': 'response_item', 'payload': {'type': 'custom_tool_call', 'name': 'apply_patch',
                     'call_id': 'patch1', 'input': '*** Begin Patch\n*** End Patch'}}),
                   (2, {'type': 'response_item', 'payload': {'type': 'custom_tool_call_output',
                     'call_id': 'patch1', 'output': 'success'}})]
        normalized, _ = converter.convert(records, Path('s'))
        self.assertEqual(normalized[0]['message']['content'][0]['name'], 'apply_patch')
        self.assertIn('Begin Patch', normalized[0]['message']['content'][0]['input']['raw_input'])
        self.assertEqual(normalized[1]['message']['content'][0]['tool_use_id'], 'patch1')
        records.append((3, {'type': 'response_item', 'payload': {'type': 'unknown_future_tool'}}))
        with self.assertRaises(ValueError):
            converter.convert(records, Path('s'))

    def test_original_claude_usage_preserved(self):
        original = {'message': {'role': 'assistant', 'content': 'done', 'usage': {'input_tokens': 20}}}
        normalized, _ = converter.convert([(3, original)], Path('claude'))
        self.assertEqual(normalized[0]['message'], original['message'])
        self.assertNotIn('conversion_warnings', original)

    def test_native_codex_agents_commands_and_question_answers_are_adapted(self):
        def call(line, name, data, cid):
            return (line, {'type': 'response_item', 'payload': {'type': 'function_call', 'name': name,
                         'call_id': cid, 'arguments': json.dumps(data)}})
        records = [call(1, 'spawn_agent', {'task_name': 'review'}, 'a'),
                   call(2, 'exec_command', {'cmd': 'rg rules docs/'}, 'b'),
                   call(3, 'request_user_input', {'questions': [{'id': 'q', 'question': '选哪个?', 'options': [{'label': 'A'}]}]}, 'c'),
                   (4, {'type': 'response_item', 'payload': {'type': 'function_call_output', 'call_id': 'c',
                         'output': '{"answers":{"q":{"answers":["A"]}}}'}})]
        normalized, manifest = converter.convert(records, Path('codex'))
        self.assertEqual([normalized[i]['message']['content'][0]['name'] for i in range(3)], ['Agent', 'Bash', 'AskUserQuestion'])
        self.assertEqual(normalized[1]['message']['content'][0]['original_tool_name'], 'exec_command')
        self.assertEqual(normalized[-1]['message']['content'], 'q: A')
        self.assertTrue(manifest['notes'])
