"""Raw citations, stale assertions and cognition/expression are different checks."""
import contextlib
import copy
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from evidence_guard import EvidenceError, review_binding, validate_evidence
import process_score


def fixture(root):
    paths = {'requirements.md': '职责：团队甲、团队乙。\n动作由系统B执行。\n',
             'draft.md': '动作由系统A执行。\n消息传商家标识和商品标识。\n',
             'final.md': '动作由系统B执行。\n商家标识为vendorKey。\n'}
    sources, evidence = [], []
    for index, (name, text) in enumerate(paths.items(), 1):
        path = root / name
        path.write_text(text, encoding='utf-8')
        sources.append({'id': 'S%d' % index, 'path': name, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
        evidence.append({'id': 'E%d' % index, 'source_id': 'S%d' % index,
                         'locator': {'lines': [1, 1]}, 'quote': text.splitlines()[0]})
    item = {'id': 'P1', 'kind': 'wrong_decision', 'evidence': '初稿执行归属与核实后规则不一致',
            'prior_state': 'incorrect', 'evidence_refs': ['E1', 'E2', 'E3'],
            'before_evidence_refs': ['E2'], 'after_evidence_refs': ['E3']}
    data = {'prd_id': 'SYNTHETIC', 'sources': sources, 'evidence': evidence, 'judgements': [item]}
    approve(item, data)
    return data


def approve(item, data):
    item['support_review'] = {'verdict': 'supported', 'rationale': '已分别重读原始需求、当时初稿与修订原文。',
                              'binding': review_binding(item, data)}


class EvidenceGuards(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='source evidence 空间 ')
        self.root = Path(self.tmp.name)
        self.data = fixture(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_true_raw_quotes_have_limited_receipt_not_semantic_certificate(self):
        receipt = validate_evidence(self.data, self.root, required=True)
        self.assertEqual(receipt['status'], 'references_verified')
        self.assertIn('不证明业务推论', receipt['limits'])

    def test_keyword_overlap_cannot_validate_fabricated_quote(self):
        self.data['evidence'][0]['quote'] = '团队甲不负责团队乙'
        approve(self.data['judgements'][0], self.data)
        with self.assertRaisesRegex(EvidenceError, 'quote不在指定原文'):
            validate_evidence(self.data, self.root, required=True)

    def test_real_quote_with_unsupported_inference_cannot_be_marked_ready(self):
        review = self.data['judgements'][0]['support_review']
        review.update(verdict='unsupported', rationale='共同责任行不支持“不负责另一团队”的推论。')
        with self.assertRaisesRegex(EvidenceError, '支持未复核'):
            validate_evidence(self.data, self.root, required=True)

    def test_changed_assertion_or_source_cannot_reuse_old_support_review(self):
        self.data['judgements'][0]['evidence'] = '改变了原结论'
        with self.assertRaisesRegex(EvidenceError, '绑定过期'):
            validate_evidence(self.data, self.root, required=True)
        approve(self.data['judgements'][0], self.data)
        (self.root / 'draft.md').write_text('并发修改', encoding='utf-8')
        with self.assertRaisesRegex(EvidenceError, 'SHA256'):
            validate_evidence(self.data, self.root, required=True)

    def test_bad_line_or_unknown_reference_is_not_missing_zero(self):
        for mutate in [lambda d: d['evidence'][0].update(locator={'lines': [90, 91]}),
                       lambda d: d['judgements'][0].update(evidence_refs=['UNKNOWN'])]:
            data = copy.deepcopy(self.data)
            mutate(data)
            with self.assertRaises(EvidenceError):
                validate_evidence(data, self.root, required=True)

    def test_expression_known_in_working_draft_cannot_be_charged_as_wrong_decision(self):
        item = self.data['judgements'][0]
        item['prior_state'] = 'correct_but_not_presented'
        approve(item, self.data)
        with self.assertRaisesRegex(EvidenceError, '认知错误'):
            validate_evidence(self.data, self.root, required=True)
        item['kind'] = 'ai_expression_corrected'
        approve(item, self.data)
        validate_evidence(self.data, self.root, required=True)

    def test_fixed_and_once_right_require_both_versions_not_only_final(self):
        for evolution in ['fixed_later', 'incomplete_later', 'once_right']:
            item = {'id': 'CP1', 'status': 'correct', 'evolution': evolution, 'evidence_refs': ['E3']}
            data = dict(self.data, judgements=[], changepoints=[item])
            approve(item, data)
            with self.subTest(evolution=evolution), self.assertRaisesRegex(EvidenceError, 'before_evidence_refs'):
                validate_evidence(data, self.root, required=True)

    def test_native_json_pointer_and_declared_encoding(self):
        path = self.root / 'native.json'
        path.write_bytes(json.dumps({'a/b': {'enabled': True}}, ensure_ascii=False).encode('utf-16'))
        data = {'sources': [{'id': 'N', 'path': path.name, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                             'encoding': 'utf-16'}],
                'evidence': [{'id': 'NE', 'source_id': 'N', 'locator': {'json_pointer': '/a~1b/enabled'}, 'quote': 'true'}]}
        self.assertEqual(validate_evidence(data, self.root, required=True)['evidence_count'], 1)
        data['sources'][0]['encoding'] = 'unknown'
        with self.assertRaises(EvidenceError):
            validate_evidence(data, self.root, required=True)

    def test_legacy_missing_index_is_explicit_and_strict_refuses(self):
        self.assertEqual(validate_evidence({'judgements': []}, self.root)['status'], 'legacy_unverified')
        with self.assertRaises(EvidenceError):
            validate_evidence({'judgements': []}, self.root, required=True)

    def test_process_cli_binds_input_weights_and_raw_references(self):
        path = self.root / 'process-judgements.json'
        path.write_text(json.dumps(self.data, ensure_ascii=False), encoding='utf-8')
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(process_score.main([str(path), '--require-evidence']), 0)
        result = json.loads((self.root / 'process-scored.json').read_text())
        self.assertEqual(result['input_sha256'], hashlib.sha256(path.read_bytes()).hexdigest())
        self.assertEqual(result['evidence_check']['status'], 'references_verified')
        self.assertIn('resolved_weights', result)
        before = (self.root / 'process-scored.json').read_bytes()
        self.data['evidence'][0]['quote'] = '团队甲不负责团队乙'
        path.write_text(json.dumps(self.data, ensure_ascii=False), encoding='utf-8')
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(process_score.main([str(path), '--require-evidence']), 2)
        self.assertEqual((self.root / 'process-scored.json').read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
