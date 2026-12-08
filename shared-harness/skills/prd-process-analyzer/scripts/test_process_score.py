#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""process_score.py 单测:手构算例验数值 + 依据闸 + 递增计价 + 封顶 + 记录型不扣分。

计价规则(v2 递增):同类 kind 第 N 次出现扣 per×N,按 judgements 列表顺序编号。
测试 WEIGHTS 与 scripts/process-weights.json 保持同步(生产权重,校准见 prd-eval/tests/scores-calibration.md)。
"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import process_score as PS

# 与脚本同级 process-weights.json 同步(错峰会在 test_weights_file_in_sync 抓到)
WEIGHTS = {
    "deductions": {
        "should_not_ask": {"per": 5, "cap": 15},
        "missed_ask": {"per": 10, "cap": 30},
        "wrong_decision": {"per": 5, "cap": 50},
        "ai_expression_corrected": {"per": 3, "cap": 9},
        "verbose_after_correction": {"per": 3, "cap": 9},
        "structure_wrong": {"per": 5, "cap": 15},
        "env_failure": {"per": 2, "cap": 6},
    }
}


def run(items, weights=None):
    data = {"prd_id": "T-1", "judgements": items}
    w = {"deductions": (weights or WEIGHTS)["deductions"]}
    PS.validate(data, w, cp_ids={"CP2", "CP3"}, fixed_later_ids={"CP2", "CP3"})
    return PS.score(data, w)


def expect_reject(items):
    try:
        run(items)
        return None
    except PS.ScoreError:
        return "rejected"


class TestProcessScore(unittest.TestCase):
    def test_clean_process_zero(self):
        r = run([])
        self.assertEqual(r["total_deduction"], 0.0)

    def test_single_deduction(self):
        r = run([{"id": "J1", "kind": "ai_expression_corrected",
                  "evidence": "S1-L326 PM「0.909 你跟我说倒数第二是0.909?」"}])
        self.assertEqual(r["total_deduction"], 3.0)

    def test_cap(self):
        # 5 次不该问,递增 5+10+15=30,封顶 15
        r = run([{"id": "J%d" % i, "kind": "should_not_ask", "evidence": "e%d" % i}
                 for i in range(5)])
        self.assertEqual(r["total_deduction"], 15.0)
        self.assertTrue(r["per_kind"]["should_not_ask"]["capped"])

    def test_multi_kind_sum(self):
        r = run([
            {"id": "A", "kind": "should_not_ask", "evidence": "e"},
            {"id": "B", "kind": "ai_expression_corrected", "evidence": "e"},
            {"id": "C", "kind": "env_failure", "evidence": "e"},
        ])
        self.assertEqual(r["total_deduction"], 5 + 3 + 2)

    def test_must_ask_credit_not_scored(self):
        r = run([{"id": "C1", "kind": "must_ask_credit", "evidence": "Q1 命门"}])
        self.assertEqual(r["total_deduction"], 0.0)
        self.assertEqual(len(r["must_ask_credits"]), 1)

    def test_evidence_gate(self):
        self.assertIsNotNone(expect_reject(
            [{"id": "J1", "kind": "should_not_ask", "evidence": " "}]))
        self.assertIsNotNone(expect_reject(
            [{"id": "J1", "kind": "should_not_ask"}]))

    def test_bad_kind_rejected(self):
        self.assertIsNotNone(expect_reject(
            [{"id": "J1", "kind": "nonsense", "evidence": "e"}]))

    def test_dup_id_rejected(self):
        self.assertIsNotNone(expect_reject([
            {"id": "J1", "kind": "env_failure", "evidence": "e"},
            {"id": "J1", "kind": "env_failure", "evidence": "e2"},
        ]))

    def test_missing_prd_id(self):
        try:
            PS.validate({"judgements": []}, WEIGHTS)
            self.fail("should reject")
        except PS.ScoreError:
            pass


