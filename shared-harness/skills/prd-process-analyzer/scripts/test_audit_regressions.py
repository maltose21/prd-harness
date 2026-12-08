"""针对复盘准确性的反例:丢失互动、错时序、跨阶段串证和无依据免扣。"""
import json
import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import adoption_rate as adoption
import dialogue_check as dialogue
import process_score as score
import render_html
import rework_trace as rework
from prd_process_analyzer.scanner import scan_paths
from prd_process_analyzer.summary import build_time_cost

SCRIPTS = Path(__file__).resolve().parent


def write_log(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(json.dumps(r, ensure_ascii=False) for r in records), encoding='utf-8')
    return str(path)


def message(role, content, timestamp=None):
    return {'timestamp': timestamp, 'message': {'role': role, 'content': content}}


class ScannerAccuracy(unittest.TestCase):
    def test_image_only_message_is_a_real_turn_and_answer_candidate(self):
        with tempfile.TemporaryDirectory() as td:
            path = write_log(Path(td)/'a.jsonl', [
                message('user', '生成PRD'), message('assistant', '请补充截图？'),
                message('user', [{'type': 'image', 'source': {'data': 'a'}}])])
            s = scan_paths([path])['summary']
            self.assertEqual(s['human_message_count'], 2)
            self.assertEqual(s['human_input_events'][1]['image_count'], 1)
            self.assertEqual(s['ai_question_events'][0]['answer_line'], 3)

    def test_different_image_only_messages_remain_distinct(self):
        with tempfile.TemporaryDirectory() as td:
            path = write_log(Path(td)/'a.jsonl', [message('user', [
                {'type': 'image', 'source': {'data': data}}]) for data in ('a', 'b')])
            self.assertEqual(scan_paths([path])['summary']['human_message_count'], 2)

    def test_unsupported_format_cli_fails_instead_of_returning_zero(self):
        with tempfile.TemporaryDirectory() as td:
            path = write_log(Path(td)/'codex.jsonl', [{'type': 'response_item', 'payload': {'role': 'user'}}])
            p = subprocess.run([sys.executable, str(SCRIPTS/'scan_transcript.py'), path, '--json'], capture_output=True, text=True)
            self.assertEqual(p.returncode, 2)
            self.assertEqual(p.stdout, '')
            self.assertNotIn('Traceback', p.stderr)

    def test_partial_damage_has_line_diagnostics(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td)/'mixed.jsonl'
            write_log(path, [message('user', '需求'), [], message('assistant', '完成')])
            with path.open('a') as f:
                f.write('\nnot-json\n')
            payload = scan_paths([str(path)])
            self.assertEqual(payload['files'][0]['scan_diagnostics']['non_object_lines'], [2])
            self.assertEqual(payload['files'][0]['scan_diagnostics']['malformed_lines'], [4])

    def test_offset_timestamps_sorted_by_instant(self):
        cost = build_time_cost([{'timestamps': ['2026-01-01T08:00:00+08:00', '2026-01-01T00:10:00Z']}])
        self.assertEqual(cost['calendar_span_hours'], 0.17)
        self.assertEqual(cost['active_hours'], 0.17)

    def test_mixed_naive_and_aware_timestamp_does_not_crash(self):
        cost = build_time_cost([{'timestamps': ['2026-01-01T00:00:00', '2026-01-01T00:10:00Z']}])
        self.assertEqual(cost['active_hours'], 0.17)

    def test_rounds_follow_chronology_not_filename(self):
        with tempfile.TemporaryDirectory() as td:
            early = write_log(Path(td)/'z.jsonl', [message('user', '最初需求', '2026-01-01T08:00:00+08:00')])
            late = write_log(Path(td)/'a.jsonl', [message('user', '继续生成', '2026-01-01T00:10:00Z')])
            rounds = scan_paths([late, early])['summary']['round_topics']['rounds']
            self.assertEqual([r['human_opening'] for r in rounds], ['最初需求', '继续生成'])

    def test_same_basename_in_different_directories_does_not_mix_calls(self):
        with tempfile.TemporaryDirectory() as td:
            user = message('user', '生成PRD')
            a = write_log(Path(td)/'a/same.jsonl', [user, message('assistant', [
                {'type': 'tool_use', 'id': 's', 'name': 'Skill', 'input': {'skill': 'only-a'}}])])
            b = write_log(Path(td)/'b/same.jsonl', [user, message('assistant', '完成')])
            rounds = scan_paths([a,b])['summary']['round_topics']['rounds']
            self.assertEqual([r['skill_agent_calls'] for r in rounds], [['Skill:only-a'], []])


