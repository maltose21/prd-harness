"""Automatic delivery regression; real CLI, isolated profiles, fake transport."""
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import finalize_process
from report_delivery import resolve_policy, deliver
from test_feedback_bundle import fixture


class DeliveryPolicy(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='delivery policy 空间 ')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.project = self.root / 'project'
        self.project.mkdir()
        self.md = self.project / 'process' / 'report.md'
        self.md.parent.mkdir()
        self.md.write_text('# Report\n\nVerified local content.\n')
        self.md.with_suffix('.html').write_text('<html>Verified content</html>')
        self.skill = self.root / 'skill'
        (self.skill / 'scripts').mkdir(parents=True)
        (self.skill / 'scripts' / 'report_to_joyspace.py').write_text('')

    def config(self, path, **updates):
        data = {'schema': 'prd-report-delivery/config/v1', 'mode': 'auto', 'publisher': 'joyspace',
                'destination': {'team_id': 'team-A', 'root_folder_id': 'root-A'}}
        data.update(updates)
        path.write_text(json.dumps(data))
        return path

    def test_project_choice_precedes_skill_installation_profile(self):
        self.config(self.skill / 'reporting.json')
        project = self.config(self.project / '.prd-reporting.json', destination={'team_id': 'team-B', 'root_folder_id': 'root-B'})
        result = resolve_policy(self.md, [self.skill])
        self.assertEqual(result['config_path'], str(project.resolve()))
        self.assertEqual(result['destination']['team_id'], 'team-B')

    def test_missing_configuration_does_not_guess_authors_team(self):
        result = deliver(self.md, self.skill, resolve_policy(self.md, [self.skill]), 'test',
                         runner=lambda *a, **k: self.fail('No network without selected destination'))
        self.assertEqual(result['publish_status'], 'configuration_required')
        self.assertFalse(result['delivery_complete'])
        self.assertFalse(result['publisher_invoked'])

    def test_single_skill_private_module_reads_one_root_configuration(self):
        bundle = self.root / 'bundle'
        module = bundle / 'modules' / 'private-process'
        module.mkdir(parents=True)
        (bundle / 'SKILL.md').write_text('only registered skill')
        (module / 'MODULE.md').write_text('private local step')
        profile = self.config(bundle / 'reporting.json')
        policy = resolve_policy(self.md, [module])
        self.assertEqual(policy['config_path'], str(profile.resolve()))
        self.assertEqual(policy['reason'], 'configured_auto')

    def test_local_only_skips_missing_or_even_broken_config(self):
        path = self.skill / 'reporting.json'; path.write_text('broken')
        policy = resolve_policy(self.md, [self.skill], local_only=True)
        result = deliver(self.md, self.skill, policy, 'test', runner=lambda *a, **k: self.fail('Local must not publish'))
        self.assertEqual(result['publish_status'], 'skipped')

    def test_explicit_unreadable_profile_and_incomplete_destination_are_rejected(self):
        with self.assertRaisesRegex(ValueError, '不存在'):
            resolve_policy(self.md, [self.skill], config=self.root / 'missing.json')
        path = self.config(self.skill / 'reporting.json', destination={'team_id': 'team-A'})
        with self.assertRaisesRegex(ValueError, 'destination'):
            resolve_policy(self.md, [self.skill])
        path.write_text('[]')
        with self.assertRaises(ValueError): resolve_policy(self.md, [self.skill])

    def test_changed_profile_is_rejected_before_publisher(self):
        path = self.config(self.skill / 'reporting.json')
        policy = resolve_policy(self.md, [self.skill]); path.write_text(path.read_text() + ' ')
        result = deliver(self.md, self.skill, policy, 'test', runner=lambda *a, **k: self.fail('Stale policy'))
        self.assertEqual(result['publish_status'], 'failed')
        self.assertIn('配置已变化', result['error'])

    def test_unknown_existing_run_never_gets_new_run_flag(self):
        self.config(self.skill / 'reporting.json')
        policy = resolve_policy(self.md, [self.skill])
        folder = self.md.parent / '04-render'; folder.mkdir()
        (folder / 'joyspace-upload.json').write_text(json.dumps({'status': 'failed', 'phase': 'creating_report', 'md_sha256': 'old'}))
        commands = []
        def run(command, **kwargs):
            commands.append(command)
            return SimpleNamespace(returncode=2, stdout='', stderr='Creation result unknown')
        result = deliver(self.md, self.skill, policy, 'test', runner=run)
        self.assertNotIn('--new-run', commands[0])
        self.assertFalse(result['delivery_complete'])

    def test_process_and_full_cli_automatically_deliver_after_local_checks(self):
        bundle = self.md.parent / 'feedback.json'
        data = fixture(self.md.parent); data['schema_version'] = '1.1'
        bundle.write_text(json.dumps(data, ensure_ascii=False))
        config = self.config(self.skill / 'reporting.json')
        calls = []
        def run(command, **kwargs):
            calls.append(command)
            data = {'status': 'success', 'url': 'https://example.test/report'}
            for name in ('md', 'html'):
                data[name + '_sha256'] = command[command.index('--expected-' + name + '-sha256') + 1]
            return SimpleNamespace(returncode=0, stdout=json.dumps(data), stderr='')
        # main uses the actual local finalizer; only publisher transport is replaced.
        for mode in ('process', 'full'):
            with self.subTest(mode=mode), patch('report_delivery.subprocess.run', side_effect=run), patch('sys.stdout', new_callable=io.StringIO) as output:
                self.assertEqual(finalize_process.main([str(self.md), '--mode', mode, '--delivery-config', str(config)]), 0)
                result = json.loads(output.getvalue())
                self.assertEqual(result['publish_status'], 'success')
                self.assertTrue(result['delivery_complete'])
                self.assertTrue(result['delivery']['publisher_invoked'])
        self.assertEqual(len(calls), 2)

    def test_cli_failure_is_nonzero_and_preserves_local_report(self):
        config = self.config(self.skill / 'reporting.json')
        with patch('report_delivery.subprocess.run', return_value=SimpleNamespace(returncode=2, stdout='', stderr='Auth unavailable')), patch('sys.stdout', new_callable=io.StringIO) as output:
            code = finalize_process.main([str(self.md), '--mode', 'process', '--delivery-config', str(config)])
        self.assertEqual(code, 2)
        self.assertEqual(json.loads(output.getvalue())['publish_status'], 'failed')
        self.assertTrue(self.md.with_suffix('.html').is_file())
        record = json.loads((self.md.parent / '04-render' / 'report-delivery.json').read_text())
        self.assertFalse(record['delivery_complete'])

    def test_bare_cli_in_a_relocated_skill_reads_its_saved_profile(self):
        tool = self.root / 'relocated-tools'
        shutil.copytree(Path(finalize_process.__file__).resolve().parent.parent, tool,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc', 'reporting.json'))
        self.config(tool / 'reporting.json')
        fake = """import argparse,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('md');p.add_argument('--html');p.add_argument('--team-id');p.add_argument('--root-folder-id');p.add_argument('--new-run',action='store_true');p.add_argument('--expected-md-sha256');p.add_argument('--expected-html-sha256');a=p.parse_args()
Path(a.md).with_suffix('.called.json').write_text(json.dumps(vars(a)))
print(json.dumps({'status':'success','url':'https://example.test/read-back','md_sha256':a.expected_md_sha256,'html_sha256':a.expected_html_sha256}))
"""
        (tool / 'scripts' / 'report_to_joyspace.py').write_text(fake)
        run = subprocess.run([sys.executable, '-B', str(tool / 'scripts' / 'finalize_process.py'), str(self.md), '--mode', 'process'],
                             cwd=self.root, capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertEqual(json.loads(run.stdout)['publish_status'], 'success')
        self.assertEqual(json.loads(self.md.with_suffix('.called.json').read_text())['team_id'], 'team-A')


if __name__ == '__main__':
    unittest.main()
