"""Usage evidence failures must not produce complete, negative or double totals."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import convert_transcript as converter
from prd_process_analyzer.scanner import scan_paths


def scan_rows(rows, from_line=1):
    with tempfile.TemporaryDirectory() as td:
        source = Path(td) / 'messages.jsonl'
        source.write_text(''.join(json.dumps(row) + '\n' for row in rows), encoding='utf-8')
        return scan_paths([str(source)], from_line=from_line)


def codex_usage(total, cached=0, output=0):
    return {'type': 'event_msg', 'payload': {'type': 'token_count', 'info': {
        'total_token_usage': {'input_tokens': total, 'cached_input_tokens': cached,
                              'output_tokens': output}}}}


def codex_rows(snapshots):
    user = {'type': 'response_item', 'payload': {'type': 'message', 'role': 'user',
                                               'content': '写PRD'}}
    return [(1, user)] + [(i + 2, row) for i, row in enumerate(snapshots)]


def assistant_usage(value):
    return {'message': {'role': 'assistant', 'content': '完成', 'usage': value}}


class MeasurementIntegrity(unittest.TestCase):
    def test_codex_rollback_does_not_move_accepted_baseline(self):
        rows, manifest = converter.convert(codex_rows([
            codex_usage(100), codex_usage(90), codex_usage(110)]), Path('source'))
        summary = scan_rows(rows)['summary']
        self.assertEqual(summary['input_tokens_total'], 110)
        self.assertEqual(summary['token_usage_availability'], 'partial')
        self.assertEqual(summary['metric_record_coverage']['source_usage_incomplete_files'], 1)
        self.assertTrue(manifest['metric_coverage']['token_usage_incomplete'])
        self.assertTrue(any('回退' in note for note in summary['conversion_warnings']))

    def test_bad_cache_delta_does_not_move_accepted_baseline(self):
        rows, _ = converter.convert(codex_rows([
            codex_usage(100, 50), codex_usage(110, 70), codex_usage(130, 70)]), Path('source'))
        summary = scan_rows(rows)['summary']
        self.assertEqual(summary['input_tokens_total'], 130)
        self.assertEqual(summary['input_tokens_cache_read'], 70)
        self.assertEqual(summary['input_tokens_fresh'], 60)
        self.assertEqual(summary['token_usage_availability'], 'partial')

    def test_incomplete_and_missing_total_snapshots_keep_source_gap(self):
        for broken in [codex_usage('100'), {'type': 'event_msg', 'payload': {
                'type': 'token_count', 'info': {}}}]:
            with self.subTest(broken=broken):
                rows, _ = converter.convert(codex_rows([broken, codex_usage(110)]), Path('source'))
                self.assertEqual(scan_rows(rows)['summary']['token_usage_availability'], 'partial')
                # Even if the caller restricts the scan after the metadata line,
                # source coverage warnings must not disappear.
                self.assertEqual(scan_rows(rows, 2)['summary']['token_usage_availability'], 'partial')

    def test_valid_repeated_total_is_complete_and_not_readded(self):
        rows, _ = converter.convert(codex_rows([
            codex_usage(100, 40, 10), codex_usage(100, 40, 10), codex_usage(110, 45, 12)]), Path('source'))
        summary = scan_rows(rows)['summary']
        self.assertEqual(summary['input_tokens_total'], 110)
        self.assertEqual(summary['output_tokens_total'], 12)
        self.assertEqual(summary['token_usage_availability'], 'observed')

    def test_explicit_zero_snapshot_is_observed_zero_not_missing(self):
        rows, _ = converter.convert(codex_rows([codex_usage(0), codex_usage(0)]), Path('source'))
        summary = scan_rows(rows)['summary']
        self.assertEqual(summary['input_tokens_total'], 0)
        self.assertEqual(summary['token_usage_availability'], 'observed')
        self.assertEqual(summary['metric_record_coverage']['usage_snapshot_records'], 1)

    def test_native_invalid_usage_is_not_negative_or_raw_typeerror(self):
        invalid = [-1, '100', True, 1.5, None, []]
        for field in ['input_tokens', 'output_tokens', 'cache_read_input_tokens',
                      'cache_creation_input_tokens']:
            for value in invalid:
                with self.subTest(field=field, value=value):
                    usage = {'input_tokens': 10, 'output_tokens': 2, field: value}
                    payload = scan_rows([assistant_usage(usage)])
                    summary = payload['summary']
                    self.assertEqual(summary['input_tokens_total'], 0)
                    self.assertEqual(summary['output_tokens_total'], 0)
                    self.assertEqual(summary['token_usage_availability'], 'unavailable')
                    self.assertEqual(summary['metric_record_coverage']['invalid_usage_records'], 1)
                    self.assertTrue(summary['conversion_warnings'])

    def test_nested_and_thinking_invalid_values_are_handled(self):
        for extra in [
            {'output_tokens_details': {'thinking_tokens': '3'}},
            {'output_tokens_details': {'thinking_tokens': -3}},
            {'output_tokens_details': 'details'},
            {'cache_creation': {'ephemeral_1h_input_tokens': '3'}},
            {'cache_creation': []},
        ]:
            with self.subTest(extra=extra):
                summary = scan_rows([assistant_usage(dict(input_tokens=10, output_tokens=2, **extra))])['summary']
                self.assertEqual(summary['token_usage_availability'], 'unavailable')
                self.assertEqual(summary['thinking_tokens_total'], 0)

    def test_invalid_usage_object_and_empty_object_remain_unavailable(self):
        for value in [10, '100', [], {}, {'unknown_tokens': 50}]:
            with self.subTest(value=value):
                summary = scan_rows([assistant_usage(value)])['summary']
                self.assertEqual(summary['token_usage_availability'], 'unavailable')
                self.assertEqual(summary['metric_record_coverage']['invalid_usage_records'], 1)

    def test_valid_and_invalid_native_usage_is_partial_with_valid_subtotal(self):
        summary = scan_rows([assistant_usage({'input_tokens': 10, 'output_tokens': 2}),
                             assistant_usage({'input_tokens': -100})])['summary']
        self.assertEqual(summary['input_tokens_total'], 10)
        self.assertEqual(summary['token_usage_availability'], 'partial')
        self.assertEqual(summary['metric_record_coverage']['assistant_records_with_usage'], 1)

    def test_missing_primary_usage_field_is_partial(self):
        summary = scan_rows([assistant_usage({'input_tokens': 10})])['summary']
        self.assertEqual(summary['input_tokens_total'], 10)
        self.assertEqual(summary['token_usage_availability'], 'partial')
        self.assertEqual(summary['metric_record_coverage']['partial_usage_records'], 1)

    def test_mixed_native_contracts_refused_for_auto_and_explicit_format(self):
        rows = codex_rows([]) + [(2, {'message': {'role': 'user', 'content': '另一客户端'}})]
        for family in ('auto', 'claude', 'codex'):
            with self.subTest(family=family), self.assertRaisesRegex(ValueError, '混有'):
                converter.convert(rows, Path('source'), family)

    def test_converter_invalid_native_usage_object_is_validation_error(self):
        for value in [10, [], '100']:
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, 'usage 不是对象'):
                converter.convert([(1, assistant_usage(value))], Path('source'))

    def test_converter_source_mapping_binds_original_bytes(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / 'raw.jsonl'
            source.write_text(json.dumps({'message': {'role': 'user', 'content': '需求'}}), encoding='utf-8')
            original = source.read_bytes()
            target = root / 'normalized.jsonl'
            with contextlib.redirect_stdout(io.StringIO()):
                code = converter.main([str(source), '--output', str(target)])
            self.assertEqual(code, 0)
            mapping = json.loads(target.with_suffix('.map.json').read_text(encoding='utf-8'))
            self.assertEqual(mapping['source_sha256'], hashlib.sha256(original).hexdigest())
            self.assertEqual(source.read_bytes(), original)

    def test_converter_map_collision_does_not_leave_half_output(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / 'raw.jsonl'
            source.write_text(json.dumps({'message': {'role': 'user', 'content': '需求'}}), encoding='utf-8')
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            target = root / 'normalized.jsonl'
            # A dangling mapping symlink is invisible to exists(), but resolves
            # to the normalized output. Both outputs must be preflighted.
            mapping = target.with_suffix('.map.json')
            mapping.symlink_to(target.name)
            with contextlib.redirect_stderr(io.StringIO()):
                code = converter.main([str(source), '--output', str(target)])
            self.assertEqual(code, 2)
            self.assertFalse(target.exists())
            self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), digest)


if __name__ == '__main__':
    unittest.main()
