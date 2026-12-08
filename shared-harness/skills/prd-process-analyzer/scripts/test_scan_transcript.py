#!/usr/bin/env python3
"""Regression tests for scan_transcript.py.

Run from repo root or this directory:
  python3 skills/prd-process-analyzer/scripts/test_scan_transcript.py
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from prd_process_analyzer.scanner import scan_paths
from prd_process_analyzer.workspace import ensure_workspace


SCRIPT_PATH = Path(__file__).with_name('scan_transcript.py')
INIT_WORKSPACE_SCRIPT = Path(__file__).with_name('init_process_workspace.py')


def write_jsonl(path, rows):
    with open(path, 'w', encoding='utf-8') as handle:
        for row in rows:
            if isinstance(row, str):
                handle.write(row + '\n')
            else:
                handle.write(json.dumps(row, ensure_ascii=False) + '\n')


class TranscriptScannerTest(unittest.TestCase):
    def test_cli_wrapper_keeps_json_contract(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'cli.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 's1', 'name': 'Skill', 'input': {'skill': 'demo-skill'}}],
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'tool_result', 'tool_use_id': 's1', 'content': 'ok'}],
                }},
            ])

            output = subprocess.check_output(
                [sys.executable, str(SCRIPT_PATH), str(transcript), '--json'], text=True)
            payload = json.loads(output)
            self.assertEqual(payload['summary']['skill_stats']['demo-skill']['ok'], 1)
            self.assertIn('files', payload)

    def test_askuserquestion_counts_only_tool_use_blocks(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'sample.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': '系统提示里提到 AskUserQuestion 不应计数'}],
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '我也提到 AskUserQuestion，但不是工具调用'}],
                }},
                {'timestamp': '2026-01-01T00:00:02.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'q1', 'name': 'AskUserQuestion', 'input': {
                        'questions': [{
                            'header': '范围',
                            'question': '是否覆盖原型？',
                            'options': [{'label': '覆盖'}, {'label': '不覆盖'}],
                        }],
                    }}],
                }},
            ])

            payload = scan_paths([str(transcript)])
            summary = payload['summary']
            self.assertEqual(summary['askuserquestion_call_count'], 1)
            self.assertEqual(summary['askuserquestion_subquestion_count'], 1)
            self.assertEqual(len(payload['files'][0]['human_messages']), 1)

    def test_cross_file_sequence_stats_and_error_fallback(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            early = Path(tmpdir) / 'early.jsonl'
            late = Path(tmpdir) / 'late.jsonl'
            write_jsonl(early, [
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'assistant',
                    'content': [
                        {'type': 'tool_use', 'id': 's1', 'name': 'Skill', 'input': {'skill': 'early-skill'}},
                        {'type': 'tool_use', 'id': 'a1', 'name': 'Task', 'input': {'subagent_type': 'Explore'}},
                    ],
                }},
                {'timestamp': '2026-01-01T00:00:02.000Z', 'message': {
                    'role': 'user',
                    'content': [
                        {'type': 'tool_result', 'tool_use_id': 's1', 'content': 'ok'},
                        {'type': 'tool_result', 'tool_use_id': 'a1', 'content': '<tool_use_error>agent failed</tool_use_error>'},
                    ],
                }},
            ])
            write_jsonl(late, [
                {'timestamp': '2026-01-01T00:00:03.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 's2', 'name': 'Skill', 'input': {'skill': 'text-error-no-flag'}}],
                }},
                {'timestamp': '2026-01-01T00:00:04.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'tool_result', 'tool_use_id': 's2', 'content': [
                        {'type': 'text', 'text': '<tool_use_error>Unknown skill</tool_use_error>'},
                    ]}],
                }},
            ])

            payload = scan_paths([str(late), str(early)])
            summary = payload['summary']
            self.assertEqual(
                [event['name'] for event in summary['skill_sequence']],
                ['early-skill', 'Explore', 'text-error-no-flag'])
            self.assertEqual(summary['first_timestamp'], '2026-01-01T00:00:01.000Z')
            self.assertEqual(summary['last_timestamp'], '2026-01-01T00:00:04.000Z')
            self.assertEqual(summary['skill_stats']['early-skill']['ok'], 1)
            self.assertEqual(summary['skill_stats']['text-error-no-flag']['fail'], 1)
            self.assertEqual(summary['agent_stats']['Explore']['fail'], 1)

    def test_structured_hooks_memory_and_manifest_noise_guards(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            memory_dir = Path(tmpdir) / 'memory'
            memory_dir.mkdir()
            (memory_dir / 'feedback-price.md').write_text('记忆内容', encoding='utf-8')
            transcript = Path(tmpdir) / 'signals.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'attachment': {
                    'type': 'hook_success', 'hookName': 'goal-guard',
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'attachment': {
                    'type': 'hook_permission_decision', 'decision': 'allow',
                }},
                {'timestamp': '2026-01-01T00:00:02.000Z', 'attachment': {
                    'type': 'hook_permission_decision', 'decision': 'deny',
                }},
                {'timestamp': '2026-01-01T00:00:03.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'a1', 'name': 'Task', 'input': {'subagent_type': 'Explore'}}],
                }},
                {'timestamp': '2026-01-01T00:00:04.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'tool_result', 'tool_use_id': 'a1', 'content': (
                        '[读取清单]\n'
                        '- 知识库文件:domains/demo/knowledge.md\n'
                        'subagent_tokens>NaN duration_ms>1234\n'
                        'feedback-price 出现在 tool_result 里不应算 memory 自然文本'
                    )}],
                }},
                {'timestamp': '2026-01-01T00:00:05.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': '按 feedback-price 记忆处理'}],
                }},
                {'timestamp': '2026-01-01T00:00:06.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '改一下，按 feedback-price 来'}],
                }},
            ])

            payload = scan_paths([str(transcript)])
            summary = payload['summary']
            self.assertEqual(summary['hooks_fired']['goal-guard'], 1)
            self.assertEqual(summary['hook_permission_decisions'], {'allow': 1, 'deny': 1})
            self.assertEqual(summary['hook_blocks'], 1)
            self.assertEqual(summary['read_manifest_seen'], 1)
            self.assertEqual(summary['subagent_metrics'], [{'tokens': 'NaN', 'duration_ms': '1234'}])
            self.assertEqual(summary['memory_slugs'], {'feedback-price': 2})
            self.assertEqual(summary['correction_candidate_count'], 1)

    def test_conciseness_rewrite_words_are_correction_candidates(self):
        """2026-10-22 026 复盘坐实:三轮精简("太啰嗦/还是啰嗦/压到")不进采集轨迹。
        词表补手写重写/精简信号后,这类返工必须产出纠错候选(候选仍由模型层判定)。"""
        with tempfile.TemporaryDirectory() as td:
            transcript = Path(td) / 't.jsonl'
            transcript.write_text(
                '{"timestamp":"2026-10-20T10:00:00.000Z","message":{"role":"user",'
                '"content":[{"type":"text","text":"太啰嗦了,压到30行以内"}]}}\n'
                '{"timestamp":"2026-10-20T10:01:00.000Z","message":{"role":"assistant",'
                '"content":[{"type":"text","text":"收到,重新裁一版"}]}}\n'
                '{"timestamp":"2026-10-20T10:05:00.000Z","message":{"role":"user",'
                '"content":[{"type":"text","text":"还是啰嗦,再精简"}]}}\n',
                encoding='utf-8')
            payload = scan_paths([str(transcript)])
            self.assertGreaterEqual(payload['summary']['correction_candidate_count'], 2)

    def test_human_followups_flow_and_contamination_are_explicit(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'realprd-like.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '基于BRD生成PRD，这个需求有变更，当做新任务来做'}],
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 's1', 'name': 'Skill', 'input': {'skill': 'card-extract-pipeline'}}],
                }},
                {'timestamp': '2026-01-01T00:00:02.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'tool_result', 'tool_use_id': 's1', 'content': 'ok'}],
                }},
                {'timestamp': '2026-01-01T00:00:03.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '现在购物车的逻辑是什么'}],
                }},
                {'timestamp': '2026-01-01T00:00:04.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '嗯，基于现状再看看到底该怎做'}],
                }},
                {'timestamp': '2026-01-01T00:00:05.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'image'}, {'type': 'text', 'text': '你先起草，我正在向业务确认：'}],
                }},
                {'timestamp': '2026-01-01T00:00:06.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 's2', 'name': 'Skill', 'input': {'skill': 'card-draft-pipeline'}}],
                }},
                {'timestamp': '2026-01-01T00:00:07.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'tool_result', 'tool_use_id': 's2', 'content': 'ok'}],
                }},
                {'timestamp': '2026-01-01T00:00:08.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'a1', 'name': 'Task', 'input': {'subagent_type': 'general-purpose'}}],
                }},
                {'timestamp': '2026-01-01T00:00:09.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'tool_result', 'tool_use_id': 'a1', 'content': '<tool_use_error>timeout</tool_use_error>'}],
                }},
                {'timestamp': '2026-01-01T00:00:10.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'a2', 'name': 'Task', 'input': {'subagent_type': 'Explore'}}],
                }},
                {'timestamp': '2026-01-01T00:00:11.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'tool_result', 'tool_use_id': 'a2', 'content': 'ok'}],
                }},
                {'timestamp': '2026-01-01T00:00:12.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'r1', 'name': 'Read', 'input': {'file_path': '/repo/knowledge/core/recommendation.md'}}],
                }},
                {'timestamp': '2026-01-01T00:00:13.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': 'Base directory for this skill: /x/prd-process-analyzer'}],
                }},
            ])

            payload = scan_paths([str(transcript)])
            summary = payload['summary']
            self.assertEqual(summary['askuserquestion_call_count'], 0)
            self.assertEqual(summary['human_input_event_count'], 4)
            self.assertEqual(summary['user_question_event_count'], 2)
            self.assertEqual(summary['user_supplement_event_count'], 3)
            self.assertEqual(summary['flow_analysis']['stage_summaries'][0]['stage'], 'extract')
            self.assertEqual(summary['flow_analysis']['stage_summaries'][1]['stage'], 'draft')
            self.assertTrue(any(item['type'] == 'failure_recovery' for item in summary['flow_analysis']['loop_candidates']))
            self.assertEqual(summary['knowledge_accesses'][0]['path'], 'knowledge/core/recommendation.md')
            self.assertEqual(summary['suggested_until_line'], 13)

    def test_exclude_contamination_cuts_each_file_independently(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            contaminated = Path(tmpdir) / 'contaminated.jsonl'
            clean = Path(tmpdir) / 'clean.jsonl'
            write_jsonl(contaminated, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 's1', 'name': 'Skill', 'input': {'skill': 'real-generate'}}],
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': 'Base directory for this skill: /x/prd-process-analyzer'}],
                }},
                {'timestamp': '2026-01-01T00:00:02.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 's2', 'name': 'Skill', 'input': {'skill': 'polluted-analyzer-work'}}],
                }},
            ])
            write_jsonl(clean, [
                {'timestamp': '2026-01-01T00:01:00.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 's3', 'name': 'Skill', 'input': {'skill': 'clean-followup'}}],
                }},
                {'timestamp': '2026-01-01T00:01:01.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'tool_result', 'tool_use_id': 's3', 'content': 'ok'}],
                }},
            ])

            payload = scan_paths([str(contaminated), str(clean)], exclude_contamination=True)
            summary = payload['summary']
            self.assertIn('real-generate', summary['skill_stats'])
            self.assertIn('clean-followup', summary['skill_stats'])
            self.assertNotIn('polluted-analyzer-work', summary['skill_stats'])
            self.assertEqual(summary['suggested_scan_ranges'][0]['until_line'], 1)
            self.assertEqual(summary['line_filter']['exclude_contamination'], True)

    def test_initial_request_is_global_not_per_file_or_from_line(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            first = Path(tmpdir) / 'first.jsonl'
            second = Path(tmpdir) / 'second.jsonl'
            write_jsonl(first, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '生成一个 PRD'}],
                }},
                {'timestamp': '2026-01-01T00:00:00.500Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '补充一下业务规则'}],
                }},
            ])
            write_jsonl(second, [
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '继续完善文案'}],
                }},
            ])

            merged = scan_paths([str(first), str(second)])['summary']
            self.assertEqual(merged['human_input_category_counts']['initial_request'], 1)

            sliced = scan_paths([str(first)], from_line=2)['summary']
            self.assertEqual(sliced['human_input_event_count'], 1)
            self.assertNotIn('initial_request', sliced['human_input_category_counts'])

    def test_assistant_text_questions_are_paired_with_next_human_answer(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'text-question.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': (
                        '需要你拍板的 3 件事：\n'
                        '1. **福粒可用口径**：有卡就算，还是要余额>0？\n'
                        '2. **返回内容**：只返可用性，还是带余额？\n'
                        '3. **返回粒度**：逐商品，还是购物车整体？')}],
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '1参考第二个。2能顺带就带余额。3逐个商品。'}],
                }},
                {'timestamp': '2026-01-01T00:00:02.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'q1', 'name': 'AskUserQuestion', 'input': {
                        'questions': [{'header': '口径', 'question': '是否按严格口径？', 'options': []}],
                    }}],
                }},
            ])

            summary = scan_paths([str(transcript)])['summary']
            self.assertEqual(summary['askuserquestion_call_count'], 1)
            self.assertEqual(summary['ai_text_question_event_count'], 1)
            self.assertEqual(summary['ai_question_event_count'], 2)
            text_event = summary['ai_question_events'][0]
            self.assertEqual(text_event['source'], 'assistant_text')
            self.assertEqual(text_event['question_kind'], 'product_decision')
            self.assertEqual(text_event['question_count'], 3)
            self.assertIn('福粒可用口径', text_event['questions'][0])
            self.assertEqual(text_event['answer_line'], 2)
            self.assertIn('逐个商品', text_event['answer_text'])

    def test_process_workspace_scaffold_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            process_dir = Path(tmpdir) / 'docs' / 'prd' / 'PRD-2099-001' / 'process'
            manifest = ensure_workspace(process_dir, prd_id='PRD-2099-001')
            self.assertEqual(manifest['stages'], ['01-collect', '02-clean', '03-analyze', '04-render'])
            self.assertTrue((process_dir / '01-collect' / 'source-inventory.md').exists())
            self.assertTrue((process_dir / '02-clean' / 'cleaning-log.md').exists())
            self.assertTrue((process_dir / '03-analyze' / 'interaction-analysis.md').exists())
            self.assertTrue((process_dir / '04-render' / 'standard-format.md').exists())

            interaction_template = (process_dir / '03-analyze' / 'interaction-analysis.md').read_text(encoding='utf-8')
            self.assertIn('完整决策路径', interaction_template)
            self.assertIn('提问价值总览', interaction_template)
            self.assertIn('提问后方案链路', interaction_template)
            self.assertIn('漏问负分', interaction_template)

            root_cause_template = (process_dir / '03-analyze' / 'root-cause-table.md').read_text(encoding='utf-8')
            self.assertIn('过程+结果纠错根因表', root_cause_template)
            self.assertIn('是否知识库缺失', root_cause_template)

            flow_template = (process_dir / '03-analyze' / 'flow-analysis.md').read_text(encoding='utf-8')
            self.assertIn('真实流程图', flow_template)
            self.assertIn('skill/agent 统计', flow_template)

            extras_template = (process_dir / '03-analyze' / 'process-extras.md').read_text(encoding='utf-8')
            self.assertIn('AI 自决清单', extras_template)
            self.assertIn('越权代拍候选', extras_template)
            self.assertIn('查询冗余', extras_template)
            self.assertIn('关键知识检索步数', extras_template)
            self.assertIn('分轮主题', extras_template)
            self.assertIn('严禁任何指向"PRD 内容本应如何"的表述', extras_template)
            self.assertIn('执行形态', flow_template)
            self.assertIn('Skill/Agent/Read/Bash/AskUserQuestion/主流程手写', flow_template)
            self.assertIn('真 invoke?', flow_template)
            self.assertIn('PM 返工 loop', flow_template)
            self.assertIn('AI 内部失败恢复', flow_template)
            self.assertIn('正常质量闭环', flow_template)
            self.assertIn('工具层成功率边界', flow_template)

            evidence_template = (process_dir / '03-analyze' / 'evidence-map.md').read_text(encoding='utf-8')
            self.assertIn('知识库怎么找到', evidence_template)
            self.assertIn('先查哪个入口/规则', evidence_template)
            self.assertIn('流程证据', evidence_template)

            checklist = (process_dir / '04-render' / 'report-checklist.md').read_text(encoding='utf-8')
            self.assertIn('统计了必问加分', checklist)
            self.assertIn('单独写了提问后方案链路', checklist)
            self.assertIn('知识库查询写了', checklist)
            self.assertIn('固定八项同序', checklist)
            self.assertIn('hooks 与 memory 写了效果', checklist)
            self.assertIn('可复制改造 prompt 仅在用户明确需要时', checklist)
            self.assertIn('项目黑话', checklist)

            custom_record = process_dir / '01-collect' / 'source-inventory.md'
            custom_record.write_text('custom content', encoding='utf-8')
            ensure_workspace(process_dir, prd_id='PRD-2099-001')
            self.assertEqual(custom_record.read_text(encoding='utf-8'), 'custom content')

            output = subprocess.check_output(
                [sys.executable, str(INIT_WORKSPACE_SCRIPT), str(process_dir), '--prd-id', 'PRD-2099-001', '--json'],
                text=True)
            payload = json.loads(output)
            self.assertEqual(payload['process_dir'], str(process_dir))
            self.assertIn('一句话总结', payload['standard_report_sections'])

    def test_autonomy_list_flags_confirmation_without_judging_correctness(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'autonomy.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '基于BRD生成PRD'}],
                }},
                # A content-scope self-decision with NO nearby question/human turn.
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': '我先按只做品牌购物卡处理，暂定只露品牌会员卡。'}],
                }},
                # Filler lines to push the next decision far from any human turn.
                *[{'timestamp': f'2026-01-01T00:00:0{n}.000Z', 'message': {
                    'role': 'assistant', 'content': [{'type': 'text', 'text': f'继续推进第{n}步。'}],
                }} for n in range(2, 6)],
                # A tool/process decision — must be classified tool_or_process.
                {'timestamp': '2026-01-01T00:00:06.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': '直接用 Read 工具读 PDF，先看结构。'}],
                }},
            ])

            summary = scan_paths([str(transcript)])['summary']
            overview = summary['autonomy_overview']
            self.assertGreaterEqual(overview['decision_count'], 2)
            # The tool decision is separated from content-scope decisions.
            self.assertGreaterEqual(overview['tool_or_process_count'], 1)
            scopes = {item['text']: item['decision_scope'] for item in summary['decision_statements']}
            read_decision = next(text for text in scopes if 'Read' in text)
            self.assertEqual(scopes[read_decision], 'tool_or_process')
            # The isolated brand-card decision has no nearby confirmation channel.
            brand_decision = next(
                item for item in summary['decision_statements'] if '品牌购物卡' in item['text'])
            self.assertFalse(brand_decision['asked_nearby'])
            self.assertIn(brand_decision, overview['over_reach_candidates'])
            # Boundary: the overview stores only process counts + the note, never a verdict.
            self.assertNotIn('correct', json.dumps(overview, ensure_ascii=False).lower())
            self.assertIn('不判对错', overview['note'])

    def test_over_reach_is_subset_of_content_decisions_with_confirmation(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'confirmed.jsonl'
            write_jsonl(transcript, [
                # AI states a decision AND asks about it in the same neighbourhood.
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': '我倾向按 endTime 降序排序，这个口径你确认吗？'}],
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'user',
                    'content': [{'type': 'text', 'text': '对，就按 endTime。'}],
                }},
            ])

            summary = scan_paths([str(transcript)])['summary']
            overview = summary['autonomy_overview']
            decision = next(
                item for item in summary['decision_statements'] if 'endTime' in item['text'])
            # Decision sits next to a question + human answer → confirmed, not over-reach.
            self.assertTrue(decision['asked_nearby'])
            self.assertNotIn(decision, overview['over_reach_candidates'])
            # Over-reach candidates are always a subset of content-scope, no-confirmation set.
            for candidate in overview['over_reach_candidates']:
                self.assertEqual(candidate['asked_nearby'], False)
                self.assertNotEqual(candidate['decision_scope'], 'tool_or_process')

    def test_query_redundancy_counts_repeats_only(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'redundancy.jsonl'
            write_jsonl(transcript, [
                # Same knowledge file mentioned three times across body text.
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': '读 knowledge/core/rules.md'}],
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': '再看 knowledge/core/rules.md 一次'}],
                }},
                {'timestamp': '2026-01-01T00:00:02.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': 'knowledge/core/rules.md 第三次'}],
                }},
                # A distinct file mentioned once.
                {'timestamp': '2026-01-01T00:00:03.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': '还有 knowledge/core/other.md'}],
                }},
                # Same explicit grep query repeated (Bash keyword search).
                {'timestamp': '2026-01-01T00:00:04.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'b1', 'name': 'Bash',
                                 'input': {'command': 'grep -rn "余额" knowledge/'}}],
                }},
                {'timestamp': '2026-01-01T00:00:05.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'b2', 'name': 'Bash',
                                 'input': {'command': 'grep -rn "余额" knowledge/'}}],
                }},
            ])

            redundancy = scan_paths([str(transcript)])['summary']['query_redundancy']
            self.assertEqual(redundancy['total_file_hits'], 4)
            self.assertEqual(redundancy['distinct_files'], 2)
            repeated = {item['path']: item['count'] for item in redundancy['repeated_files']}
            self.assertEqual(repeated, {'knowledge/core/rules.md': 3})
            self.assertEqual(redundancy['redundancy_ratio'], 0.5)
            self.assertEqual(len(redundancy['repeated_queries']), 1)
            self.assertEqual(redundancy['repeated_queries'][0]['count'], 2)
            # Boundary: redundancy speaks to volume only, never correctness.
            self.assertIn('不判查得对不对', redundancy['note'])

    def test_key_knowledge_steps_track_first_hit_and_circling(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'steps.jsonl'
            write_jsonl(transcript, [
                # Explicit retrieval action 1: read file A.
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'r1', 'name': 'Read',
                                 'input': {'file_path': '/repo/knowledge/core/aaa.md'}}],
                }},
                # A keyword search in between (no path) — still an explicit action.
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'g1', 'name': 'Grep',
                                 'input': {'pattern': 'x', 'path': 'knowledge/'}}],
                }},
                # Explicit retrieval action 3: read file B (key file circled in body a lot).
                {'timestamp': '2026-01-01T00:00:02.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 'r2', 'name': 'Read',
                                 'input': {'file_path': '/repo/knowledge/core/bbb.md'}}],
                }},
                # File B mentioned repeatedly in body → higher mention_count.
                {'timestamp': '2026-01-01T00:00:03.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': '依据 knowledge/core/bbb.md 再确认'}],
                }},
                {'timestamp': '2026-01-01T00:00:04.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'text', 'text': 'knowledge/core/bbb.md 又一次'}],
                }},
            ])

            steps = scan_paths([str(transcript)])['summary']['key_knowledge_steps']
            self.assertEqual(steps['total_explicit_retrieval_actions'], 3)
            by_path = {item['path']: item for item in steps['files_first_hit']}
            self.assertEqual(by_path['knowledge/core/aaa.md']['steps_to_first_hit'], 1)
            self.assertEqual(by_path['knowledge/core/bbb.md']['steps_to_first_hit'], 3)
            # bbb was circled more in body → higher mention_count, sorted first.
            self.assertGreater(
                by_path['knowledge/core/bbb.md']['mention_count'],
                by_path['knowledge/core/aaa.md']['mention_count'])
            self.assertEqual(steps['files_first_hit'][0]['path'], 'knowledge/core/bbb.md')
            self.assertIn('不由脚本判重要性', steps['note'])

    def test_round_topics_split_by_human_turn_with_empty_topic_label(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'rounds.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'user', 'content': [{'type': 'text', 'text': '生成 PRD 第一轮需求'}],
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 's1', 'name': 'Skill',
                                 'input': {'skill': 'card-extract-pipeline'}}],
                }},
                {'timestamp': '2026-01-01T00:00:02.000Z', 'message': {
                    'role': 'user', 'content': [{'type': 'tool_result', 'tool_use_id': 's1', 'content': 'ok'}],
                }},
                {'timestamp': '2026-01-01T00:00:03.000Z', 'message': {
                    'role': 'assistant', 'content': [{'type': 'text', 'text': '我暂定只做品牌卡。'}],
                }},
                # Second human turn → new round.
                {'timestamp': '2026-01-01T00:00:04.000Z', 'message': {
                    'role': 'user', 'content': [{'type': 'text', 'text': '改一下，也要覆盖E卡'}],
                }},
                {'timestamp': '2026-01-01T00:00:05.000Z', 'message': {
                    'role': 'assistant',
                    'content': [{'type': 'tool_use', 'id': 's2', 'name': 'Skill',
                                 'input': {'skill': 'card-draft-pipeline'}}],
                }},
                {'timestamp': '2026-01-01T00:00:06.000Z', 'message': {
                    'role': 'user', 'content': [{'type': 'tool_result', 'tool_use_id': 's2', 'content': 'ok'}],
                }},
            ])

            topics = scan_paths([str(transcript)])['summary']['round_topics']
            self.assertEqual(topics['round_count'], 2)
            first, second = topics['rounds']
            self.assertEqual(first['round'], 1)
            self.assertIn('Skill:card-extract-pipeline', first['skill_agent_calls'])
            self.assertGreaterEqual(first['decision_count'], 1)
            self.assertEqual(second['round'], 2)
            self.assertIn('Skill:card-draft-pipeline', second['skill_agent_calls'])
            self.assertEqual(second['correction_signal_count'], 1)  # "改一下" is a correction hint
            # Boundary: the script never fills the topic; the model layer does.
            self.assertIsNone(first['topic_label'])
            self.assertIsNone(second['topic_label'])

    def test_new_signals_keep_json_contract_stable(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'contract.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'user', 'content': [{'type': 'text', 'text': '生成 PRD'}],
                }},
            ])
            summary = scan_paths([str(transcript)])['summary']
            for key in ('decision_statements', 'autonomy_overview', 'query_redundancy',
                        'key_knowledge_steps', 'round_topics'):
                self.assertIn(key, summary)
            self.assertEqual(summary['autonomy_overview']['decision_count'], 0)
            self.assertEqual(summary['query_redundancy']['total_file_hits'], 0)
            self.assertEqual(summary['key_knowledge_steps']['total_explicit_retrieval_actions'], 0)
            self.assertEqual(summary['round_topics']['round_count'], 1)

    def test_foreign_kb_and_repo_layouts_are_counted(self):
        """非本机布局(kb/、docs/kb、wiki/、src/)的知识库与代码仓提及不许静默归零。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'foreign.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant', 'content': [{'type': 'text',
                        'text': '依据 kb/term-table.md 和 docs/kb/rule.md 核对 src/pay 的实现'}],
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'assistant', 'content': [{'type': 'text',
                        'text': 'wiki/home.md 也提了一句 repos/ledger'}],
                }},
            ])
            summary = scan_paths([str(transcript)])['summary']
            self.assertEqual(summary['kb_files'], {
                'kb/term-table.md': 1, 'docs/kb/rule.md': 1, 'wiki/home.md': 1})
            self.assertEqual(summary['code_repo_hits'], {'src/pay': 1, 'repos/ledger': 1})

    def test_cjk_kb_and_repo_paths_are_counted(self):
        """中文目录/文件名的知识库与代码仓提及不许静默归零(他系统实测:
        'knowledge/规则中心/枚举清单.md' 在旧 ASCII 字符类下全漏,kb_files=0)。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'cjk.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant', 'content': [{'type': 'text',
                        'text': '读了 knowledge/规则中心/枚举清单.md 和 知识库/上下游依赖库.md'}],
                }},
                {'timestamp': '2026-01-01T00:00:01.000Z', 'message': {
                    'role': 'assistant', 'content': [{'type': 'text',
                        'text': '代码在 src/支付模块/核心服务.java,接口定义见 docs/kb/上下游依赖.md'}],
                }},
            ])
            summary = scan_paths([str(transcript)])['summary']
            self.assertEqual(summary['kb_files'], {
                'knowledge/规则中心/枚举清单.md': 1,
                '知识库/上下游依赖库.md': 1,
                'docs/kb/上下游依赖.md': 1})
            self.assertEqual(summary['code_repo_hits'], {'src/支付模块/核心服务.java': 1})

    def test_old_kb_capture_scope_unchanged(self):
        """旧口径不回归:命中从 knowledge 目录段起算,不含其前缀(/repo/ 等不进匹配)。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'scope.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant', 'content': [{'type': 'text',
                        'text': '读了 /repo/knowledge/core/a.md 和 jd-repos/jimen-soa 的代码'}],
                }},
            ])
            summary = scan_paths([str(transcript)])['summary']
            self.assertEqual(summary['kb_files'], {'knowledge/core/a.md': 1})
            self.assertEqual(summary['code_repo_hits'], {'jd-repos/jimen-soa': 1})

    def test_env_injected_regex_extends_and_bad_regex_raises(self):
        """环境变量注入的补充正则参与计数;坏正则显式报错,不静默跳过。"""
        import importlib
        import prd_process_analyzer.patterns as patterns_mod
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'env.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T00:00:00.000Z', 'message': {
                    'role': 'assistant', 'content': [{'type': 'text',
                        'text': '按 product-kb/terms/rule.md 执行'}],
                }},
            ])
            old = os.environ.get('PRD_EVAL_KB_RE')
            os.environ['PRD_EVAL_KB_RE'] = r'product-kb/[\w./-]+\.md'
            try:
                importlib.reload(patterns_mod)
                # scanner 在模块级绑定了 patterns 的名字,重新加载 scanner 让其重新引用
                import prd_process_analyzer.scanner as scanner_mod
                importlib.reload(scanner_mod)
                summary = scanner_mod.scan_paths([str(transcript)])['summary']
                self.assertIn('product-kb/terms/rule.md', summary['kb_files'])
            finally:
                if old is None:
                    os.environ.pop('PRD_EVAL_KB_RE', None)
                else:
                    os.environ['PRD_EVAL_KB_RE'] = old
                importlib.reload(patterns_mod)
                import prd_process_analyzer.scanner as scanner_mod
                importlib.reload(scanner_mod)

        # 坏正则:子进程跑,断言非零退出且报错信息点名环境变量
        env = dict(os.environ, PRD_EVAL_KB_RE='([unclosed')
        proc = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), '/dev/null'],
            capture_output=True, text=True, env=env)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn('PRD_EVAL_KB_RE', proc.stderr)


    def test_active_hours_split_into_work_blocks(self):
        """日历跨度不是耗时:两段工作中间隔了 3 小时,活跃时长只能算块内的时间。

        为什么钉这条:026 真样本日历跨度 90.9 小时、活跃时长 2.3 小时,差 40 倍。
        把跨度当"耗时"写进报告第一行,会把提效说成拖延。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'blocks.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T09:00:00.000Z', 'message': {'role': 'user', 'content': '开始'}},
                {'timestamp': '2026-01-01T09:20:00.000Z', 'message': {'role': 'assistant', 'content': '好'}},
                {'timestamp': '2026-01-01T09:40:00.000Z', 'message': {'role': 'user', 'content': '继续'}},
                # 隔 3 小时 → 人离开了,新工作块
                {'timestamp': '2026-01-01T12:40:00.000Z', 'message': {'role': 'user', 'content': '回来'}},
                {'timestamp': '2026-01-01T13:00:00.000Z', 'message': {'role': 'assistant', 'content': '收到'}},
            ])
            tc = scan_paths([str(transcript)])['summary']['time_cost']
            self.assertEqual(tc['active_blocks'], 2)
            self.assertAlmostEqual(tc['active_hours'], 1.0)      # 40 分钟 + 20 分钟
            self.assertAlmostEqual(tc['calendar_span_hours'], 4.0)
            self.assertEqual(tc['active_gap_minutes'], 30)
            self.assertEqual(tc['message_count'], 5)

    def test_active_hours_none_when_no_timestamp(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'nots.jsonl'
            write_jsonl(transcript, [{'message': {'role': 'user', 'content': '没有时间戳'}}])
            tc = scan_paths([str(transcript)])['summary']['time_cost']
            self.assertIsNone(tc['active_hours'])
            self.assertIsNone(tc['calendar_span_hours'])
            self.assertEqual(tc['active_blocks'], 0)

    def test_active_hours_stable_when_timestamps_out_of_order(self):
        """sidechain/多分支会让时间戳乱序,先排序再算,结果必须与顺序输入一致。"""
        rows_ordered = [
            {'timestamp': '2026-01-01T09:00:00.000Z', 'message': {'role': 'user', 'content': 'a'}},
            {'timestamp': '2026-01-01T09:10:00.000Z', 'message': {'role': 'user', 'content': 'b'}},
            {'timestamp': '2026-01-01T09:25:00.000Z', 'message': {'role': 'user', 'content': 'c'}},
        ]
        rows_shuffled = [rows_ordered[2], rows_ordered[0], rows_ordered[1]]
        with tempfile.TemporaryDirectory() as tmpdir:
            a, b = Path(tmpdir) / 'a.jsonl', Path(tmpdir) / 'b.jsonl'
            write_jsonl(a, rows_ordered)
            write_jsonl(b, rows_shuffled)
            ta = scan_paths([str(a)])['summary']['time_cost']
            tb = scan_paths([str(b)])['summary']['time_cost']
            self.assertEqual(ta['active_hours'], tb['active_hours'])
            self.assertAlmostEqual(ta['active_hours'], 25 / 60, places=2)

    def test_other_skill_injection_mentioning_self_is_not_contamination(self):
        """别的技能的 SKILL.md 正文里提到 prd-process-analyzer,不算污染起点。

        为什么钉这条:026 真样本上 L322 注入的是 sep-draft-pipeline,它的正文提过
        "下游复盘用 prd-process-analyzer",旧的"全行同时含两个关键词"判定就把这里
        当成了污染起点,--exclude-contamination 于是把 L322 之后 5 次真实纠偏整段砍掉,
        真人互动 10 条 → 2 条。污染判定只认紧邻的技能目录路径。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'inject.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T09:00:00.000Z', 'message': {'role': 'user', 'content': '写个 PRD'}},
                {'timestamp': '2026-01-01T09:01:00.000Z', 'message': {'role': 'user', 'content': (
                    'Base directory for this skill: /x/skills/sep-draft-pipeline . '
                    '定稿后可用 prd-process-analyzer 复盘生成过程。')}},
                {'timestamp': '2026-01-01T09:02:00.000Z', 'message': {'role': 'user', 'content': '这里写错了,改一下'}},
            ])
            clean = scan_paths([str(transcript)], exclude_contamination=True)
            self.assertEqual(clean['files'][0]['contamination_markers'], [])
            self.assertIsNone(clean['files'][0]['stopped_before_contamination_line'])
            # 后面那句真实纠偏必须还在(注入行本身不算真人消息,所以是 2 条)
            self.assertEqual(clean['summary']['human_message_count'], 2)
            texts = [m['text'] for m in clean['files'][0]['human_messages']]
            self.assertIn('这里写错了,改一下', texts)

    def test_self_skill_injection_still_detected(self):
        """真正注入本技能目录时,照旧要判成污染起点(上一条修的是误杀,不是关掉闸)。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'self.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T09:00:00.000Z', 'message': {'role': 'user', 'content': '写个 PRD'}},
                {'timestamp': '2026-01-01T09:05:00.000Z', 'message': {'role': 'user', 'content': (
                    'Base directory for this skill: /x/skills/prd-process-analyzer')}},
                {'timestamp': '2026-01-01T09:06:00.000Z', 'message': {'role': 'user', 'content': '复盘后的讨论'}},
            ])
            payload = scan_paths([str(transcript)], exclude_contamination=True)
            marker = payload['files'][0]['contamination_markers'][0]
            self.assertEqual(marker['type'], 'prd_process_analyzer_skill_injection')
            self.assertEqual(payload['files'][0]['stopped_before_contamination_line'], 2)
            self.assertEqual(payload['summary']['human_message_count'], 1)

    def test_adjacent_duplicate_human_message_counted_once(self):
        """自动重试把同一条真人消息重复落盘,只能算一次互动。

        026 真样本 L732/L742 完全相同。隔开的同样内容不去重——那可能是真人又说了一遍。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'dup.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T09:00:00.000Z', 'message': {'role': 'user', 'content': '把背景补一下'}},
                {'timestamp': '2026-01-01T09:00:05.000Z', 'message': {'role': 'user', 'content': '把背景补一下'}},
                {'timestamp': '2026-01-01T09:10:00.000Z', 'message': {'role': 'user', 'content': '换个说法'}},
                {'timestamp': '2026-01-01T09:20:00.000Z', 'message': {'role': 'user', 'content': '把背景补一下'}},
            ])
            payload = scan_paths([str(transcript)])
            self.assertEqual(payload['summary']['human_message_count'], 3)
            self.assertEqual(payload['summary']['duplicate_human_message_count'], 1)
            dup = payload['files'][0]['duplicate_human_messages'][0]
            self.assertEqual((dup['line'], dup['same_as_line']), (2, 1))

    def test_self_reference_trigger_is_flagged_but_still_counted(self):
        """复盘触发语只标记、不静默剔除:它属评估任务本身,报对话次数时由人减掉。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'selfref.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T09:00:00.000Z', 'message': {'role': 'user', 'content': '写个 PRD'}},
                {'timestamp': '2026-01-01T09:30:00.000Z', 'message': {
                    'role': 'user', 'content': '好的。评估这次 prd 的生成质量。'}},
            ])
            payload = scan_paths([str(transcript)])
            self.assertEqual(payload['summary']['self_reference_message_count'], 1)
            self.assertEqual(payload['summary']['human_message_count'], 2)
            self.assertEqual(payload['files'][0]['self_reference_messages'][0]['line'], 2)

    def test_long_markdown_user_message_flagged_as_suspected_injection(self):
        """长篇且以 markdown 标题开头的 user 消息标为疑似注入文档,但仍计入 human_messages。

        026 真样本 L14 是 16966 字符、零中文的 "# Workflow authoring reference"。
        只标不剔:真人也会粘大段材料,静默剔除会把"用户补材料"抹掉。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'injdoc.jsonl'
            long_doc = '# Workflow authoring reference\n\n' + ('step detail line. ' * 120)
            self.assertGreaterEqual(len(long_doc), 1500)
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T09:00:00.000Z', 'message': {'role': 'user', 'content': long_doc}},
                {'timestamp': '2026-01-01T09:05:00.000Z', 'message': {'role': 'user', 'content': '按这个写'}},
            ])
            payload = scan_paths([str(transcript)])
            self.assertEqual(payload['summary']['suspected_injected_doc_count'], 1)
            self.assertEqual(payload['summary']['human_message_count'], 2)
            flagged = payload['files'][0]['suspected_injected_docs'][0]
            self.assertEqual(flagged['line'], 1)
            self.assertGreaterEqual(flagged['chars'], 1500)

    def test_short_markdown_user_message_not_flagged(self):
        """短的 markdown 片段不标:真人常用标题写需求,标出来等于天天报假警。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'shortmd.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T09:00:00.000Z', 'message': {
                    'role': 'user', 'content': '# 需求\n\n做个搜索页,支持按时间排序。'}},
            ])
            payload = scan_paths([str(transcript)])
            self.assertEqual(payload['summary']['suspected_injected_doc_count'], 0)

    def test_token_usage_split_into_fresh_cache_read_and_cache_creation(self):
        """三类token分别累计;嵌套缓存写细分仅在平铺总数缺失时使用。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'usage.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T09:00:00.000Z', 'message': {
                    'role': 'assistant', 'content': 'a',
                    'usage': {'input_tokens': 100, 'cache_read_input_tokens': 9000,
                              'cache_creation_input_tokens': 50, 'output_tokens': 20,
                              'output_tokens_details': {'thinking_tokens': 7}}}},
                {'timestamp': '2026-01-01T09:01:00.000Z', 'message': {
                    'role': 'assistant', 'content': 'b',
                    'usage': {'input_tokens': 10, 'output_tokens': 5,
                              'cache_creation': {'ephemeral_1h_input_tokens': 3,
                                                 'ephemeral_5m_input_tokens': 4}}}},
            ])
            s = scan_paths([str(transcript)])['summary']
            self.assertEqual(s['input_tokens_fresh'], 110)
            self.assertEqual(s['input_tokens_cache_read'], 9000)
            self.assertEqual(s['input_tokens_cache_creation'], 57)   # 50 + 3 + 4
            self.assertEqual(s['input_tokens_total'], 110 + 9000 + 57)
            self.assertEqual(s['output_tokens_total'], 25)
            self.assertEqual(s['thinking_tokens_total'], 7)

    def test_cache_creation_total_and_breakdown_not_double_counted(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'cache.jsonl'
            write_jsonl(p, [{'message': {'role': 'assistant', 'content': 'ok', 'usage': {
                'input_tokens': 10, 'cache_creation_input_tokens': 7,
                'cache_creation': {'ephemeral_1h_input_tokens': 3, 'ephemeral_5m_input_tokens': 4}
            }}}])
            s = scan_paths([str(p)])['summary']
            self.assertEqual(s['input_tokens_cache_creation'], 7)
            self.assertEqual(s['input_tokens_total'], 17)

    def test_user_repeats_after_assistant_response_is_new_interaction(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'repeat.jsonl'
            write_jsonl(p, [
                {'message': {'role': 'user', 'content': '继续'}},
                {'message': {'role': 'assistant', 'content': '已完成第一步'}},
                {'message': {'role': 'user', 'content': '继续'}},
            ])
            s = scan_paths([str(p)])['summary']
            self.assertEqual(s['human_message_count'], 2)
            self.assertEqual(s['duplicate_human_message_count'], 0)

    def test_long_messages_with_same_prefix_not_deduplicated(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'prefix.jsonl'
            prefix = '需求材料' * 100
            write_jsonl(p, [
                {'message': {'role': 'user', 'content': prefix + '方案甲'}},
                {'message': {'role': 'user', 'content': prefix + '方案乙'}},
            ])
            payload = scan_paths([str(p)])
            self.assertEqual(payload['summary']['human_message_count'], 2)
            self.assertNotIn('_last_human_signature', payload['files'][0])

    def test_same_text_different_images_not_deduplicated(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'images.jsonl'
            write_jsonl(p, [{'message': {'role': 'user', 'content': [
                {'type': 'text', 'text': '看这个'},
                {'type': 'image', 'source': {'type': 'base64', 'data': image}}
            ]}} for image in ('image-a', 'image-b')])
            s = scan_paths([str(p)])['summary']
            self.assertEqual(s['human_message_count'], 2)
            self.assertEqual(s['duplicate_human_message_count'], 0)

    def test_timestamps_not_leaked_into_payload(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / 'leak.jsonl'
            write_jsonl(transcript, [
                {'timestamp': '2026-01-01T09:00:00.000Z', 'message': {'role': 'user', 'content': 'x'}},
            ])
            payload = scan_paths([str(transcript)])
            self.assertFalse(any('timestamps' in f for f in payload['files']))

if __name__ == '__main__':
    unittest.main()
