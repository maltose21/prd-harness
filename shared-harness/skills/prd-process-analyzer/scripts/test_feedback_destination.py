"""Destination admission protects native routing without prescribing a store."""
import copy
from pathlib import Path
import tempfile
import unittest

from check_feedback import validate
from test_feedback_bundle import fixture


class DestinationAdmission(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='native-routing-')
        self.root = Path(self.tmp.name)
        self.data = fixture(self.root)
        self.action = self.data['actions'][0]
        self.action['target'].update(path='team-handbook.md', mode='new')
        self.action['comparison'].update(state='new')
        self.action['destination_proof'] = {
            'audience': '负责需求编写和复核的人',
            'consumer_entry': '项目已有写作约定入口',
            'reason': '此条是方法规则，读者在写作前会加载此入口',
            'knowledge_kind': 'methodology', 'repository_kind': 'mixed',
            'storage_kind': 'local_file', 'entry_evidence_ids': ['E1'],
            'metadata_selection': {'mode': 'not_applicable'},
        }

    def tearDown(self):
        self.tmp.cleanup()

    def errors(self):
        return '\n'.join(validate(self.data, self.root, require_destination=True))

    def test_local_methodology_has_no_mandatory_product_metadata(self):
        self.assertEqual(self.errors(), '')

    def test_concrete_proposal_requires_reader_and_entry(self):
        del self.action['destination_proof']
        self.assertIn('destination_proof', self.errors())

    def test_unresolved_proposal_keeps_unknown_destination(self):
        del self.action['destination_proof']
        self.action['target'].update(path=None, mode='unresolved')
        self.action['comparison'].update(state='not_checked')
        self.assertEqual(self.errors(), '')

    def test_method_cannot_default_to_product_only_store(self):
        self.action['destination_proof']['repository_kind'] = 'business_domain'
        self.assertIn('product/domain-only', self.errors())

    def test_remote_metadata_must_be_selected_explicitly(self):
        proof = self.action['destination_proof']
        proof['storage_kind'] = 'remote_record'
        self.assertIn('cannot be silently', self.errors())
        proof['metadata_selection'] = {'mode': 'explicit', 'values': {'collection': 'team-methods'},
                                       'evidence_ids': ['E1']}
        self.assertEqual(self.errors(), '')

    def test_observed_unassociated_support_is_allowed(self):
        proof = self.action['destination_proof']
        proof['storage_kind'] = 'remote_record'
        proof['metadata_selection'] = {'mode': 'unassociated', 'supported': True, 'evidence_ids': ['E1']}
        self.assertEqual(self.errors(), '')
        proof['metadata_selection']['supported'] = False
        self.assertIn('observed native support', self.errors())

    def test_first_default_node_and_fabricated_entry_are_rejected(self):
        for metadata in ({'mode': 'first'}, {'mode': 'explicit', 'values': {}, 'evidence_ids': ['E1']}):
            self.action['destination_proof']['metadata_selection'] = metadata
            self.assertTrue(self.errors())
        self.action['destination_proof']['metadata_selection'] = {'mode': 'not_applicable'}
        self.action['destination_proof']['entry_evidence_ids'] = ['nonexistent']
        self.assertIn('unknown reference', self.errors())

    def test_business_retrieval_fix_may_belong_in_business_index(self):
        self.action['category'] = 'retrieval'
        proof = self.action['destination_proof']
        proof.update(knowledge_kind='business_rule', repository_kind='business_domain')
        self.assertEqual(self.errors(), '')

    def test_business_fact_and_project_decision_have_distinct_roles(self):
        for category, kind in [('business_knowledge', 'business_rule'), ('project_decision', 'project_decision')]:
            with self.subTest(category=category):
                self.action['category'] = category
                self.assertTrue(self.errors())
                self.action['destination_proof']['knowledge_kind'] = kind
                self.assertEqual(self.errors(), '')
                self.action['destination_proof']['knowledge_kind'] = 'methodology'

    def test_legacy_validator_does_not_claim_destination_admission(self):
        data = copy.deepcopy(self.data)
        del data['actions'][0]['destination_proof']
        self.assertEqual(validate(data, self.root), [])
        self.assertTrue(validate(data, self.root, require_destination=True))


if __name__ == '__main__':
    unittest.main()
