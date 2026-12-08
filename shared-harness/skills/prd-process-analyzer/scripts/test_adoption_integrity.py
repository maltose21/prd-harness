"""Evidence must stay bound across compare/aggregate and output failures must preserve inputs."""
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import adoption_rate as adoption


class AdoptionIntegrity(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.initial = self.root / 'source' / 'initial.md'
        self.final = self.root / 'source' / 'final.md'
        self.initial.parent.mkdir()
        self.initial.write_text('仅管理员可以暂停，恢复权限未定。', encoding='utf-8')
        self.final.write_bytes(self.initial.read_bytes())
        self.output = self.root / 'process' / '03-analyze'
        self.units = self.output / 'adoption-units.json'
        self.judges = self.output / 'adoption-judgements.json'

    def compare(self):
        with contextlib.redirect_stdout(io.StringIO()):
            adoption.compare(self.initial, self.final, self.output)
        self.judges.write_text('{"judgements": []}', encoding='utf-8')

    def aggregate(self, **kwargs):
        with contextlib.redirect_stdout(io.StringIO()):
            return adoption.aggregate(self.units, self.judges, **kwargs)

    def snapshot(self):
        return {str(path.relative_to(self.root)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in self.root.rglob('*') if path.is_file()}

    def test_compare_source_change_before_write_is_preserved_and_rejected(self):
        original_writer = adoption.write_outputs
        for target in (self.initial, self.final):
            with self.subTest(target=target):
                original = target.read_bytes()
                before = self.snapshot()
                changed = original + '并发新增规则。'.encode('utf-8')

                def concurrent_writer(*args, **kwargs):
                    target.write_bytes(changed)
                    return original_writer(*args, **kwargs)

                with patch.object(adoption, 'write_outputs', side_effect=concurrent_writer):
                    with self.assertRaisesRegex(adoption.AdoptionError, '读取后文件已变化'):
                        adoption.compare(self.initial, self.final, self.output)
                before[str(target.relative_to(self.root))] = hashlib.sha256(changed).hexdigest()
                self.assertEqual(self.snapshot(), before)
                self.assertFalse(self.units.exists())
                self.assertEqual(target.read_bytes(), changed)
                target.write_bytes(original)

    def test_aggregate_input_change_before_write_is_preserved_and_rejected(self):
        self.compare()
        original_writer = adoption.write_outputs
        for target in (self.units, self.judges, self.initial, self.final):
            with self.subTest(target=target):
                original = target.read_bytes()
                before = self.snapshot()
                changed = original + b'\n  '

                def concurrent_writer(*args, **kwargs):
                    target.write_bytes(changed)
                    return original_writer(*args, **kwargs)

                with patch.object(adoption, 'write_outputs', side_effect=concurrent_writer):
                    with self.assertRaisesRegex(adoption.AdoptionError, '读取后文件已变化'):
                        self.aggregate()
                before[str(target.relative_to(self.root))] = hashlib.sha256(changed).hexdigest()
                self.assertEqual(self.snapshot(), before)
                self.assertFalse((self.output / 'adoption-summary.json').exists())
                self.assertFalse((self.output / 'adoption-summary.md').exists())
                self.assertEqual(target.read_bytes(), changed)
                target.write_bytes(original)

    def test_repeated_capture_keeps_earliest_read_version(self):
        read_set = adoption.capture_read_set((self.initial,))
        original_state = read_set[self.initial.absolute()]
        self.initial.write_text('其他人刚刚新增的业务规则。', encoding='utf-8')
        adoption.capture_read_set((self.initial,), read_set)
        self.assertEqual(read_set[self.initial.absolute()], original_state)
        with self.assertRaisesRegex(ValueError, '读取后文件已变化'):
            adoption.write_outputs([(self.root / 'should-not-exist.md', 'stale result')],
                                   expected_inputs=read_set)
        self.assertFalse((self.root / 'should-not-exist.md').exists())
        self.assertIn('其他人刚刚新增', self.initial.read_text())

    def test_fresh_sources_verified_in_summary(self):
        self.compare()
        result = self.aggregate()
        self.assertEqual((result['文本采纳率'], result['语义采纳率']), (1, 1))
        self.assertEqual(result['source_verification'], 'sha256_verified')
        self.assertEqual(result['source_binding']['initial']['sha256'],
                         hashlib.sha256(self.initial.read_bytes()).hexdigest())
        self.assertIn('摘要已核验', adoption.render_md(result))

    def test_changed_final_rejected_without_any_output_mutation(self):
        self.compare()
        self.final.write_text('所有用户均可暂停和恢复。', encoding='utf-8')
        before = self.snapshot()
        with self.assertRaisesRegex(adoption.AdoptionError, '终版文件已变更'):
            self.aggregate()
        self.assertEqual(self.snapshot(), before)

    def test_changed_initial_cannot_keep_previous_denominator(self):
        self.compare()
        self.initial.write_text('仅管理员可以暂停。\n暂停后须发送通知。', encoding='utf-8')
        before = self.snapshot()
        with self.assertRaisesRegex(adoption.AdoptionError, '初版文件已变更'):
            self.aggregate()
        self.assertEqual(self.snapshot(), before)

    def test_hash_is_original_bytes_even_when_newlines_normalize(self):
        self.initial.write_bytes('第一条规则要求先审查。\r\n第二条规则要求记录来源。'.encode('utf-8'))
        self.final.write_bytes(self.initial.read_bytes())
        self.compare()
        data = json.loads(self.units.read_text())
        self.assertEqual(data['source_binding']['final']['sha256'],
                         hashlib.sha256(self.final.read_bytes()).hexdigest())
        self.final.write_bytes(self.final.read_bytes().replace(b'\r\n', b'\n'))
        with self.assertRaisesRegex(adoption.AdoptionError, 'SHA256不匹配'):
            self.aggregate()

    def test_legacy_unbound_ledger_requires_recompare(self):
        self.compare()
        data = json.loads(self.units.read_text())
        data.pop('source_binding')
        self.units.write_text(json.dumps(data), encoding='utf-8')
        before = self.snapshot()
        with self.assertRaisesRegex(adoption.AdoptionError, '旧账不能当作当前已验证'):
            self.aggregate()
        self.assertEqual(self.snapshot(), before)

    def test_modified_machine_result_rejected_even_with_valid_source_hash(self):
        self.compare()
        data = json.loads(self.units.read_text())
        data['units'][0]['verbatim'] = False
        data['units'][0]['final_location'] = None
        self.units.write_text(json.dumps(data), encoding='utf-8')
        judges = {'units_sha256': hashlib.sha256(self.units.read_bytes()).hexdigest(),
                  'judgements': [{'id': 'U001', 'semantic': 'dropped', 'note': '伪造删除'}]}
        self.judges.write_text(json.dumps(judges), encoding='utf-8')
        before = self.snapshot()
        with self.assertRaisesRegex(adoption.AdoptionError, '单元/逐字判定与当前初终稿不一致'):
            self.aggregate()
        self.assertEqual(self.snapshot(), before)

    def test_modified_machine_location_rejected(self):
        self.compare()
        data = json.loads(self.units.read_text())
        data['units'][0]['final_location'] = '终版不存在的第99行'
        self.units.write_text(json.dumps(data), encoding='utf-8')
        with self.assertRaisesRegex(adoption.AdoptionError, '单元/逐字判定与当前初终稿不一致'):
            self.aggregate()

    def test_malformed_binding_rejected_cleanly(self):
        self.compare()
        data = json.loads(self.units.read_text())
        data['source_binding']['final']['sha256'] = ['not a digest']
        self.units.write_text(json.dumps(data), encoding='utf-8')
        with self.assertRaisesRegex(adoption.AdoptionError, 'source_binding无效'):
            self.aggregate()

    def test_relocated_tree_works_from_unrelated_cwd(self):
        self.compare()
        data = json.loads(self.units.read_text())
        self.assertFalse(Path(data['source_binding']['initial']['path']).is_absolute())
        with tempfile.TemporaryDirectory() as moved, tempfile.TemporaryDirectory() as unrelated:
            target = Path(moved) / 'copied evidence with spaces'
            shutil.copytree(self.root, target)
            shutil.rmtree(self.root)
            result = subprocess.run([sys.executable, str(Path(adoption.__file__).absolute()),
                                     '--aggregate', str(target / self.units.relative_to(self.root)),
                                     str(target / self.judges.relative_to(self.root))],
                                    cwd=unrelated, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            summary = json.loads((target / 'process/03-analyze/adoption-summary.json').read_text())
            self.assertEqual(summary['文本采纳率'], 1)

    def test_missing_binding_path_does_not_fall_back_to_cwd(self):
        self.compare()
        data = json.loads(self.units.read_text())
        data['source_binding']['initial']['path'] = 'initial.md'
        self.units.write_text(json.dumps(data), encoding='utf-8')
        result = subprocess.run([sys.executable, str(Path(adoption.__file__).absolute()),
                                 '--aggregate', str(self.units), str(self.judges)],
                                cwd=self.initial.parent, capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn('初版绑定文件不存在', result.stderr)
        self.assertNotIn('Traceback', result.stderr)

    def test_semantic_judgement_requires_current_units_digest(self):
        self.final.write_text('所有用户均可暂停和恢复。', encoding='utf-8')
        self.compare()
        judges = {'judgements': [{'id': 'U001', 'semantic': 'changed',
                                 'note': '终版第一行', 'difference': '暂停权限从管理员扩展为所有人'}]}
        self.judges.write_text(json.dumps(judges), encoding='utf-8')
        with self.assertRaisesRegex(adoption.AdoptionError, 'units_sha256'):
            self.aggregate()
        judges['units_sha256'] = hashlib.sha256(self.units.read_bytes()).hexdigest()
        self.judges.write_text(json.dumps(judges), encoding='utf-8')
        result = self.aggregate()
        self.assertEqual(result['文本采纳率'], 0)
        self.assertEqual(result['units_sha256'], judges['units_sha256'])

    def test_recompare_same_ids_cannot_reuse_previous_semantic_judgements(self):
        self.final.write_text('所有用户均可暂停和恢复。', encoding='utf-8')
        self.compare()
        judges = {'units_sha256': hashlib.sha256(self.units.read_bytes()).hexdigest(),
                  'judgements': [{'id': 'U001', 'semantic': 'changed',
                                  'note': '终版第一行', 'difference': '暂停权限从管理员扩展为所有人'}]}
        self.judges.write_text(json.dumps(judges), encoding='utf-8')
        self.aggregate()
        self.initial.write_text('仅管理员可以恢复，暂停权限未定。', encoding='utf-8')
        with contextlib.redirect_stdout(io.StringIO()):
            adoption.compare(self.initial, self.final, self.output)
        before = self.snapshot()
        with self.assertRaisesRegex(adoption.AdoptionError, 'units_sha256'):
            self.aggregate()
        self.assertEqual(self.snapshot(), before)

    def test_compare_output_cannot_overwrite_source(self):
        source = self.root / 'adoption-units.json'
        source.write_bytes(self.initial.read_bytes())
        before = self.snapshot()
        with self.assertRaisesRegex(adoption.AdoptionError, '不能覆盖输入'):
            adoption.compare(source, self.final, self.root)
        self.assertEqual(self.snapshot(), before)

    def test_compare_output_symlink_and_hardlink_cannot_damage_source(self):
        for kind in ('symlink', 'hardlink'):
            with self.subTest(kind=kind):
                output = self.root / kind
                output.mkdir()
                alias = output / 'adoption-units.json'
                if kind == 'symlink':
                    alias.symlink_to(self.initial)
                else:
                    os.link(self.initial, alias)
                before = self.snapshot()
                with self.assertRaises(adoption.AdoptionError):
                    adoption.compare(self.initial, self.final, output)
                self.assertEqual(self.snapshot(), before)

    def test_aggregate_cannot_overwrite_inputs_or_bound_sources(self):
        self.compare()
        for target in (self.units, self.judges, self.initial, self.final):
            with self.subTest(target=target):
                before = self.snapshot()
                with self.assertRaisesRegex(adoption.AdoptionError, '不能覆盖输入'):
                    self.aggregate(out_md=target)
                self.assertEqual(self.snapshot(), before)

    def test_aggregate_output_aliases_rejected_before_writing(self):
        self.compare()
        for kind in ('same', 'hardlink'):
            with self.subTest(kind=kind):
                first = self.output / ('out-' + kind + '.json')
                first.write_text('keep old summary', encoding='utf-8')
                second = first if kind == 'same' else self.output / ('out-' + kind + '.md')
                if second != first:
                    os.link(first, second)
                before = self.snapshot()
                with self.assertRaisesRegex(adoption.AdoptionError, '互相冲突'):
                    self.aggregate(out_json=first, out_md=second)
                self.assertEqual(self.snapshot(), before)

    def test_second_output_directory_failure_preserves_first_then_recovers(self):
        self.compare()
        first = self.output / 'existing-summary.json'
        second = self.output / 'blocked-summary.md'
        first.write_text('old original summary', encoding='utf-8')
        second.mkdir()
        before = self.snapshot()
        with self.assertRaises(adoption.AdoptionError):
            self.aggregate(out_json=first, out_md=second)
        self.assertEqual(self.snapshot(), before)
        self.assertFalse(list(self.root.rglob('*.artifact-tmp')))
        second.rmdir()
        self.aggregate(out_json=first, out_md=second)
        self.assertEqual(json.loads(first.read_text())['文本采纳率'], 1)
        self.assertIn('初版内容采纳率', second.read_text())


if __name__ == '__main__':
    unittest.main()
