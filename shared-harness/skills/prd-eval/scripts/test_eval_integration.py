"""Offline composed fixtures: real producers and finalizer, fake publisher transport.

No installed skill, real PRD, knowledge store or network is read or written.
"""
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import check_eval_bundle as bundle_module
from check_eval_bundle import check_bundle, report_body, canonical_sha, analysis_paths
from evidence_guard import review_binding
from test_metric_validation import save


SOURCE_ROOT = Path(__file__).resolve().parents[3]
EVAL = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


FAKE_REPORTER = '''from _report_impl import *
if __name__ == '__main__':
    import argparse, json, sys
    from datetime import datetime
    from pathlib import Path
    import _report_impl as report
    from test_report_to_joyspace import FakeClient
    import test_report_to_joyspace as fake_fixture
    fake_fixture.report = report
    p = argparse.ArgumentParser()
    p.add_argument('markdown', type=Path)
    p.add_argument('--html', type=Path, required=True)
    p.add_argument('--new-run', action='store_true')
    p.add_argument('--team-id')
    p.add_argument('--root-folder-id')
    p.add_argument('--expected-md-sha256')
    p.add_argument('--expected-html-sha256')
    a = p.parse_args()
    if a.team_id:
        report.configure_destination(a.team_id, a.root_folder_id)
    root = a.markdown.parent
    state = root / '04-render' / 'joyspace-upload.json'
    client_path = root / '.fake-client.json'
    calls_path = root / '.fake-publish-calls.json'
    calls = json.loads(calls_path.read_text()) if calls_path.exists() else []
    calls.append({'markdown': str(a.markdown), 'new_run': a.new_run})
    calls_path.write_text(json.dumps(calls))
    client = FakeClient()
    if client_path.exists():
        client.__dict__.update(json.loads(client_path.read_text()))
    client.folder_list = [{'id': 'week', 'name': '2026.11.09-2026.11.15'}]
    report.now = lambda: datetime(2026, 11, 12, 10, tzinfo=report.SHANGHAI)
    lose = root / '.fake-lose-response'
    if lose.exists():
        client.lost_response = True
        client.defer_report_lookup = True
        lose.unlink()
    else:
        client.defer_report_lookup = False
    try:
        expected = {'md_sha256': a.expected_md_sha256, 'html_sha256': a.expected_html_sha256}
        result = report.publish(a.markdown, a.html, state, client, new_run=a.new_run, expected_hashes=expected)
        print(json.dumps(result))
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
    finally:
        client_path.write_text(json.dumps(client.__dict__))
'''


