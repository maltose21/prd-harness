"""Audited denominator selection, portability, stale policy rejection and precision."""
import contextlib
import copy
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import adoption_rate as adoption


class DenominatorProfiles(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='profile evidence 空间 ')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.initial = self.root / 'source' / 'working.md'
        self.initial.parent.mkdir()
        self.final = self.initial.parent / 'delivered.md'
        self.out = self.root / 'analysis'
        self.profile = self.root / 'policy' / 'review.json'
        self.profile.parent.mkdir()
        self.initial.write_text('# 费用规则\n预约取消不足十分钟收二元。\n## Claim Ledger\n'
                                '| Claim | 内容 | 来源 |\n|---|---|---|\n'
                                '| C001 | 预约取消不足十分钟收二元。 | 业务确认 |\n'
                                '详见 C001\n引用依据：approval.txt\n'
                                '内部待核：跨系统超时后是否补偿仍需业务确认。\n', encoding='utf-8')
        self.final.write_text('# 费用规则\n预约取消不足十分钟收二元。\n'
                              '内部待核：跨系统超时后是否补偿仍需业务确认。\n', encoding='utf-8')

    def digest(self):
        return hashlib.sha256(self.initial.read_bytes()).hexdigest()

    def profile_data(self, scope='all_content_units'):
        decisions = []
        for number, text in enumerate(adoption.split_units(self.initial.read_text()), 1):
            if adoption.is_non_content(text):
                continue
            row = {'raw_unit': number, 'text': text, 'decision': 'keep',
                   'reason': '合成逐项审阅：正文规则或未决业务边界须保留'}
            if number in (3, 4, 6, 7, 8):
                row.update(decision='exclude', reason='合成逐项审阅：内部承载或重复来源')
                row['business_rule_disposition'] = 'no_business_rule'
                if number == 6:
                    row.update(business_rule_disposition='preserved_in_kept_units', preserved_in_raw_units=[2])
            decisions.append(row)
        return {'schema': adoption.EXCLUSION_PROFILE_SCHEMA, 'initial_sha256': self.digest(),
                'review_scope': scope, 'unit_decisions': decisions}

    def save_profile(self, data=None):
        self.profile.write_text(json.dumps(data or self.profile_data(), ensure_ascii=False, indent=2), encoding='utf-8')

    def compare(self, profile=None, **kwargs):
        with contextlib.redirect_stdout(io.StringIO()):
            adoption.compare(self.initial, self.final, self.out, exclusion_profile=profile, **kwargs)
        return json.loads((self.out / 'adoption-units.json').read_text())

    def aggregate(self, units=None):
        units_path = self.out / 'adoption-units.json'
        units = units or json.loads(units_path.read_text())
        judges = {'units_sha256': hashlib.sha256(units_path.read_bytes()).hexdigest(),
                  'judgements': [{'id': row['id'], 'semantic': 'kept', 'note': '合成最终稿保持对应业务语义'}
                                 for row in units['units'] if not row['verbatim']]}
        judge_path = self.out / 'judgements.json'
        judge_path.write_text(json.dumps(judges, ensure_ascii=False))
        with contextlib.redirect_stdout(io.StringIO()):
            return adoption.aggregate(units_path, judge_path)

    def test_hints_do_not_delete_mixed_business_rows_or_real_blockers(self):
        units = self.compare()
        self.assertEqual(units['unit_count'], 8)
        raw = units['raw_unit_inventory']
        self.assertTrue(raw[5]['included'])
        self.assertTrue(raw[8]['included'])
        self.assertEqual(raw[5]['lines'], [6, 6])
        self.assertEqual(raw[8]['lines'], [9, 9])
        self.assertEqual(units['denominator_review']['status'], 'requires_review')
        self.assertFalse(units['denominator_review']['business_denominator_reviewed'])
        self.assertIsNone(units['comparison_context']['cross_layer'])
        self.assertEqual(units['comparison_context']['status'], 'suspected')
        summary = self.aggregate(units)
        self.assertEqual(summary['denominator_kind'], 'raw_content_units')
        self.assertIn('业务分母未完成逐项复核', adoption.render_md(summary))

    def test_explicit_profile_retains_original_inventory_and_applies_review(self):
        self.save_profile()
        units = self.compare(self.profile, initial_role='项目原生工作稿', final_role='对外文档', comparison_layer='cross')
        self.assertEqual(units['unit_count'], 3)
        self.assertEqual(units['raw_unit_count'], 9)
        self.assertEqual(units['excluded_builtin_count'], 1)
        self.assertEqual(units['excluded_profile_count'], 5)
        self.assertEqual(units['excluded_non_content_count'], 6)
        self.assertEqual(units['raw_unit_inventory'][5]['preserved_in_raw_units'], [2])
        self.assertTrue(units['raw_unit_inventory'][8]['included'])
        summary = self.aggregate(units)
        self.assertEqual(summary['总单元'], 3)
        self.assertEqual(summary['文本采纳率'], 1)
        self.assertTrue(summary['business_denominator_reviewed'])
        self.assertTrue(summary['cross_layer'])
        self.assertEqual(summary['denominator_kind'], 'reviewed_content_units')
        self.assertIn('跨层比较', adoption.render_md(summary))

    def test_reviewed_candidates_are_not_claimed_as_full_business_review(self):
        data = self.profile_data(scope='selected_units')
        data['unit_decisions'] = [row for row in data['unit_decisions'] if row['raw_unit'] in (3, 4, 6, 7, 8, 9)]
        self.save_profile(data)
        units = self.compare(self.profile)
        self.assertEqual(units['denominator_review']['status'], 'reviewed_candidates')
        self.assertFalse(units['denominator_review']['business_denominator_reviewed'])

    def test_incomplete_full_review_or_fake_quote_or_wrong_source_refused(self):
        for mutation in ('missing', 'quote', 'source'):
            data = self.profile_data()
            if mutation == 'missing':
                data['unit_decisions'].pop()
            elif mutation == 'quote':
                data['unit_decisions'][0]['text'] = 'not the original unit'
            else:
                data['initial_sha256'] = '0' * 64
            self.save_profile(data)
            with self.subTest(mutation=mutation), self.assertRaises(adoption.AdoptionError):
                self.compare(self.profile)
            self.assertFalse((self.out / 'adoption-units.json').exists())

    def test_excluding_business_without_retained_location_or_with_cycle_refused(self):
        for variant in ('absent', 'self', 'excluded', 'format'):
            data = self.profile_data()
            row = next(row for row in data['unit_decisions'] if row['raw_unit'] == 6)
            row['preserved_in_raw_units'] = {'absent': [], 'self': [6], 'excluded': [7], 'format': [5]}[variant]
            self.save_profile(data)
            with self.subTest(variant=variant), self.assertRaises(adoption.AdoptionError):
                self.compare(self.profile)

    def test_current_profile_hash_and_early_read_binding_are_required(self):
        self.save_profile()
        self.compare(self.profile)
        self.profile.write_text(self.profile.read_text() + '\n')
        with self.assertRaisesRegex(adoption.AdoptionError, 'profile已变更'):
            self.aggregate()
        self.save_profile()
        original_writer = adoption.write_outputs

        def concurrent_writer(*args, **kwargs):
            self.profile.write_text(self.profile.read_text() + '\n')
            return original_writer(*args, **kwargs)

        with patch.object(adoption, 'write_outputs', side_effect=concurrent_writer):
            with self.assertRaisesRegex(adoption.AdoptionError, '读取后文件已变化'):
                self.compare(self.profile)

    def test_profile_relocates_with_tree_and_never_uses_original_author_path(self):
        self.save_profile()
        units = self.compare(self.profile)
        self.assertFalse(Path(units['profile_binding']['path']).is_absolute())
        self.aggregate(units)
        with tempfile.TemporaryDirectory() as td:
            relocated = Path(td) / 'relocated'
            shutil.copytree(self.root, relocated)
            shutil.rmtree(self.root)
            result = subprocess.run([sys.executable, '-B', str(Path(adoption.__file__).resolve()), '--aggregate',
                                     str(relocated / 'analysis/adoption-units.json'),
                                     str(relocated / 'analysis/judgements.json')],
                                    cwd=td, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            summary = json.loads((relocated / 'analysis/adoption-summary.json').read_text())
            self.assertEqual(summary['文本采纳率'], 1)
            self.assertTrue(summary['business_denominator_reviewed'])

    def test_same_layer_requires_explicit_statement_not_size_or_role_names(self):
        self.final.write_text('短终稿。')
        unknown = self.compare(initial_role='working', final_role='delivery')
        self.assertIsNone(unknown['comparison_context']['cross_layer'])
        same = self.compare(comparison_layer='same')
        self.assertIs(same['comparison_context']['cross_layer'], False)
        same['comparison_context']['cross_layer'] = True
        (self.out / 'adoption-units.json').write_text(json.dumps(same, ensure_ascii=False))
        with self.assertRaisesRegex(adoption.AdoptionError, 'comparison_context自相矛盾'):
            self.aggregate(same)

    def test_inventory_or_review_cannot_be_forged_after_compare(self):
        for key in ('raw_unit_inventory', 'denominator_review'):
            units = self.compare()
            if key == 'raw_unit_inventory':
                units[key][0]['text'] = 'forged metadata'
            else:
                units[key]['business_denominator_reviewed'] = True
            (self.out / 'adoption-units.json').write_text(json.dumps(units, ensure_ascii=False))
            with self.subTest(key=key), self.assertRaisesRegex(adoption.AdoptionError, key + '与当前来源'):
                self.aggregate(units)

    def test_raw_and_exclusion_counts_cannot_be_forged(self):
        self.save_profile()
        for key in ('raw_unit_count', 'excluded_non_content_count', 'excluded_builtin_count', 'excluded_profile_count'):
            units = self.compare(self.profile)
            units[key] = 0
            (self.out / 'adoption-units.json').write_text(json.dumps(units, ensure_ascii=False))
            with self.subTest(key=key), self.assertRaisesRegex(adoption.AdoptionError, key + '与实际'):
                self.aggregate(units)

    def test_old_rule_version_is_not_reinterpreted_as_reviewed_business_units(self):
        units = self.compare()
        units['rule_version'] = 'units-2026-10-24'
        (self.out / 'adoption-units.json').write_text(json.dumps(units, ensure_ascii=False))
        with contextlib.redirect_stderr(io.StringIO()):
            summary = self.aggregate(units)
        self.assertEqual(summary['rule_version'], 'units-2026-10-24')
        self.assertEqual(summary['denominator_review']['status'], 'legacy_not_reinterpreted')
        self.assertFalse(summary['business_denominator_reviewed'])
        self.save_profile()
        units = self.compare(self.profile)
        units['rule_version'] = 'units-2026-10-24'
        (self.out / 'adoption-units.json').write_text(json.dumps(units, ensure_ascii=False))
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaisesRegex(adoption.AdoptionError, '旧rule_version不能'):
            self.aggregate(units)

    def test_profile_output_alias_is_not_allowed(self):
        self.save_profile()
        before = self.profile.read_bytes()
        target = self.profile.parent / 'adoption-units.json'
        target.symlink_to(self.profile)
        with self.assertRaises(adoption.AdoptionError):
            with contextlib.redirect_stdout(io.StringIO()):
                adoption.compare(self.initial, self.final, self.profile.parent, exclusion_profile=self.profile)
        self.assertEqual(self.profile.read_bytes(), before)

    def test_readonly_recompute_matches_written_facts_and_creates_nothing(self):
        self.save_profile()
        units = self.compare(self.profile)
        expected = self.aggregate(units)
        for path in (self.out / 'adoption-summary.json', self.out / 'adoption-summary.md'):
            path.unlink()
        before = {str(path): path.read_bytes() for path in self.root.rglob('*') if path.is_file()}
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            actual = adoption.aggregate(self.out / 'adoption-units.json', self.out / 'judgements.json', write=False)
        self.assertEqual(actual, expected)
        self.assertEqual(stream.getvalue(), '')
        self.assertEqual(before, {str(path): path.read_bytes() for path in self.root.rglob('*') if path.is_file()})
        self.profile.write_text(self.profile.read_text() + '\n')
        with self.assertRaisesRegex(adoption.AdoptionError, 'profile已变更'):
            adoption.aggregate(self.out / 'adoption-units.json', self.out / 'judgements.json', write=False)

    def test_readonly_recompute_catches_final_concurrent_input_change(self):
        self.save_profile()
        units = self.compare(self.profile)
        self.aggregate(units)
        original_check = adoption.assert_unchanged

        def changing_check(read_set):
            self.profile.write_text(self.profile.read_text() + '\n')
            return original_check(read_set)

        with patch.object(adoption, 'assert_unchanged', side_effect=changing_check):
            with self.assertRaisesRegex(adoption.AdoptionError, '只读复算期间输入发生变化'):
                adoption.aggregate(self.out / 'adoption-units.json', self.out / 'judgements.json', write=False)

    def test_readonly_flag_does_not_accept_ambiguous_string(self):
        with self.assertRaisesRegex(adoption.AdoptionError, 'write必须是布尔值'):
            adoption.aggregate('unused.json', 'unused-judges.json', write='false')


class PercentagePrecision(unittest.TestCase):
    def test_five_out_of_seventy_three_is_rendered_once_as_six_point_eight(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            initial, final = root / 'initial.md', root / 'final.md'
            lines = ['业务规则%03d需要保留对应条件。' % i for i in range(73)]
            initial.write_text('\n'.join(lines))
            final.write_text('\n'.join(lines[:5]))
            with contextlib.redirect_stdout(io.StringIO()):
                adoption.compare(initial, final, root)
            units_path = root / 'adoption-units.json'
            units = json.loads(units_path.read_text())
            judge = {'units_sha256': hashlib.sha256(units_path.read_bytes()).hexdigest(),
                     'judgements': [{'id': row['id'], 'semantic': 'dropped', 'note': '合成精度试验：此条不在最终文本'}
                                    for row in units['units'] if not row['verbatim']]}
            judge_path = root / 'judges.json';judge_path.write_text(json.dumps(judge, ensure_ascii=False))
            with contextlib.redirect_stdout(io.StringIO()):
                result = adoption.aggregate(units_path, judge_path)
            self.assertEqual(result['总单元'], 73)
            self.assertEqual(result['逐字保留'], 5)
            self.assertEqual(result['文本采纳率'], 5 / 73)
            self.assertIn('**6.8%**', (root / 'adoption-summary.md').read_text())
            self.assertNotIn('6.9%', (root / 'adoption-summary.md').read_text())
            # Even a historical rounded value must not govern the current display.
            rounded = copy.deepcopy(result);rounded['文本采纳率'] = round(5 / 73, 4)
            self.assertIn('**6.8%**', adoption.render_md(rounded))


if __name__ == '__main__':
    unittest.main()
