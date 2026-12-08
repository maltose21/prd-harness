#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""rework_trace.py 回归测试:版本链清点+对话对账+缺口判定,坏则 exit 2 说人话。"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rework_trace.py")


def run_cli(args):
    return subprocess.run([sys.executable, SCRIPT] + args,
                          capture_output=True, text=True)


def make_prd(td, stage_files):
    """stage_files: {stage: [(name, line_count)]}"""
    for stage, files in stage_files.items():
        os.makedirs(os.path.join(td, stage), exist_ok=True)
        for name, lines in files:
            with open(os.path.join(td, stage, name), "w", encoding="utf-8") as f:
                f.write("\n" * lines)


class TestReworkTrace(unittest.TestCase):

    def _run_in(self, td, extra=()):
        return run_cli([td] + list(extra))

    def test_missing_dir_exit2(self):
        r = run_cli(["/nonexistent_dir_xyz"])
        self.assertEqual(r.returncode, 2)
        self.assertIn("不存在", r.stderr)

    def test_bad_scan_json_exit2(self):
        with tempfile.TemporaryDirectory() as td:
            make_prd(td, {"draft": [("v1.md", 5)]})
            bad = os.path.join(td, "bad.json")
            with open(bad, "w", encoding="utf-8") as f:
                f.write("not json")
            r = self._run_in(td, ["--scan-json", bad])
            self.assertEqual(r.returncode, 2)
            self.assertIn("读取 scan-json 失败", r.stderr)

    def test_versions_and_line_counts_collected(self):
        with tempfile.TemporaryDirectory() as td:
            make_prd(td, {"draft": [("v1.md", 10), ("v2.md", 5)],
                          "deliver": [("final.md", 3)]})
            r = self._run_in(td)
            self.assertEqual(r.returncode, 0)
            out = json.load(open(os.path.join(
                td, "process", "02-clean", "rework-trace.json")))
            files = {v["file"]: v for v in out["versions"]}
            self.assertEqual(files["v1.md"]["lines"], 10)
            self.assertEqual(files["v2.md"]["lines"], 5)
            self.assertEqual(files["final.md"]["lines"], 3)
            # 三个版本在无 scan 时全部"无记录",draft 有缺口,deliver 单版本无缺口
            stages_with_gaps = {g["stage"] for g in out["gaps"]}
            self.assertEqual(stages_with_gaps, {"draft"})

    def test_mentioned_version_no_false_gap(self):
        """对话里提到过的版本不算缺口(对账的正向:红绿的关键在别误报)。"""
        with tempfile.TemporaryDirectory() as td:
            make_prd(td, {"draft": [("v1.md", 10), ("v2.md", 5)]})
            scan = {"summary": {"correction_candidates": [
                {"text": "重写 v2.md 一次,太啰嗦"}]}}
            scan_path = os.path.join(td, "scan.json")
            json.dump(scan, open(scan_path, "w"))
            r = self._run_in(td, ["--scan-json", scan_path])
            self.assertEqual(r.returncode, 0)
            out = json.load(open(os.path.join(
                td, "process", "02-clean", "rework-trace.json")))
            files = {v["file"]: v for v in out["versions"]}
            self.assertTrue(files["v2.md"]["in_dialogue"])
            self.assertFalse(files["v1.md"]["in_dialogue"])
            self.assertEqual(len(out["gaps"]), 1)
            self.assertEqual(out["gaps"][0]["untracked"], ["v1.md"])

    def test_all_mentioned_no_gap(self):
        with tempfile.TemporaryDirectory() as td:
            make_prd(td, {"draft": [("v1.md", 10), ("v2.md", 5)]})
            scan = {"summary": {"human_input_events": [
                {"text": "先按 v1.md 写,后改 v2.md"}]}}
            scan_path = os.path.join(td, "scan.json")
            json.dump(scan, open(scan_path, "w"))
            r = self._run_in(td, ["--scan-json", scan_path])
            self.assertEqual(r.returncode, 0)
            out = json.load(open(os.path.join(
                td, "process", "02-clean", "rework-trace.json")))
            self.assertEqual(out["gaps"], [])

    def test_process_companions_not_versions(self):
        """reasoning/review/log/correction/summary/report 等伴生文件不算版本。"""
        with tempfile.TemporaryDirectory() as td:
            make_prd(td, {"draft": [
                ("v1.md", 10), ("v1.reasoning.md", 20),
                ("review-log.md", 3), ("corrections.md", 4),
                ("README.md", 2)]})
            r = self._run_in(td)
            self.assertEqual(r.returncode, 0)
            out = json.load(open(os.path.join(
                td, "process", "02-clean", "rework-trace.json")))
            self.assertEqual([v["file"] for v in out["versions"]], ["v1.md"])
            self.assertEqual(out["gaps"], [])  # 单版本无缺口

    def test_regen_stage_counted(self):
        with tempfile.TemporaryDirectory() as td:
            make_prd(td, {"regen": [("v2.md", 8), ("v3.md", 6)]})
            r = self._run_in(td)
            self.assertEqual(r.returncode, 0)
            out = json.load(open(os.path.join(
                td, "process", "02-clean", "rework-trace.json")))
            self.assertEqual(len(out["versions"]), 2)
            self.assertEqual(out["versions"][0]["stage"], "regen")

    def test_md_rendered_with_gap_note(self):
        with tempfile.TemporaryDirectory() as td:
            make_prd(td, {"draft": [("v1.md", 10), ("v2.md", 5)]})
            r = self._run_in(td)
            md = open(os.path.join(
                td, "process", "02-clean", "rework-trace.md"), encoding="utf-8").read()
            self.assertIn("返工轨迹缺口", md)
            self.assertIn("10→5", md)
            self.assertIn("未提供对话扫描,未知", md)

    def test_empty_prd_dir_zero_versions_ok(self):
        with tempfile.TemporaryDirectory() as td:
            r = self._run_in(td)
            self.assertEqual(r.returncode, 0)
            out = json.load(open(os.path.join(
                td, "process", "02-clean", "rework-trace.json")))
            self.assertEqual(out["versions"], [])
            self.assertEqual(out["gaps"], [])


if __name__ == "__main__":
    unittest.main()
