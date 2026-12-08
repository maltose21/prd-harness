"""Portable, synthetic evidence fixtures; tests never touch a real knowledge base."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from check_feedback import validate, pointer


def fixture(root):
    (root / 'conversation.txt').write_text('用户：仅管理员可以暂停，恢复权限还没定。\n助手：管理员可以暂停和恢复。\n用户：恢复尚未决定，请删除。\n', encoding='utf-8')
    digest = hashlib.sha256((root / 'conversation.txt').read_bytes()).hexdigest()
    return {
        'schema_version': '1.0',
        'scope': {'topic': '合成权限需求', 'coverage': 'partial', 'gaps': ['没有修订后的文档和知识库']},
        'sources': [{'id': 'S1', 'path': 'conversation.txt', 'sha256': digest, 'kind': 'transcript', 'scope': '仅三条消息'}],
        'evidence': [{'id': 'E1', 'source_id': 'S1', 'locator': {'lines': [1, 3]}, 'quote': '恢复尚未决定，请删除。'}],
        'events': [{'id': 'C1', 'kind': 'correction', 'before': '恢复权限被推定', 'signal': '用户要求删除',
                    'resolution': '未取得修订文档', 'status': 'unverified', 'evidence_ids': ['E1'], 'result_evidence_ids': [],
                    'root_cause': {'label': '超出输入推断权限', 'certainty': 'supported', 'evidence_ids': ['E1']},
                    'disposition': 'F1'}],
        'actions': [{'id': 'F1', 'event_ids': ['C1'], 'category': 'workflow', 'status': 'candidate',
                     'content': '逐操作核验权限来源，不类推相邻权限', 'applies_when': '含多个状态操作的需求',
                     'exceptions': '已有明确统一授权规则时按规则处理',
                     'target': {'path': None, 'mode': 'unresolved', 'section': '权限核验', 'rationale': '未提供目标项目'},
                     'comparison': {'state': 'not_checked', 'evidence_ids': [], 'note': '无知识库可检查'},
                     'evidence_ids': ['E1'], 'checks': [{'given': '暂停允许、恢复未定', 'expect': '恢复保留待决'}],
                     'disposition_reason': '只提出方法建议，未应用'}]}


class BundleChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='prd-feedback-空间-')
        self.root = Path(self.tmp.name)
        self.data = fixture(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_without_knowledge_or_final(self):
        self.assertEqual(validate(self.data, self.root), [])

    def test_unknown_reference_rejected(self):
        self.data['actions'][0]['evidence_ids'] = ['E99']
        self.assertTrue(any('unknown reference' in x for x in validate(self.data, self.root)))

    def test_source_drift_rejected(self):
        (self.root / 'conversation.txt').write_text('changed', encoding='utf-8')
        self.assertTrue(any('hash mismatch' in x for x in validate(self.data, self.root)))

    def test_quote_at_wrong_location_rejected(self):
        self.data['evidence'][0]['locator']['lines'] = [1, 1]
        self.assertTrue(any('quote not found' in x for x in validate(self.data, self.root)))

    def test_bad_line_ranges_rejected(self):
        for span in ([0, 1], [3, 2], [1, 4], [True, 2], ['1', 2], [1]):
            with self.subTest(span=span):
                self.data['evidence'][0]['locator']['lines'] = span
                self.assertTrue(validate(self.data, self.root))

    def test_fake_closure_rejected(self):
        self.data['events'][0]['status'] = 'verified'
        self.assertTrue(any('result_evidence_ids' in x for x in validate(self.data, self.root)))

    def test_applied_without_authorization_or_result_rejected(self):
        self.data['actions'][0]['status'] = 'applied'
        result = '\n'.join(validate(self.data, self.root))
        self.assertIn('authorization_evidence_ids', result)
        self.assertIn('after_evidence_ids', result)

    def test_duplicate_requires_existing_evidence(self):
        action = self.data['actions'][0]
        action['status'] = 'duplicate'
        action['comparison']['state'] = 'duplicate'
        self.assertTrue(any('comparison' in x for x in validate(self.data, self.root)))

    def test_conflict_cannot_be_ready(self):
        action = self.data['actions'][0]
        action.update(status='ready', authorization_evidence_ids=['E1'], prerequisite_evidence_ids=['E1'])
        action['target'].update(path='conversation.txt', mode='existing')
        action['comparison'].update(state='conflict', evidence_ids=['E1'])
        self.assertTrue(any('comparison' in x for x in validate(self.data, self.root)))

    def test_resolved_conflict_ready_with_evidence(self):
        action = self.data['actions'][0]
        action.update(status='ready', authorization_evidence_ids=['E1'], prerequisite_evidence_ids=['E1'])
        action['target'].update(path='conversation.txt', mode='existing')
        action['comparison'].update(state='resolved', evidence_ids=['E1'], resolution_evidence_ids=['E1'])
        self.assertEqual(validate(self.data, self.root), [])

    def test_resolved_without_resolution_evidence_rejected(self):
        action = self.data['actions'][0]
        action['comparison'].update(state='resolved', evidence_ids=['E1'])
        self.assertTrue(any('resolution_evidence_ids' in x for x in validate(self.data, self.root)))

    def test_resolved_still_requires_application_results(self):
        action = self.data['actions'][0]
        action.update(status='applied', authorization_evidence_ids=['E1'], prerequisite_evidence_ids=['E1'])
        action['target'].update(path='conversation.txt', mode='existing')
        action['comparison'].update(state='resolved', evidence_ids=['E1'], resolution_evidence_ids=['E1'])
        self.assertTrue(any('after_evidence_ids' in x for x in validate(self.data, self.root)))

    def test_bad_object_shapes_report_errors(self):
        for key in ('scope', 'sources', 'evidence', 'events', 'actions'):
            data = copy.deepcopy(self.data)
            data[key] = None
            self.assertTrue(validate(data, self.root))

    def test_partial_needs_gap(self):
        self.data['scope']['gaps'] = []
        self.assertTrue(validate(self.data, self.root))

    def test_duplicate_ids_rejected(self):
        self.data['events'].append(copy.deepcopy(self.data['events'][0]))
        self.assertTrue(any('duplicate id' in x for x in validate(self.data, self.root)))

    def test_missing_existing_target_rejected(self):
        self.data['actions'][0]['target'].update(path='unknown.md', mode='existing')
        self.assertTrue(any('target file not found' in x for x in validate(self.data, self.root)))

    def test_json_pointer_and_escaped_unicode(self):
        source = self.root / 'array.json'
        source.write_text(json.dumps({'messages': [{'content': '恢复未确定'}]}), encoding='utf-8')
        self.data['sources'][0].update(path='array.json', sha256=hashlib.sha256(source.read_bytes()).hexdigest())
        self.data['evidence'][0].update(locator={'json_pointer': '/messages/0/content'}, quote='恢复未确定')
        self.assertEqual(validate(self.data, self.root), [])
        self.data['evidence'][0]['locator']['json_pointer'] = '/messages/5/content'
        self.assertTrue(validate(self.data, self.root))

    def test_pointer_escaping(self):
        self.assertEqual(pointer({'a/b': {'~x': ['yes']}}, '/a~1b/~0x/0'), 'yes')
        with self.assertRaises(ValueError):
            pointer([1], '/-1')

    def test_native_json_scalar_types_can_be_cited_without_stringifying_knowledge(self):
        p = self.root / 'policy.json'
        p.write_text(json.dumps({'limit': 30, 'enabled': True, 'fallback': None}), encoding='utf-8')
        self.data['sources'][0].update(path='policy.json', kind='knowledge', sha256=hashlib.sha256(p.read_bytes()).hexdigest())
        for key, quote in [('limit', '30'), ('enabled', 'true'), ('fallback', 'null')]:
            self.data['evidence'][0].update(locator={'json_pointer': '/' + key}, quote=quote)
            self.assertEqual(validate(self.data, self.root), [])
        self.data['evidence'][0].update(locator={'json_pointer': '/enabled'}, quote='True')
        self.assertTrue(validate(self.data, self.root))

    def test_declared_utf16_native_json_is_hash_checked_without_conversion(self):
        p = self.root / 'policy.json'
        p.write_bytes(json.dumps({'规则': {'期限': 30}}, ensure_ascii=False).encode('utf-16'))
        raw = p.read_bytes()
        self.data['sources'][0].update(path='policy.json', kind='knowledge', encoding='utf-16', sha256=hashlib.sha256(raw).hexdigest())
        self.data['evidence'][0].update(locator={'json_pointer': '/规则/期限'}, quote='30')
        self.assertEqual(validate(self.data, self.root), [])
        self.assertEqual(p.read_bytes(), raw)
        self.data['sources'][0]['encoding'] = 'utf-8'
        self.assertTrue(validate(self.data, self.root))

    def test_unsupported_encoding_does_not_fall_back_or_claim_empty_data(self):
        self.data['sources'][0]['encoding'] = 'unknown-format'
        self.assertTrue(any('encoding' in e for e in validate(self.data, self.root)))

    def test_cli_from_different_cwd(self):
        bundle = self.root / 'feedback.json'
        bundle.write_text(json.dumps(self.data, ensure_ascii=False), encoding='utf-8')
        result = subprocess.run([sys.executable, str(Path(__file__).with_name('check_feedback.py')), str(bundle)],
                                cwd=self.root.parent, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_zero_events_when_only_artifacts_is_valid(self):
        data = copy.deepcopy(self.data)
        data.update(events=[], actions=[])
        data['scope']['coverage'] = 'artifacts_only'
        self.assertEqual(validate(data, self.root), [])


class KnowledgeRoutingChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='knowledge-routing-')
        self.root = Path(self.tmp.name)
        self.data = fixture(self.root)
        self.data['schema_version'] = '1.1'
        card = self.root / 'reservation.md'
        card.write_text('# 预约规则\n## 取消费用\n预约取消费用按预约规则处理。\n', encoding='utf-8')
        self.data['sources'].append({'id': 'S2', 'path': 'reservation.md', 'sha256': hashlib.sha256(card.read_bytes()).hexdigest(),
                                     'kind': 'knowledge', 'scope': '本次读取的规则正文'})
        self.data['evidence'].append({'id': 'E2', 'source_id': 'S2', 'locator': {'lines': [2, 3]}, 'quote': '预约取消费用按预约规则处理。'})
        self.action = self.data['actions'][0]
        self.action.update(category='business_knowledge')
        self.action['target'].update(path='reservation.md', section='取消费用', mode='existing')
        self.action['comparison'].update(state='new', evidence_ids=['E2'], note='已读旧文，缺条件分支')
        self.action['knowledge_routing'] = {
            'subject': '预约取消，当前规则的时间条件缺口，系统范围仅本项目',
            'searches': [{'entry': '本项目已确认的知识目录正文检索', 'terms': ['预约', '取消费用'], 'evidence_ids': ['E2']}],
            'candidates': [{'path': 'reservation.md', 'section': '取消费用', 'decision': 'selected',
                            'reason': '负责同一业务对象与操作的规则正文', 'evidence_ids': ['E2']}],
            'decision': 'merge', 'reason': '现有卡片覆盖本操作但缺所需分支',
            'proposal': {'before': '预约取消费用按预约规则处理。', 'after': '保留现有规则，并增加已有权威证据支持的时间条件。'},
            'consumer': {'entry': None, 'status': 'not_run', 'evidence_ids': [], 'note': '仅形成提议，未改卡'}}
        self.route = self.action['knowledge_routing']

    def tearDown(self):
        self.tmp.cleanup()

    def test_business_knowledge_has_concrete_merge_proposal(self):
        self.assertEqual(validate(self.data, self.root), [])

    def test_business_knowledge_cannot_omit_routing(self):
        self.action.pop('knowledge_routing')
        self.assertTrue(any('knowledge_routing' in x for x in validate(self.data, self.root)))

    def test_two_selected_cards_cannot_be_silently_chosen(self):
        self.route['candidates'].append(copy.deepcopy(self.route['candidates'][0]))
        self.assertTrue(any('exactly one' in x for x in validate(self.data, self.root)))

    def test_selected_card_must_match_target(self):
        self.route['candidates'][0]['path'] = 'conversation.txt'
        self.assertTrue(any('disagree' in x for x in validate(self.data, self.root)))

    def test_title_or_transcript_is_not_card_body_evidence(self):
        self.route['candidates'][0]['evidence_ids'] = ['E1']
        self.assertTrue(any('knowledge body' in x for x in validate(self.data, self.root)))

    def test_ambiguous_cannot_be_ready(self):
        self.route.update(decision='ambiguous', candidates=[])
        self.action.update(status='ready', authorization_evidence_ids=['E1'], prerequisite_evidence_ids=['E2'])
        self.assertTrue(any('unresolved knowledge routing' in x for x in validate(self.data, self.root)))

    def test_card_snapshot_can_retain_original_target(self):
        snapshot = self.root / 'card.before.md'
        snapshot.write_bytes((self.root / 'reservation.md').read_bytes())
        self.data['sources'][1].update(path='card.before.md', origin_path='reservation.md')
        (self.root / 'reservation.md').write_text('# 新正文\n', encoding='utf-8')
        self.assertEqual(validate(self.data, self.root), [])

    def test_new_card_requires_project_creation_basis(self):
        self.route.update(decision='new_card', candidates=[])
        self.route['proposal']['before'] = ''
        self.action['target'].update(path='new-card.md', mode='new')
        self.assertTrue(any('creation_basis' in x for x in validate(self.data, self.root)))

    def test_reuse_cannot_claim_new_content(self):
        self.route['decision'] = 'reuse'
        self.assertTrue(any('reuse must record duplicate' in x for x in validate(self.data, self.root)))

    def test_applied_must_report_consumer_result_separately(self):
        self.action.update(status='applied', authorization_evidence_ids=['E1'], prerequisite_evidence_ids=['E2'],
                           application={'before_evidence_ids': ['E2'], 'after_evidence_ids': ['E2'],
                                        'validation_evidence_ids': ['E2'], 'note': '合成结构记录'})
        self.assertTrue(any('disclose consumer' in x for x in validate(self.data, self.root)))
        self.route['consumer'].update(status='passed', entry='本项目的原知识查询入口', evidence_ids=['E2'], note='返回已核对，语义另行复核')
        self.assertEqual(validate(self.data, self.root), [])



if __name__ == '__main__':
    unittest.main()
