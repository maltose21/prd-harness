#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""adoption_rate.py 单测:逐字含/不含、归一命中、表行与标题、坏路径、缺判定、零单元、汇总数学。

临时文件造例,不碰真 PRD。
"""
import json
import hashlib
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adoption_rate as AR

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "adoption_rate.py")


def run_cli(argv):
    r = subprocess.run([sys.executable, SCRIPT] + argv,
                        capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


class TestCompare(unittest.TestCase):
    def _run_pair(self, initial, final):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        ip = write(os.path.join(td.name, "v1.md"), initial)
        fp = write(os.path.join(td.name, "final.md"), final)
        out = os.path.join(td.name, "out")
        code, so, se = run_cli(["--initial", ip, "--final", fp, "--out-dir", out])
        self.assertEqual(code, 0, se)
        units = json.load(open(os.path.join(out, "adoption-units.json"), encoding="utf-8"))
        return units["units"]

    def test_verbatim_hit_and_miss(self):
        units = self._run_pair(
            "# 标题\n守门规则:本金≥1000取最低档位。\n这句终版没有。",
            "# 标题\n守门规则:本金≥1000取最低档位。\n")
        # 标题和第一句逐字保留;最后一句不在终版
        self.assertTrue(units[0]["verbatim"])
        self.assertTrue(units[1]["verbatim"])
        self.assertFalse(units[2]["verbatim"])
        self.assertEqual(sum(1 for u in units if u["verbatim"]), 2)

    def test_normalization_hit(self):
        # 全角逗号/空格差异不影响逐字判定
        units = self._run_pair(
            "筛选条件为余额＞0，且状态正常。",
            "筛选条件为余额>0, 且状态正常。")
        self.assertTrue(units[0]["verbatim"])

    def test_table_row_and_heading_kept_whole(self):
        # 表行/标题整块保留,不按句切
        initial = "# 规则表\n| 档位 | 金额 |\n|---|---|\n| 一档 | 100。二档 | 200。 |"
        units = self._run_pair(initial, initial)
        # 表格分隔行是排版，不计入初版内容单元
        self.assertEqual(len(units), 3)
        self.assertTrue(all(u["verbatim"] for u in units))
        # 数据行含句号但作为表行整块
        self.assertIn("一档", units[2]["snippet"])

    def test_format_only_units_excluded_from_both_rates(self):
        initial = "# 规则\n---\n| 字段 | 说明 |\n|:---|---:|\n| 限制 | 余额>0 |\n***\n___\n```\n接口校验通过。\n```"
        units = self._run_pair(initial, initial)
        self.assertEqual([u["snippet"] for u in units],
                         ["# 规则", "| 字段 | 说明 |", "| 限制 | 余额>0 |", "接口校验通过。"])

    def test_format_exclusion_count_is_in_units(self):
        with tempfile.TemporaryDirectory() as td:
            ip = write(os.path.join(td, "initial.md"), "# 规则\n---\n|---|---|\n| 字段 | 余额 |")
            fp = write(os.path.join(td, "final.md"), "# 规则\n| 字段 | 余额 |")
            AR.compare(ip, fp, td)
            with open(os.path.join(td, "adoption-units.json"), encoding="utf-8") as f:
                result = json.load(f)
            self.assertEqual(result["excluded_non_content_count"], 2)
            self.assertEqual(result["unit_count"], 2)
            self.assertEqual(result["schema"], AR.UNITS_SCHEMA)

    def test_annotation_only_units_excluded_but_annotated_sentence_kept(self):
        """整行/整段只有 [from:…] 溯源标注的单元不是业务内容,不进分母;
        标注前面的正文句仍要计入,否则会把真内容一起漏掉。"""
        initial = ("[from:慧记会议2026-09-23][from:代码取证 GE-1]\n"
                   "接口出参新增人群包字段。[from:代码取证 GE-4]\n"
                   "[待确认]")
        units = self._run_pair(initial, initial)
        self.assertEqual([u["snippet"] for u in units], ["接口出参新增人群包字段。"])

    def test_annotation_prefix_before_prose_still_counted(self):
        """标注贴在正文句前面时,这条仍是业务内容,不许整条丢掉。"""
        units = self._run_pair("[from:代码取证 GE-1]未配置按空值下发。",
                               "未配置按空值下发。")
        self.assertEqual(len(units), 1)
        self.assertIn("未配置按空值下发", units[0]["snippet"])

    def test_markdown_link_line_is_still_content(self):
        """[文字](链接) 不是纯标注,别被方括号规则误杀。"""
        units = self._run_pair("[接口文档](http://x/y)", "[接口文档](http://x/y)")
        self.assertEqual(len(units), 1)

    def test_only_format_has_no_content_denominator(self):
        with tempfile.TemporaryDirectory() as td:
            ip = write(os.path.join(td, "initial.md"), "---\n|---|:---:|\n***\n___\n```\n```")
            fp = write(os.path.join(td, "final.md"), "---")
            code, _, err = run_cli(["--initial", ip, "--final", fp, "--out-dir", td])
            self.assertEqual(code, 2)
            self.assertIn("0 个内容单元", err)

    def test_bad_initial_path_exit2(self):
        code, so, se = run_cli(["--initial", "/tmp/不存在的初版v1.md",
                                "--final", "/etc/hosts", "--out-dir", "/tmp/x"])
        self.assertEqual(code, 2)
        self.assertIn("不存在", se)
        self.assertIn("绝不静默出 0", se)

    def test_zero_units_exit2(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        ip = write(os.path.join(td.name, "v1.md"), "\n\n   \n")  # 只有空白
        fp = write(os.path.join(td.name, "final.md"), "内容")
        code, so, se = run_cli(["--initial", ip, "--final", fp,
                                "--out-dir", os.path.join(td.name, "o")])
        self.assertEqual(code, 2)
        self.assertIn("0 个内容单元", se)
        self.assertIn("除零", se)



    def test_gbk_file_rejected_with_message(self):
        """非 UTF-8 文件 exit 2 报'不是 UTF-8',不许甩 Traceback 栈。"""
        with tempfile.TemporaryDirectory() as td:
            import json as _json
            gbk_path = os.path.join(td, "gbk.md")
            with open(gbk_path, "wb") as f:
                f.write("正文内容测试".encode("gbk"))
            fin = os.path.join(td, "fin.md")
            with open(fin, "w", encoding="utf-8") as f:
                f.write("正文内容测试")
            r = subprocess.run([sys.executable, SCRIPT, "--initial", gbk_path,
                                "--final", fin, "--out-dir", td],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("不是 UTF-8", r.stderr + r.stdout)

    def test_deep_nested_json_exit2_not_traceback(self):
        """深嵌套 JSON(标准库递归上限)必须 exit 2 说人话,不许 RecursionError 栈(红队 c 项)。"""
        with tempfile.TemporaryDirectory() as td:
            deep_path = os.path.join(td, "deep.json")
            with open(deep_path, "w", encoding="utf-8") as f:
                f.write("[" * 20000 + "]" * 20000)
            good_units = os.path.join(td, "u.json")
            with open(good_units, "w", encoding="utf-8") as f:
                json.dump({"units": [{"id": "U1", "snippet": "A",
                                      "verbatim": True}]}, f)
            r = subprocess.run([sys.executable, SCRIPT, "--aggregate",
                                deep_path, good_units],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("嵌套过深", r.stderr + r.stdout)
            self.assertNotIn("Traceback", r.stderr)

    def test_bad_out_dir_exit2_not_traceback(self):
        """输出目录写不进去必须 exit 2 说人话,不许 OSError 栈(红队 d 项)。"""
        with tempfile.TemporaryDirectory() as td:
            fin = os.path.join(td, "fin.md")
            with open(fin, "w", encoding="utf-8") as f:
                f.write("内容")
            r = subprocess.run([sys.executable, SCRIPT, "--initial", fin,
                                "--final", fin,
                                "--out-dir", "/nonexistent_dir_xyz"],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("写不进去", r.stderr + r.stdout)
            self.assertNotIn("Traceback", r.stderr)
            self.assertNotIn("Traceback", r.stderr)

    # ---- 红队 2026-10-24:口径偏差三条 ----

    def test_bracketed_real_requirement_counts_in_denominator(self):
        """[必须支持导出PDF…] 是需求不是标注:只按括号形状剔会偷分母、把采纳率抬高。
        只有溯源前缀和单个标记词才剔。"""
        self.assertFalse(AR.is_non_content("[必须支持导出 PDF，否则商家没法对账]"))
        self.assertFalse(AR.is_non_content("[支持导出]"))
        self.assertTrue(AR.is_non_content("[from:代码取证 GE-4]"))
        self.assertTrue(AR.is_non_content("【来源：慧记】"))
        self.assertTrue(AR.is_non_content("[待确认]"))

    def test_short_units_need_whole_line_match_not_substring(self):
        """"P0"/"是" 这类短单元必然是某行的子串,子串命中等于白送采纳率;
        标题改层级(归一后 ##背景 ⊂ ###背景)同理。短单元只认整行相等。"""
        units = self._run_pair("P0\n是\n## 背景",
                               "本次只做 P0 的版本,是否导出看后续。\n### 背景")
        self.assertEqual([u["verbatim"] for u in units], [False, False, False],
                         "短单元被子串蒙混: %r" % units)

    def test_short_unit_exact_line_still_verbatim(self):
        """短单元整行相等时仍算逐字——不是一刀切判否。"""
        units = self._run_pair("P0", "P0")
        self.assertTrue(units[0]["verbatim"])

    def test_gfm_short_alignment_row_is_non_content(self):
        """GFM 合法的 |-|-| 对齐行也是排版,不进分母。"""
        self.assertTrue(AR.is_non_content("|-|-|"))


class TestComparisonScale(unittest.TestCase):
    """体量提示不是采纳率上限,也不自动判定跨层或返工。"""

    def _scale(self, initial, final):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        ip = write(os.path.join(td.name, "v1.md"), initial)
        fp = write(os.path.join(td.name, "final.md"), final)
        out = os.path.join(td.name, "out")
        code, so, se = run_cli(["--initial", ip, "--final", fp, "--out-dir", out])
        self.assertEqual(code, 0, se)
        data = json.loads(Path(os.path.join(out, "adoption-units.json")).read_text(encoding="utf-8"))
        return data["comparison_scale"], so

    def test_large_contraction_flagged(self):
        initial = "\n".join("规则%d:口径第%d条,按配置执行。" % (i, i) for i in range(1, 21))
        scale, so = self._scale(initial, "规则1:口径第1条,按配置执行。")
        self.assertEqual(scale["initial_units"], 20)
        self.assertEqual(scale["final_units"], 1)
        self.assertAlmostEqual(scale["unit_count_ratio"], 0.05)
        self.assertTrue(scale["large_contraction"])
        self.assertIn("体量比", so)
        self.assertIn("复核版本用途", so)

    def test_similar_scale_not_flagged(self):
        initial = "\n".join("规则%d:口径第%d条,按配置执行。" % (i, i) for i in range(1, 11))
        final = "\n".join("规则%d:口径第%d条,按配置执行。" % (i, i) for i in range(1, 10))
        scale, so = self._scale(initial, final)
        self.assertEqual((scale["initial_units"], scale["final_units"]), (10, 9))
        self.assertFalse(scale["large_contraction"])
        self.assertNotIn("体量比", so)

    def test_scale_not_capped_when_final_bigger(self):
        """终版是初版五倍时,体量比是500%,不能按采纳率截成100%。"""
        initial = "规则1:口径第1条。"
        final = "\n".join("规则%d:口径第%d条。" % (i, i) for i in range(1, 6))
        scale, _ = self._scale(initial, final)
        self.assertEqual(scale["unit_count_ratio"], 5.0)
        self.assertFalse(scale["large_contraction"])

    def test_scale_reaches_summary_and_md(self):
        """体量提示一路带到summary和md,且不冒充采纳率上限。"""
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        initial = "\n".join("规则%d:口径第%d条,按配置执行。" % (i, i) for i in range(1, 21))
        ip = write(os.path.join(td.name, "v1.md"), initial)
        fp = write(os.path.join(td.name, "final.md"), "规则1:口径第1条,按配置执行。")
        out = os.path.join(td.name, "out")
        self.assertEqual(run_cli(["--initial", ip, "--final", fp, "--out-dir", out])[0], 0)
        up = os.path.join(out, "adoption-units.json")
        units = json.loads(Path(up).read_text(encoding="utf-8"))["units"]
        jp = os.path.join(out, "adoption-judgements.json")
        with open(jp, "w", encoding="utf-8") as f:
            json.dump({"units_sha256": hashlib.sha256(Path(up).read_bytes()).hexdigest(), "judgements": [
                {"id": u["id"], "semantic": "dropped", "note": "交付版没要这条"}
                for u in units if not u["verbatim"]]}, f, ensure_ascii=False)
        self.assertEqual(run_cli(["--aggregate", up, jp])[0], 0)
        s = json.loads(Path(os.path.join(out, "adoption-summary.json")).read_text(encoding="utf-8"))
        self.assertTrue(s["comparison_scale"]["large_contraction"])
        self.assertAlmostEqual(s["comparison_scale"]["unit_count_ratio"], 0.05)
        md = Path(os.path.join(out, "adoption-summary.md")).read_text(encoding="utf-8")
        self.assertIn("单元体量比", md)
        self.assertIn("5.0%", md)

    def test_bound_units_without_scale_do_not_invent_scale(self):
        """体量字段可缺,当前来源绑定不可缺。"""
        with tempfile.TemporaryDirectory() as td:
            ip = write(os.path.join(td, "v1.md"), "A")
            fp = write(os.path.join(td, "final.md"), "A")
            up = AR.compare(ip, fp, td)
            data = json.loads(Path(up).read_text())
            data.pop("comparison_scale")
            Path(up).write_text(json.dumps(data))
            jp = write(os.path.join(td, "adoption-judgements.json"), '{"judgements": []}')
            code, so, se = run_cli(["--aggregate", up, jp])
            self.assertEqual(code, 0, se)
            result = json.loads(Path(td, "adoption-summary.json").read_text())
            self.assertIsNone(result["comparison_scale"])
            self.assertNotIn("两率天花板", Path(td, "adoption-summary.md").read_text())


    def test_one_final_table_unit_can_keep_all_initial_units(self):
        """三个初版单元合进一个终版表行,逐字采纳仍能100%,体量比仅33.3%。"""
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        initial = "规则甲要求订单支持立即取消\n规则乙要求订单支持修改地址\n规则丙要求订单支持延迟发货"
        final = "| 综合要求 | " + "；".join(initial.splitlines()) + " |"
        ip = write(os.path.join(td.name, "v1.md"), initial)
        fp = write(os.path.join(td.name, "final.md"), final)
        up = AR.compare(ip, fp, td.name)
        with open(up, encoding="utf-8") as f:
            u = json.load(f)
        self.assertEqual(sum(x["verbatim"] for x in u["units"]), 3)
        self.assertAlmostEqual(u["comparison_scale"]["unit_count_ratio"], 1 / 3)
        self.assertNotIn("max_possible_rate", u["comparison_scale"])
        jp = write(os.path.join(td.name, "judgements.json"), '{"judgements": []}')
        s = AR.aggregate(up, jp)
        self.assertEqual(s["文本采纳率"], 1.0)
        self.assertEqual(s["语义采纳率"], 1.0)
        self.assertTrue(all(len(line.encode("utf-8")) <= 200 for line in AR.render_md(s).splitlines()))

class TestAggregate(unittest.TestCase):
    def _make(self, units, judgements=None, rule_version=AR.RULE_VERSION,
              declared_count=None):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        up = os.path.join(td.name, "adoption-units.json")
        head = {"schema": "prd-process-analyzer/adoption-units/v2",
                "initial": "v1.md", "final": "final.md",
                "unit_count": declared_count if declared_count is not None else len(units),
                "units": units}
        ip = Path(td.name, "v1.md")
        fp = Path(td.name, "final.md")
        ip.write_text("\n".join(u["snippet"] for u in units), encoding="utf-8")
        fp.write_text("\n".join(u["snippet"] for u in units if u["verbatim"]), encoding="utf-8")
        expected = {u["id"]: u for u in AR.comparison_records(
            [u for u in AR.split_units(ip.read_text()) if not AR.is_non_content(u)], fp.read_text())}
        for unit in units:
            if unit["id"] in expected:
                unit["final_location"] = expected[unit["id"]]["final_location"]
        head["source_binding"] = AR.source_binding(ip, fp, ip.read_bytes(), fp.read_bytes(), up)
        if rule_version is not None:
            head["rule_version"] = rule_version
        with open(up, "w", encoding="utf-8") as f:
            json.dump(head, f, ensure_ascii=False)
        jp = os.path.join(td.name, "adoption-judgements.json")
        with open(jp, "w", encoding="utf-8") as f:
            json.dump({"units_sha256": hashlib.sha256(Path(up).read_bytes()).hexdigest(),
                       "judgements": judgements or []}, f, ensure_ascii=False)
        return td.name, up, jp

    def test_unit_count_mismatch_exit2(self):
        """头部 unit_count=308、实际 2 条:分母从头读、分子从明细数就能凭空造一个率。"""
        units = [{"id": "U001", "snippet": "A", "verbatim": True, "final_location": "L1"},
                 {"id": "U002", "snippet": "B", "verbatim": True, "final_location": "L2"}]
        _, up, jp = self._make(units, declared_count=308)
        code, so, se = run_cli(["--aggregate", up, jp])
        self.assertEqual(code, 2)
        self.assertIn("自相矛盾", se)
        self.assertIn("308", se)

    def test_stale_rule_version_warns_but_passes(self):
        """口径指纹不是当前版本:仍出数(账本身自洽),但必须在 stderr 明说不可横向比。"""
        units = [{"id": "U001", "snippet": "A", "verbatim": True, "final_location": "L1"}]
        _, up, jp = self._make(units, rule_version="units-2026-09-01")
        code, so, se = run_cli(["--aggregate", up, jp])
        self.assertEqual(code, 0, se)
        self.assertIn("口径指纹不是当前版本", se)
        self.assertIn("不能", se)

    def test_missing_judgement_exit2(self):
        units = [
            {"id": "U001", "snippet": "A", "verbatim": True, "final_location": "L1"},
            {"id": "U002", "snippet": "B", "verbatim": False, "final_location": None},
            {"id": "U003", "snippet": "C", "verbatim": False, "final_location": None},
        ]
        _, up, jp = self._make(units, judgements=[
            {"id": "U002", "semantic": "kept", "note": "改写在终版第2节"}])
        code, so, se = run_cli(["--aggregate", up, jp])
        self.assertEqual(code, 2)
        self.assertIn("缺语义判定", se)
        self.assertIn("U003", se)

    def test_aggregate_math(self):
        # 5 单元:2 逐字 + 1 语义保留 + 1 改写 + 1 删掉
        # 文本采纳率 2/5,语义采纳率 3/5
        units = [
            {"id": "U001", "snippet": "A", "verbatim": True, "final_location": "L1"},
            {"id": "U002", "snippet": "B", "verbatim": True, "final_location": "L2"},
            {"id": "U003", "snippet": "C", "verbatim": False, "final_location": None},
            {"id": "U004", "snippet": "D", "verbatim": False, "final_location": None},
            {"id": "U005", "snippet": "E", "verbatim": False, "final_location": None},
        ]
        judgements = [
            {"id": "U003", "semantic": "kept", "note": "意思在终版第3节"},
            {"id": "U004", "semantic": "changed", "note": "方向变了",
             "difference": "初版按余额筛选,终版改为按开通状态筛选"},
            {"id": "U005", "semantic": "dropped", "note": "终版删掉"},
        ]
        tdir, up, jp = self._make(units, judgements)
        code, so, se = run_cli(["--aggregate", up, jp,
                                "--out-json", os.path.join(tdir, "s.json"),
                                "--out-md", os.path.join(tdir, "s.md")])
        self.assertEqual(code, 0, se)
        s = json.load(open(os.path.join(tdir, "s.json"), encoding="utf-8"))
        self.assertEqual(s["总单元"], 5)
        self.assertEqual(s["逐字保留"], 2)
        self.assertEqual(s["语义保留"], 1)
        self.assertEqual(s["改写"], 1)
        self.assertEqual(s["删掉"], 1)
        self.assertAlmostEqual(s["文本采纳率"], 0.4)
        self.assertAlmostEqual(s["语义采纳率"], 0.6)
        self.assertEqual(s["schema"], "prd-process-analyzer/adoption-summary/v2")
        self.assertEqual(s["units"][3]["difference"],
                         "初版按余额筛选,终版改为按开通状态筛选")
        md = open(os.path.join(tdir, "s.md"), encoding="utf-8").read()
        self.assertIn("文本采纳率", md)
        self.assertIn("语义采纳率", md)
        self.assertIn("实质变化", md)

    def test_changed_requires_substantive_difference(self):
        units = [{"id": "U001", "snippet": "余额大于零", "verbatim": False}]
        _, up, jp = self._make(units, judgements=[
            {"id": "U001", "semantic": "changed", "note": "终版改写承接了这条规则"}])
        code, _, err = run_cli(["--aggregate", up, jp])
        self.assertEqual(code, 2)
        self.assertIn("U001", err)
        self.assertIn("difference", err)

    def test_old_units_cannot_be_silently_reused(self):
        units = [{"id": "U001", "snippet": "正文", "verbatim": True}]
        _, up, jp = self._make(units)
        with open(up, encoding="utf-8") as f:
            old = json.load(f)
        old.pop("schema")
        with open(up, "w", encoding="utf-8") as f:
            json.dump(old, f)
        code, _, err = run_cli(["--aggregate", up, jp])
        self.assertEqual(code, 2)
        self.assertIn("旧口径", err)
        self.assertIn("--initial", err)

    def test_verbatim_needs_no_judgement(self):
        # 逐字单元不给判定也过(判定只对非逐字必需)
        units = [{"id": "U001", "snippet": "A", "verbatim": True, "final_location": "L1"}]
        _, up, jp = self._make(units, judgements=[])
        code, so, se = run_cli(["--aggregate", up, jp])
        self.assertEqual(code, 0, se)

    def test_bad_semantic_rejected(self):
        units = [{"id": "U001", "snippet": "A", "verbatim": False, "final_location": None}]
        _, up, jp = self._make(units, judgements=[
            {"id": "U001", "semantic": "半保留", "note": "x"}])
        code, so, se = run_cli(["--aggregate", up, jp])
        self.assertEqual(code, 2)
        self.assertIn("semantic 非法", se)

    def test_empty_note_rejected(self):
        units = [{"id": "U001", "snippet": "A", "verbatim": False, "final_location": None}]
        _, up, jp = self._make(units, judgements=[
            {"id": "U001", "semantic": "kept", "note": "  "}])
        code, so, se = run_cli(["--aggregate", up, jp])
        self.assertEqual(code, 2)
        self.assertIn("note", se)

    def test_unknown_judgement_id_rejected(self):
        # judgements 里有 units 没有的 id(打错字) → 点名拒,不静默吞
        units = [{"id": "U001", "snippet": "A", "verbatim": False, "final_location": None}]
        _, up, jp = self._make(units, judgements=[
            {"id": "U001", "semantic": "kept", "note": "x"},
            {"id": "U999", "semantic": "dropped", "note": "打错字"}])
        code, so, se = run_cli(["--aggregate", up, jp])
        self.assertEqual(code, 2)
        self.assertIn("U999", se)
        self.assertIn("不存在", se)

    def test_units_top_level_not_dict_rejected(self):
        """红队 2026-10-22 坐实:units 顶层 null/数字/裸列表原样 AttributeError 栈。
        aggregate 输入闸必须 exit 2 说人话(adoption-units.json 可能被手改/异版产出)。"""
        for bad in (None, 42, ["U001"], "text"):
            with tempfile.TemporaryDirectory() as td:
                up = os.path.join(td, "adoption-units.json")
                with open(up, "w", encoding="utf-8") as f:
                    json.dump(bad, f)
                jp = os.path.join(td, "adoption-judgements.json")
                with open(jp, "w", encoding="utf-8") as f:
                    json.dump({"judgements": []}, f)
                code, so, se = run_cli(["--aggregate", up, jp])
                self.assertEqual(code, 2, "顶层 %r 必须 exit 2" % (bad,))
                self.assertIn("顶层必须是对象", se)
                self.assertNotIn("Traceback", se)

    def test_units_entry_shape_rejected(self):
        """红队坐实:条目非对象/缺 id/缺 verbatim/缺 snippet/id 重复,原样 KeyError/TypeError 栈。"""
        bad_units = [
            ["U001"],                                   # 条目是字符串
            [{}],                                       # 缺 id
            [{"id": "U001"}],                           # 缺 verbatim
            [{"id": "U001", "verbatim": True}],         # 缺 snippet
            [{"id": "U001", "verbatim": True, "snippet": 123}],   # snippet 非字符串
            [{"id": "U001", "verbatim": True, "snippet": None}],  # snippet null
            [{"id": "U001", "verbatim": True, "snippet": "  "}],  # snippet 纯空白
            [{"id": "U001", "verbatim": "false", "snippet": "A"},
             {"id": "U001", "verbatim": True, "snippet": "B"}],  # id 重复
            [{"id": 123, "verbatim": True, "snippet": "A"}],      # id 非字符串
        ]
        for units in bad_units:
            with tempfile.TemporaryDirectory() as td:
                up = os.path.join(td, "adoption-units.json")
                with open(up, "w", encoding="utf-8") as f:
                    json.dump({"units": units}, f)
                jp = os.path.join(td, "adoption-judgements.json")
                with open(jp, "w", encoding="utf-8") as f:
                    json.dump({"judgements": []}, f)
                code, so, se = run_cli(["--aggregate", up, jp])
                self.assertEqual(code, 2, "units=%r 必须 exit 2" % (units,))
                self.assertNotIn("Traceback", se)
                self.assertIn("adoption-units.json", se)

    def test_judgements_top_level_variants_rejected(self):
        """红队坐实:judgements 顶层 null/数字/字符串(裸列表已有钉子)原样 AttributeError 栈。"""
        good_units = [{"id": "U001", "snippet": "A", "verbatim": True,
                       "final_location": None}]
        for bad in (None, 42, "text"):
            with tempfile.TemporaryDirectory() as td:
                up = os.path.join(td, "adoption-units.json")
                with open(up, "w", encoding="utf-8") as f:
                    json.dump({"units": good_units}, f)
                jp = os.path.join(td, "adoption-judgements.json")
                with open(jp, "w", encoding="utf-8") as f:
                    json.dump(bad, f)
                code, so, se = run_cli(["--aggregate", up, jp])
                self.assertEqual(code, 2, "judgements 顶层 %r 必须 exit 2" % (bad,))
                self.assertIn("顶层必须是对象", se)
                self.assertNotIn("Traceback", se)

    def test_judgements_note_must_be_string(self):
        """红队二次攻击坐实:note=123/null 被 str() 强转洗白("123"/"None")入账。必须 exit 2。"""
        units = [{"id": "U001", "snippet": "A", "verbatim": False, "final_location": None}]
        for bad_note in (123, None, "  "):
            _, up, jp = self._make(units, judgements=[
                {"id": "U001", "semantic": "kept", "note": bad_note}])
            code, so, se = run_cli(["--aggregate", up, jp])
            self.assertEqual(code, 2, "note=%r 必须 exit 2" % (bad_note,))
            self.assertIn("note", se)
            self.assertNotIn("Traceback", se)

    def test_judgements_entry_id_must_be_string(self):
        """红队坐实:id 是 int 时 174 行守卫放行、189 行 join 崩 TypeError——死在报错路上。"""
        units = [{"id": "U001", "snippet": "A", "verbatim": False, "final_location": None}]
        _, up, jp = self._make(units, judgements=[
            {"id": 123, "semantic": "kept", "note": "n"}])
        code, so, se = run_cli(["--aggregate", up, jp])
        self.assertEqual(code, 2)
        self.assertIn("id", se)
        self.assertNotIn("Traceback", se)



    def test_aggregate_rejects_bare_list_judgements(self):
        """裸列表(没包 {"judgements": [...]})必须 exit 2 指路,不是 AttributeError 栈。"""
        with tempfile.TemporaryDirectory() as td:
            units_path = os.path.join(td, "units.json")
            judge_path = os.path.join(td, "judge.json")
            with open(units_path, "w", encoding="utf-8") as f:
                json.dump({"initial": "a", "final": "b", "unit_count": 2,
                           "units": [{"id": "U1", "snippet": "x", "verbatim": False},
                                     {"id": "U2", "snippet": "y", "verbatim": True}]}, f, ensure_ascii=False)
            with open(judge_path, "w", encoding="utf-8") as f:
                json.dump([{"id": "U1", "semantic": "kept", "note": "n"}], f, ensure_ascii=False)
            r = subprocess.run([sys.executable, SCRIPT, "--aggregate", units_path, judge_path],
                               capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("裸列表", r.stderr + r.stdout)
            self.assertNotIn("Traceback", r.stderr)  # 不许甩栈


class TestNormalize(unittest.TestCase):
    def test_normalize_strips_space_and_fullwidth(self):
        self.assertEqual(AR.normalize("余额＞0,可用。"), AR.normalize("余额>0 ，可用。"))
        self.assertNotEqual(AR.normalize("余额>0"), AR.normalize("余额>1"))

    def test_render_clips_long_notes(self):
        # 模型层写了超长 note → 逐单元表行仍 ≤200 字节(模板铁律),数据不动只截呈现
        s = {"文本采纳率": 0.5, "语义采纳率": 0.5, "总单元": 1, "逐字保留": 0,
             "语义保留": 1, "改写": 0, "删掉": 0,
             "units": [{"id": "U001", "status": "语义保留",
                        "final_location": None, "note": "长" * 200}]}
        md = AR.render_md(s)
        over = [l for l in md.splitlines() if len(l.encode("utf-8")) > 200]
        self.assertEqual(over, [], "render 后不许有超200字节行: %r" % over[:1])

    def test_render_row_bytes_with_all_columns_full(self):
        """位置、说明、实质差异三列同时写满也不许超 200 字节:_clip 必须按字节算。
        按字符算时实测 323 字节(红队 2026-10-24),中文 1 字 3 字节,50 字就是 150。"""
        s = {"文本采纳率": 0.5, "语义采纳率": 0.5, "总单元": 2, "逐字保留": 1,
             "语义保留": 0, "改写": 1, "删掉": 0, "excluded_non_content_count": 0,
             "rule_version": AR.RULE_VERSION,
             "units": [{"id": "U001", "snippet": "x", "status": "改写",
                        "final_location": "终" * 60, "note": "说" * 60,
                        "difference": "差" * 60}]}
        over = [l for l in AR.render_md(s).splitlines()
                if len(l.encode("utf-8")) > 200]
        self.assertEqual(over, [], "超200字节行: %r" % over[:1])

    def test_render_escapes_pipes_so_table_survives(self):
        """模型层 note 引用底稿表行(含裸 |)时,逐单元表列数不许被撑破。"""
        s = {"文本采纳率": 0.0, "语义采纳率": 0.0, "总单元": 1, "逐字保留": 0,
             "语义保留": 0, "改写": 0, "删掉": 1,
             "units": [{"id": "U001", "status": "删掉",
                        "final_location": None,
                        "note": "初版表行 | 字段 | 说明 | 未进终版"}]}
        md = AR.render_md(s)
        row = [l for l in md.splitlines() if l.startswith("| U001 ")][0]
        self.assertEqual(row.count("|") - row.count("\\|"), 5)  # 4 列 = 5 根真竖线

    def test_rule_version_travels_from_units_to_summary_and_md(self):
        """口径指纹必须从 units 落到 summary 再落到报告:换口径的数字不可横向比,
        没有这个指纹,两份不同口径的率并排放会被误读成质量变化。"""
        with tempfile.TemporaryDirectory() as td:
            ip = write(os.path.join(td, "v1.md"), "规则甲生效。规则乙废弃。")
            fp = write(os.path.join(td, "final.md"), "规则甲生效。")
            AR.compare(ip, fp, td)
            up = os.path.join(td, "adoption-units.json")
            with open(up, encoding="utf-8") as f:
                units = json.load(f)
            self.assertEqual(units["rule_version"], AR.RULE_VERSION)
            jp = write(os.path.join(td, "adoption-judgements.json"), json.dumps(
                {"units_sha256": hashlib.sha256(Path(up).read_bytes()).hexdigest(),
                 "judgements": [{"id": "U002", "semantic": "dropped", "note": "终版删掉"}]},
                ensure_ascii=False))
            s = AR.aggregate(up, jp)
            self.assertEqual(s["rule_version"], AR.RULE_VERSION)
            md = AR.render_md(s)
            self.assertIn(AR.RULE_VERSION, md)
            self.assertIn("同口径", md)
            self.assertIn("含模型逐单元判定", md)

    def test_old_units_without_rule_version_are_marked_not_recorded(self):
        s = {"文本采纳率": 0.0, "语义采纳率": 0.0, "总单元": 1, "逐字保留": 0,
             "语义保留": 0, "改写": 0, "删掉": 1, "units": []}
        self.assertIn("未记录", AR.render_md(s))

    def test_compare_snippet_clipped(self):
        # 对比模式:超长单元 snippet 截到 ≤66 字符,units json 不超载
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        ip = write(os.path.join(td.name, "v1.md"), "这是一条特别长" * 30 + "。")
        fp = write(os.path.join(td.name, "final.md"), "别的")
        out = os.path.join(td.name, "o")
        code, so, se = run_cli(["--initial", ip, "--final", fp, "--out-dir", out])
        self.assertEqual(code, 0, se)
        units = json.load(open(os.path.join(out, "adoption-units.json"), encoding="utf-8"))
        self.assertLessEqual(len(units["units"][0]["snippet"]), 66)


    def test_comment_block_is_one_unit(self):
        """多行 <!-- --> 注释块必须合成一个单元,不按标点切碎;全角！？也切句。"""
        text = "# 标题\n<!-- @reasoning\n决定! 用 A 方案!因为唯一。\n-->\n正文一。正文二！\n<!-- 单行注释 ok -->\n"
        units = AR.split_units(text)
        self.assertEqual(len(units), 5)  # 标题+注释块+2句+单行注释
        self.assertTrue(units[1].startswith("<!--"))
        self.assertIn("-->", units[1])          # 多行注释闭合在同一个单元里
        self.assertEqual(units[2], "正文一。")
        self.assertEqual(units[3], "正文二！")
        self.assertTrue(units[4].startswith("<!--"))
        # 不许出现 <! 或 --> 碎片单元
        for u in units:
            self.assertNotEqual(u, "<!")
            self.assertNotEqual(u, "-->")

if __name__ == "__main__":
    unittest.main()