class ComposedEvaluation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tools_temp = tempfile.TemporaryDirectory(prefix='relocated 评估 tools ')
        cls.tool_root = Path(cls.tools_temp.name)
        cls.analyzer = cls.tool_root / 'prd-process-analyzer'
        cls.scorer = cls.tool_root / 'prd-changepoint-scorer'
        cls.eval_root = cls.tool_root / 'prd-eval'
        suite_root = EVAL.parent.parent
        analyzer_source = suite_root / 'prd-process-analyzer'
        if not analyzer_source.is_dir():
            analyzer_source = SOURCE_ROOT / 'prd-process-analyzer-kit' / 'prd-process-analyzer'
        for source, target in [
            (analyzer_source, cls.analyzer),
            (suite_root / 'prd-changepoint-scorer', cls.scorer),
            (EVAL.parent, cls.eval_root),
        ]:
            shutil.copytree(source, target, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
            (target / 'reporting.json').unlink(missing_ok=True)
        reporter = cls.analyzer / 'scripts' / 'report_to_joyspace.py'
        reporter.rename(reporter.with_name('_report_impl.py'))
        reporter.write_text(FAKE_REPORTER, encoding='utf-8')

    @classmethod
    def tearDownClass(cls):
        cls.tools_temp.cleanup()

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='unknown host 空格 项目 ')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'native-output'
        self.root.mkdir()
        self.clean = Path(self.temp.name) / 'unrelated-cwd'
        self.clean.mkdir()
        self.cp_path = self.root / 'changepoint-score' / 'changepoints.json'
        self.process_path = self.root / 'process-judgements.json'
        self.md = self.root / 'eval-report.md'
        self.fixture()

    def command(self, *args, success=True):
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1')
        result = subprocess.run([sys.executable, '-B', *map(str, args)], cwd=self.clean,
                                env=env, capture_output=True, text=True, encoding='utf-8')
        if success:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        else:
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        return result

    def finalize(self, *args, success=True, auto=False):
        if not auto and not any(x in args for x in ('--publish', '--publish-only', '--publisher', '--delivery-config')):
            args += ('--local-only',)
        r = self.command(self.eval_root / 'scripts' / 'finalize_eval.py', self.md,
                         '--analyzer-dir', self.analyzer, *args, success=success)
        return read(self.root / '04-render' / 'eval-check.json') if success else r

    def score(self):
        self.command(self.scorer / 'scripts' / 'score.py', self.cp_path, '--require-evidence', '--require-coverage')
        self.command(self.analyzer / 'scripts' / 'process_score.py', self.process_path, '--require-evidence')

    def review_report(self):
        save(self.root / '03-analyze' / 'report-review.json', {
            'schema': 'prd-evaluation/report-review/v1', 'verdict': 'supported',
            'report_body_sha256': hashlib.sha256(report_body(self.md.read_text()).encode()).hexdigest(),
            'process_sha256': digest(self.process_path), 'changepoints_sha256': digest(self.cp_path),
            'rationale': '合成fixture逐句对照所建原需求、初稿与终稿；不声称历史事实重验',
            'evidence_refs': ['process:E1', 'changepoint:E3'],
            'analysis_sha256': {str(path.relative_to(self.root)): digest(path)
                                for path in analysis_paths(self.root) if path.is_file()}})

    def collected_metrics(self):
        transcript = self.root / 'source.jsonl'
        records = [{'timestamp': '2026-11-20T09:59:00+08:00', 'message': {
            'role': 'assistant', 'id': 'initial', 'content': '请核对初始判断。',
            'usage': {'input_tokens': 200, 'output_tokens': 10}}}]
        for i in range(6):
            records.extend([
                {'timestamp': '2026-11-20T10:%02d:00+08:00' % (i * 2),
                 'message': {'role': 'user', 'content': '这轮的产品口径变动%d，请按原需求处理。' % i}},
                {'timestamp': '2026-11-20T10:%02d:00+08:00' % (i * 2 + 1),
                 'message': {'role': 'assistant', 'id': 'answer-%d' % i, 'content': '记录此次处理。',
                             'usage': {'input_tokens': 200, 'output_tokens': 10}}}])
        transcript.write_text(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in records), encoding='utf-8')
        scan_path = self.root / '01-collect' / 'scan.json'
        scan_path.parent.mkdir()
        run = self.command(self.analyzer / 'scripts' / 'scan_transcript.py', transcript, '--json')
        scan = json.loads(run.stdout)
        save(scan_path, scan)
        rounds = [{'round': i, 'bucket': 'correction' if i <= 3 else 'other',
                   'summary': '合成轮次', 'evidence': 'source.jsonl:L%d' % (2 * i),
                   'classification': {'reason': '合成夹具逐轮分类',
                                      'prior_ai': ({'stance': 'settled', 'text': '原判断',
                                                    'evidence': 'source.jsonl:L%d' % (2 * i - 1)}
                                                   if i <= 3 else {'stance': 'none'}),
                                      'user_effect': 'corrects_ai' if i <= 3 else 'progresses'}} for i in range(1, 7)]
        buckets = self.root / '02-clean' / 'dialogue-buckets.json'
        save(buckets, {'prd_id': 'SYNTHETIC', 'rounds': rounds, 'excluded': []})
        self.command(self.analyzer / 'scripts' / 'dialogue_check.py', buckets, '--scan-json', scan_path,
                     '--require-classification')
        s = scan['summary']
        return '''## 一、提效事实

| 指标 | 数值 | 口径 |
|---|---|---|
| 耗时 | 活跃%.2f小时 | 按会话时间估算 |
| token 消耗 | 未缓存输入%d / 输出%d | 已观测主会话 |
| 对话次数 | 6 | 已分桶 |
| 纠错次数 | 3 | 原话复核 |
| 澄清次数 | 0 | 原话复核 |
| 其他对话次数 | 3 | 原话复核 |
| 文本终版/初版采纳率 | 不可算 | 无初稿 |
| 语义采纳率 | 不可算 | 无初稿 |
''' % (s['time_cost']['active_hours'], s['input_tokens_fresh'], s['output_tokens_total'])

    def fixture(self):
        facts = self.root / 'facts'
        facts.mkdir()
        texts = {'requirements.md': '本期要求服务A生成凭据。\n凭据有效期必须为10分钟。\n',
                 'first.md': '服务A生成凭据。\n凭据有效期随后补齐。\n',
                 'final.md': '服务A生成凭据。\n凭据有效期必须为10分钟。\n'}
        for name, text in texts.items():
            (facts / name).write_text(text, encoding='utf-8')
        self.cp = {'mode': 'with_baseline', 'prd_id': 'SYNTHETIC', 'sources': [], 'evidence': [],
                   'changepoints': [{'id': 'C1', 'title': '生成带有效期的凭据', 'level': 'big',
                       'status': 'correct', 'verdict': 'human_reviewed', 'confidence': 'high',
                       'evolution': 'incomplete_later', 'repair_group': 'lifetime', 'evidence': '初稿方向正确，后补有效期',
                       'evidence_refs': ['E1', 'E3'], 'before_evidence_refs': ['E2'], 'after_evidence_refs': ['E3']}]}
        for sid, name, role in [('REQ', 'requirements.md', 'requirements'), ('FIRST', 'first.md', 'initial'),
                                ('FINAL', 'final.md', 'final')]:
            self.cp['sources'].append({'id': sid, 'path': '../facts/' + name, 'role': role,
                                       'sha256': digest(facts / name)})
        for eid, sid, quote in [('E1', 'REQ', texts['requirements.md'].strip()),
                                ('E2', 'FIRST', texts['first.md'].strip()), ('E3', 'FINAL', texts['final.md'].strip())]:
            self.cp['evidence'].append({'id': eid, 'source_id': sid, 'locator': {'lines': [1, 2]}, 'quote': quote})
        self.cp['requirement_coverage'] = {'schema': 'prd-changepoint-scorer/coverage/v1', 'scope': 'complete',
            'inventory_evidence_refs': ['E1'], 'requirements': [{'id': 'R1', 'text': '生成带有效期凭据',
                'state': 'covered', 'source_evidence_refs': ['E1'], 'result_evidence_refs': ['E3'],
                'changepoint_ids': ['C1'], 'rationale': '本合成输入的两行要求作为一个业务单元'}]}
        candidate = self.cp['changepoints'][0]
        candidate['support_review'] = {'verdict': 'supported', 'rationale': '方向正确后补完整',
                                       'binding': review_binding(candidate, self.cp)}
        save(self.cp_path, self.cp)
        self.process = {'prd_id': 'SYNTHETIC', 'sources': copy.deepcopy(self.cp['sources']),
            'evidence': copy.deepcopy(self.cp['evidence']), 'judgements': [
                {'id': 'P1', 'kind': 'missed_ask', 'mapped_to': 'C1', 'evidence': '有效期未明确时未追问',
                 'evidence_refs': ['E1', 'E2', 'E3']},
                {'id': 'P2', 'kind': 'structure_wrong', 'evidence': '独立过程结构fixture', 'evidence_refs': ['E2']}]}
        for s in self.process['sources']:
            s['path'] = s['path'].replace('../facts/', 'facts/')
        for item in self.process['judgements']:
            item['support_review'] = {'verdict': 'supported', 'rationale': '合成独立复核声明',
                                      'binding': review_binding(item, self.process)}
        save(self.process_path, self.process)
        self.score()
        save(self.root / '03-analyze' / 'duplicate-review.json', {
            'schema': 'prd-evaluation/duplicate-review/v1', 'process_sha256': digest(self.process_path),
            'changepoints_sha256': digest(self.cp_path), 'groups': [{'repair_group': 'lifetime',
                'member_ids': ['C1'], 'process_ids': ['P1'], 'disposition': 'mapped',
                'reason': '同一有效期补全已经收修复费用', 'evidence_refs': ['process:E2', 'changepoint:E3']}],
            'separate_process': [{'process_id': 'P2', 'reason': '合成结构问题独立于有效期缺口',
                                  'evidence_refs': ['process:E2']}]})
        section = self.collected_metrics()
        self.command(self.analyzer / 'scripts' / 'adoption_rate.py', '--initial', facts / 'first.md',
                     '--final', facts / 'final.md', '--out-dir', self.root / '03-analyze',
                     '--initial-role', '工作初稿', '--final-role', '同层交付稿', '--comparison-layer', 'same')
        units_path = self.root / '03-analyze' / 'adoption-units.json'
        units = read(units_path)
        save(self.root / '03-analyze' / 'adoption-judgements.json', {'units_sha256': digest(units_path), 'judgements': [
            {'id': x['id'], 'semantic': 'changed', 'note': '终稿第二行补有效期', 'difference': '初稿未限定有效期'}
            for x in units['units'] if not x['verbatim']]})
        self.command(self.analyzer / 'scripts' / 'adoption_rate.py', '--aggregate', units_path,
                     self.root / '03-analyze' / 'adoption-judgements.json')
        summary = read(self.root / '03-analyze' / 'adoption-summary.json')
        section = section.replace('| 不可算 | 无初稿 |', '| %.1f%% | 已核单元 |' % (100 * summary['文本采纳率']), 1)
        section = section.replace('| 不可算 | 无初稿 |', '| %.1f%% | 同一分母 |' % (100 * summary['语义采纳率']), 1)
        analysis = ('\n## 知识库查了什么，哪些用到了\n\n本次原始工具记录没有知识库访问，使用原需求和初终稿核对。\n'
                    '\n## 关键返工与根因\n\n原始fixture初稿方向正确，后补有效期。\n'
                    '\n## 终稿未闭合与业务影响\n\n有效期已明确，未取到真实运行行为。\n'
                    '\n## 下次优先改动与验收\n\n初稿明确有效期，测试到期前后凭据是否可用。\n')
        (self.root / 'process-report.md').write_text('# 合成过程报告\n\n' + section + analysis, encoding='utf-8')
        product = read(self.cp_path.parent / 'scored.json')['independent_gross']
        process_deduction = read(self.root / 'process-scored.json')['total_deduction']
        self.md.write_text('# 合成综合评估\n\n' + section + analysis + '\n## 二、提效参考\n\n| 账目 | 分 |\n|---|---|\n'
                           '| 产物侧参考账 | %s |\n| 过程扣分 | %s |\n| 综合参考分 | %s |\n'
                           '\n### 逐条判定\n\n'
                           '| 改造点 | 判定 | 依据 |\n|---|---|---|\n'
                           '| 生成带有效期的凭据 | 方向正确后补完整 | 初稿方向正确，后补有效期 |\n' %
                           (product, process_deduction, product - process_deduction), encoding='utf-8')
        save(self.root / 'feedback.json', {'schema_version': '1.1',
            'scope': {'topic': '合成综合评估', 'coverage': 'full', 'gaps': []},
            'sources': [], 'evidence': [], 'events': [], 'actions': []})
        self.review_report()

    def test_local_full_same_renderer_no_publication_or_knowledge_write(self):
        result = self.finalize()
        self.assertEqual(result['status'], 'local_ready')
        self.assertEqual(result['publish_status'], 'skipped')
        self.assertEqual(result['child_publish_invocations'], 0)
        self.assertEqual(self.md.read_text().count('<!-- prd-feedback-loop:start -->'), 1)
        self.assertTrue(self.md.with_suffix('.html').is_file())
        self.assertTrue((self.root / 'knowledge-confirmation.md').is_file())
        self.assertFalse((self.root / '.fake-client.json').exists())
        self.assertEqual(list(self.clean.iterdir()), [])

    def test_only_final_report_publishes_once_and_retry_resumes_existing_run(self):
        first = self.finalize('--publish', '--publisher', 'joyspace', '--new-run')
        client = read(self.root / '.fake-client.json')
        self.assertEqual(client['writes'].count('report'), 1)
        self.assertEqual(client['writes'].count('upload'), 1)
        second = self.finalize('--publish-only', '--publisher', 'joyspace')
        self.assertEqual(first['publication']['run_id'], second['publication']['run_id'])
        self.assertEqual(client['writes'], read(self.root / '.fake-client.json')['writes'])
        calls = read(self.root / '.fake-publish-calls.json')
        self.assertTrue(all(Path(c['markdown']).name == 'eval-report.md' for c in calls))

    def automatic_policy(self):
        save(self.root / '.prd-reporting.json', {'schema': 'prd-report-delivery/config/v1',
            'mode': 'auto', 'publisher': 'joyspace',
            'destination': {'team_id': 'portable-team', 'root_folder_id': 'portable-root'}})

    def test_bare_command_automatically_publishes_configured_final_report_once(self):
        self.automatic_policy()
        first = self.finalize(auto=True)
        second = self.finalize(auto=True)
        self.assertEqual(first['publish_status'], 'success')
        self.assertEqual(first['publication']['run_id'], second['publication']['run_id'])
        client = read(self.root / '.fake-client.json')
        self.assertEqual(client['writes'].count('report'), 1)
        self.assertEqual(client['writes'].count('upload'), 1)
        self.assertEqual(first['publication']['destination']['team_id'], 'portable-team')
        calls = read(self.root / '.fake-publish-calls.json')
        self.assertEqual([Path(c['markdown']).name for c in calls], ['eval-report.md', 'eval-report.md'])
        self.assertTrue(second['delivery_complete'])
        self.assertTrue(second['delivery']['publisher_invoked'])

    def test_automatic_failure_then_bare_retry_recovers_without_duplicate(self):
        self.automatic_policy()
        (self.root / '.fake-lose-response').touch()
        self.finalize(auto=True, success=False)
        failed = read(self.root / '04-render' / 'eval-check.json')
        self.assertEqual(failed['publish_status'], 'failed')
        self.assertFalse(failed['delivery_complete'])
        result = self.finalize(auto=True)
        self.assertEqual(result['publish_status'], 'success')
        self.assertEqual(read(self.root / '.fake-client.json')['writes'].count('report'), 1)

    def test_automatic_new_report_version_starts_new_run_only_after_terminal_success(self):
        self.automatic_policy()
        first = self.finalize(auto=True)
        self.md.write_text(self.md.read_text() + '\n补充说明：同一合成案例的新一轮报告。\n')
        self.review_report()
        second = self.finalize(auto=True)
        self.assertNotEqual(first['publication']['run_id'], second['publication']['run_id'])
        self.assertEqual(read(self.root / '.fake-client.json')['writes'].count('report'), 2)

    def test_explicit_local_bypasses_even_configured_automatic_delivery(self):
        self.automatic_policy()
        result = self.finalize('--local-only', auto=True)
        self.assertEqual(result['publish_status'], 'skipped')
        self.assertTrue(result['delivery_complete'])
        self.assertFalse((self.root / '.fake-client.json').exists())

    def test_no_destination_is_visible_incomplete_delivery_not_silent_local_success(self):
        self.finalize(auto=True, success=False)
        result = read(self.root / '04-render' / 'eval-check.json')
        self.assertEqual(result['status'], 'local_ready')
        self.assertEqual(result['publish_status'], 'configuration_required')
        self.assertFalse(result['delivery_complete'])
        self.assertFalse((self.root / '.fake-client.json').exists())

    def test_scorer_interruption_automatically_publishes_checked_partial_report(self):
        self.automatic_policy()
        (self.cp_path.parent / 'scored.json').unlink()
        self.md.unlink()
        first = self.finalize(auto=True)
        self.assertEqual(first['status'], 'partial_ready')
        self.assertFalse(first['evaluation_complete'])
        self.assertEqual(first['publish_status'], 'success')
        self.assertIn('评估未完成', self.md.read_text())
        self.assertIn('不可算（产物支未完成）', self.md.read_text())
        self.assertGreater(len(first['pending']), 0)
        again = self.finalize(auto=True)
        self.assertEqual(first['publication']['run_id'], again['publication']['run_id'])
        client = read(self.root / '.fake-client.json')
        self.assertEqual(client['writes'].count('report'), 1)
        self.assertEqual(client['writes'].count('upload'), 1)

    def test_missing_entire_product_branch_does_not_hold_back_valid_process(self):
        self.automatic_policy()
        for item in self.process['judgements']:
            item.pop('mapped_to', None)
            item['support_review']['binding'] = review_binding(item, self.process)
        save(self.process_path, self.process)
        self.command(self.analyzer / 'scripts' / 'process_score.py', self.process_path, '--require-evidence')
        self.cp_path.unlink()
        (self.cp_path.parent / 'scored.json').unlink()
        self.md.unlink()
        result = self.finalize(auto=True)
        self.assertEqual(result['status'], 'partial_ready')
        self.assertEqual(result['publish_status'], 'success')
        self.assertFalse(result['evaluation_complete'])

    def test_local_review_renders_without_any_ledger_or_publication(self):
        target = self.root / 'visible-only'
        target.mkdir()
        md = target / 'eval-report.md'
        md.write_text('# Visible facts\n\n## 评估状态：本地证据报告，完整评估未通过\n\n'
                      '核对到一条规则。\n\n## 一、提效事实\n\n| 指标 | 数值 | 来源 |\n|---|---|---|\n' +
                      ''.join('| %s | 不可得 | 记录缺失 |\n' % label for label in
                              ('耗时', 'token 消耗', '对话次数', '纠错次数', '澄清次数', '其他对话次数')) +
                      '| 文本终版/初版采纳率 | 不可算 | 未取得初版 |\n'
                      '| 语义采纳率 | 不可算 | 未取得初版 |\n\n'
                      '## 知识库查了什么，哪些用到了\n\n宿主只提供当前文字，历史检索不可得。\n\n'
                      '## 关键返工与根因\n\n缺原稿，尚无法判断。\n\n'
                      '## 终稿未闭合与业务影响\n\n仅核对当前可见规则。\n\n'
                      '## 下次优先改动与验收\n\n取得原版后检查规则来源是否一致。\n', encoding='utf-8')
        script = self.eval_root / 'scripts' / 'finalize_eval.py'
        result = self.command(script, md, '--analyzer-dir', self.analyzer, '--local-review')
        receipt = json.loads(result.stdout)
        self.assertEqual(receipt['status'], 'local_review_rendered')
        self.assertFalse(receipt['evaluation_complete'])
        self.assertIn('核对到一条规则', md.with_suffix('.html').read_text())
        self.assertFalse((target / '04-render/joyspace-upload.json').exists())
        self.command(script, md, '--analyzer-dir', self.analyzer, '--local-review', '--publish-only', success=False)

    def test_partial_delivery_does_not_relax_process_source_validation(self):
        self.automatic_policy()
        (self.cp_path.parent / 'scored.json').unlink()
        path = self.root / 'process-report.md'
        path.write_text(path.read_text().replace('| 纠错次数 | 3', '| 纠错次数 | 9'))
        self.finalize(auto=True, success=False)
        self.assertFalse((self.root / '.fake-client.json').exists())

    def test_product_completion_after_partial_publishes_a_complete_version_with_history(self):
        self.automatic_policy()
        score_path = self.cp_path.parent / 'scored.json'
        original_score, original_report = score_path.read_bytes(), self.md.read_text()
        score_path.unlink()
        partial = self.finalize(auto=True)
        score_path.write_bytes(original_score)
        self.md.write_text(original_report)
        self.review_report()
        complete = self.finalize(auto=True)
        self.assertTrue(complete['evaluation_complete'])
        self.assertEqual(complete['publish_status'], 'success')
        self.assertNotEqual(partial['publication']['run_id'], complete['publication']['run_id'])
        self.assertTrue(list((self.root / '04-render/joyspace-upload-runs').glob('*.json')))
        client = read(self.root / '.fake-client.json')
        self.assertEqual(client['writes'].count('report'), 2)  # two disclosed report versions

    def test_unknown_creation_result_recovers_without_second_report_or_upload(self):
        (self.root / '.fake-lose-response').touch()
        self.finalize('--publish', '--publisher', 'joyspace', success=False)
        self.assertEqual(read(self.root / '.fake-client.json')['writes'].count('report'), 1)
        result = self.finalize('--publish-only', '--publisher', 'joyspace')
        self.assertEqual(result['publish_status'], 'success')
        client = read(self.root / '.fake-client.json')
        self.assertEqual(client['writes'].count('report'), 1)
        self.assertEqual(client['writes'].count('upload'), 1)

    def test_source_facts_or_locator_drift_stops_before_publication(self):
        path = self.root / 'facts' / 'requirements.md'
        path.write_text(path.read_text().replace('10分钟', '20分钟'))
        self.finalize('--publish', '--publisher', 'joyspace', success=False)
        self.assertFalse((self.root / '.fake-client.json').exists())

    def test_report_fact_change_invalidates_explicit_review(self):
        self.md.write_text(self.md.read_text().replace('初稿方向正确', '初稿方向错误'))
        self.finalize(success=False)

    def test_all_metric_numbers_checked_in_final_report(self):
        self.md.write_text(self.md.read_text().replace('| 纠错次数 | 3', '| 纠错次数 | 2'))
        self.review_report()
        self.finalize(success=False)

    def test_denominator_unit_tamper_cannot_reuse_old_summary(self):
        path = self.root / '03-analyze' / 'adoption-units.json'
        data = read(path)
        data['unit_count'] -= 1
        save(path, data)
        self.finalize(success=False)

    def test_each_scored_ledger_field_tamper_is_recomputed(self):
        for path, field, value in [(self.root / 'process-scored.json', 'total_deduction', 0),
                                   (self.cp_path.parent / 'scored.json', 'independent_gross', 99),
                                   (self.cp_path.parent / 'scored.json', 'net_detail', {})]:
            original = path.read_bytes()
            with self.subTest(field=field):
                data = read(path); data[field] = value; save(path, data)
                self.finalize(success=False)
                path.write_bytes(original)

    def test_duplicate_review_missing_or_stale_is_rejected(self):
        path = self.root / '03-analyze' / 'duplicate-review.json'
        data = read(path); data['groups'][0]['disposition'] = 'unresolved'; save(path, data)
        self.finalize(success=False)
        data['groups'][0]['disposition'] = 'mapped'; data['process_sha256'] = '0' * 64; save(path, data)
        self.finalize(success=False)

    def test_feedback_change_cannot_use_publish_only_receipt(self):
        self.finalize()
        path = self.root / 'feedback.json'
        data = read(path); data['scope']['gaps'] = ['补充已核范围']; save(path, data)
        self.finalize('--publish-only', '--publisher', 'joyspace', success=False)
        self.assertFalse((self.root / '.fake-client.json').exists())

    def test_matching_but_forged_scan_and_report_fail_source_replay(self):
        scan_path = self.root / '01-collect/scan.json'
        scan = read(scan_path)
        self.assertEqual(scan['summary']['input_tokens_fresh'], 1400)
        scan['summary']['input_tokens_fresh'] = 1700
        save(scan_path, scan)
        dialogue_path = self.root / '02-clean/dialogue-summary.json'
        dialogue = read(dialogue_path)
        dialogue['input_bindings'][1]['sha256'] = digest(scan_path)
        save(dialogue_path, dialogue)
        for path in (self.root / 'process-report.md', self.md):
            path.write_text(path.read_text().replace('未缓存输入1400', '未缓存输入1700'))
        self.review_report()
        result = self.finalize(success=False)
        self.assertIn('重算不一致', result.stderr)

    def test_nonexistent_round_evidence_cannot_be_reclassified_as_grounded(self):
        buckets_path = self.root / '02-clean/dialogue-buckets.json'
        buckets = read(buckets_path)
        buckets['rounds'][0]['classification']['prior_ai']['evidence'] = 'nonexistent.jsonl:L999'
        save(buckets_path, buckets)
        self.command(self.analyzer / 'scripts/dialogue_check.py', buckets_path, '--scan-json',
                     self.root / '01-collect/scan.json', '--require-classification')
        result = self.finalize(success=False)
        self.assertIn('冻结会话', result.stderr)

    def test_publish_only_never_drops_complete_report_to_partial(self):
        self.automatic_policy()
        self.finalize(auto=True)
        before = self.md.read_bytes()
        (self.cp_path.parent / 'scored.json').unlink()
        self.finalize('--publish-only', '--publisher', 'joyspace', success=False)
        self.assertEqual(self.md.read_bytes(), before)
        self.assertEqual(len(read(self.root / '.fake-publish-calls.json')), 1)

    def test_partial_output_cannot_replace_a_verified_source_or_draft(self):
        html = self.md.with_suffix('.html')
        html.write_bytes((self.root / 'facts' / 'first.md').read_bytes())
        source = next(s for s in self.process['sources'] if s['id'] == 'FIRST')
        source['path'] = html.name
        for item in self.process['judgements']:
            item['support_review']['binding'] = review_binding(item, self.process)
        save(self.process_path, self.process)
        self.command(self.analyzer / 'scripts' / 'process_score.py', self.process_path, '--require-evidence')
        (self.cp_path.parent / 'scored.json').unlink()
        original = self.md.read_bytes(), html.read_bytes()
        self.finalize(success=False)
        self.assertEqual((self.md.read_bytes(), html.read_bytes()), original)

    def test_independently_valid_product_ledger_for_other_prd_is_refused(self):
        self.cp['prd_id'] = 'UNRELATED-PRD'
        save(self.cp_path, self.cp)
        self.command(self.scorer / 'scripts' / 'score.py', self.cp_path, '--require-evidence', '--require-coverage')
        self.review_report()
        rejected = self.finalize(success=False)
        self.assertIn('PRD标识不一致', rejected.stderr)

    def test_reader_cannot_receive_wrong_subscore_or_missing_root_cause(self):
        before = self.md.read_text()
        deduction = read(self.root / 'process-scored.json')['total_deduction']
        self.md.write_text(before.replace('| 过程扣分 | %s |' % deduction, '| 过程扣分 | 99 |'))
        self.review_report()
        self.assertIn('过程扣分与当前原账本不一致', self.finalize(success=False).stderr)
        self.md.write_text(before.replace('## 关键返工与根因', '## 其他'))
        self.review_report()
        self.assertIn('缺少供读者决策的正文', self.finalize(success=False).stderr)
        self.md.write_text(before.replace('## 终稿未闭合与业务影响', '## 评分与复核范围'))
        self.review_report()
        self.assertIn('报告缺少供读者决策的正文: 终稿未闭合与业务影响', self.finalize(success=False).stderr)

    def test_existing_mapping_cannot_be_described_as_no_counterpart(self):
        review_path = self.root / '03-analyze/duplicate-review.json'
        review = read(review_path)
        review['groups'][0].update(disposition='no_process_counterpart', process_ids=[])
        save(review_path, review)
        self.assertIn('已映射项不一致', self.finalize(success=False).stderr)

    def test_stale_sidechain_and_changed_rework_cannot_pass_current_report_review(self):
        scan = self.root / '01-collect/scan.json'
        source = read(scan)['files'][0]
        raw = Path(source['source_path'])
        agent = 'a12345678'
        lines = [json.loads(line) for line in raw.read_bytes().splitlines()]
        activity = lines[-1]['message']
        activity['content'] = [{'type': 'text', 'text': activity['content']},
                               {'type': 'tool_use', 'id': 'delegate-1', 'name': 'Agent', 'input': {}}]
        lines.append({'timestamp': lines[-1]['timestamp'], 'message': {'role': 'user', 'content': [
            {'type': 'tool_result', 'tool_use_id': 'delegate-1', 'content': 'agentId: ' + agent}]}})
        raw.write_text(''.join(json.dumps(line, ensure_ascii=False) + '\n' for line in lines))
        collector = self.command(self.analyzer / 'scripts/scan_transcript.py', raw, '--json')
        save(scan, json.loads(collector.stdout))
        self.command(self.analyzer / 'scripts/dialogue_check.py', self.root / '02-clean/dialogue-buckets.json',
                     '--scan-json', scan, '--require-classification')
        child = self.root / 'side.jsonl'
        child.write_text(json.dumps({'agentId': agent, 'sessionId': raw.stem, 'message': {'role': 'assistant', 'content': [
            {'type': 'tool_use', 'id': 'read-1', 'name': 'Read', 'input': {'file_path': 'knowledge/rule.md'}}]}}) + '\n' +
            json.dumps({'message': {'role': 'user', 'content': [
                {'type': 'tool_result', 'tool_use_id': 'read-1', 'content': '有效期十分钟'}]}}, ensure_ascii=False) + '\n')
        manifest, trace, _, rework = analysis_paths(self.root)
        save(manifest, {'sources': [
            {'path': str(raw), 'role': 'main', 'from_line': 1, 'until_line': len(lines), 'sha256': digest(raw)},
            {'path': str(child), 'role': 'subagent', 'from_line': 1, 'until_line': 2, 'sha256': digest(child),
             'parent_source': str(raw), 'parent_tool_id': 'delegate-1', 'parent_result_line': len(lines)}]})
        self.command(self.analyzer / 'scripts/knowledge_trace.py', manifest, '--out', trace)
        labeled = self.command(self.analyzer / 'scripts/knowledge_trace.py', manifest, '--verify', trace,
                               '--scan', scan, '--report-summary').stdout.strip()
        for path in (self.root / 'process-report.md', self.md):
            text = path.read_text().replace('本次原始工具记录没有知识库访问，使用原需求和初终稿核对。',
                                            labeled + '\n\n子助手返回有效期规则。')
            path.write_text(text)
        save(rework, {'changes': ['合成版本记录']})
        self.review_report()
        verified = self.finalize()
        self.assertEqual(verified['local_check']['knowledge_replay']['source_count'], 2)
        old_child = child.read_bytes()
        child.write_bytes(old_child + b'\n')
        self.assertIn('来源缺少摘要或已变更', self.finalize(success=False).stderr)
        child.write_bytes(old_child)
        save(rework, {'changes': ['事后替换']})
        self.assertIn('正文复核未绑定当前知识与返工记录版本', self.finalize(success=False).stderr)

    def test_unsupported_knowledge_count_cannot_reach_html_or_sync(self):
        self.automatic_policy()
        self.md.write_text(self.md.read_text().replace('本次原始工具记录没有知识库访问，使用原需求和初终稿核对。',
                                                      '本次查知识库 87 次，命中 86 次，采用 85 条规则。'))
        self.review_report()
        self.assertIn('知识统计须使用台账', self.finalize(auto=True, success=False).stderr)
        self.assertFalse(self.md.with_suffix('.html').exists())
        self.assertFalse((self.root / '.fake-client.json').exists())

    def test_independent_process_cli_rejects_displayed_metrics_in_conflict_with_log(self):
        path = self.root / 'process-report.md'
        path.write_text(path.read_text().replace('未缓存输入1400', '未缓存输入987654'))
        result = self.command(self.analyzer / 'scripts/finalize_process.py', path, '--mode', 'process', '--local-only',
                              success=False)
        self.assertIn('报告token分项与scan.json不一致', result.stderr)
        self.assertFalse(path.with_suffix('.html').exists())

    def test_missing_metrics_are_degraded_and_combined_score_unavailable(self):
        for path in [self.root / '01-collect' / 'scan.json', self.root / '02-clean' / 'dialogue-summary.json']:
            path.unlink()
        for path in [self.root / 'process-report.md', self.md]:
            lines = path.read_text().splitlines()
            labels = ['耗时', 'token 消耗', '对话次数', '纠错次数', '澄清次数', '其他对话次数']
            lines = ['| %s | 不可得 | 缺原始会话 |' % line.split('|')[1].strip()
                     if line.startswith('| ') and line.split('|')[1].strip() in labels else line for line in lines]
            text = '\n'.join(lines) + '\n'
            if path == self.md:
                text = text.replace('| 综合参考分 | 73.0 |', '| 综合参考分 | 不可算 |')
            path.write_text(text)
        # Use the actual producer value instead of assuming this fixture's score.
        import re
        self.md.write_text(re.sub(r'\| 综合参考分 \| [0-9.]+ \|', '| 综合参考分 | 不可算 |', self.md.read_text()))
        self.md.write_text(self.md.read_text().replace('## 一、提效事实', '## 评估状态：证据范围有限\n\n缺原始会话。\n\n## 一、提效事实', 1))
        self.review_report()
        result = self.finalize()
        self.assertIsNone(result['local_check']['net_reference_score'])
        self.assertEqual(result['local_check']['metrics']['metrics']['status'], 'degraded_metrics_unavailable')
        self.assertFalse(result['evaluation_complete'])

    def test_output_alias_cannot_overwrite_raw_source(self):
        html = self.md.with_suffix('.html')
        for target in (self.root / 'facts' / 'requirements.md', self.root / 'source.jsonl'):
            with self.subTest(source=target.name):
                html.unlink(missing_ok=True)
                os.link(target, html)
                before = target.read_bytes()
                self.finalize(success=False)
                self.assertEqual(target.read_bytes(), before)
                html.unlink()
                self.command(self.eval_root / 'scripts' / 'check_eval_bundle.py', self.root,
                             '--analyzer-dir', self.analyzer, '--out', target, success=False)
                self.assertEqual(target.read_bytes(), before)

    def test_parallel_runs_are_refused_without_overwriting_live_outputs(self):
        lock = self.root / '.eval-finalize.lock'
        lock.write_text('pid=external-running-fixture\n')
        before = self.md.read_bytes()
        self.finalize(success=False)
        self.assertEqual(self.md.read_bytes(), before)
        self.assertTrue(lock.exists())

    def test_legacy_layout_check_is_explicitly_not_admission(self):
        (self.root / '01-collect' / 'scan.json').unlink()
        r = self.command(self.eval_root / 'scripts' / 'check_process_report.py', self.root, '--layout-only')
        self.assertIn('不代表严格可复用', r.stdout)
        self.finalize(success=False)

    def test_zero_corrections_still_finalizes_nonempty_feedback_without_login(self):
        buckets_path = self.root / '02-clean' / 'dialogue-buckets.json'
        dialogue_path = self.root / '02-clean' / 'dialogue-summary.json'
        buckets, dialogue = read(buckets_path), read(dialogue_path)
        for row in buckets['rounds']:
            row['bucket'] = 'other'
            row['classification']['user_effect'] = 'progresses'
        save(buckets_path, buckets)
        dialogue['rounds'] = buckets['rounds']
        dialogue['counts'].update(纠偏次数=0, 其他对话次数=6, 合理对话=0)
        dialogue['input_bindings'][0]['sha256'] = digest(buckets_path)
        save(dialogue_path, dialogue)
        for path in (self.root / 'process-report.md', self.md):
            path.write_text(path.read_text().replace('| 纠错次数 | 3', '| 纠错次数 | 0').replace('| 其他对话次数 | 3', '| 其他对话次数 | 6'))
        feedback = read(self.root / 'feedback.json')
        feedback['sources'] = [dict(source, kind='artifact', scope='合成需求及版本') for source in self.process['sources']]
        feedback['evidence'] = self.process['evidence']
        feedback['events'] = [{'id': 'F-E1', 'kind': 'positive_pattern', 'before': '初稿已用正确方向',
            'signal': '版本对照保留有效做法', 'resolution': '形成方法提议', 'status': 'verified',
            'evidence_ids': ['E1', 'E2'], 'result_evidence_ids': ['E3'],
            'root_cause': {'label': '先核方向再补细节', 'certainty': 'supported', 'evidence_ids': ['E1']},
            'disposition': 'F1'}]
        feedback['actions'] = [{'id': 'F1', 'event_ids': ['F-E1'], 'category': 'workflow', 'status': 'candidate',
            'content': '先核方向，再补业务细节', 'applies_when': '有需求与版本链', 'exceptions': '证据缺失先补证',
            'target': {'path': None, 'mode': 'unresolved', 'section': '方法', 'rationale': '未知实际入口'},
            'comparison': {'state': 'not_checked', 'evidence_ids': [], 'note': '尚未取得方法入口'},
            'evidence_ids': ['E1'], 'checks': [{'given': '方向正确但缺细节', 'expect': '按补完整归因'}],
            'disposition_reason': '仅本地提议'}]
        save(self.root / 'feedback.json', feedback)
        self.review_report()
        result = self.finalize()
        self.assertEqual(result['local_check']['feedback_actions'], 1)
        self.assertFalse((self.root / '.fake-client.json').exists())
        self.assertFalse((self.root / 'team-handbook.md').exists())
        # Once a concrete candidate is selected, its real reader/entry is mandatory.
        action = feedback['actions'][0]
        action['target'].update(path='team-handbook.md', mode='new')
        action['comparison']['state'] = 'new'
        save(self.root / 'feedback.json', feedback)
        self.finalize(success=False)
        action['destination_proof'] = {'audience': '需求编写者', 'consumer_entry': '团队现有方法入口',
            'knowledge_kind': 'methodology', 'repository_kind': 'methodology', 'storage_kind': 'local_file',
            'entry_evidence_ids': ['E1'], 'metadata_selection': {'mode': 'not_applicable'},
            'reason': '合成fixture显式声明方法去向'}
        save(self.root / 'feedback.json', feedback)
        self.assertEqual(self.finalize()['status'], 'local_ready')
        self.assertFalse((self.root / 'team-handbook.md').exists())

    def test_concurrent_ledger_edit_during_admission_is_refused(self):
        original = bundle_module.recompute_score
        changed = []
        def injected(*args, **kwargs):
            result = original(*args, **kwargs)
            if not changed:
                path = self.root / 'process-scored.json'
                path.write_text(path.read_text() + '\n')
                changed.append(True)
            return result
        with patch.object(bundle_module, 'recompute_score', side_effect=injected):
            with self.assertRaisesRegex(ValueError, '文件已变化'):
                check_bundle(self.root, self.analyzer, self.md, scorer_dir=self.scorer)

    def test_intermediate_process_report_cannot_be_publication_owner(self):
        self.command(self.eval_root / 'scripts' / 'finalize_eval.py', self.root / 'process-report.md',
                     '--analyzer-dir', self.analyzer, '--publish', '--publisher', 'joyspace', success=False)
        self.assertFalse((self.root / '.fake-client.json').exists())

    def test_weight_snapshot_or_derived_fee_tamper_is_rejected(self):
        path = self.cp_path.parent / 'scored.json'
        data = read(path)
        data['resolved_weights']['full_score'] = 999
        save(path, data)
        self.finalize(success=False)


if __name__ == '__main__':
    unittest.main()
