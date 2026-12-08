#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
score.py 单测 —— 手构规格算例,亲手核对数值,不信执行者自报。
覆盖铁律的每一条机器强制点:
  - 扣分完全由权重表 (层级,状态) 推导(手算 vs 脚本)
  - 无依据的扣分被拒绝(禁黑箱分)
  - needs_human 不扣分、单列
  - missed+input_gap 不扣 AI(输入不足桶)
  - final_only 降级不崩、禁 redundant
  - 结构闸:漏/多余块下不挂细规则、needs_human 大块下不挂已扣分细规则
  - 权重可调:改权重表 → 分随之变(非写死)
不 mock、不 skip。跑: python3 test_score.py
"""
import copy
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score as S


DEFAULT_WEIGHTS = {
    "scoring_policy": "legacy-v1",
    "full_score": 100,
    "deductions": {
        "big":   {"wrong": 30, "missed": 40, "redundant": 10},
        "rule":  {"wrong": 10, "missed": 10, "redundant": 5},
        "minor": {"wrong": 5,  "missed": 5,  "redundant": 5},
    },
    "evolution_deductions": {"big": 10, "rule": 5},
}


def cp(id, title, level, status, **kw):
    d = {"id": id, "title": title, "level": level, "status": status,
         "verdict": kw.get("verdict", "ai_initial"),
         "confidence": kw.get("confidence", "high")}
    if "evidence" in kw:
        d["evidence"] = kw["evidence"]
    if "attribution" in kw:
        d["attribution"] = kw["attribution"]
    if "evolution" in kw:
        d["evolution"] = kw["evolution"]
    if "rules" in kw:
        d["rules"] = kw["rules"]
    return d


def run_score(data, weights=None):
    w = weights or DEFAULT_WEIGHTS
    mode = S.validate(data)
    wobj, full, _ = S.resolve_weights({"weights": w}, None, "/nonexistent")
    return S.score(data, wobj, full, mode)


def expect_reject(data, weights=None):
    """校验应拒绝:返回错误信息字符串。"""
    try:
        S.validate(data)
        w = weights or DEFAULT_WEIGHTS
        wobj, full, _ = S.resolve_weights({"weights": w}, None, "/nonexistent")
        S.score(data, wobj, full, "with_baseline")
    except S.ScoreError as e:
        return str(e)
    return None


class TestWeightDerivation(unittest.TestCase):
    def test_all_correct_full_score(self):
        data = {"mode": "with_baseline", "prd_id": "T", "changepoints": [
            cp("C1", "改造点1", "big", "correct", rules=[
                cp("R1", "规则1", "rule", "correct"),
            ]),
        ]}
        r = run_score(data)
        self.assertEqual(r["score"], 100.0)
        self.assertEqual(r["total_deduction_ai"], 0.0)

    def test_big_wrong_minus_30(self):
        # 手算:1个大改造点方案错 = -30 → 70
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "大错", "big", "wrong", evidence="代码 X 与规则相反"),
        ]}
        self.assertEqual(run_score(data)["score"], 70.0)

    def test_big_missed_ai_minus_40(self):
        # 大改造点漏(AI该做没做) = -40 → 60
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "漏块", "big", "missed", attribution="ai",
               evidence="终版无、需求 §2 明确要求"),
        ]}
        self.assertEqual(run_score(data)["score"], 60.0)

    def test_rule_wrong_minus_10_minor_minus_5(self):
        # 大对,其下1细规则错(-10)+1小失误(-5) = -15 → 85
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "块", "big", "correct", rules=[
                cp("R1", "细错", "rule", "wrong", evidence="边界写反"),
                cp("R2", "小失误", "minor", "wrong", evidence="异常分支没写全"),
            ]),
        ]}
        self.assertEqual(run_score(data)["score"], 85.0)

    def test_symbol_flip_is_one_rule_wrong_not_text_rate(self):
        # 反例2:一段全对,就一个 >/< 反了 → 1条细规则错 -10,不是文本采纳率99%
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "排序规则", "big", "correct", rules=[
                cp("R1", "按endTime降序", "rule", "correct", evidence="与代码一致"),
                cp("R2", "并列取较新", "rule", "wrong",
                   evidence="PRD写>实际应<,方向反"),
            ]),
        ]}
        r = run_score(data)
        self.assertEqual(r["score"], 90.0)  # 扣的是1条规则错=10,不是"差1字=99分"

    def test_weights_adjustable_not_hardcoded(self):
        # 改权重表,分随之变 → 证明没写死
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "大错", "big", "wrong", evidence="e"),
        ]}
        custom = copy.deepcopy(DEFAULT_WEIGHTS)
        custom["deductions"]["big"]["wrong"] = 50
        self.assertEqual(run_score(data, custom)["score"], 50.0)

    def test_score_never_negative(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C%d" % i, "错%d" % i, "big", "wrong", evidence="e") for i in range(5)
        ]}  # 5*30=150 > 100
        self.assertEqual(run_score(data)["score"], 0.0)


class TestEvidenceGate(unittest.TestCase):
    def test_wrong_without_evidence_rejected(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "无依据的错", "big", "wrong"),  # 没 evidence
        ]}
        msg = expect_reject(data)
        self.assertIsNotNone(msg)
        self.assertIn("依据", msg)

    def test_empty_evidence_rejected(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "空依据", "big", "wrong", evidence="   "),
        ]}
        self.assertIsNotNone(expect_reject(data))

    def test_correct_needs_no_evidence(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "对无需依据也可", "big", "correct"),
        ]}
        self.assertEqual(run_score(data)["score"], 100.0)


class TestNeedsHuman(unittest.TestCase):
    def test_needs_human_not_deducted_and_listed(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "判不了", "big", "needs_human", evidence="够不着代码"),
        ]}
        r = run_score(data)
        self.assertEqual(r["score"], 100.0)          # 不扣
        self.assertEqual(r["counts"]["needs_human"], 1)
        self.assertEqual(len(r["needs_human_items"]), 1)

    def test_not_all_reviewed_flag(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "AI初判", "big", "correct", verdict="ai_initial"),
        ]}
        self.assertFalse(run_score(data)["all_human_reviewed"])
        data2 = {"mode": "with_baseline", "changepoints": [
            cp("C1", "已人核", "big", "correct", verdict="human_reviewed"),
        ]}
        self.assertTrue(run_score(data2)["all_human_reviewed"])


class TestInputGap(unittest.TestCase):
    def test_missed_input_gap_not_charged_to_ai(self):
        # 反例1:漏是因为原始输入没提 → 不扣 AI,记输入不足
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "输入没提的漏", "big", "missed", attribution="input_gap",
               evidence="原始BRD无此要求,无从做起"),
        ]}
        r = run_score(data)
        self.assertEqual(r["score"], 100.0)           # AI 不背
        self.assertEqual(r["counts"]["input_gap"], 1)
        self.assertEqual(len(r["input_gap_items"]), 1)

    def test_missed_ai_vs_input_gap_differ(self):
        ai = {"mode": "with_baseline", "changepoints": [
            cp("C1", "AI漏", "big", "missed", attribution="ai", evidence="需求明确要求却没做")]}
        gap = {"mode": "with_baseline", "changepoints": [
            cp("C1", "输入漏", "big", "missed", attribution="input_gap", evidence="输入没提")]}
        self.assertEqual(run_score(ai)["score"], 60.0)   # 扣AI
        self.assertEqual(run_score(gap)["score"], 100.0) # 不扣

    def test_missed_without_attribution_rejected(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "漏没归因", "big", "missed", evidence="e"),
        ]}
        msg = expect_reject(data)
        self.assertIn("attribution", msg)


class TestDegradation(unittest.TestCase):
    def test_final_only_no_crash(self):
        data = {"mode": "final_only", "prd_id": "JD-009", "changepoints": [
            cp("C1", "终版改造点", "big", "correct", rules=[
                cp("R1", "细规则", "rule", "correct"),
            ]),
            cp("C2", "有问题的", "big", "wrong", evidence="与需求矛盾"),
        ]}
        r = run_score(data)
        self.assertEqual(r["mode"], "final_only")
        self.assertEqual(r["score"], 70.0)   # 只 C2 错 -30

    def test_final_only_rejects_redundant(self):
        # 无初版判不了"多余(初版有终版删)"
        data = {"mode": "final_only", "changepoints": [
            cp("C1", "判多余", "big", "redundant", evidence="e"),
        ]}
        msg = expect_reject_mode(data, "final_only")
        self.assertIsNotNone(msg)
        self.assertIn("多余", msg)


class TestStructureGates(unittest.TestCase):
    def test_missed_big_with_rules_rejected(self):
        # 整块漏了还挂细规则 = 重复计分风险,拒绝
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "漏块", "big", "missed", attribution="ai", evidence="e", rules=[
                cp("R1", "细", "rule", "wrong", evidence="e"),
            ]),
        ]}
        self.assertIsNotNone(expect_reject(data))

    def test_needs_human_big_with_deducted_rule_rejected(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "未定", "big", "needs_human", evidence="e", rules=[
                cp("R1", "却已判错", "rule", "wrong", evidence="e"),
            ]),
        ]}
        self.assertIsNotNone(expect_reject(data))

    def test_empty_changepoints_rejected(self):
        data = {"mode": "with_baseline", "changepoints": []}
        self.assertIsNotNone(expect_reject(data))

    def test_dup_big_id_rejected(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "correct"),
            cp("C1", "b", "big", "correct"),
        ]}
        self.assertIsNotNone(expect_reject(data))

    def test_bad_status_rejected(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "maybe"),
        ]}
        self.assertIsNotNone(expect_reject(data))


class TestWarnings(unittest.TestCase):
    def test_big_wrong_and_rule_wrong_warns(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "大错", "big", "wrong", evidence="e", rules=[
                cp("R1", "细也错", "rule", "wrong", evidence="e"),
            ]),
        ]}
        r = run_score(data)
        self.assertTrue(len(r["warnings"]) >= 1)
        # 分仍确定:30(big)+10(rule)=40 → 60,警告只提示人核,不改分
        self.assertEqual(r["score"], 60.0)


class TestEvolution(unittest.TestCase):
    def test_evolution_recorded_not_scored(self):
        # 后来改对:初版漏/错判、终版对。演进只记录,不影响分(仍满分)
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "只露品牌会员购物卡", "big", "correct",
               evolution="fixed_later", verdict="human_reviewed",
               evidence="review-log Finding1:初版当现成透传,终版改对为真新增"),
        ]}
        r = run_score(data)
        self.assertEqual(r["score"], 100.0)               # 演进不扣分
        self.assertEqual(r["rows"][0]["evolution"], "fixed_later")

    def test_bad_evolution_rejected(self):
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "x", "big", "correct", evolution="maybe"),
        ]}
        self.assertIsNotNone(expect_reject(data))

    def test_pm_added_recorded_not_scored(self):
        # PM后补:初版时输入没提,终版有。演进只记录,不影响分(仍满分)
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "大额守门", "big", "correct",
               evolution="pm_added", verdict="ai_initial",
               evidence="corrections.md Round4:PM 交付后补充,原始BRD未提"),
        ]}
        r = run_score(data)
        self.assertEqual(r["score"], 100.0)               # PM后补不扣分
        self.assertEqual(r["rows"][0]["evolution"], "pm_added")


class TestIndependentGross(unittest.TestCase):
    """产物侧净分(记账制,2026-09-28 PM 拍板"做对加分做错减分"):
    赚=once_right big×份额(100/big_total);赔=救援费(fixed_later big 10/rule 5)
    +终版缺陷(wrong/missed/redundant 按 deductions;missed+input_gap 不扣)。
    pm_added/needs_human/input_gap/其余 rule 计 0;演进没判全→None(不可算,不静默当 0)。"""

    def test_011_shape_23(self):
        # 011 形态:7 big = 3 once_right + 2 fixed_later + 1 needs_human + 1 input_gap
        # 份额=100/7;净分 = 3×(100/7) − 2×10 = 42.857 − 20 → 取整 23
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "correct", evolution="once_right"),
            cp("C2", "b", "big", "correct", evolution="once_right"),
            cp("C3", "c", "big", "correct", evolution="once_right"),
            cp("C4", "d", "big", "correct", evolution="fixed_later",
               rules=[cp("R1", "细也对", "rule", "correct", evolution="once_right")]),
            cp("C5", "e", "big", "correct", evolution="fixed_later"),
            cp("C6", "f", "big", "needs_human", evolution="once_right"),  # 占坑计 0
            cp("C7", "g", "big", "missed", attribution="input_gap",
               evidence="输入没提"),                                      # 占坑计 0
        ]}
        r = run_score(data)
        self.assertEqual(r["independent_gross"], 23)
        self.assertEqual(r["score"], 100.0)  # 终版产物分口径一行不动,仍满分

    def test_032_shape_defect_into_net(self):
        # 032 形态:终版缺陷(redundant big −10 + redundant rule −5)进净分。
        # 注意结构闸:redundant big 下不挂细规则 → CP1-R5(redundant rule)挂在
        # 一个 correct big 下,defect=10+5=15。救援费=4 big×10+2 rule×5=50。
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "correct", evolution="fixed_later",
               rules=[cp("R1", "细后来改对", "rule", "correct", evolution="fixed_later"),
                      cp("R5", "终版被删的细规则", "rule", "redundant",
                         evidence="PM 终版手动删除,当初多做了")]),
            cp("C2", "b", "big", "correct", evolution="pm_added"),
            cp("C3", "c", "big", "correct", evolution="fixed_later"),
            cp("C4", "d", "big", "correct", evolution="fixed_later"),
            cp("C6", "f", "big", "correct", evolution="fixed_later",
               rules=[cp("R2", "细后来改对2", "rule", "correct", evolution="fixed_later")]),
            cp("C5", "e", "big", "redundant", evidence="PM 终版删除,当初多做了"),
        ]}
        r = run_score(data)
        # 赚 0 − 救援费 50 − 终版缺陷(10+5) = −65
        self.assertEqual(r["independent_gross"], -65)
        self.assertEqual(r["net_detail"]["earn"], 0.0)
        self.assertEqual(r["net_detail"]["rescue"], 50.0)
        self.assertEqual(r["net_detail"]["defect"], 15.0)

    def test_task_sheet_shape_61(self):
        # 防过拟合对照片(任务6):7 big = 5 once + 1 fixed + 1 占坑 → 5×100/7−10 = 61.43 → 61
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "correct", evolution="once_right"),
            cp("C2", "b", "big", "correct", evolution="once_right"),
            cp("C3", "c", "big", "correct", evolution="once_right"),
            cp("C4", "d", "big", "correct", evolution="once_right"),
            cp("C5", "e", "big", "correct", evolution="once_right"),
            cp("C6", "f", "big", "correct", evolution="fixed_later"),
            cp("C7", "g", "big", "needs_human"),  # 占坑计 0
        ]}
        r = run_score(data)
        self.assertEqual(r["independent_gross"], 61)

    def test_all_once_right_full_gross(self):
        # 防过拟合对照片:7 big 全 once_right → 100
        data = {"mode": "with_baseline", "changepoints": [
            cp("C%d" % i, "c%d" % i, "big", "correct", evolution="once_right")
            for i in range(1, 8)
        ]}
        r = run_score(data)
        self.assertEqual(r["independent_gross"], 100.0)

    def test_fixed_later_rule_rescue_fee(self):
        # big once + 其下 1 条 rule fixed_later:份额照赚,细规则救援费 −5
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "correct", evolution="once_right", rules=[
                cp("R1", "细后来改对", "rule", "correct", evolution="fixed_later"),
            ]),
        ]}
        r = run_score(data)
        self.assertEqual(r["independent_gross"], 95.0)  # 100 − 5

    def test_pm_added_counts_zero(self):
        # PM 后补:占坑计 0,既不赚份额也不付救援费
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "correct", evolution="once_right"),
            cp("C2", "b", "big", "correct", evolution="pm_added"),
        ]}
        r = run_score(data)
        self.assertEqual(r["independent_gross"], 50.0)

    def test_missing_evolution_null_not_zero(self):
        # big correct 没判演进 → 毛分 None + 警告,不是 0(防静默低估 AI)
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "correct"),  # 无 evolution
        ]}
        r = run_score(data)
        self.assertIsNone(r["independent_gross"])
        self.assertTrue(any("演进未判" in w for w in r["warnings"]))
        self.assertEqual(r["score"], 100.0)  # 终版产物分照出

    def test_evolution_status_conflict_rejected(self):
        # wrong+once_right 矛盾:一次做对却终版错 → 拒绝
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "wrong", evidence="e", evolution="once_right"),
        ]}
        msg = expect_reject(data)
        self.assertIsNotNone(msg)
        self.assertIn("矛盾", msg)

    def test_fixed_later_with_wrong_missed_rejected(self):
        # fixed_later(后来改对)却终版判错/漏 → 两账打架,拒绝(2026-09-28 补的缺口)
        for status in ("wrong", "missed"):
            data = {"mode": "with_baseline", "changepoints": [
                cp("C1", "a", "big", status,
                   evidence="e", evolution="fixed_later",
                   **({"attribution": "ai"} if status == "missed" else {})),
            ]}
            msg = expect_reject(data)
            self.assertIsNotNone(msg, "fixed_later+%s 应被拒绝" % status)
            self.assertIn("矛盾", msg)

    def test_fixed_later_with_redundant_allowed(self):
        # fixed_later + redundant 不矛盾:做对了但 PM 终版删了(032 的 CP1-R5 形态
        # evolution 缺省,但同形态合法)——救援费侧与终版缺陷 D 分开计,不拒绝
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "correct", evolution="once_right", rules=[
                cp("R1", "细做对了但被删", "rule", "redundant",
                   evidence="PM 终版手动删除", evolution="fixed_later"),
            ]),
        ]}
        r = run_score(data)
        # 赚 100 − rule 救援费 5 − rule 多余缺陷 5 = 90
        self.assertEqual(r["independent_gross"], 90)

    def test_gross_can_be_negative(self):
        # 救援费可把净分推负(不截 0):4 fixed_later big 赚 0 付 4×10 = −40,如实记
        data = {"mode": "with_baseline", "changepoints": [
            cp("C%d" % i, "c%d" % i, "big", "correct", evolution="fixed_later")
            for i in range(1, 5)
        ]}
        r = run_score(data)
        self.assertEqual(r["independent_gross"], -40)

    def test_gross_weights_adjustable(self):
        # 救援费可调:rule 档 5→2,细规则 fixed_later 只扣 2
        data = {"mode": "with_baseline", "changepoints": [
            cp("C1", "a", "big", "correct", evolution="once_right", rules=[
                cp("R1", "细", "rule", "correct", evolution="fixed_later"),
            ]),
        ]}
        custom = copy.deepcopy(DEFAULT_WEIGHTS)
        custom["evolution_deductions"]["rule"] = 2
        self.assertEqual(run_score(data, custom)["independent_gross"], 98.0)


def expect_reject_mode(data, mode):
    try:
        S.validate(data)
        wobj, full, _ = S.resolve_weights({"weights": DEFAULT_WEIGHTS}, None, "/nonexistent")
        S.score(data, wobj, full, mode)
    except S.ScoreError as e:
        return str(e)
    return None


if __name__ == "__main__":
    unittest.main(verbosity=2)