class VersionEvidence(unittest.TestCase):
    def chain(self, *items):
        return [{'versions': [{'stage': stage, 'file': name, 'lines': 1} for stage, name in items]}]

    def test_path_of_another_stage_is_not_a_match(self):
        rows = rework.trace(self.chain(('draft','v1.md')), '读取 extract/v1.md')
        self.assertFalse(rows[0]['in_dialogue'])

    def test_bare_filename_is_ambiguous_when_shared(self):
        rows = rework.trace(self.chain(('draft','v1.md'),('extract','v1.md')), '读取 v1.md')
        self.assertEqual([r['dialogue_status'] for r in rows], ['ambiguous','ambiguous'])

    def test_partial_version_number_is_not_a_match(self):
        row = rework.trace(self.chain(('draft','v1.md')), '读取 v10.md')[0]
        self.assertFalse(row['in_dialogue'])

    def test_round_opening_is_a_hint(self):
        hints = rework.build_hints({'summary': {'round_topics': {'rounds': [{'human_opening': '修改 draft/v2.md'}]}}})
        self.assertTrue(rework.trace(self.chain(('draft','v2.md')), hints)[0]['in_dialogue'])

    def test_no_scan_is_unknown(self):
        self.assertEqual(rework.trace(self.chain(('draft','v1.md')), None)[0]['dialogue_status'], 'unknown')

    def test_natural_version_order_and_zero_line_delta(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)/'draft'; root.mkdir()
            for name in ('v10.md','v2.md','final.md','v1.md'):
                (root/name).write_text('')
            chain = rework.collect_versions(td)
            self.assertEqual([v['file'] for v in chain[0]['versions']], ['v1.md','v2.md','v10.md','final.md'])
            self.assertEqual(rework.gaps(rework.trace(chain, None))[0]['line_delta'], '0→0')

    def test_invalid_scan_has_clean_error(self):
        with self.assertRaises(rework.TraceError):
            rework.build_hints([])

    def test_relative_output_filename_works(self):
        with tempfile.TemporaryDirectory() as td:
            p = subprocess.run([sys.executable, str(SCRIPTS/'rework_trace.py'), td, '--out','trace.json'], cwd=td, capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertTrue((Path(td)/'trace.md').exists())


class ValidationIntegrity(unittest.TestCase):
    def data(self):
        return {'prd_id':'AUDIT','judgements':[{'id':'J1','kind':'wrong_decision','evidence':'a.jsonl:L3','mapped_to':'CP1'}]}

    def weights(self):
        return json.loads((SCRIPTS/'process-weights.json').read_text())

    def test_missing_mapping_evidence_rejected(self):
        for ids in (None, set()):
            with self.subTest(ids=ids), self.assertRaises(score.ScoreError):
                score.validate(self.data(), self.weights(), cp_ids=ids, fixed_later_ids=set())

    def test_no_fixed_later_target_rejected(self):
        with self.assertRaises(score.ScoreError):
            score.validate(self.data(), self.weights(), cp_ids={'CP1'}, fixed_later_ids=set())

    def test_bad_judgement_types_rejected_cleanly(self):
        for entry in (None, [], {'id': [], 'kind':'wrong_decision','evidence':'e'}):
            with self.subTest(entry=entry), self.assertRaises(score.ScoreError):
                score.validate({'prd_id':'T','judgements':[entry]}, self.weights())

    def test_invalid_numeric_weights_rejected(self):
        for value in (-1, float('nan'), float('inf'), True):
            data = {'prd_id':'T','judgements':[], 'weights': {'deductions': {'wrong_decision': {'per':value,'cap':50}}}}
            with self.subTest(value=value), self.assertRaises(score.ScoreError):
                score.resolve_weights(data, None, str(SCRIPTS))

    def test_dialogue_table_survives_pipe_and_newline_in_summary(self):
        rounds = [{'round':1,'bucket':'other','summary':'选择 A|B\n继续','evidence':'L2'}]
        md = dialogue.render_md(dialogue.summarize(rounds), {'prd_id':'T'}, rounds, [])
        html = render_html.render(md, '')
        self.assertIn('A|B', html)

    def test_adoption_declared_count_must_be_a_real_integer(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)
            units={'schema':adoption.UNITS_SCHEMA, 'rule_version':adoption.RULE_VERSION,
                   'units':[{'id':'U1','snippet':'保留内容','verbatim':True}]}
            (p/'j.json').write_text('{"judgements":[]}')
            for count in (None, True, '1'):
                units['unit_count']=count
                (p/'u.json').write_text(json.dumps(units))
                with self.subTest(count=count), self.assertRaises(adoption.AdoptionError):
                    adoption.aggregate(str(p/'u.json'),str(p/'j.json'))

    def test_conflicting_verbatim_and_semantic_status_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)
            units={'schema':adoption.UNITS_SCHEMA,'rule_version':adoption.RULE_VERSION,'unit_count':1,
                   'units':[{'id':'U1','snippet':'保留内容','verbatim':True}]}
            (p/'u.json').write_text(json.dumps(units))
            (p/'j.json').write_text(json.dumps({'judgements':[{'id':'U1','semantic':'dropped','note':'终稿已删除'}]}))
            with self.assertRaises(adoption.AdoptionError):
                adoption.aggregate(str(p/'u.json'),str(p/'j.json'))


