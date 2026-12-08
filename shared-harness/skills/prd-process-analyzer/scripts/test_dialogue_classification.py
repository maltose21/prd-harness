"""Evidence-consistency guards, not a keyword-based semantic classifier."""
import contextlib
import copy
import io
import json
from pathlib import Path
import tempfile
import unittest

import dialogue_check as dialogue


def reviewed(round_no=2, bucket='correction', effect='corrects_ai', stance='settled', needed=None):
    prior = {'stance': stance, 'text': '本系统直接执行动作A。', 'evidence': 'generation.jsonl:L2'}
    if stance in ('none', 'unavailable'):
        prior.update(text=None, evidence=None)
    if stance == 'open_question':
        prior['text'] = '动作A由哪个系统执行？材料尚未确定。'
    review = {'prior_ai': prior, 'user_effect': effect,
              'reason': '对照前文AI立场与本轮用户作用后判定。', 'issue_id': 'system-boundary'}
    if needed is not None:
        review['question_needed'] = needed
    if effect == 'changes_requirement':
        review['previous_user_decision_evidence'] = 'generation.jsonl:L1'
    return {'round': round_no, 'bucket': bucket, 'summary': '本轮系统边界互动',
            'evidence': 'generation.jsonl:L3', 'classification': review}


def bundle(rows):
    return {'prd_id': 'SYNTHETIC', 'rounds': rows, 'excluded': []}


class ClassificationGuards(unittest.TestCase):
    def test_wrong_boundary_cannot_be_labelled_clarification(self):
        row = reviewed(bucket='clarification')
        with self.assertRaisesRegex(dialogue.DialogueCheckError, 'corrects_ai.*应为correction'):
            dialogue.validate(bundle([row]), require_classification=True)

    def test_wrong_premise_in_question_still_has_correction_priority(self):
        row = reviewed(stance='open_question')
        row['classification']['prior_ai']['text'] = '既然动作A由本系统执行，失败重试几次？'
        dialogue.validate(bundle([row]), require_classification=True)
        row['bucket'] = 'clarification'
        with self.assertRaises(dialogue.DialogueCheckError):
            dialogue.validate(bundle([row]))

    def test_legitimate_gap_stays_clarification_and_is_not_forced_to_correction(self):
        row = reviewed(bucket='clarification', effect='answers_gap', stance='open_question', needed=True)
        dialogue.validate(bundle([row]), require_classification=True)
        row['bucket'] = 'correction'
        with self.assertRaisesRegex(dialogue.DialogueCheckError, '应为clarification'):
            dialogue.validate(bundle([row]), require_classification=True)

    def test_answering_gap_requires_open_question_not_settled_claim(self):
        row = reviewed(bucket='clarification', effect='answers_gap', needed=True)
        with self.assertRaisesRegex(dialogue.DialogueCheckError, '真实未决问题'):
            dialogue.validate(bundle([row]), require_classification=True)

    def test_avoidable_question_is_other(self):
        row = reviewed(bucket='other', effect='answers_gap', stance='open_question', needed=False)
        dialogue.validate(bundle([row]), require_classification=True)
        row['bucket'] = 'clarification'
        with self.assertRaisesRegex(dialogue.DialogueCheckError, '应为other'):
            dialogue.validate(bundle([row]))

    def test_changes_and_independent_context_do_not_inflate_corrections(self):
        for effect, stance in [('changes_requirement', 'settled'), ('adds_context', 'settled'), ('selects_option', 'open_question'), ('progresses', 'none')]:
            row = reviewed(bucket='other', effect=effect, stance=stance)
            with self.subTest(effect=effect):
                dialogue.validate(bundle([row]), require_classification=True)
        row = reviewed(bucket='other', effect='changes_requirement')
        del row['classification']['previous_user_decision_evidence']
        with self.assertRaisesRegex(dialogue.DialogueCheckError, 'previous_user_decision_evidence'):
            dialogue.validate(bundle([row]))

    def test_repeated_boundary_corrections_count_rounds_not_unique_issue_ids(self):
        rows = [reviewed(round_no=i) for i in [2, 3, 4]]
        rows.append(reviewed(round_no=5, bucket='clarification', effect='answers_gap', stance='open_question', needed=True))
        dialogue.validate(bundle(rows), require_classification=True)
        counts = dialogue.summarize(rows)
        self.assertEqual((counts['纠偏次数'], counts['澄清次数'], counts['对话总次数']), (3, 1, 4))

    def test_unresolved_context_cannot_silently_become_clarification_or_other(self):
        for row in [reviewed(bucket='other', effect='unresolved', stance='unavailable'),
                    reviewed(bucket='clarification', effect='answers_gap', stance='unavailable', needed=True)]:
            with self.subTest(row=row), self.assertRaisesRegex(dialogue.DialogueCheckError, '证据不足'):
                dialogue.validate(bundle([row]), require_classification=True)

    def test_review_requires_source_quote_reason_and_real_boolean(self):
        row = reviewed()
        for path, value in [('reason', ''), ('prior_ai', {}), ('user_effect', 'unknown'), ('issue_id', '')]:
            bad = copy.deepcopy(row)
            bad['classification'][path] = value
            with self.subTest(path=path), self.assertRaises(dialogue.DialogueCheckError):
                dialogue.validate(bundle([bad]), require_classification=True)
        for key in ('text', 'evidence'):
            bad = copy.deepcopy(row)
            bad['classification']['prior_ai'][key] = ''
            with self.subTest(key=key), self.assertRaises(dialogue.DialogueCheckError):
                dialogue.validate(bundle([bad]))
        for value in (1, 'true', None):
            bad = reviewed(bucket='clarification', effect='answers_gap', stance='open_question')
            bad['classification']['question_needed'] = value
            with self.subTest(value=value), self.assertRaises(dialogue.DialogueCheckError):
                dialogue.validate(bundle([bad]))

    def test_strict_mode_rejects_legacy_but_legacy_read_remains_explicit(self):
        row = reviewed()
        del row['classification']
        dialogue.validate(bundle([row]))
        with self.assertRaisesRegex(dialogue.DialogueCheckError, '缺classification'):
            dialogue.validate(bundle([row]), require_classification=True)

    def test_rendered_evidence_does_not_depend_on_excluded_first_round(self):
        rows = [reviewed()]
        result = dialogue.render_md(dialogue.summarize(rows), bundle(rows), rows, [])
        self.assertIn('本系统直接执行动作A', result)
        self.assertIn('用户作用与判定理由', result)


