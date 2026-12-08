"""Bounded accounting, forward coverage and real-source strict CLI regressions."""
import contextlib
import copy
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import score as scorer
from evidence_guard import review_binding


def item(ident, evolution='once_right', status='correct', level='big', **fields):
    result = {'id': ident, 'title': '业务断言 ' + ident, 'status': status, 'level': level,
              'verdict': 'ai_initial', 'confidence': 'high', 'evidence': '原始业务证据'}
    if evolution is not None:
        result['evolution'] = evolution
    result.update(fields)
    return result


def score(items, **fields):
    data = {'mode': 'with_baseline', 'prd_id': 'SYNTHETIC', 'changepoints': items}
    data.update(fields)
    mode = scorer.validate(data)
    weights, full, _ = scorer.resolve_weights(data, None, str(Path(scorer.__file__).parent))
    return scorer.score(data, weights, full, mode)


def real_fixture(root, evolution='incomplete_later'):
    for name, text in [('requirements.md', '本期要求服务A生成凭据。\n凭据有效期必须为10分钟。\n'),
                       ('first.md', '服务A生成凭据，有效期随后补齐。\n'),
                       ('final.md', '服务A生成凭据，有效期为10分钟。\n')]:
        (root / name).write_text(text, encoding='utf-8')
    data = {'mode': 'with_baseline', 'prd_id': 'SYNTHETIC', 'sources': [], 'evidence': [],
            'changepoints': [item('C1', evolution, evidence_refs=['E1', 'E3'], before_evidence_refs=['E2'],
                                 after_evidence_refs=['E3'], repair_group='credential-lifetime')]}
    for sid, name, role in [('REQ', 'requirements.md', 'requirements'), ('FIRST', 'first.md', 'initial'),
                            ('FINAL', 'final.md', 'final')]:
        data['sources'].append({'id': sid, 'path': name, 'role': role,
                                'sha256': hashlib.sha256((root / name).read_bytes()).hexdigest()})
    for eid, sid, quote, span in [('E1', 'REQ', '本期要求服务A生成凭据。\n凭据有效期必须为10分钟。', [1, 2]),
                                  ('E2', 'FIRST', '服务A生成凭据，有效期随后补齐。', [1, 1]),
                                  ('E3', 'FINAL', '服务A生成凭据，有效期为10分钟。', [1, 1])]:
        data['evidence'].append({'id': eid, 'source_id': sid, 'locator': {'lines': span}, 'quote': quote})
    data['requirement_coverage'] = {'schema': 'prd-changepoint-scorer/coverage/v1', 'scope': 'complete',
        'inventory_evidence_refs': ['E1'], 'requirements': [
            {'id': 'REQ1', 'text': '生成带有效期的凭据', 'source_evidence_refs': ['E1'],
             'state': 'covered', 'changepoint_ids': ['C1'], 'result_evidence_refs': ['E3'],
             'rationale': '本合成输入的两行要求作为同一个可验业务单元核对'}]}
    candidate = data['changepoints'][0]
    candidate['support_review'] = {'verdict': 'supported', 'rationale': '对照实际初稿/终稿，初稿方向正确但缺有效期细节',
                                   'binding': review_binding(candidate, data)}
    return data


