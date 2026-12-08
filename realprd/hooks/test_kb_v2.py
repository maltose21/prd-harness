from __future__ import annotations

import argparse
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import kb_v2


class KnowledgeCardOptimizationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="kb-v2-optimized-test-")
        self.kb = Path(self.tmp.name)
        for card_id, title in [("TEST-RULE-001", "规则一"), ("TEST-RULE-002", "规则二")]:
            meta = {
                "schema_version": 1,
                "id": card_id,
                "type": "business-rule",
                "title": title,
                "domain": "test",
                "tags": ["测试", title],
                "summary": "用于解析复用回归",
                "confidence": "tentative",
                "source_refs": [],
                "owner": "待确认",
                "effective_from": "2026-12-08",
                "last_verified": "2026-12-08",
                "review_cycle_days": 30,
                "version": 1,
                "related": [],
                "fields": {
                    "rule_type": "查询",
                    "trigger": "收到请求",
                    "conclusion": "返回结果",
                    "exception": "无结果",
                    "failure": "明确失败",
                },
                "code_refs": [],
                "gaps": [],
            }
            sections = {
                "定义": "明确业务定义",
                "结构": "明确业务结构",
                "边界": "错误：省略边界\n正确：说明边界",
                "动作": "1. 查询业务数据",
                "路由": "回到对应需求",
            }
            path = self.kb / "cards/30-business-rules" / f"{card_id}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(kb_v2.render_card(meta, sections), encoding="utf-8")
        (self.kb / "grep-fixtures.json").write_text('{"probes": []}\n', encoding="utf-8")
        kb_v2.rebuild(self.kb)

    def tearDown(self):
        self.tmp.cleanup()

    def test_reused_scan_avoids_reparsing_and_preserves_output(self):
        expected_index, expected_slots, expected_errors = kb_v2.build_indexes(self.kb)
        expected_lint = kb_v2.lint(self.kb)
        scanned = kb_v2.scan_cards(self.kb)
        with mock.patch.object(kb_v2, "parse_card", side_effect=AssertionError("unexpected reparse")):
            actual_index, actual_slots, actual_errors = kb_v2.build_indexes(self.kb, scanned)
            actual_lint = kb_v2.lint(self.kb, scanned=scanned)
        self.assertEqual(expected_errors, actual_errors)
        self.assertEqual(kb_v2.normalized_index(expected_index), kb_v2.normalized_index(actual_index))
        self.assertEqual(expected_slots, actual_slots)
        self.assertEqual(expected_lint, actual_lint)

    def test_write_card_uses_one_full_scan_and_one_aggregation(self):
        args = argparse.Namespace(
            kb_root=str(self.kb),
            id="TEST-RULE-001",
            intent="update",
            patch=json.dumps({"sections": {"定义": "更新后的明确业务定义"}}, ensure_ascii=False),
            operator="unit-test",
            reason="verify one scan and one aggregation",
        )
        original_scan = kb_v2.scan_cards
        original_aggregate = kb_v2.aggregate_usage
        with mock.patch.object(kb_v2, "scan_cards", wraps=original_scan) as scan, mock.patch.object(
            kb_v2, "aggregate_usage", wraps=original_aggregate
        ) as aggregate:
            self.assertEqual(kb_v2.write_card(args), 0)
        self.assertEqual(scan.call_count, 1)
        real_aggregates = [call for call in aggregate.call_args_list if Path(call.args[0]) == self.kb.resolve()]
        self.assertEqual(len(real_aggregates), 1)
        self.assertTrue(kb_v2.lint(self.kb)["ok"])


if __name__ == "__main__":
    unittest.main()
