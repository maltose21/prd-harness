"""Team installs: bundled login, expired tickets, rejected writes, independent projects."""
import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import urllib.error

import joyspace_auth as auth
import report_to_joyspace as report
import test_report_to_joyspace as fixtures
FakeClient = fixtures.FakeClient


class Recovery(fixtures.Publishing):
    # Reuse fixtures, not the inherited tests (loaded only by the original test class).
    def test_rejected_create_is_retryable_after_permission_is_fixed(self):
        original = self.client.create
        def denied(title, folder, content, markdown=False):
            if not markdown:
                raise report.RejectedError('HTTP 403')
            return original(title, folder, content, markdown)
        with patch.object(self.client, 'create', side_effect=denied):
            with self.assertRaises(report.RejectedError):
                self.publish()
        self.assertEqual(json.loads(self.state.read_text())['phase'], 'converted')
        self.assertEqual(self.publish()['status'], 'success')
        self.assertEqual(self.client.writes.count('upload'), 1)

    def test_preflight_with_zero_remote_writes_allows_revised_report(self):
        self.client.folder_list = []
        with self.assertRaises(report.UploadError):
            self.publish()
        self.assertEqual(self.client.writes, [])
        self.md.write_text('# Revised after missing folder\n\nComplete report.\n', encoding='utf-8')
        self.render()
        self.client.folder_list = [{'id': 'week', 'name': '2026.11.02-2026.11.08'}]
        self.assertEqual(self.publish()['status'], 'success')

    def test_known_failure_can_be_closed_after_content_changes(self):
        self.client.upload_error = True
        with self.assertRaises(report.UploadError):
            self.publish()
        self.assertEqual(report.abandon_run(self.state, self.client)['status'], 'abandoned')
        self.md.write_text('# New analysis\n\nChanged.\n', encoding='utf-8')
        self.render()
        self.client.upload_error = False
        self.assertEqual(self.publish(new_run=True)['status'], 'success')

    def test_unknown_create_cannot_be_abandoned_and_duplicated(self):
        self.client.lost_response = True
        self.client.defer_report_lookup = True
        with self.assertRaises(report.UploadError):
            self.publish()
        self.client.defer_report_lookup = False
        with self.assertRaises(report.UploadError):
            report.abandon_run(self.state, self.client)
        self.assertEqual(self.client.writes.count('report'), 1)

    def test_expired_ticket_refreshes_once_and_succeeds(self):
        def factory(ticket):
            if ticket == 'expired':
                broken = FakeClient()
                broken.identity = lambda: (_ for _ in ()).throw(report.AuthError('401'))
                return broken
            return self.client
        with patch.object(report, 'load_auth', side_effect=['expired', 'new-ticket']) as loader, \
                patch.object(report, 'Client', side_effect=factory), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(report.main([str(self.md), '--new-run']), 0)
        self.assertEqual([call.kwargs['force'] for call in loader.call_args_list], [False, True])
        self.assertEqual(self.client.writes.count('report'), 1)

    def test_mid_create_expiry_resumes_run_without_new_document(self):
        original = self.client.create
        first = [True]
        def create(title, folder, content, markdown=False):
            if not markdown and first[0]:
                first[0] = False
                raise report.AuthError('401 before create')
            return original(title, folder, content, markdown)
        with patch.object(self.client, 'create', side_effect=create), \
                patch.object(report, 'load_auth', return_value='ticket'), \
                patch.object(report, 'Client', return_value=self.client), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(report.main([str(self.md), '--new-run']), 0)
        self.assertEqual(self.client.writes.count('report'), 1)
        self.assertEqual(self.client.writes.count('upload'), 1)


class LoginPackaging(unittest.TestCase):
    def test_table_layout_height_is_not_report_content_but_cells_and_images_are(self):
        original = [{'type': 'table', 'children': [{'text': 'Count: 3'}]}]
        opened = [{'type': 'table', 'height': 600, 'children': [{'text': 'Count: 3'}]}]
        self.assertEqual(report.body_digest(original), report.body_digest(opened))
        opened[0]['children'][0]['text'] = 'Count: 4'
        self.assertNotEqual(report.body_digest(original), report.body_digest(opened))
        self.assertNotEqual(report.body_digest([{'type': 'img', 'height': 100}]),
                            report.body_digest([{'type': 'img', 'height': 200}]))

    def test_clean_home_uses_bundled_provider_in_any_skill_root(self):
        with tempfile.TemporaryDirectory() as td, patch.object(auth.Path, 'home', return_value=Path(td)), \
                patch.dict(os.environ, {'JOYSPACE_ACCESS_SKILL_DIR': '', 'ZEROCODE_SKILLS_ROOT': td}), \
                patch.object(auth, 'get_token', return_value='test-ticket') as provider:
            self.assertEqual(report.load_auth(), 'test-ticket')
            provider.assert_called_once_with(force=False, allow_browser=False)

    def test_force_refresh_bypasses_both_environment_and_old_cache(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            cache = home / '.joyclaw/workspace/jd-sso-token.json'
            cache.parent.mkdir(parents=True)
            cache.write_text(json.dumps({'sso.jd.com': 'old-cache'}), encoding='utf-8')
            result = SimpleNamespace(returncode=0, stdout='cache updated\n{"sso.jd.com":"fresh"}', stderr='')
            with patch.object(auth.Path, 'home', return_value=home), \
                    patch.dict(os.environ, {'SSO_TOKEN': 'old-env', 'SSO_TICKET': 'old-env'}), \
                    patch.object(auth, 'dependency_status', return_value={'bundled_extractor_ok': True, 'cryptography_installed': True}), \
                    patch.object(auth.subprocess, 'run', return_value=result) as extractor:
                self.assertEqual(auth.get_token(force=True), 'fresh')
                self.assertIn('--no-cache', extractor.call_args.args[0])

    def test_bundled_login_sources_match_manifest(self):
        self.assertTrue(auth.dependency_status()['bundled_extractor_ok'])

    def test_actual_http_rejection_and_timeout_are_distinct(self):
        client = report.Client('fake')
        with patch.object(report.urllib.request, 'urlopen', side_effect=urllib.error.HTTPError('https://example.invalid', 403, '', {}, None)):
            with self.assertRaises(report.RejectedError):
                client.create('title', 'folder', [])
        with patch.object(report.urllib.request, 'urlopen', side_effect=TimeoutError()):
            with self.assertRaises(report.UploadError) as error:
                client.create('title', 'folder', [])
            self.assertNotIsInstance(error.exception, report.RejectedError)

    def test_gbk_redirected_cli_help_is_utf8_and_does_not_crash(self):
        script = Path(__file__).resolve().parent / 'setup_reporting.py'
        result = subprocess.run([sys.executable, str(script), '--help'], capture_output=True,
                                env=dict(os.environ, PYTHONIOENCODING='gbk', PYTHONDONTWRITEBYTECODE='1'))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('首次安装', result.stdout.decode('utf-8'))


# unittest discovers inherited test methods; keep the shared fixtures without doubling the baseline.
for _name in tuple(dir(fixtures.Publishing)):
    if _name.startswith('test_') and _name not in Recovery.__dict__:
        setattr(Recovery, _name, None)


if __name__ == '__main__':
    unittest.main()