class ClassificationCLI(unittest.TestCase):
    def test_mislabel_refused_without_replacing_existing_summary_then_corrected(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / 'buckets.json'
            scan = root / 'scan.json'
            scan.write_text(json.dumps({'summary': {'round_topics': {'rounds': [{'round': 2}]}}}))
            output = root / 'dialogue-summary.json'
            output.write_text('previous result')
            row = reviewed(bucket='clarification')
            source.write_text(json.dumps(bundle([row]), ensure_ascii=False))
            before = source.read_bytes()
            args = [str(source), '--scan-json', str(scan), '--require-classification']
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(dialogue.main(args), 2)
            self.assertEqual(output.read_text(), 'previous result')
            self.assertEqual(source.read_bytes(), before)
            self.assertFalse((root / 'dialogue-summary.md').exists())
            row['bucket'] = 'correction'
            source.write_text(json.dumps(bundle([row]), ensure_ascii=False))
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(dialogue.main(args), 0)
            summary = json.loads(output.read_text())
            self.assertEqual(summary['counts']['纠偏次数'], 1)
            self.assertEqual(summary['counts']['澄清次数'], 0)
            self.assertEqual(summary['classification_check']['status'], 'declared_evidence_consistent')

    def test_legacy_summary_reports_unreviewed_annotations(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            row = reviewed()
            del row['classification']
            source = root / 'legacy.json'
            source.write_text(json.dumps(bundle([row]), ensure_ascii=False))
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(dialogue.main([str(source)]), 0)
            data = json.loads((root / 'dialogue-summary.json').read_text())
            self.assertEqual(data['classification_check']['unreviewed_rounds'], [2])
            self.assertIn('仅复算原标注', (root / 'dialogue-summary.md').read_text())


if __name__ == '__main__':
    unittest.main()