class WorkflowSmoke(unittest.TestCase):
    def test_all_workflow_scripts_on_one_generation(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root/'draft').mkdir()
            (root/'deliver').mkdir()
            initial = root/'draft/v1.md'
            final = root/'deliver/final.md'
            initial.write_text('商家可以导出完整的账单。\n导出数据默认保留七天。', encoding='utf-8')
            final.write_text('商家可以导出完整的账单。\n导出数据默认保留三十天。', encoding='utf-8')
            log = write_log(root/'generation.jsonl', [
                message('user', '生成账单PRD', '2026-11-01T08:00:00+08:00'),
                {**message('assistant', '默认保留七天可以吗？', '2026-11-01T00:01:00Z'),
                 'message': {'role':'assistant','content':'默认保留七天可以吗？',
                             'usage':{'input_tokens':100,'output_tokens':20}}},
                message('user', '可以,先写 draft/v1.md', '2026-11-01T00:02:00Z'),
                message('assistant', '初稿已生成', '2026-11-01T00:03:00Z'),
                message('user', '业务确认改为三十天,生成 deliver/final.md', '2026-11-01T00:04:00Z'),
                message('assistant', '交付完成', '2026-11-01T00:05:00Z')])

            def cli(script, *args):
                result = subprocess.run([sys.executable, str(SCRIPTS/script), *map(str,args)],
                                        cwd=td,capture_output=True,text=True)
                self.assertEqual(result.returncode,0,result.stderr)
                return result.stdout

            process = root/'process'
            cli('init_process_workspace.py', process, '--prd-id', 'SMOKE')
            source = cli('scan_transcript.py', log, '--json')
            (process/'01-collect/scan.json').write_text(source, encoding='utf-8')
            summary = json.loads(source)['summary']
            self.assertEqual(summary['input_tokens_total'],100)
            self.assertEqual(summary['time_cost']['active_hours'],0.08)
            self.assertEqual(summary['round_topics']['round_count'],3)
            cli('rework_trace.py', root, '--scan-json', process/'01-collect/scan.json')
            versions = json.loads((process/'02-clean/rework-trace.json').read_text())
            self.assertTrue(all(v['in_dialogue'] for v in versions['versions']))
            buckets = {'prd_id':'SMOKE','rounds':[
                {'round':2,'bucket':'clarification','summary':'确认默认保留期限','evidence':'generation.jsonl:L3',
                 'classification':{'prior_ai':{'stance':'open_question','text':'默认保留七天可以吗？','evidence':'generation.jsonl:L2'},'user_effect':'answers_gap','question_needed':True,'reason':'期限此前未定，用户回答真实缺口'}},
                {'round':3,'bucket':'other','summary':'业务主动变更保留期限','evidence':'generation.jsonl:L5',
                 'classification':{'prior_ai':{'stance':'settled','text':'消息保留七天。','evidence':'draft/v1.md:L2'},'user_effect':'changes_requirement','previous_user_decision_evidence':'generation.jsonl:L3','reason':'用户先批准七天，之后业务决定改为三十天'}}],
                'excluded':[{'round':1,'reason':'首条需求'}]}
            (process/'02-clean/dialogue-buckets.json').write_text(json.dumps(buckets), encoding='utf-8')
            cli('dialogue_check.py',process/'02-clean/dialogue-buckets.json','--scan-json',process/'01-collect/scan.json','--require-classification')
            counts = json.loads((process/'02-clean/dialogue-summary.json').read_text())['counts']
            self.assertEqual(counts['对话总次数'],2)
            cli('adoption_rate.py','--initial',initial,'--final',final,'--out-dir',process/'03-analyze')
            judgements={'units_sha256':hashlib.sha256((process/'03-analyze/adoption-units.json').read_bytes()).hexdigest(),'judgements':[{'id':'U002','semantic':'changed','note':'终稿第二行',
                                       'difference':'期限七天变为三十天'}]}
            (process/'03-analyze/adoption-judgements.json').write_text(json.dumps(judgements), encoding='utf-8')
            cli('adoption_rate.py','--aggregate',process/'03-analyze/adoption-units.json',process/'03-analyze/adoption-judgements.json')
            rates=json.loads((process/'03-analyze/adoption-summary.json').read_text())
            self.assertEqual((rates['文本采纳率'],rates['语义采纳率']),(0.5,0.5))
            (process/'process-judgements.json').write_text(json.dumps({'prd_id':'SMOKE','judgements':[]}),encoding='utf-8')
            cli('process_score.py',process/'process-judgements.json')
            self.assertEqual(json.loads((process/'process-scored.json').read_text())['total_deduction'],0)
            metrics = ['0.08小时','输入100/输出20','2','0','1','1','50.0%','50.0%']
            md = '# 合成样例过程报告\n\n## 一、提效事实\n\n| 指标 | 数值 | 口径与边界 |\n|---|---|---|\n'
            md += '\n'.join('| %s | %s | 合成样例 |' % pair for pair in zip(render_html.METRICS,metrics))
            md += '\n\n## 下次怎么少走弯路\n\n业务主动变更保留期限,本例不归咎AI错误。\n'
            report = process/'process-report.md'; report.write_text(md,encoding='utf-8')
            cli('render_html.py',report)
            html=report.with_suffix('.html').read_text(encoding='utf-8')
            self.assertEqual(html.count('data-index="08"'),2)
            self.assertIn('50.0%',html)
            self.assertNotIn('<script',html)


if __name__ == '__main__':
    unittest.main()
