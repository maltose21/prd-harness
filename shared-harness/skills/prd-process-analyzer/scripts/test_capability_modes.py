"""Independent local modes, publication gates, and recovery from real path failures."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import artifact_io
import convert_transcript
import dialogue_check
import finalize_process as finish
import process_score
import render_html
import report_to_joyspace as upload
import rework_trace
from prd_process_analyzer.workspace import ensure_workspace
from test_feedback_bundle import fixture
from test_report_to_joyspace import FakeClient
from datetime import datetime, timezone


class LocalModes(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='capability modes 空间 ')
        self.root = Path(self.tmp.name)
        self.data = fixture(self.root)
        self.data['schema_version'] = '1.1'
        self.bundle = self.root / 'feedback.json'
        self.bundle.write_text(json.dumps(self.data, ensure_ascii=False))
        self.md = self.root / 'report.md'
        self.md.write_text('# 完整分析\n\n这是已有的过程判断。\n')

    def tearDown(self):
        self.tmp.cleanup()

    def test_handoff_without_process_report_and_without_approval(self):
        self.md.unlink()
        before = self.bundle.read_bytes()
        result = finish.handoff(self.bundle)
        self.assertEqual(result['status'], 'handoff_prepared')
        self.assertEqual(self.bundle.read_bytes(), before)
        self.assertFalse(self.md.exists())
        self.assertFalse((self.root / '04-render' / 'feedback-check.json').exists())
        prompt = (self.root / 'apply-feedback-prompt.md').read_text()
        self.assertIn(hashlib.sha256(before).hexdigest(), prompt)
        self.assertIn('【在此填写】', prompt)
        self.assertNotIn('- [x]', (self.root / 'knowledge-confirmation.md').read_text())

    def test_process_scaffold_excludes_feedback_and_keeps_existing_records(self):
        root = self.root / 'process'
        manifest = ensure_workspace(root, prd_id='T', mode='process')
        self.assertEqual(manifest['mode'], 'process')
        self.assertFalse((root / '03-analyze/feedback-routing.md').exists())
        self.assertTrue(all('知识回流' not in section for section in manifest['standard_report_sections']))
        readme = root / 'README.md'
        original = readme.read_bytes()
        self.assertNotIn('自动执行本技能 scripts/report_to_joyspace.py', readme.read_text())
        ensure_workspace(root, prd_id='T', mode='full')
        self.assertEqual(readme.read_bytes(), original)

    def test_full_and_process_preserve_concurrent_manual_report(self):
        for mode in ('full', 'process'):
            self.md.write_text('# Original\n')
            original_write = artifact_io.write_outputs

            def concurrent_write(outputs, **kwargs):
                self.md.write_text('# Concurrent manual report\n')
                return original_write(outputs, **kwargs)

            with self.subTest(mode=mode), patch.object(finish, 'write_outputs', side_effect=concurrent_write), self.assertRaises(ValueError):
                finish.finalize(self.md, mode=mode)
            self.assertEqual(self.md.read_text(), '# Concurrent manual report\n')
            self.assertFalse(self.md.with_suffix('.html').exists())

    def test_handoff_preserves_concurrent_manual_confirmation(self):
        finish.handoff(self.bundle)
        confirmation = self.root / 'knowledge-confirmation.md'
        original_write = artifact_io.write_outputs

        def concurrent_write(outputs, **kwargs):
            confirmation.write_text(confirmation.read_text() + '\nDo not approve\n')
            return original_write(outputs, **kwargs)

        with patch.object(finish, 'write_outputs', side_effect=concurrent_write), self.assertRaises(ValueError):
            finish.handoff(self.bundle)
        self.assertIn('Do not approve', confirmation.read_text())

    def test_feedback_or_transcript_drift_before_write_is_rejected(self):
        original_write = artifact_io.write_outputs

        def changed_feedback(outputs, **kwargs):
            self.data['actions'][0]['content'] = 'Concurrent different proposal'
            self.bundle.write_text(json.dumps(self.data, ensure_ascii=False))
            return original_write(outputs, **kwargs)

        with patch.object(finish, 'write_outputs', side_effect=changed_feedback), self.assertRaises(ValueError):
            finish.handoff(self.bundle)
        self.assertFalse((self.root / 'knowledge-confirmation.md').exists())
        source = self.root / 'raw.jsonl'
        source.write_text(json.dumps({'message': {'role': 'user', 'content': 'Original'}}))

        def changed_transcript(outputs, **kwargs):
            source.write_text(json.dumps({'message': {'role': 'user', 'content': 'Concurrent'}}))
            return original_write(outputs, **kwargs)

        with patch.object(convert_transcript, 'write_outputs', side_effect=changed_transcript), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(convert_transcript.main([str(source), '--output', str(self.root / 'new.jsonl')]), 2)
        self.assertFalse((self.root / 'new.jsonl').exists())
        self.assertIn('Concurrent', source.read_text())

    def test_publication_precheck_rejects_mixed_version_read(self):
        finish.finalize(self.md, mode='process')
        original_render = render_html.render

        def changed_report(source, css):
            result = original_render(source, css)
            self.md.write_text('# Concurrent report\n')
            return result

        with patch.object(render_html, 'render', side_effect=changed_report), self.assertRaises(upload.UploadError):
            upload.inputs(self.md, self.md.with_suffix('.html'))
        self.assertEqual(self.md.read_text(), '# Concurrent report\n')

    def test_template_change_during_finalize_or_publication_is_rejected(self):
        template = self.root / 'template.html'
        template.write_bytes(Path(render_html.TEMPLATE).read_bytes())
        original = template.read_bytes()
        original_render = render_html.render

        def changed_template(source, css):
            result = original_render(source, css)
            template.write_bytes(original + b'\n<!-- concurrent template change -->')
            return result

        with patch.object(render_html, 'TEMPLATE', template):
            with patch.object(render_html, 'render', side_effect=changed_template), self.assertRaises(ValueError):
                finish.finalize(self.md, mode='process')
            self.assertFalse(self.md.with_suffix('.html').exists())
            template.write_bytes(original)
            finish.finalize(self.md, mode='process')
            with patch.object(render_html, 'render', side_effect=changed_template), self.assertRaises(upload.UploadError):
                upload.inputs(self.md, self.md.with_suffix('.html'))

    def test_publish_uses_prechecked_html_snapshot_during_network_preflight(self):
        finish.finalize(self.md, mode='process')
        html = self.md.with_suffix('.html')
        original = html.read_bytes()
        client = FakeClient()
        uploaded = []
        upload_file = client.upload

        def capture_upload(path):
            uploaded.append(path.read_bytes())
            self.assertEqual(path.name, html.name)
            return upload_file(path)

        with patch.object(client, 'check_folder', side_effect=lambda folder, **kwargs: html.write_text('Concurrent html')), \
             patch.object(client, 'upload', side_effect=capture_upload), \
             patch.object(upload, 'now', return_value=datetime(2026, 11, 5, tzinfo=timezone.utc)):
            result = upload.publish(self.md, html, self.root / 'upload.json', client)
        self.assertEqual(result['status'], 'success')
        self.assertEqual(uploaded, [original])
        self.assertEqual(result['html_sha256'], hashlib.sha256(original).hexdigest())
        self.assertEqual(html.read_text(), 'Concurrent html')

    def test_process_only_does_not_consume_invalid_feedback_or_generate_handoff(self):
        self.bundle.write_text('{invalid')
        original = self.md.read_bytes()
        result = finish.finalize(self.md, mode='process')
        self.assertEqual(result['mode'], 'process')
        self.assertEqual(self.md.read_bytes(), original)
        self.assertFalse((self.root / 'knowledge-confirmation.md').exists())
        upload.inputs(self.md, self.md.with_suffix('.html'))
        self.md.write_text('# 变更过的报告\n')
        self.md.with_suffix('.html').write_text(render_html.render(self.md.read_text(), render_html.extract_css(render_html.TEMPLATE)))
        with self.assertRaises(upload.UploadError):
            upload.inputs(self.md, self.md.with_suffix('.html'))

    def test_marker_free_integrated_artifacts_cannot_bypass_publication_gate(self):
        self.bundle.write_text('{invalid')
        self.md.with_suffix('.html').write_text(render_html.render(self.md.read_text(), render_html.extract_css(render_html.TEMPLATE)))
        with self.assertRaises(upload.UploadError):
            upload.inputs(self.md, self.md.with_suffix('.html'))

    def test_finalize_preflight_keeps_original_then_recovers(self):
        original = self.md.read_bytes()
        html = self.md.with_suffix('.html')
        html.mkdir()
        with self.assertRaises(ValueError):
            finish.finalize(self.md)
        self.assertEqual(self.md.read_bytes(), original)
        self.assertFalse((self.root / 'knowledge-confirmation.md').exists())
        self.assertFalse(list(self.root.glob('*.feedback-tmp')))
        html.rmdir()
        finish.finalize(self.md)
        upload.inputs(self.md, html)

    def test_alternating_handoff_and_full_refreshes_only_generated_documents(self):
        finish.handoff(self.bundle)
        for change, operation in [('first change', lambda: finish.finalize(self.md)),
                                  ('second change', lambda: finish.handoff(self.bundle))]:
            self.data['actions'][0]['content'] = change
            self.bundle.write_text(json.dumps(self.data, ensure_ascii=False))
            operation()
            self.assertIn(change, (self.root / 'knowledge-confirmation.md').read_text())
        confirmation = self.root / 'knowledge-confirmation.md'
        confirmation.write_text(confirmation.read_text() + '\n人工批准记录\n')
        self.data['actions'][0]['content'] = 'third change'
        self.bundle.write_text(json.dumps(self.data, ensure_ascii=False))
        with self.assertRaises(ValueError):
            finish.finalize(self.md)
        self.assertIn('人工批准记录', confirmation.read_text())

    def test_render_refuses_source_path_without_damage(self):
        before = self.md.read_bytes()
        with contextlib.redirect_stderr(io.StringIO()):
            code = render_html.main(['render_html.py', str(self.md), str(self.md)])
        self.assertNotEqual(code, 0)
        self.assertEqual(self.md.read_bytes(), before)

    def test_rework_implicit_markdown_cannot_overwrite_draft(self):
        draft = self.root / 'draft'
        draft.mkdir()
        source = draft / 'v1.md'
        source.write_text('# 原初稿\n')
        before = source.read_bytes()
        with contextlib.redirect_stderr(io.StringIO()):
            code = rework_trace.main([str(self.root), '--out', str(draft / 'v1.json')])
        self.assertNotEqual(code, 0)
        self.assertEqual(source.read_bytes(), before)
        self.assertFalse((draft / 'v1.json').exists())

    def test_dialogue_output_cannot_replace_input(self):
        source = self.root / 'buckets.json'
        source.write_text(json.dumps({'prd_id': 'T', 'rounds': [], 'excluded': []}))
        before = source.read_bytes()
        with contextlib.redirect_stderr(io.StringIO()):
            code = dialogue_check.main([str(source), '--out-md', str(source)])
        self.assertNotEqual(code, 0)
        self.assertEqual(source.read_bytes(), before)
        self.assertFalse((self.root / 'dialogue-summary.json').exists())

    def test_score_output_cannot_replace_input(self):
        source = self.root / 'judgements.json'
        source.write_text(json.dumps({'prd_id': 'T', 'judgements': []}))
        before = source.read_bytes()
        with contextlib.redirect_stderr(io.StringIO()):
            code = process_score.main([str(source), '--out-json', str(source)])
        self.assertNotEqual(code, 0)
        self.assertEqual(source.read_bytes(), before)
        self.assertFalse((self.root / 'process-score.md').exists())


if __name__ == '__main__':
    unittest.main()
