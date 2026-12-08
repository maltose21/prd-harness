"""One report: source-backed feedback, stable metrics, local render and upload guard."""
import contextlib
import io
import json
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from test_feedback_bundle import fixture
import finalize_process as finish
import render_html
import report_to_joyspace as upload


class Integration(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='unified-process-空间 ')
        self.root = Path(self.tmp.name)
        self.data = fixture(self.root)
        self.data['schema_version'] = '1.1'
        self.bundle = self.root / 'feedback.json'
        self.save_bundle()
        self.md = self.root / 'process-report.md'
        metrics = '\n'.join('| %s | %s | 仅本次 |' % (name, '3' if name == '对话次数' else '不可得')
                            for name in render_html.METRICS)
        self.original = '# 过程复盘\n\n## 一、提效事实\n\n| 指标 | 数值 | 口径 |\n|---|---|---|\n' + metrics + '\n\n## 下次怎么少走弯路\n\n根因及依据见F1。\n\n## 过程扣分\n\n参考扣分0。\n'
        self.md.write_text(self.original, encoding='utf-8')

    def tearDown(self):
        self.tmp.cleanup()

    def save_bundle(self):
        self.bundle.write_text(json.dumps(self.data, ensure_ascii=False, indent=2), encoding='utf-8')

    def test_one_report_preserves_metrics_and_places_feedback_before_score(self):
        result = finish.finalize(self.md)
        source = self.md.read_text()
        self.assertIn('| 对话次数 | 3 | 仅本次 |', source)
        self.assertLess(source.index('## 知识回流'), source.index('## 过程扣分'))
        self.assertIn('候选，未应用', source)
        self.assertEqual(result['applied'], 0)
        self.assertEqual(self.md.with_suffix('.html').read_text(), render_html.render(source, render_html.extract_css(render_html.TEMPLATE)))
        self.assertFalse((self.root / 'retrospective.md').exists())

    def test_finalize_is_idempotent_and_never_changes_knowledge_source(self):
        before = (self.root / 'conversation.txt').read_bytes()
        finish.finalize(self.md)
        first = self.md.read_bytes()
        finish.finalize(self.md)
        self.assertEqual(first, self.md.read_bytes())
        self.assertEqual(self.md.read_text().count(finish.START), 1)
        self.assertEqual(before, (self.root / 'conversation.txt').read_bytes())

    def test_invalid_feedback_does_not_modify_reports(self):
        self.data['actions'][0]['evidence_ids'] = ['missing']
        self.save_bundle()
        with self.assertRaises(ValueError):
            finish.finalize(self.md)
        self.assertEqual(self.md.read_text(), self.original)
        self.assertFalse(self.md.with_suffix('.html').exists())

    def test_empty_actions_are_not_reported_as_zero_historical_corrections(self):
        self.data.update(events=[], actions=[])
        self.save_bundle()
        finish.finalize(self.md)
        self.assertIn('不据此推断历史没有纠偏', self.md.read_text())

    def test_legacy_schema_cannot_claim_integrated_card_validation(self):
        self.data['schema_version'] = '1.0'
        self.save_bundle()
        with self.assertRaises(ValueError):
            finish.finalize(self.md)

    def test_unbalanced_markers_rejected_without_overwrite(self):
        source = self.original + finish.START
        self.md.write_text(source)
        with self.assertRaises(ValueError):
            finish.finalize(self.md)
        self.assertEqual(self.md.read_text(), source)

    def test_changed_json_cannot_publish_stale_summary_even_if_html_matches_md(self):
        finish.finalize(self.md)
        self.data['actions'][0]['content'] = 'Changed recommendation'
        self.save_bundle()
        with self.assertRaises(upload.UploadError):
            upload.inputs(self.md, self.md.with_suffix('.html'))

    def test_changed_provenance_also_invalidates_report_even_if_visible_summary_is_unchanged(self):
        finish.finalize(self.md)
        self.data['actions'][0]['disposition_reason'] = 'Updated review rationale'
        self.save_bundle()
        with self.assertRaises(upload.UploadError):
            upload.inputs(self.md, self.md.with_suffix('.html'))

    def test_changed_source_blocks_upload_before_auth(self):
        finish.finalize(self.md)
        (self.root / 'conversation.txt').write_text('source changed')
        with patch.object(upload, 'load_auth') as auth, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(upload.main([str(self.md), '--dry-run']), 2)
        auth.assert_not_called()

    def test_legacy_report_without_feedback_still_renders_and_checks(self):
        self.md.with_suffix('.html').write_text(render_html.render(self.original, render_html.extract_css(render_html.TEMPLATE)))
        self.bundle.unlink()
        source, title, hashes = upload.inputs(self.md, self.md.with_suffix('.html'))
        self.assertEqual(source, self.original)
        self.assertTrue(hashes['md_sha256'])

    def test_cli_from_foreign_cwd_without_network_or_other_skill(self):
        # The CLI now checks its report against real sources. This fixture has
        # no raw collection or independent initial version.
        source = self.original.replace('| 对话次数 | 3 |', '| 对话次数 | 不可得 |')
        source = source.replace('采纳率 | 不可得 |', '采纳率 | 不可算 |')
        self.md.write_text(source, encoding='utf-8')
        result = subprocess.run([sys.executable, str(Path(finish.__file__)), str(self.md), '--local-only'],
                                cwd=self.root.parent, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['status'], 'local_finalized')

    def test_handoff_is_bound_to_feedback_and_does_not_grant_approval(self):
        result = finish.finalize(self.md)
        prompt = (self.root / 'apply-feedback-prompt.md').read_text()
        self.assertIn(hashlib.sha256(self.bundle.read_bytes()).hexdigest(), prompt)
        self.assertIn('【在此填写】', prompt)
        self.assertNotIn('- [x]', (self.root / 'knowledge-confirmation.md').read_text())
        self.assertEqual(json.loads(self.bundle.read_text())['actions'][0]['status'], 'candidate')
        self.assertEqual(set(result['handoff_sha256']), {'knowledge-confirmation.md', 'apply-feedback-prompt.md'})

    def test_conflict_is_not_offered_as_an_approve_checkbox(self):
        action = self.data['actions'][0]
        action.update(status='conflict')
        action['comparison'].update(state='conflict', evidence_ids=['E1'])
        self.save_bundle()
        finish.finalize(self.md)
        confirmation = (self.root / 'knowledge-confirmation.md').read_text()
        self.assertNotIn('- [ ] 同意', confirmation)
        self.assertIn('本次没有可直接送审的条目', confirmation)

    def test_edited_confirmation_is_preserved_before_any_report_replacement(self):
        finish.finalize(self.md)
        confirmation = self.root / 'knowledge-confirmation.md'
        amended = confirmation.read_text() + '\n人工确认记录：批准F1\n'
        confirmation.write_text(amended)
        report_before = self.md.read_bytes()
        self.data['actions'][0]['content'] = 'A different proposed change'
        self.save_bundle()
        with self.assertRaises(ValueError):
            finish.finalize(self.md)
        self.assertEqual(confirmation.read_text(), amended)
        self.assertEqual(self.md.read_bytes(), report_before)

    def test_changed_plan_refreshes_unedited_prompt_instead_of_reusing_old_hash(self):
        finish.finalize(self.md)
        old = hashlib.sha256(self.bundle.read_bytes()).hexdigest()
        self.data['actions'][0]['content'] = 'A revised change'
        self.save_bundle()
        finish.finalize(self.md)
        prompt = (self.root / 'apply-feedback-prompt.md').read_text()
        self.assertNotIn(old, prompt)
        self.assertIn(hashlib.sha256(self.bundle.read_bytes()).hexdigest(), prompt)


if __name__ == '__main__':
    unittest.main()