class NormalizedAccounting(unittest.TestCase):
    def test_new_default_and_evolution_states_are_distinct(self):
        once = score([item('C')]); incomplete = score([item('C', 'incomplete_later')]); fixed = score([item('C', 'fixed_later')])
        self.assertEqual(once['scoring_policy'], 'normalized-v2')
        self.assertEqual((once['independent_gross'], incomplete['independent_gross'], fixed['independent_gross']), (100, 78, 40))
        self.assertLess(incomplete['net_detail']['rescue'], fixed['net_detail']['rescue'])
        self.assertNotEqual(incomplete['net_detail']['earn'], fixed['net_detail']['earn'])

    def test_correct_does_not_mean_once_right(self):
        result = score([item('C', 'incomplete_later')])
        self.assertEqual(result['rows'][0]['status'], 'correct')
        self.assertEqual(result['rows'][0]['evolution'], 'incomplete_later')

    def test_fine_rules_earn_within_fixed_parent_budget(self):
        result = score([item('C', rules=[item('R', level='rule')])])
        component = result['net_detail']['components'][1]
        self.assertEqual(component['earn'], 50)
        self.assertEqual(sum(c['budget'] for c in result['net_detail']['components']), 100)
        self.assertEqual(result['independent_gross'], 100)

    def test_refinement_does_not_increase_fixed_group_rescue_or_rewards(self):
        totals = []
        for count in [1, 2, 8, 100]:
            result = score([item('C', 'fixed_later', rules=[item('R%d' % i, 'fixed_later', level='rule') for i in range(count)])])
            totals.append((result['net_detail']['earn'], result['net_detail']['rescue'], result['independent_gross']))
            self.assertEqual(len(result['net_detail']['repair_charges'][0]['member_ids']), count + 1)
        self.assertEqual(totals, [(50, 5, 45)] * 4)

    def test_child_only_repairs_also_remain_invariant_under_refinement(self):
        for count in [1, 2, 8]:
            result = score([item('C', rules=[item('R%d' % i, 'fixed_later', level='rule') for i in range(count)])])
            self.assertEqual((result['net_detail']['earn'], result['net_detail']['rescue']), (75, 5))

    def test_cross_parent_same_group_charged_once_and_all_members_retained(self):
        result = score([item('C1', 'fixed_later', repair_group='same-root-cause'),
                        item('C2', 'fixed_later', repair_group='same-root-cause')])
        charges = result['net_detail']['repair_charges']
        self.assertEqual(len(charges), 1)
        self.assertEqual(set(charges[0]['member_ids']), {'C1', 'C2'})
        self.assertEqual(charges[0]['amount'], 5)
        self.assertEqual(sum(c['rescue_charged'] for c in result['net_detail']['components']), 5)
        self.assertEqual(sum(c['rescue_charged'] == 0 for c in result['net_detail']['components']), 1)

    def test_parent_and_child_final_defects_stay_within_total_budget(self):
        result = score([item('C', None, 'wrong', rules=[item('R%d' % i, None, 'wrong', 'rule') for i in range(100)])])
        self.assertEqual(result['total_deduction_ai'], 100)
        self.assertEqual(result['score'], 0)
        self.assertEqual(result['net_detail']['defect'], 100)

    def test_unknown_rule_evolution_and_final_only_do_not_become_zero_net(self):
        for evolution in [None, 'unknown']:
            result = score([item('C', rules=[item('R', evolution, level='rule')])])
            self.assertIsNone(result['independent_gross'])
            self.assertEqual(result['net_detail']['unknown_evolution_ids'], ['R'])
        self.assertIsNone(score([item('C')], mode='final_only')['independent_gross'])
        self.assertIsNone(score([item('C', None, 'needs_human')])['independent_gross'])

    def test_legacy_requires_explicit_policy_and_cannot_misprice_incomplete(self):
        legacy = score([item('C', 'fixed_later')], scoring_policy='legacy-v1')
        self.assertEqual((legacy['scoring_policy'], legacy['independent_gross']), ('legacy-v1', -10))
        with self.assertRaisesRegex(scorer.ScoreError, '不支持incomplete_later'):
            score([item('C', 'incomplete_later')], scoring_policy='legacy-v1')

    def test_missing_forward_inventory_warns_even_for_all_correct(self):
        result = score([item('C')])
        self.assertEqual(result['coverage_receipt']['status'], 'not_provided')
        self.assertTrue(any('零漏' in warning for warning in result['warnings']))
        with self.assertRaisesRegex(scorer.ScoreError, '缺少原始需求'):
            data = {'mode': 'with_baseline', 'changepoints': [item('C')]}
            weights, full, _ = scorer.resolve_weights(data, None, str(Path(scorer.__file__).parent))
            scorer.score(data, weights, full, scorer.validate(data), require_coverage=True)

    def test_malformed_decision_shapes_are_friendly_rejections(self):
        for fields in [{'mode': []}, {'changepoints': [None]},
                       {'changepoints': [item('C', [], 'correct')]},
                       {'changepoints': [item('C', None, 'needs_human', rules=[None])]}]:
            data = {'mode': 'with_baseline', 'changepoints': [item('C')]}
            data.update(fields)
            with self.subTest(fields=fields), self.assertRaises(scorer.ScoreError):
                scorer.validate(data)