class TestIncrementalPricing(unittest.TestCase):
    """递增计价:同类第 N 次扣 per×N。"""

    def test_incremental_second_occurrence_costs_double(self):
        # 2 条 wrong_decision:第1条 5,第2条 10(不是 5)——这是 011 案例重算的核心口径
        r = run([
            {"id": "J3a", "kind": "wrong_decision", "evidence": "e1"},
            {"id": "J3b", "kind": "wrong_decision", "evidence": "e2"},
        ])
        self.assertEqual(r["total_deduction"], 5 + 10)
        rows = {row["id"]: row for row in r["rows"]}
        self.assertEqual(rows["J3a"]["this_deduction"], 5.0)
        self.assertEqual(rows["J3a"]["nth"], 1)
        self.assertEqual(rows["J3b"]["this_deduction"], 10.0)
        self.assertEqual(rows["J3b"]["nth"], 2)

    def test_incremental_third_occurrence(self):
        # 3 条 wrong_decision:5+10+15=30(011 三版方向错的目标总扣)
        r = run([
            {"id": "A", "kind": "wrong_decision", "evidence": "e1"},
            {"id": "B", "kind": "wrong_decision", "evidence": "e2"},
            {"id": "C", "kind": "wrong_decision", "evidence": "e3"},
        ])
        self.assertEqual(r["total_deduction"], 5 + 10 + 15)
        nths = [row["nth"] for row in r["rows"]]
        self.assertEqual(nths, [1, 2, 3])

    def test_incremental_cap_on_wrong_decision(self):
        # cap=50:5+10+15+20=50 恰好触顶;加第 5 条(25)仍 50
        r4 = run([{"id": "J%d" % i, "kind": "wrong_decision", "evidence": "e%d" % i}
                  for i in range(4)])
        self.assertEqual(r4["total_deduction"], 50.0)
        self.assertFalse(r4["per_kind"]["wrong_decision"]["capped"])  # 50==cap 不算超
        r5 = run([{"id": "J%d" % i, "kind": "wrong_decision", "evidence": "e%d" % i}
                  for i in range(5)])
        self.assertEqual(r5["total_deduction"], 50.0)
        self.assertTrue(r5["per_kind"]["wrong_decision"]["capped"])  # 75>50 封顶

    def test_incremental_missed_ask_new_weights(self):
        # missed_ask per=10 递增:第1条 10,第2条 20,cap=30 → 两条 10+20=30 恰触顶
        r = run([
            {"id": "A", "kind": "missed_ask", "evidence": "e1"},
            {"id": "B", "kind": "missed_ask", "evidence": "e2"},
        ])
        self.assertEqual(r["total_deduction"], 30.0)

    def test_incremental_counts_by_list_order(self):
        # 递增序号跟 judgements 列表顺序:同类条目被其他 kind 打断也不重置
        r = run([
            {"id": "A", "kind": "wrong_decision", "evidence": "e1"},
            {"id": "B", "kind": "should_not_ask", "evidence": "e2"},
            {"id": "C", "kind": "wrong_decision", "evidence": "e3"},
        ])
        rows = {row["id"]: row for row in r["rows"]}
        self.assertEqual(rows["C"]["nth"], 2)  # wrong_decision 的第 2 次,不因夹了别的类重置
        self.assertEqual(rows["C"]["this_deduction"], 10.0)

    def test_incremental_applies_to_all_kinds(self):
        # 拍板:递增适用全部七类,不只 wrong_decision——拿 env_failure(per=2)验
        r = run([
            {"id": "A", "kind": "env_failure", "evidence": "e1"},
            {"id": "B", "kind": "env_failure", "evidence": "e2"},
        ])
        self.assertEqual(r["total_deduction"], 2 + 4)

    def test_row_schema_v2(self):
        r = run([{"id": "J1", "kind": "wrong_decision", "evidence": "e"}])
        self.assertEqual(r["schema"], "prd-process-analyzer/process-scored/v2")
        self.assertEqual(r["pricing"], "incremental")
        row = r["rows"][0]
        self.assertIn("nth", row)
        self.assertIn("this_deduction", row)


