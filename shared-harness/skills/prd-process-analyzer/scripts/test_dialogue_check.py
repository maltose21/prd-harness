#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dialogue_check.py 单测:字段闸 + 重复回合闸 + 非法桶闸 + 对账闸 + 空列表合法 + 三桶+总数表数学。

合成 JSON,不依赖真 transcript。
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dialogue_check as DC

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dialogue_check.py")


def good_round(n, bucket="other"):
    return {"round": n, "bucket": bucket, "summary": "第%d回合一句话" % n, "evidence": "L%d 原话" % n}


def good_buckets(rounds=None, excluded=None):
    return {"prd_id": "T-1", "rounds": rounds or [], "excluded": excluded or []}


def run_cli(buckets, scan=None, tmpdir=None):
    """跑 CLI,返回 (exit_code, stdout, stderr)。"""
    if tmpdir is None:
        with tempfile.TemporaryDirectory() as td:
            return run_cli(buckets, scan=scan, tmpdir=td)
    bp = os.path.join(tmpdir, "dialogue-buckets.json")
    with open(bp, "w", encoding="utf-8") as f:
        json.dump(buckets, f, ensure_ascii=False)
    cmd = [sys.executable, SCRIPT, bp]
    if scan is not None:
        sp = os.path.join(tmpdir, "scan.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump(scan, f, ensure_ascii=False)
        cmd += ["--scan-json", sp]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


class TestValidate(unittest.TestCase):

    def test_gbk_file_rejected_with_message(self):
        """非 UTF-8 JSON exit 2 报'不是 UTF-8',不许甩 Traceback 栈。"""
        with tempfile.TemporaryDirectory() as td:
            gbk_path = os.path.join(td, "gbk.json")
            with open(gbk_path, "wb") as f:
                f.write('{"prd_id":"测试","rounds":[]}'.encode("gbk"))
            r = subprocess.run([sys.executable, SCRIPT, gbk_path],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("不是 UTF-8", r.stderr + r.stdout)
            self.assertNotIn("Traceback", r.stderr)

    def test_valid_passes(self):
        # 合法文件过校验(含三桶混合+excluded)
        data = good_buckets(
            rounds=[good_round(2, "correction"), good_round(3, "clarification"), good_round(4)],
            excluded=[{"round": 1, "reason": "首条需求"}])
        rounds, excluded = DC.validate(data)
        self.assertEqual(len(rounds), 3)
        self.assertEqual(len(excluded), 1)

    def test_duplicate_round_rejected(self):
        data = good_buckets(rounds=[good_round(2), good_round(2)])
        with self.assertRaises(DC.DialogueCheckError) as cm:
            DC.validate(data)
        self.assertIn("重复", str(cm.exception))

    def test_invalid_bucket_rejected(self):
        data = good_buckets(rounds=[good_round(2, "怒")])
        with self.assertRaises(DC.DialogueCheckError) as cm:
            DC.validate(data)
        self.assertIn("bucket 非法", str(cm.exception))

    def test_missing_evidence_rejected(self):
        r = good_round(2)
        r["evidence"] = "  "
        with self.assertRaises(DC.DialogueCheckError) as cm:
            DC.validate(good_buckets(rounds=[r]))
        self.assertIn("evidence", str(cm.exception))

    def test_empty_rounds_list_valid(self):
        # 全程无互动:空回合列表合法
        rounds, excluded = DC.validate(good_buckets())
        self.assertEqual(rounds, [])
        self.assertEqual(excluded, [])


class TestReconcile(unittest.TestCase):
    def test_mismatch_rejected(self):
        # scan 有 4 轮,分桶只覆盖 3 轮 → exit 2 列缺谁
        rounds = [good_round(2, "correction"), good_round(3), good_round(4)]
        excluded = [{"round": 1, "reason": "首条需求"}]
        scan = {"summary": {"round_topics": {"round_count": 4, "rounds": [
            {"round": i} for i in (1, 2, 3, 4, 5)]}}}  # scan 5 轮,covered 4 轮
        code, out, err = run_cli(good_buckets(rounds, excluded), scan=scan)
        self.assertEqual(code, 2)
        self.assertIn("对账不齐", err)
        self.assertIn("5", err)  # 缺第 5 轮被点名

    def test_excluded_reconcile_passes(self):
        # rounds+excluded 正好全覆盖 scan 轮次 → 过
        rounds = [good_round(2, "correction"), good_round(3, "clarification")]
        excluded = [{"round": 1, "reason": "首条需求"}]
        scan = {"summary": {"round_topics": {"round_count": 3, "rounds": [
            {"round": i} for i in (1, 2, 3)]}}}
        code, out, err = run_cli(good_buckets(rounds, excluded), scan=scan)
        self.assertEqual(code, 0, err)
        self.assertIn("总2", out)

    def test_extra_round_rejected(self):
        # 分桶多编了 scan 里没有的轮次 → exit 2
        rounds = [good_round(9)]
        scan = {"summary": {"round_topics": {"round_count": 1, "rounds": [{"round": 1}]}}}
        code, out, err = run_cli(good_buckets(rounds), scan=scan)
        self.assertEqual(code, 2)
        self.assertIn("多轮次", err)


class TestSummary(unittest.TestCase):
    def test_four_numbers_math(self):
        # 总=纠偏+澄清+其他;合理对话=纠偏+澄清(按构造成立)
        rounds = ([good_round(2, "correction")] * 2
                  + [good_round(3, "clarification")] * 3
                  + [good_round(4, "other")] * 4)
        s = DC.summarize(rounds)
        self.assertEqual(s["对话总次数"], 9)
        self.assertEqual(s["纠偏次数"], 2)
        self.assertEqual(s["澄清次数"], 3)
        self.assertEqual(s["其他对话次数"], 4)
        self.assertEqual(s["对话总次数"], s["纠偏次数"] + s["澄清次数"] + s["其他对话次数"])
        self.assertEqual(s["合理对话"], 5)

    def test_empty_list_four_zeros(self):
        # 空回合列表 → 出四个 0
        with tempfile.TemporaryDirectory() as td:
            code, out, err = run_cli(good_buckets(), tmpdir=td)
            self.assertEqual(code, 0, err)
            sp = os.path.join(td, "dialogue-summary.json")
            with open(sp, encoding="utf-8") as f:
                result = json.load(f)
            self.assertEqual(result["counts"], {
                "对话总次数": 0, "纠偏次数": 0, "合理对话": 0,
                "澄清次数": 0, "其他对话次数": 0})
            md = open(os.path.join(td, "dialogue-summary.md"), encoding="utf-8").read()
            self.assertIn("对话总次数", md)


class TestScanShapes(unittest.TestCase):
    def test_bare_summary_tolerated(self):
        # 有的调用方直接存了 summary 体(无 {"summary":...} 外壳)——两种都认
        rounds_set = {1, 2}
        self.assertEqual(DC.collect_scan_rounds(
            {"round_topics": {"rounds": [{"round": 1}, {"round": 2}]}}), rounds_set)
        self.assertEqual(DC.collect_scan_rounds(
            {"summary": {"round_topics": {"rounds": [{"round": 1}, {"round": 2}]}}}), rounds_set)

    def test_bad_round_number_rejected(self):
        # round 非整数(字符串) → 拒
        with self.assertRaises(DC.DialogueCheckError):
            DC.validate(good_buckets(rounds=[{"round": "2", "bucket": "other",
                                               "summary": "s", "evidence": "e"}]))

    def test_zero_round_rejected(self):
        # round<1(回合从1起数) → 拒
        with self.assertRaises(DC.DialogueCheckError) as cm:
            DC.validate(good_buckets(rounds=[{"round": 0, "bucket": "other",
                                              "summary": "s", "evidence": "e"}]))
        self.assertIn("≥1", str(cm.exception))

    def test_non_string_text_fields_rejected(self):
        # summary/evidence/reason 是数字等非字符串 → 拒(旧校验把 123 当"非空"放过)
        with self.assertRaises(DC.DialogueCheckError):
            DC.validate(good_buckets(rounds=[{"round": 1, "bucket": "other",
                                               "summary": 123, "evidence": "e"}]))
        with self.assertRaises(DC.DialogueCheckError):
            DC.validate(good_buckets(rounds=[{"round": 1, "bucket": "other",
                                               "summary": "s", "evidence": ["L1"]}]))
        with self.assertRaises(DC.DialogueCheckError):
            DC.validate(good_buckets(excluded=[{"round": 1, "reason": 123}]))
        # prd_id 非字符串(数字) → 拒
        with self.assertRaises(DC.DialogueCheckError):
            DC.validate({"prd_id": 42, "rounds": [], "excluded": []})

    def test_excluded_internal_duplicate_message(self):
        # 两个同号都在 excluded → 报"excluded 内部重复",不误报"同时出现在 rounds 和 excluded"
        with self.assertRaises(DC.DialogueCheckError) as cm:
            DC.validate(good_buckets(excluded=[
                {"round": 1, "reason": "首条需求"},
                {"round": 1, "reason": "重复条目"}]))
        self.assertIn("excluded 内部回合号重复", str(cm.exception))
        # 一边一条(真跨区) → 仍报"同时出现在 rounds 和 excluded"
        with self.assertRaises(DC.DialogueCheckError) as cm2:
            DC.validate(good_buckets(
                rounds=[good_round(1)],
                excluded=[{"round": 1, "reason": "首条需求"}]))
        self.assertIn("同时出现在 rounds 和 excluded", str(cm2.exception))


    def test_deep_nested_json_exit2_not_traceback(self):
        """深嵌套 JSON(标准库递归上限)必须 exit 2 说人话,不许 RecursionError 栈(红队 c 项)。"""
        import subprocess, sys as _sys
        import os as _os
        with tempfile.TemporaryDirectory() as td:
            deep = _os.path.join(td, "deep.json")
            with open(deep, "w", encoding="utf-8") as f:
                f.write("[" * 20000 + "]" * 20000)
            r = subprocess.run([_sys.executable, SCRIPT, deep],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("嵌套过深", r.stderr + r.stdout)
            self.assertNotIn("Traceback", r.stderr)

    def test_bad_out_path_exit2_not_traceback(self):
        """--out-json 指向不存在目录必须 exit 2 说人话,不许 FileNotFoundError 栈(红队 d 项)。
        2026-10-22 钉:首个修复版 except OSError 里走 _die(抛 DialogueCheckError),
        但文件写入块在 except DialogueCheckError 之后,异常没人接仍 exit 1——此测试钉住
        "输出路径坏 → exit 2 + 人话"不回退。"""
        import subprocess, sys as _sys
        import os as _os
        with tempfile.TemporaryDirectory() as td:
            buckets = _os.path.join(td, "b.json")
            with open(buckets, "w", encoding="utf-8") as f:
                json.dump({"prd_id": "T-10",
                           "rounds": [good_round(1, "correction")],
                           "excluded": []}, f)
            r = subprocess.run(
                [_sys.executable, SCRIPT, buckets,
                 "--out-json", _os.path.join(td, "no-dir", "x", "y.json")],
                capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("写不进去", r.stderr + r.stdout)
            self.assertNotIn("Traceback", r.stderr)

    def test_render_clips_long_free_text(self):
        # 模型层写了超长 reason/summary → 输出 md 仍无超200字节行(模板铁律)
        excluded = [{"round": 1, "reason": "首条需求" * 40}]
        rounds = [good_round(2, "correction")]
        rounds[0]["summary"] = "总结" * 60
        s = {"对话总次数": 1, "纠偏次数": 1, "合理对话": 1,
             "澄清次数": 0, "其他对话次数": 0}
        md = DC.render_md(s, {"prd_id": "T-9"}, rounds, excluded)
        over = [l for l in md.splitlines() if len(l.encode("utf-8")) > 200]
        self.assertEqual(over, [], "render 后不许有超200字节行: %r" % over[:1])


if __name__ == "__main__":
    unittest.main()
