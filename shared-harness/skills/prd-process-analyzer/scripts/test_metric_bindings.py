"""Metric snapshots bind the actual generation range, not later review traffic."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import dialogue_check
from prd_process_analyzer import scanner


class MetricBindings(unittest.TestCase):
    def test_scan_freezes_actual_slice_and_keeps_metadata_binding(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 'source.jsonl'
            lines = [json.dumps({'conversion_warnings': ['原范围覆盖边界']}),
                     json.dumps({'message': {'role': 'user', 'content': '原始生成请求'}}),
                     json.dumps({'message': {'role': 'assistant', 'content': '完成'}})]
            path.write_text('\n'.join(lines) + '\n')
            raw = path.read_bytes().splitlines(keepends=True)
            result = scanner.scan_paths([str(path)], from_line=2, until_line=3)['files'][0]
            self.assertEqual(result['range_sha256'], hashlib.sha256(b''.join(raw[1:3])).hexdigest())
            self.assertEqual(result['metadata_sha256'], hashlib.sha256(raw[0]).hexdigest())
            self.assertEqual(result['until_line'], 3)
            self.assertEqual(result['source_path'], str(path.resolve()))

    def test_append_after_frozen_scope_is_allowed_but_change_inside_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 'source.jsonl'
            raw = (json.dumps({'message': {'role': 'user', 'content': '原始生成请求'}}) + '\n').encode()
            path.write_bytes(raw)
            original = scanner.handle_natural_text

            def append_after(*args, **kwargs):
                path.write_bytes(raw + (json.dumps({'message': {'role': 'user', 'content': '复盘自身'}}) + '\n').encode())
                return original(*args, **kwargs)

            with patch.object(scanner, 'handle_natural_text', side_effect=append_after):
                result = scanner.scan_paths([str(path)])
            self.assertEqual(result['files'][0]['until_line'], 1)
            self.assertEqual(result['summary']['round_topics']['round_count'], 1)

            def change_inside(*args, **kwargs):
                path.write_text(json.dumps({'message': {'role': 'user', 'content': '新内容'}}) + '\n')
                return original(*args, **kwargs)

            path.write_bytes(raw)
            with patch.object(scanner, 'handle_natural_text', side_effect=change_inside), self.assertRaisesRegex(ValueError, '范围已变更'):
                scanner.scan_paths([str(path)])

    def test_dialogue_output_binds_actual_bucket_and_scan_files(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            buckets = root / 'buckets.json'
            scan = root / 'scan.json'
            buckets.write_text(json.dumps({'prd_id': 'T', 'rounds': [], 'excluded': [{'round': 1, 'reason': '首条需求'}]}))
            scan.write_text(json.dumps({'summary': {'round_topics': {'rounds': [{'round': 1}]}}}))
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(dialogue_check.main([str(buckets), '--scan-json', str(scan)]), 0)
            result = json.loads((root / 'dialogue-summary.json').read_text())
            bindings = {entry['role']: entry for entry in result['input_bindings']}
            self.assertEqual(bindings['buckets']['sha256'], hashlib.sha256(buckets.read_bytes()).hexdigest())
            self.assertEqual(bindings['scan']['sha256'], hashlib.sha256(scan.read_bytes()).hexdigest())


if __name__ == '__main__':
    unittest.main()