class TestMappedTo(unittest.TestCase):
    """mapped_to:判定条目映射到改造点后只记录不扣(根因折进③产物账救援费),递增计价对未映射项照旧。"""

    def test_mapped_item_not_deducted(self):
        # 同类两条 wrong_decision:一条带 mapped_to 一条不带 → 只扣未映射那条(第1次 5)
        r = run([
            {"id": "J1", "kind": "wrong_decision", "evidence": "e1",
             "mapped_to": "CP3"},
            {"id": "J2", "kind": "wrong_decision", "evidence": "e2"},
        ])
        self.assertEqual(r["total_deduction"], 5.0)          # 只 J2 扣,且按第 1 次价
        self.assertEqual(len(r["mapped_items"]), 1)
        self.assertEqual(r["mapped_items"][0]["mapped_to"], "CP3")
        rows = {row["id"]: row for row in r["rows"]}
        self.assertNotIn("J1", rows)                          # J1 不进扣分明细
        self.assertEqual(rows["J2"]["nth"], 1)                # 递增序号只数未映射的

    def test_mapped_skips_incremental_numbering(self):
        # 映射项不占递增序号:J1 映射后,后续同类的 J2/J3 按第1/2次计价
        r = run([
            {"id": "J1", "kind": "wrong_decision", "evidence": "e1", "mapped_to": "CP2"},
            {"id": "J2", "kind": "wrong_decision", "evidence": "e2"},
            {"id": "J3", "kind": "wrong_decision", "evidence": "e3"},
        ])
        self.assertEqual(r["total_deduction"], 5 + 10)
        rows = {row["id"]: row for row in r["rows"]}
        self.assertEqual(rows["J2"]["nth"], 1)
        self.assertEqual(rows["J3"]["nth"], 2)

    def test_mapped_missed_ask_not_deducted(self):
        # missed_ask 也可映射(该问没问的根因若已映射改造点,同样只记录)
        r = run([
            {"id": "J1", "kind": "missed_ask", "evidence": "e1", "mapped_to": "CP3"},
        ])
        self.assertEqual(r["total_deduction"], 0.0)
        self.assertEqual(len(r["mapped_items"]), 1)

    def test_unmapped_deduction_unchanged(self):
        # 没标 mapped_to 的行为与旧版一字不差:两条 wrong_decision 5+10
        r = run([
            {"id": "J1", "kind": "wrong_decision", "evidence": "e1"},
            {"id": "J2", "kind": "wrong_decision", "evidence": "e2"},
        ])
        self.assertEqual(r["total_deduction"], 15.0)
        self.assertEqual(r["mapped_items"], [])


class TestWeightsFileInSync(unittest.TestCase):
    """测试内嵌 WEIGHTS 必须与生产 process-weights.json 一步不差。"""

    def test_sync_with_production_weights(self):
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "process-weights.json"), "r", encoding="utf-8") as f:
            prod = json.load(f)["deductions"]
        for kind, w in WEIGHTS["deductions"].items():
            self.assertEqual(prod[kind]["per"], w["per"], "%s per 不同步" % kind)
            self.assertEqual(prod[kind]["cap"], w["cap"], "%s cap 不同步" % kind)


