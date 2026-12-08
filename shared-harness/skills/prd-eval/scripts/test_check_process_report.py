#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_process_report.py 单测:合格放过、旧骨架/旧口径/旧两率/搬错数字一律 exit 2。

真阳性校准(项目教训:检查器自己要先被真样本校准过,否则 0 命中说明不了问题):
test_real_stale_layout_is_rejected 用的就是改版前的「数字概览」骨架。
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "check_process_report.py")

TIME_ROW = "| 耗时 | 活跃 2.3 小时(日历跨度 90.9 小时) | 间隔≤30分连块累加,是下限 |"

GOOD_SECTION = """## 一、提效事实：先看过程数据

| 指标 | 数值 | 怎么读 / 取数边界 |
|---|---|---|
""" + TIME_ROW + """
| token 消耗 | 输入 120 万 / 输出 6 万 | 含缓存;子助手内部不回传 |
| 对话次数 | 6 | 总=纠错+澄清+其他 |
| 纠错次数 | 3 | 纠偏桶 |
| 澄清次数 | 0 | 澄清桶 |
| 其他对话次数 | 3 | 其他桶 |
| 文本终版/初版采纳率 | **4.6%** | 初版内容单元作分母 |
| 语义采纳率 | **13.7%** | 同一分母 |

## 最初需求哪些说清了、哪些没有

说清了需求场景。
"""

HEAD = "# PRD-2026-999 过程报告\n\n## 一句话总结\n\n一句话。\n\n"


def make_report(dirpath, section=GOOD_SECTION):
    os.makedirs(dirpath, exist_ok=True)
    path = os.path.join(dirpath, "process-report.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEAD + section)
    return path


def make_summary(dirpath, schema="prd-process-analyzer/adoption-summary/v2",
                 text=0.0457, semantic=0.1371, rule_version="units-2026-10-24",
                 total=394, verbatim=18, semantic_kept=36,
                 cross_layer=None, with_scale=False):
    d = os.path.join(dirpath, "03-analyze")
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, "adoption-summary.json")
    body = {"schema": schema, "文本采纳率": text, "语义采纳率": semantic,
            "总单元": total, "逐字保留": verbatim, "语义保留": semantic_kept}
    if cross_layer is not None or with_scale:
        body["comparison_scale"] = (
            {"initial_units": 308, "final_units": 23, "initial_bytes": 37857,
             "final_bytes": 1610, "unit_count_ratio": 0.0747,
             "large_contraction": True} if cross_layer else
            {"initial_units": 394, "final_units": 380, "initial_bytes": 40000,
             "final_bytes": 39000, "unit_count_ratio": 0.9645,
             "large_contraction": False})
    if rule_version is not None:
        body["rule_version"] = rule_version
    with open(path, "w", encoding="utf-8") as f:
        json.dump(body, f, ensure_ascii=False)
    return path


