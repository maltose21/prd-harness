"""Offline tests for upload routing, resume safety and read-back verification."""
import contextlib
import copy
import io
import json
import tempfile
import unittest
import urllib.error
from datetime import date, datetime, timezone
from pathlib import Path
from unittest.mock import patch

import report_to_joyspace as report


class FakeClient:
    def __init__(self):
        self.erp = 'test_erp'
        self.author_id = 'author-test'
        self.pages = {}
        self.writes = []
        self.folder_list = [{'id': 'week', 'name': '2026.11.02-2026.11.08'}]
        self.upload_error = False
        self.lost_response = False
        self.lost_scratch_response = False
        self.defer_report_lookup = False
        self.bad = None

    def identity(self):
        return self.erp

    def folders(self):
        return self.folder_list

    def check_folder(self, folder, require_create=True):
        pass

    def upload(self, path):
        self.writes.append('upload')
        if self.upload_error:
            raise report.UploadError('upload unavailable')
        return {'fileId': 'file-' + str(len(self.writes)), 'fileName': path.name,
                'size': path.stat().st_size, 'mimeType': 'text/html'}

    def create(self, title, folder, content, markdown=False):
        self.writes.append('scratch' if markdown else 'report')
        pid = 'page-' + str(len(self.writes))
        if markdown:
            # 真实服务端：markdown 转换时用页面 title 顶替正文一级标题，成为首个节点；
            # 剩余 markdown 原文接在后面（正文节点）——这是 scratch title 污染的来源。
            nodes = [{'type': 'p', 'id': 'new-id', 'children': [{'text': title}]},
                     {'type': 'p', 'id': 'new-id-2', 'children': [{'text': content}]}]
        else:
            # 真实服务端：非 markdown 创建时用页面 title 规范化首个节点的文本。
            nodes = copy.deepcopy(content)
            if nodes and isinstance(nodes[0], dict) and nodes[0].get('children'):
                nodes[0] = dict(nodes[0], children=[dict(nodes[0]['children'][0], text=title)])
        self.pages[pid] = {'title': title, 'folder_id': folder, 'team_id': report.TEAM,
                           'author': {'id': self.author_id}, 'created_by': self.author_id, 'blocks': nodes}
        if markdown and self.lost_scratch_response:
            self.lost_scratch_response = False
            raise report.UploadError('private conversion committed, response lost')
        if not markdown and self.lost_response:
            self.lost_response = False
            raise report.UploadError('response lost after commit')
        return pid

    def info(self, pid):
        info = copy.deepcopy(self.pages[pid])
        if self.bad == 'author':
            info['author']['id'] = 'another_author'
        if self.bad == 'folder':
            info['folder_id'] = 'wrong'
        return info

    def content(self, pid):
        nodes = copy.deepcopy(self.pages[pid]['blocks'])
        if self.pages[pid]['folder_id'] != 'root':
            if self.bad == 'body':
                nodes[0]['children'][0]['text'] = 'lost content'
            if self.bad == 'attachment':
                nodes[-1]['value']['size'] = 1
        return nodes

    def find_report(self, folder, title, fid):
        found = [pid for pid, p in self.pages.items() if p['folder_id'] == folder
                 and p['title'] == title and fid in report.file_ids(p['blocks'])]
        if self.defer_report_lookup or len(found) != 1:
            raise report.UploadError('unconfirmed create')
        return found[0]

    def find_scratch(self, title):
        found = [pid for pid, page in self.pages.items() if page['folder_id'] == 'root' and page['title'] == title]
        if len(found) != 1:
            raise report.ReadbackPending('unconfirmed private conversion')
        return found[0]

    def remove_scratch(self, pid):
        self.writes.append('cleanup')
        self.pages.pop(pid)


class DateRouting(unittest.TestCase):
    def test_week_and_cross_year(self):
        for label, start, end in [
            ('2026.11.02-2026.11.08', date(2026, 11, 2), date(2026, 11, 8)),
            ('2026-12-28 ~ 2027-01-03', date(2026, 12, 28), date(2027, 1, 3)),
            ('2026年11月3日', date(2026, 11, 3), date(2026, 11, 3)),
        ]:
            with self.subTest(label=label):
                self.assertEqual(report.date_range(label), (start, end))

    def test_incomplete_and_invalid_dates_never_guessed(self):
        for label in ['2026.11.09-2026.15', '11.02-11.08', '2026.02.30', '2026.11.08-2026.11.02']:
            with self.subTest(label=label):
                self.assertIsNone(report.date_range(label))

    def test_missing_and_overlapping_ranges_refused(self):
        folders = [{'id': 'a', 'name': '2026.11.02-2026.11.08'}]
        with self.assertRaises(report.UploadError):
            report.select_folder(folders, date(2026, 11, 10))
        with self.assertRaises(report.UploadError):
            report.select_folder(folders + [{'id': 'b', 'name': '2026.11.03'}], date(2026, 11, 3))

    def test_shanghai_date_at_utc_boundary(self):
        instant = datetime(2026, 11, 2, 18, tzinfo=timezone.utc)
        self.assertEqual(instant.astimezone(report.SHANGHAI).date(), date(2026, 11, 3))


