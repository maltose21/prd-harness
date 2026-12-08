"""Independent metric/source mismatches must stop combined-report admission."""
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from check_process_report import cells
from metric_validation import check_metrics, MetricError


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')


def metric_fixture(root):
    raw = root / 'source.jsonl'
    raw.write_bytes(b'{"conversion_warnings": []}\n{"message": "frozen one"}\n{"message": "frozen two"}\n')
    source = {'file': 'source.jsonl', 'source_path': str(raw), 'from_line': 2, 'until_line': 3,
              'range_sha256': hashlib.sha256(b''.join(raw.read_bytes().splitlines(keepends=True)[1:3])).hexdigest(),
              'metadata_line': 1, 'metadata_sha256': hashlib.sha256(raw.read_bytes().splitlines(keepends=True)[0]).hexdigest()}
    scan = root / '01-collect/scan.json'
    scan_data = {'files': [source], 'summary': {'input_tokens_fresh': 123456, 'input_tokens_cache_read': 100000,
        'input_tokens_cache_creation': 20000, 'input_tokens_total': 243456, 'output_tokens_total': 23456,
        'thinking_tokens_total': 1000, 'token_usage_availability': 'partial',
        'message_time_availability': 'observed', 'time_cost': {'active_hours': 2.34, 'calendar_span_hours': 90.9}}}
    save(scan, scan_data)
    buckets = root / '02-clean/dialogue-buckets.json'
    rounds = [{'round': i, 'bucket': 'correction' if i <= 3 else 'other', 'summary': 'synthetic round',
               'evidence': 'source.jsonl:L2', 'classification': {'reason': '合成fixture，仅检查指标来源一致性'}} for i in range(1, 7)]
    save(buckets, {'prd_id': 'SYNTHETIC', 'rounds': rounds, 'excluded': []})
    dialogue = root / '02-clean/dialogue-summary.json'
    dialogue_data = {'counts': {'对话总次数': 6, '纠偏次数': 3, '澄清次数': 0, '其他对话次数': 3},
                     'rounds': rounds, 'excluded': [],
                     'classification_check': {'status': 'declared_evidence_consistent', 'unreviewed_rounds': []},
                     'input_bindings': [{'role': 'buckets', 'path': str(buckets), 'sha256': digest(buckets)},
                                        {'role': 'scan', 'path': str(scan), 'sha256': digest(scan)}]}
    save(dialogue, dialogue_data)
    section = '''## 一、提效事实
| 指标 | 数值 | 口径 |
|---|---|---|
| 耗时 | 活跃2.3小时（日历跨度90.9小时） | 活跃估算 |
| token消耗 | 未缓存输入12.35万 / 输出2.35万 | 缓存读10.0万/写2.0万/思考0.10万，已观测片段 |
| 对话次数 | 6 | 已分桶 |
| 纠错次数 | 3 | 原话复核 |
| 澄清次数 | 0 | 原话复核 |
| 其他对话次数 | 3 | 原话复核 |
| 文本终版/初版采纳率 | 不可算 | 无初稿 |
| 语义采纳率 | 不可算 | 无初稿 |
'''
    return section, raw, scan, dialogue, buckets


class MetricSources(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='eval metrics 空间 ')
        self.root = Path(self.tmp.name)
        self.section, self.raw, self.scan, self.dialogue, self.buckets = metric_fixture(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, section=None):
        return check_metrics(section or self.section, self.root, cells, required=True)

    def test_rounded_units_and_partial_are_checked_against_sources(self):
        result = self.check()
        self.assertEqual(result['status'], 'metric_sources_checked')
        self.assertEqual(len(result['source_bindings']), 3)

    def test_each_dialogue_bucket_mismatch_is_refused(self):
        for before, after in [('| 对话次数 | 6', '| 对话次数 | 7'), ('| 纠错次数 | 3', '| 纠错次数 | 2'),
                              ('| 澄清次数 | 0', '| 澄清次数 | 1'), ('| 其他对话次数 | 3', '| 其他对话次数 | 4')]:
            with self.subTest(before=before), self.assertRaises(MetricError):
                self.check(self.section.replace(before, after))

    def test_all_token_components_including_short_cache_write_are_checked(self):
        for before, after in [('12.35万', '12.30万'), ('2.35万', '2.31万'), ('10.0万', '11.0万'),
                              ('写2.0万', '写2.5万'), ('思考0.10万', '思考0.20万')]:
            with self.subTest(before=before), self.assertRaisesRegex(MetricError, 'token分项'):
                self.check(self.section.replace(before, after))

    def test_calendar_substitution_and_undisclosed_partial_are_refused(self):
        with self.assertRaisesRegex(MetricError, '活跃时长'):
            self.check(self.section.replace('活跃2.3小时', '活跃90.9小时'))
        with self.assertRaisesRegex(MetricError, '部分可得'):
            self.check(self.section.replace('，已观测片段', ''))

    def test_source_slice_and_metadata_drift_are_refused_but_append_is_allowed(self):
        before = self.raw.read_bytes()
        self.raw.write_bytes(before + b'new conversation after frozen range\n')
        self.check()
        self.raw.write_bytes(before.replace(b'frozen one', b'changed'))
        with self.assertRaisesRegex(MetricError, '来源已变更'):
            self.check()
        self.raw.write_bytes(before.replace(b'conversion_warnings', b'conversion_changed'))
        with self.assertRaisesRegex(MetricError, '元信息'):
            self.check()

    def test_stale_or_hand_edited_dialogue_summary_is_refused(self):
        self.buckets.write_text(self.buckets.read_text() + '\n')
        with self.assertRaisesRegex(MetricError, '来源已变更'):
            self.check()

    def test_missing_metrics_are_unavailable_never_zero(self):
        self.scan.unlink()
        self.dialogue.unlink()
        degraded = self.section
        for old in ['活跃2.3小时（日历跨度90.9小时）', '未缓存输入12.35万 / 输出2.35万']:
            degraded = degraded.replace(old, '不可得')
        degraded = degraded.replace('缓存读10.0万/写2.0万/思考0.10万，已观测片段', '缺原始会话')
        for old in ['| 对话次数 | 6', '| 纠错次数 | 3', '| 澄清次数 | 0', '| 其他对话次数 | 3']:
            degraded = degraded.replace(old, old.rsplit('|', 1)[0] + '| 不可得')
        self.assertEqual(self.check(degraded)['status'], 'degraded_metrics_unavailable')
        with self.assertRaises(MetricError):
            self.check(degraded.replace('| 对话次数 | 不可得', '| 对话次数 | 0'))


if __name__ == '__main__':
    unittest.main()
