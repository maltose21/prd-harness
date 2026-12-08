"""Protect the native sidechain scope and recovery path."""
import json
from pathlib import Path
import tempfile
import unittest

from capture_transcripts import capture, materialize
from knowledge_trace import verify_trace
from verify_collection import replay


def records(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(''.join(json.dumps(row) + '\n' for row in rows), encoding='utf-8')


class CaptureTranscripts(unittest.TestCase):
    def test_linked_child_is_frozen_and_missing_trace_can_be_resumed(self):
        with tempfile.TemporaryDirectory(prefix='native capture 场景 ') as directory:
            root = Path(directory)
            main = root / 'main.jsonl'
            agent = 'a123456789'
            child = root / 'main/subagents' / ('agent-' + agent + '.jsonl')
            records(main, [
                {'timestamp': '2026-11-20T10:00:00+08:00', 'message': {'role': 'assistant', 'content': [
                    {'type': 'tool_use', 'id': 'linked', 'name': 'Agent', 'input': {}},
                    {'type': 'tool_use', 'id': 'failed', 'name': 'Agent', 'input': {}}]}},
                {'timestamp': '2026-11-20T10:04:00+08:00', 'message': {'role': 'user', 'content': [
                    {'type': 'tool_result', 'tool_use_id': 'linked', 'content': 'agentId: ' + agent},
                    {'type': 'tool_result', 'tool_use_id': 'failed', 'is_error': True, 'content': 'failure'}]}},
                {'message': {'role': 'user', 'content': 'later review, excluded'}},
            ])
            records(child, [
                {'timestamp': '2026-11-20T10:02:00+08:00', 'agentId': agent, 'sessionId': 'main',
                 'message': {'role': 'assistant', 'content': [
                     {'type': 'tool_use', 'id': 'read', 'name': 'Read', 'input': {'file_path': 'kb/rule.md'}}]}},
                {'timestamp': '2026-11-20T10:03:00+08:00', 'agentId': agent, 'sessionId': 'main',
                 'message': {'role': 'user', 'content': [
                     {'type': 'tool_result', 'tool_use_id': 'read', 'content': 'rule body'}]}},
                {'timestamp': '2026-11-20T10:05:00+08:00', 'agentId': agent, 'sessionId': 'main',
                 'message': {'role': 'user', 'content': 'later event, excluded'}},
            ])
            output = root / 'run' / '01-collect'
            result = capture([(main, 2)], output, ['kb'], snapshot_dir=root / 'run' / 'snapshots')
            self.assertEqual((result['main'], result['subagents']), (1, 1))
            self.assertEqual([row['status'] for row in result['uncollected_calls']], ['failed_without_link'])
            manifest = Path(result['manifest'])
            recorded = json.loads(manifest.read_text())['sources']
            self.assertEqual([row['until_line'] for row in recorded], [2, 2])
            self.assertEqual(recorded[1]['parent_tool_id'], 'linked')
            scan, trace = output / 'scan.json', output / 'knowledge-trace.json'
            before = trace.read_bytes()
            trace.unlink()
            materialize(manifest, ['kb'])
            self.assertEqual(trace.read_bytes(), before)
            self.assertEqual(replay(scan)['source_count'], 1)
            self.assertEqual(verify_trace(manifest, trace, scan)['source_count'], 2)
            traced = json.loads(trace.read_text())
            self.assertEqual(traced['by_actor']['subagent']['business_knowledge']['outcomes']['content_returned'], 1)
            (output / recorded[1]['path']).write_bytes(b'changed\n')
            with self.assertRaisesRegex(ValueError, '已变更'):
                materialize(manifest, ['kb'])
            self.assertEqual(trace.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