class Transport(unittest.TestCase):
    def test_profile_stale_ticket_code_triggers_refresh_contract(self):
        client = report.Client('fixture')
        with patch.object(client, 'request', return_value={'errorCode': '0002', 'content': None}):
            with self.assertRaises(report.AuthError):
                client.identity()

    def test_transient_http_response_retries_reads_but_never_unknown_writes(self):
        client = report.Client('fixture')
        error = urllib.error.HTTPError('https://example.invalid', 503, 'unavailable', {}, None)
        with patch.object(report.time, 'sleep'), patch.object(report.urllib.request, 'urlopen', side_effect=error) as network:
            with self.assertRaises(report.UploadError):
                client.content('fixture')
            self.assertEqual(network.call_count, 3)
            network.reset_mock()
            with self.assertRaises(report.UploadError):
                client.create('Fixture', 'test-folder', [])
            self.assertEqual(network.call_count, 1)


class Publishing(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.md = self.root / 'process-report.md'
        self.html = self.md.with_suffix('.html')
        self.state = self.root / '04-render' / 'joyspace-upload.json'
        self.md.write_text('# Example process report\n\n| Item | Value |\n|---|---|\n| Count | 0 |\n', encoding='utf-8')
        self.render()
        self.client = FakeClient()
        fixed = datetime(2026, 11, 3, 10, tzinfo=report.SHANGHAI)
        p = patch.object(report, 'now', return_value=fixed)
        p.start()
        self.addCleanup(p.stop)
        delay = patch.object(report.time, 'sleep', return_value=None)
        delay.start()
        self.addCleanup(delay.stop)

    def render(self):
        self.html.write_text(report.render_html.render(self.md.read_text(encoding='utf-8'),
                             report.render_html.extract_css(report.render_html.TEMPLATE)), encoding='utf-8')

    def publish(self, **kwargs):
        return report.publish(self.md, self.html, self.state, self.client, **kwargs)

    def test_full_report_and_native_html_card(self):
        result = self.publish()
        self.assertEqual(result['status'], 'success')
        self.assertEqual(result['erp'], 'test_erp')
        self.assertEqual(result['report_date'], '2026-11-03')
        self.assertEqual(result['folder']['id'], 'week')
        blocks = self.client.content(result['page_id'])
        # 真实服务端用页面标题规范化正文首节点：报告的一级标题作为首个节点，
        # 临时转换页的标题污染已在 converted_body 里被替换回报告标题。
        self.assertEqual(blocks[0]['children'][0]['text'], 'Example process report')
        self.assertEqual(blocks[-1]['type'], 'attachment')
        self.assertTrue(result['scratch_removed'])
        self.assertTrue(self.md.exists() and self.html.exists())

    def test_successful_retry_never_creates_or_uploads_again(self):
        first = self.publish()
        before = list(self.client.writes)
        second = self.publish()
        self.assertEqual(first['page_id'], second['page_id'])
        self.assertEqual(self.client.writes, before)

    def test_local_incomplete_report_cannot_use_direct_publisher(self):
        self.md.write_text('# Report\n\n## 评估状态：本地证据报告，完整评估未通过\n\nFacts\n', encoding='utf-8')
        self.render()
        with self.assertRaisesRegex(report.UploadError, '未通过完整准入'):
            self.publish()
        self.assertEqual(self.client.writes, [])

    def test_markdown_conversion_strips_only_feedback_metadata(self):
        raw = '# Report\n\n<!-- prd-feedback-loop:start -->\n## 提案\n正文\n<!-- prd-feedback-loop:end -->\n'
        self.assertEqual(report.markdown_for_conversion(raw), '# Report\n\n## 提案\n正文\n')

    def test_new_analysis_with_same_contents_gets_own_run_and_history(self):
        first = self.publish()
        second = self.publish(new_run=True)
        self.assertNotEqual(first['page_id'], second['page_id'])
        self.assertNotEqual(first['run_id'], second['run_id'])
        self.assertTrue((self.state.parent / 'joyspace-upload-runs' / (first['run_id'] + '.json')).exists())

    def test_response_lost_recovers_committed_document(self):
        self.client.lost_response = True
        self.client.defer_report_lookup = True
        with self.assertRaises(report.UploadError):
            self.publish()
        self.assertEqual(self.client.writes.count('report'), 1)
        self.client.defer_report_lookup = False
        result = self.publish()
        self.assertEqual(result['status'], 'success')
        self.assertEqual(self.client.writes.count('report'), 1)
        self.assertEqual(self.client.writes.count('upload'), 1)

    def test_uncertain_creation_never_automatically_repeats(self):
        self.client.lost_response = True
        self.client.defer_report_lookup = True
        with self.assertRaises(report.UploadError):
            self.publish()
        self.client.pages = {}
        with self.assertRaises(report.UploadError):
            self.publish()
        self.assertEqual(self.client.writes.count('report'), 1)

    def test_lost_private_and_team_write_responses_recover_in_same_run(self):
        self.client.lost_scratch_response = True
        self.client.lost_response = True
        result = self.publish()
        self.assertEqual(result['status'], 'success')
        self.assertEqual(self.client.writes, ['upload', 'scratch', 'report', 'cleanup'])

    def test_read_replica_delay_is_recovered_without_writing_again(self):
        original = self.client.info
        unseen = True
        def delayed(pid):
            nonlocal unseen
            if unseen and self.client.pages[pid]['folder_id'] != 'root':
                unseen = False
                raise report.RejectedError('not visible yet', 404)
            return original(pid)
        with patch.object(self.client, 'info', side_effect=delayed):
            self.assertEqual(self.publish()['status'], 'success')
        self.assertEqual(self.client.writes.count('report'), 1)

    def test_existing_run_uses_pinned_folder_and_no_create_permission_for_readback(self):
        original = self.publish()
        self.client.folder_list = []
        with patch.object(self.client, 'check_folder') as check:
            readback = self.publish()
        check.assert_called_once_with(original['folder'], require_create=False)
        self.assertEqual(original['page_id'], readback['page_id'])

    def test_upload_failure_keeps_report_and_resumes(self):
        self.client.upload_error = True
        with self.assertRaises(report.UploadError):
            self.publish()
        self.assertEqual(json.loads(self.state.read_text())['status'], 'failed')
        self.client.upload_error = False
        self.assertEqual(self.publish()['status'], 'success')
        self.assertEqual(self.client.writes.count('report'), 1)

    def test_login_account_change_refuses_resume(self):
        self.publish()
        self.client.erp = 'different_erp'
        before = list(self.client.writes)
        with self.assertRaises(report.UploadError):
            self.publish()
        self.assertEqual(self.client.writes, before)

    def test_changed_report_refuses_same_run(self):
        self.publish()
        self.md.write_text('# Changed report\n\nNew contents\n')
        self.render()
        with self.assertRaises(report.UploadError):
            self.publish()

    def test_stale_html_refused_before_network(self):
        self.md.write_text('# Changed report\n')
        with patch.object(self.client, 'identity') as identity:
            with self.assertRaises(report.UploadError):
                self.publish()
            identity.assert_not_called()

    def test_incomplete_previous_run_blocks_new_run(self):
        self.client.upload_error = True
        with self.assertRaises(report.UploadError):
            self.publish()
        before = list(self.client.writes)
        with self.assertRaises(report.UploadError):
            self.publish(new_run=True)
        self.assertEqual(self.client.writes, before)

    def test_readback_must_check_author_folder_body_and_attachment(self):
        for invalid in ('author', 'folder', 'body', 'attachment'):
            with self.subTest(invalid=invalid):
                if self.state.exists():
                    self.state.unlink()
                self.client = FakeClient()
                self.client.bad = invalid
                with self.assertRaises(report.UploadError):
                    self.publish()
                self.assertEqual(json.loads(self.state.read_text())['status'], 'failed')

    def test_missing_date_folder_fails_with_record_and_no_remote_writes(self):
        self.client.folder_list = []
        with self.assertRaises(report.UploadError):
            self.publish()
        self.assertEqual(self.client.writes, [])
        self.assertEqual(json.loads(self.state.read_text())['status'], 'failed')

    def test_dry_run_has_no_state_or_remote_writes(self):
        self.assertEqual(self.publish(dry_run=True)['status'], 'dry_run')
        self.assertFalse(self.state.exists())
        self.assertEqual(self.client.writes, [])

    def test_failed_dry_run_also_has_no_state(self):
        self.client.folder_list = []
        with self.assertRaises(report.UploadError):
            self.publish(dry_run=True)
        self.assertFalse(self.state.exists())

    def test_resume_crosses_midnight_but_keeps_original_execution_date(self):
        self.client.upload_error = True
        with self.assertRaises(report.UploadError):
            self.publish()
        self.client.upload_error = False
        with patch.object(report, 'now', return_value=datetime(2026, 11, 4, 1, tzinfo=report.SHANGHAI)):
            self.assertEqual(self.publish()['report_date'], '2026-11-03')

    def test_cleanup_failure_preserves_success_and_retries_only_cleanup(self):
        real_cleanup = self.client.remove_scratch
        with patch.object(self.client, 'remove_scratch', side_effect=report.UploadError('unavailable')):
            result = self.publish()
        self.assertEqual(result['status'], 'success')
        self.assertIn('cleanup_warning', result)
        self.client.remove_scratch = real_cleanup
        self.assertTrue(self.publish()['scratch_removed'])
        self.assertEqual(self.client.writes.count('report'), 1)

    def test_new_run_dry_run_keeps_success_record_and_does_not_archive(self):
        self.publish()
        before = self.state.read_bytes()
        self.publish(dry_run=True, new_run=True)
        self.assertEqual(before, self.state.read_bytes())
        self.assertFalse((self.state.parent / 'joyspace-upload-runs').exists())

    def test_corrupt_state_is_refused_without_remote_mutation(self):
        self.state.parent.mkdir()
        self.state.write_text('[]')
        with self.assertRaises(report.UploadError):
            self.publish()
        self.assertEqual(self.client.writes, [])

    def test_cli_auth_failure_records_error_and_unlocks(self):
        with patch.object(report, 'load_auth', side_effect=report.UploadError('need login')), \
                contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(report.main([str(self.md)]), 2)
        error = self.state.with_name('joyspace-upload-error.json')
        self.assertEqual(json.loads(error.read_text())['status'], 'failed')
        self.assertFalse(self.state.with_suffix('.lock').exists())

    def test_cli_lock_refuses_second_process_without_deleting_lock(self):
        self.state.parent.mkdir()
        lock = self.state.with_suffix('.lock')
        lock.write_text('123')
        with patch.object(report, 'load_auth') as auth, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(report.main([str(self.md)]), 2)
            auth.assert_not_called()
        self.assertTrue(lock.exists())


class ProtocolValidation(unittest.TestCase):
    def test_boolean_false_cannot_count_as_success(self):
        self.assertFalse(report.successful({'status': False}))
        self.assertFalse(report.successful(None))
        for status in ('success', '0', 0):
            self.assertTrue(report.successful({'status': status}))

    def test_erp_uses_team_account_from_https_with_same_sso(self):
        client = report.Client('private-test-token')
        result = {'errorCode': '0', 'content': {'account': 'jd-wrong', 'teamUserInfo': {'account': 'correct_erp'}}}
        employees = {'mixedContent': [{'id': 'author-id', 'username': 'correct_erp'}]}
        with patch.object(client, 'request', return_value=result) as request, patch.object(client, 'api', return_value=employees):
            self.assertEqual(client.identity(), 'correct_erp')
            self.assertEqual(client.author_id, 'author-id')
        self.assertTrue(request.call_args.args[1].startswith('https://'))
        self.assertIn(b'loginType=7', request.call_args.args[2])

    def test_content_digest_ignores_only_server_generated_node_ids(self):
        a = [{'type': 'p', 'id': 'a', 'children': [{'text': 'full content'}]}]
        b = copy.deepcopy(a)
        b[0]['id'] = 'b'
        self.assertEqual(report.body_digest(a), report.body_digest(b))
        b[0]['children'][0]['text'] = 'changed'
        self.assertNotEqual(report.body_digest(a), report.body_digest(b))

    def test_ambiguous_erp_mapping_is_refused(self):
        client = report.Client('test')
        profile = {'errorCode': '0', 'content': {'teamUserInfo': {'account': 'erp'}}}
        ambiguous = {'mixedContent': [{'id': 'one', 'username': 'erp'}, {'id': 'two', 'username': 'erp'}]}
        with patch.object(client, 'request', return_value=profile), patch.object(client, 'api', return_value=ambiguous):
            with self.assertRaises(report.UploadError):
                client.identity()


if __name__ == '__main__':
    unittest.main()