def run(target):
    r = subprocess.run([sys.executable, SCRIPT, target, '--layout-only'],
                       capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


class TestCheckProcessReport(unittest.TestCase):
    def test_good_report_passes(self):
        with tempfile.TemporaryDirectory() as td:
            proc = os.path.join(td, "process")
            make_report(proc)
            make_summary(proc)
            code, out, err = run(td)
            self.assertEqual(code, 0, err)
            self.assertIn("可复用", out)
            self.assertIn("4.6%", out)

    def test_process_dir_accepted_directly(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td)
            make_summary(td)
            code, out, err = run(td)
            self.assertEqual(code, 0, err)

    def test_real_stale_layout_is_rejected(self):
        """改版前的「数字概览」旧骨架——真阳性校准样本。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, "## 数字概览：先看怎么读\n\n| 指标 | 值 |\n|---|---|\n"
                            "| 对话总次数 | 6 |\n| 纠偏次数 | 3 |\n| 合理对话 | 3 |\n")
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("提效事实", err)
            self.assertIn("旧骨架", err)

    def test_missing_report_reports_path(self):
        with tempfile.TemporaryDirectory() as td:
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("process-report.md", err)
            self.assertIn("prd-process-analyzer", err)

    def test_stale_reasonable_dialogue_row_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace(
                "| 澄清次数 | 0 | 澄清桶 |",
                "| 合理对话 | 3 | 旧口径 |\n| 澄清次数 | 0 | 澄清桶 |"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("合理对话", err)

    def test_missing_one_of_eight_rows_rejected(self):
        """漏「对话次数」时不许被「其他对话次数」子串蒙混过关。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace(
                "| 对话次数 | 6 | 总=纠错+澄清+其他 |\n", ""))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("八项指标", err)

    def test_score_in_first_section_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace(
                "| 耗时 |", "| 净提效分 | 9 | 评分 |\n| 耗时 |"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("净提效分", err)
            self.assertIn("第二部分", err)

    def test_v1_summary_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td)
            make_summary(td, schema="prd-process-analyzer/adoption-summary/v1")
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("旧口径", err)
            self.assertIn("重跑", err)

    def test_rates_not_matching_summary_rejected(self):
        """报告搬了旧数字、summary 已是新账——必须拦。summary 自身自洽(0/500、142/500)。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td)
            make_summary(td, text=0.0, semantic=0.284,
                         total=500, verbatim=0, semantic_kept=142)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("对不上", err)
            self.assertIn("搬旧数字", err)

    def test_rates_with_number_but_no_summary_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("adoption-summary.json", err)

    def test_degraded_not_computable_passes_without_summary(self):
        """无独立初版:两率写不可算,不要求 summary 文件。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION
                        .replace("| **4.6%** |", "| 不可算 |")
                        .replace("| **13.7%** |", "| 不可算 |"))
            code, out, err = run(td)
            self.assertEqual(code, 0, err)
            self.assertIn("不可算", out)

    def test_two_decimal_rate_accepted(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace("**4.6%**", "**4.57%**"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 0, err)

    def test_calendar_span_only_time_row_rejected(self):
        """改版前写法「首末自然跨度/净工时无记录」——真阳性校准样本。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace(
                "| 耗时 | 活跃 2.3 小时(日历跨度 90.9 小时) | 间隔≤30分连块累加,是下限 |",
                "| 耗时 | 3 小时 10 分 | 首末消息自然跨度,净工时无记录 |"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("活跃时长", err)
            self.assertIn("active_hours", err)

    def test_time_row_unavailable_passes(self):
        """没有时间戳:耗时写不可得,放过。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace(
                "| 耗时 | 活跃 2.3 小时(日历跨度 90.9 小时) | 间隔≤30分连块累加,是下限 |",
                "| 耗时 | 不可得 | transcript 无时间戳字段 |"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 0, err)

    # ---- 红队 2026-10-24 坐实的 8 条绕过路径,逐条钉住 ----

    def test_active_word_in_note_column_does_not_count(self):
        """"活跃"写在备注列、主数仍是"约 4 天"——原来加两个字就能过闸。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace(
                TIME_ROW, "| 耗时 | **约 4 天** | 首末自然跨度 90.9 小时；活跃时长没记录 |"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("写在备注列不算", err)

    def test_decoy_time_row_does_not_shadow_real_row(self):
        """前面插一条「耗时口径说明」诱饵行,真跨度行在后面——必须逐行都查。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace(
                TIME_ROW,
                "| 耗时口径说明 | 见下 | 活跃时长=间隔≤30分 |\n| 耗时 | **约 4 天** | 自然跨度 |"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("耗时行主数", err)

    def test_true_rate_hidden_in_note_column_rejected(self):
        """主数写 92.0%、真值 0.0% 塞进备注列——原来集合求交会放过。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace(
                "| 文本终版/初版采纳率 | **4.6%** | 初版内容单元作分母 |",
                "| 文本终版/初版采纳率 | **92.0%** | 旧口径 4.6% 已作废 |"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("报告主数", err)

    def test_degraded_plus_sidecar_percent_row_rejected(self):
        """两率写不可算、另开一行「逐字留存比 99.2%」偷报采纳率。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION
                        .replace("| **4.6%** |", "| 不可算 |")
                        .replace("| **13.7%** |", "| 不可算 |")
                        .replace("## 最初需求",
                                 "| 其中初版内容逐字留存比 | **99.2%** | 308 留 306 |\n\n## 最初需求"))
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("旁路行", err)

    def test_stale_row_moved_to_later_section_rejected(self):
        """八行合规放第一节、整篇旧概览挪到第二节——旧口径行要扫全文。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION
                        + "\n## 附:旧版数字概览\n\n| 指标 | 值 |\n|---|---|\n| 合理对话 | 3 |\n")
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("挪到别的章节也算", err)

    def test_line_separator_cannot_truncate_section(self):
        """U+2028:Python 当换行、markdown 不当换行,用它伪造一个 ## 提前结束第一部分。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION
                        + " ## 伪标题\n\n| 合理对话 | 3 |\n")
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("合理对话", err)

    def test_hand_edited_summary_rejected(self):
        """手改 summary 的两个率(计数仍是 0/308)——闸原来会主动盖章"一致"。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION
                        .replace("**4.6%**", "**92.0%**")
                        .replace("**13.7%**", "**95.0%**"))
            make_summary(td, text=0.92, semantic=0.95,
                         total=308, verbatim=0, semantic_kept=0)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("自相矛盾", err)

    def test_missing_rule_version_rejected(self):
        """口径指纹没记:两率不知道能不能横向比,不许复用。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td)
            make_summary(td, rule_version=None)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("rule_version", err)

    def test_uppercase_token_label_accepted(self):
        """正当写法不许误杀:"Token 消耗"大写 T。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace("| token 消耗", "| Token 消耗"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 0, err)

    def test_spaced_and_fullwidth_percent_accepted(self):
        """正当写法不许误杀:"4.6 %"(带空格)与"13.7％"(全角)。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION
                        .replace("**4.6%**", "**4.6 %**")
                        .replace("**13.7%**", "**13.7％**"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 0, err)

    def test_active_hours_in_label_accepted(self):
        """正当写法不许误杀:标签列写「耗时(活跃时长)」、数值列只有数。"""
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace(
                TIME_ROW, "| 耗时(活跃时长) | 2.3 小时 | 日历跨度 90.9 小时 |"))
            make_summary(td)
            code, _, err = run(td)
            self.assertEqual(code, 0, err)

    def test_contraction_without_context_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td)
            make_summary(td, cross_layer=True)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("体量明显收缩", err)

    def test_contraction_with_context_passes_without_fake_ceiling(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace("初版内容单元作分母", "底稿到交付版跨层压缩;逐单元复核"))
            make_summary(td, cross_layer=True)
            code, _, err = run(td)
            self.assertEqual(code, 0, err)

    def test_contraction_context_only_in_rate_value_does_not_pass(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace("**4.6%**", "**4.6%**(体量收缩)"))
            make_summary(td, cross_layer=True)
            self.assertEqual(run(td)[0], 2)

    def test_old_false_ceiling_field_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td)
            path = make_summary(td, cross_layer=True)
            with open(path, encoding="utf-8") as f:
                s = json.load(f)
            s["comparison_scale"]["max_possible_rate"] = 0.0747
            with open(path, "w", encoding="utf-8") as f:
                json.dump(s, f)
            code, _, err = run(td)
            self.assertEqual(code, 2)
            self.assertIn("错误的采纳率上限", err)

    def test_high_retention_not_restricted_by_scale(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td, GOOD_SECTION.replace("**4.6%**", "**100.0%**")
                        .replace("**13.7%**", "**100.0%**")
                        .replace("初版内容单元作分母", "多个初版单元合并保留,体量明显收缩"))
            make_summary(td, text=1.0, semantic=1.0, total=308,
                         verbatim=308, semantic_kept=0, cross_layer=True)
            code, _, err = run(td)
            self.assertEqual(code, 0, err)

    def test_similar_scale_needs_no_contraction_text(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td)
            make_summary(td, cross_layer=False, with_scale=True)
            self.assertEqual(run(td)[0], 0)

    def test_old_summary_without_scale_passes(self):
        with tempfile.TemporaryDirectory() as td:
            make_report(td)
            make_summary(td)
            self.assertEqual(run(td)[0], 0)

    def test_bad_dir_reports_path(self):
        code, _, err = run("/tmp/这个目录不存在-prdeval")
        self.assertEqual(code, 2)
        self.assertIn("目录不存在", err)


if __name__ == "__main__":
    unittest.main()