class TestMappedToDangling(unittest.TestCase):
    """mapped_to 指向防静默失败(2026-09-24 50次随机验证加固)。"""

    def _judg(self, mapped_to=None):
        j = {"id": "P1", "kind": "wrong_decision", "evidence": "e1"}
        if mapped_to:
            j["mapped_to"] = mapped_to
        return j

    def test_dangling_mapped_to_rejected(self):
        # 指向不在已知改造点集合的 mapped_to → 拒绝(本该扣的分不许被"只记录"无声吞掉)
        data = {"prd_id": "T-2", "judgements": [self._judg("CP99-NOPE")]}
        w = {"deductions": WEIGHTS["deductions"]}
        with self.assertRaises(PS.ScoreError) as cm:
            PS.validate(data, w, cp_ids={"CP1", "CP1-R1"})
        self.assertIn("mapped_to 指向不存在的改造点", str(cm.exception))

    def test_nested_rule_id_accepted(self):
        # 嵌套 rule id(如 032 P1→CP1-R1)在集合内 → 合法,照常只记录不扣
        data = {"prd_id": "T-2", "judgements": [self._judg("CP1-R1")]}
        w = {"deductions": WEIGHTS["deductions"]}
        PS.validate(data, w, cp_ids={"CP1", "CP1-R1"}, fixed_later_ids={"CP1-R1"})  # 不抛即过
        r = PS.score(data, w)
        self.assertEqual(r["total_deduction"], 0.0)
        self.assertEqual(len(r["mapped_items"]), 1)

    def test_no_cp_ids_rejects_unverified_mapping(self):
        # ③没跑(changepoints.json 不存在)→ 空集合不拦(无从校验)
        data = {"prd_id": "T-2", "judgements": [self._judg("WHATEVER")]}
        w = {"deductions": WEIGHTS["deductions"]}
        with self.assertRaises(PS.ScoreError):
            PS.validate(data, w, cp_ids=set())

    def test_mapped_to_once_right_rejected(self):
        # 2026-09-28 第二闸:map 到 evolution≠fixed_later 的改造点 → 拒绝。
        # ②不扣的前提是③收救援费,救援费只挂 fixed_later;map 到 once_right
        # 则③侧也不收,该笔过程扣分两本账静默双零。
        data = {"prd_id": "T-2", "judgements": [self._judg("CP1")]}
        w = {"deductions": WEIGHTS["deductions"]}
        with self.assertRaises(PS.ScoreError) as cm:
            PS.validate(data, w, cp_ids={"CP1"},
                        fixed_later_ids={"CP2"})
        self.assertIn("fixed_later", str(cm.exception))

    def test_mapped_to_fixed_later_accepted(self):
        # map 到 fixed_later 的改造点 → 合法(③收救援费,②只记录)
        data = {"prd_id": "T-2", "judgements": [self._judg("CP2")]}
        w = {"deductions": WEIGHTS["deductions"]}
        PS.validate(data, w, cp_ids={"CP1", "CP2"},
                    fixed_later_ids={"CP2"})  # 不抛即过
        r = PS.score(data, w)
        self.assertEqual(r["total_deduction"], 0.0)

    def test_collect_cp_ids_real_layout(self):
        # 同目录/子目录 changepoints.json 都能认出,含嵌套 rules id
        import tempfile, os, json as J
        with tempfile.TemporaryDirectory() as td:
            J.dump({"changepoints": [
                {"id": "CP1", "rules": [{"id": "CP1-R1"}]},
                {"id": "CP2"},
            ]}, open(os.path.join(td, 'changepoints.json'), 'w'))
            ids, fixed_later = PS._collect_cp_ids(os.path.join(td, 'process-judgements.json'))
        self.assertEqual(ids, {"CP1", "CP1-R1", "CP2"})
        self.assertEqual(fixed_later, set())  # 无 evolution 标注 → 无 fixed_later

    def test_collect_fixed_later_ids(self):
        # evolution=fixed_later 的 big/rule 都进 fixed_later 集
        import tempfile, os, json as J
        with tempfile.TemporaryDirectory() as td:
            J.dump({"changepoints": [
                {"id": "CP1", "evolution": "fixed_later",
                 "rules": [{"id": "CP1-R1", "evolution": "fixed_later"},
                           {"id": "CP1-R2", "evolution": "once_right"}]},
                {"id": "CP2", "evolution": "once_right"},
            ]}, open(os.path.join(td, 'changepoints.json'), 'w'))
            ids, fixed_later = PS._collect_cp_ids(os.path.join(td, 'process-judgements.json'))
        self.assertEqual(fixed_later, {"CP1", "CP1-R1"})
        self.assertEqual(ids, {"CP1", "CP1-R1", "CP1-R2", "CP2"})


if __name__ == "__main__":
    unittest.main()