class ForwardCoverageAndSources(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='scoring source 空间 ')
        self.root = Path(self.tmp.name)
        self.data = real_fixture(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def cli(self, data=None, *extra):
        path = self.root / 'changepoints.json'
        path.write_text(json.dumps(data or self.data, ensure_ascii=False, indent=2), encoding='utf-8')
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            code = scorer.main([str(path), '--require-coverage', '--require-evidence'] + list(extra))
        return code

    def test_strict_real_sources_positive_and_input_binding(self):
        self.assertEqual(self.cli(), 0)
        result = json.loads((self.root / 'scored.json').read_text())
        self.assertEqual(result['evidence_check']['status'], 'references_verified')
        self.assertEqual(result['input_sha256'], hashlib.sha256((self.root / 'changepoints.json').read_bytes()).hexdigest())
        self.assertEqual(result['coverage_receipt']['status'], 'declared_coverage_consistent')

    def test_final_only_cannot_stand_in_for_original_and_earlier_versions(self):
        data = copy.deepcopy(self.data)
        cp = data['changepoints'][0]
        cp.update(evidence_refs=['E3'], before_evidence_refs=['E3'])
        data['requirement_coverage']['inventory_evidence_refs'] = ['E3']
        data['requirement_coverage']['requirements'][0]['source_evidence_refs'] = ['E3']
        cp['support_review']['binding'] = review_binding(cp, data)
        self.assertEqual(self.cli(data), 2)

    def test_forward_inventory_exposes_unmapped_requirement(self):
        self.data['requirement_coverage']['requirements'].append({'id': 'REQ2', 'text': '独立要求尚未覆盖',
            'source_evidence_refs': ['E1'], 'state': 'missed', 'changepoint_ids': [],
            'result_evidence_refs': [], 'rationale': '已有原始需求条目，不得从终版列表丢掉它'})
        self.assertEqual(self.cli(), 2)
        self.assertFalse((self.root / 'scored.json').exists())

    def test_missing_and_unknown_requirements_map_to_real_statuses(self):
        for state in ['missed', 'needs_human']:
            data = copy.deepcopy(self.data)
            source = self.root / 'requirements.md'
            source.write_text('本期要求服务A生成凭据。\n凭据有效期必须为10分钟。\n凭据还应记录用途，格式另见定义页。\n')
            data['sources'][0]['sha256'] = hashlib.sha256(source.read_bytes()).hexdigest()
            data['evidence'].append({'id': 'E4', 'source_id': 'REQ', 'locator': {'lines': [3, 3]},
                                     'quote': '凭据还应记录用途，格式另见定义页。'})
            data['requirement_coverage']['inventory_evidence_refs'] = ['E1', 'E4']
            data['changepoints'].append(item('C2', None, state, attribution='ai',
                                            title='凭据用途记录', evidence_refs=['E4', 'E3']))
            data['requirement_coverage']['requirements'].append({'id': 'REQ2', 'text': '凭据记录用途',
                'source_evidence_refs': ['E4'], 'state': state, 'changepoint_ids': ['C2'],
                'result_evidence_refs': [], 'rationale': '终版只有生成与有效期，没有用途记录；用途格式定义页未提供'})
            if state == 'missed':
                cp = data['changepoints'][1]
                cp['support_review'] = {'verdict': 'supported', 'rationale': '按完整终稿核对，原始用途记录要求未覆盖',
                                        'binding': review_binding(cp, data)}
            else:
                data['requirement_coverage'].update(scope='partial', gaps=['用途格式定义页不可读'])
            first = data['changepoints'][0]
            first['support_review']['binding'] = review_binding(first, data)
            self.assertEqual(self.cli(data), 0)
            result = json.loads((self.root / 'scored.json').read_text())
            self.assertEqual(result['coverage_receipt']['counts'][state], 1)

    def test_redundant_item_maps_to_original_scope_constraint_without_being_hidden(self):
        data = copy.deepcopy(self.data)
        for name, text in [('requirements.md', '本期不允许生成账单。\n'),
                           ('first.md', '生成账单。\n'), ('final.md', '生成账单。\n')]:
            (self.root / name).write_text(text)
        for source in data['sources']:
            source['sha256'] = hashlib.sha256((self.root / source['path']).read_bytes()).hexdigest()
        for evidence, quote in zip(data['evidence'], ['本期不允许生成账单。', '生成账单。', '生成账单。']):
            evidence.update(locator={'lines': [1, 1]}, quote=quote)
        cp = data['changepoints'][0]
        cp.update(status='redundant', evolution=None, title='额外生成账单')
        req = data['requirement_coverage']['requirements'][0]
        req.update(text='本期不生成账单', rationale='原始范围明确排除账单，终稿仍增加该操作，记录为冗余')
        cp['support_review'].update(rationale='原文范围明确禁止账单，终稿仍出现账单生成', binding=review_binding(cp, data))
        self.assertEqual(self.cli(data), 0)
        result = json.loads((self.root / 'scored.json').read_text())
        self.assertEqual(result['rows'][0]['status'], 'redundant')
        self.assertGreater(result['total_deduction_ai'], 0)

    def test_partial_scope_needs_concrete_gap_and_unknown_item(self):
        self.data['requirement_coverage'].update(scope='partial', gaps=['定义页不可访问'])
        self.assertEqual(self.cli(), 2)

    def test_stale_source_or_changed_assertion_rejects_and_preserves_old_results(self):
        self.assertEqual(self.cli(), 0)
        before = (self.root / 'scored.json').read_bytes()
        self.data['changepoints'][0]['title'] = '新的未复核断言'
        self.assertEqual(self.cli(), 2)
        self.assertEqual((self.root / 'scored.json').read_bytes(), before)
        self.data = real_fixture(self.root)
        (self.root / 'first.md').write_text('并发新版本')
        self.assertEqual(self.cli(), 2)
        self.assertEqual((self.root / 'scored.json').read_bytes(), before)

    def test_once_right_also_requires_actual_before_and_after(self):
        data = real_fixture(self.root, evolution='once_right')
        del data['changepoints'][0]['before_evidence_refs']
        cp = data['changepoints'][0]
        cp['support_review']['binding'] = review_binding(cp, data)
        self.assertEqual(self.cli(data), 2)

    def test_output_cannot_replace_input_or_source(self):
        original = (self.root / 'first.md').read_bytes()
        self.assertEqual(self.cli(None, '--out-json', str(self.root / 'first.md')), 2)
        self.assertEqual((self.root / 'first.md').read_bytes(), original)

    def test_source_change_between_evidence_review_and_write_is_rejected(self):
        from artifact_io import write_outputs
        def concurrent(outputs, **kwargs):
            (self.root / 'first.md').write_text('外部并发修改')
            return write_outputs(outputs, **kwargs)
        with patch('artifact_io.write_outputs', side_effect=concurrent):
            self.assertEqual(self.cli(), 2)
        self.assertEqual((self.root / 'first.md').read_text(), '外部并发修改')
        self.assertFalse((self.root / 'scored.json').exists())


if __name__ == '__main__':
    unittest.main()
