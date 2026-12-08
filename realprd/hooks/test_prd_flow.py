"""Exercise the supported CLI on an isolated project. Model transport uses a receipt fixture."""

import base64
import argparse
import contextlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

import prd_flow as flow


class LocalFlow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        template = self.root / flow.TEMPLATE
        template.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(flow.ROOT / flow.TEMPLATE, template)
        for skill in (flow.ROOT / ".agents/skills").glob("*"):
            shutil.copytree(skill, self.root / ".agents/skills" / skill.name)
        self.addCleanup(patch.stopall)
        patch.object(flow, "ROOT", self.root).start()
        patch.object(flow, "HOOKS", self.root / "no-extra-historical-checks").start()
        patch.object(flow, "KB", ["kb"]).start()
        patch.dict(
            os.environ,
            {
                "CODEX_THREAD_ID": "writer-session",
                "CLAUDECODE": "",
                "CODEX_HOME": str(self.root / "codex"),
            },
        ).start()
        self.case = "PRD-TEST"
        self.prd = self.root / "docs/prd" / self.case
        self.input = self.root / "input.md"
        self.input.write_text("同单重复退分最多一笔。")
        self.source = self.root / "kb/cancel.md"
        self.source.parent.mkdir()
        self.source.write_text("重复退分返回首笔结果。\n")
        self.command("start", str(self.input))
        (self.prd / "extract/v1.md").write_text("- R1：同单重复退分最多一笔。\n")
        self.draft = self.prd / "draft/v1.md"
        self.draft.parent.mkdir()

    def command(self, action, *args):
        with (
            patch.object(sys, "argv", ["flow", action, self.case, *args]),
            contextlib.redirect_stdout(io.StringIO()),
        ):
            flow.main()
            if action == "ground" and self.case == "PRD-TEST" and not self.draft.exists():
                self.draft.write_text("# 取消\n重复退分返回首笔结果。\n")

    def read(self):
        self.command("read", "R1", str(self.source))

    def response(self, prompt, host, cwd):
        self.assertNotEqual(Path(cwd), self.root)
        digest = re.search(r"审稿摘要 ([a-f0-9]{64})", prompt)[1]
        packet = json.loads(prompt.split("主流程提供原始输入、清单、证据摘录和待审正文。\n", 1)[1])
        row = packet["evidence"][-1]
        draft = next(v for k, v in packet["files"].items() if k.startswith("draft/"))
        report = dict(
            omitted_input=[],
            scope=[
                dict(
                    part=key,
                    ids=["R1"],
                    quote=next(l for l in text.splitlines() if l.strip() and not l.startswith("#")),
                    reason="本段解释退分边界，未增加外部动作",
                    status="grounded",
                )
                for key, (_, _, text) in flow.sections(draft).items()
            ],
            target=digest,
            decision="pass",
            coverage=[
                dict(
                    id="R1",
                    status="open" if row["kind"] == "ask" else "covered",
                    reason="退分次数有验收",
                    quote="重复退分返回首笔结果。",
                    input_quote="同单重复退分最多一笔。",
                    basis=[{"id": f"E{len(packet['evidence'])}", "quote": row["quote"]}],
                )
            ],
            reads=["draft/v1.md"],
        )
        if packet.get("blocking_questions"):
            report["decisions"] = [
                dict(
                    id=q["ask"],
                    answer=q["answer"],
                    status="decided",
                    decision_quote=packet["evidence"][int(q["answer"][1:]) - 1]["quote"],
                    draft_quote="重复退分返回首笔结果。",
                )
                for q in packet["blocking_questions"]
            ]
        return [
            {"type": "thread.started", "thread_id": "fresh-reviewer"},
            {"type": "turn.completed"},
            {"type": "item.completed", "item": {"type": "agent_message", "text": json.dumps(report)}},
        ]

    def review(self):
        self.command("ground")
        with patch.object(flow, "independent_review", side_effect=self.response):
            self.command("review", "--host", "codex")

    def test_checklist_markdown_variants_and_literal_examples(self):
        for a, b in (
            ("可批量导入记录。", "导入失败时保留原文件。"),
            ("编辑可预览草稿。", "撤稿后隐藏公开页面。"),
            ("可查看空闲时段。", "取消预约后释放时段。"),
        ):
            expected = {"R1": a, "R2": b}
            for body in (
                f"- R1：{a}\n* **R2**：{b}",
                f"1. [ ] R1: {a}\n2、[x] __R2：__ {b}",
                f"|编号|需求描述|\n|---|---|\n|R1|{a}|\n|R2|{b}|",
            ):
                text = body + "\n~~~md\n- R8：格式示例\n~~~\n> - R9：引述\n<!--\n- R6：备注\n-->"
                with self.subTest(body=body):
                    self.assertEqual(flow.checklist(text), (expected, {}))
        rows, _ = flow.checklist("- R1：保留草稿。\n\n  发布前再次确认。\n- R2：正文。")
        self.assertEqual(rows["R1"], "保留草稿。 发布前再次确认。")
        rows, _ = flow.checklist("| 编号 | 需求 | 例外 |\n|---|---|---|\n| R1 | 发布 | 已撤稿除外 |")
        self.assertIn("已撤稿除外", rows["R1"])

    def test_invalid_checklist_rows_cannot_disappear_into_valid_rows(self):
        for text, line in (
            ("- R1：\n- R2：有效正文", "L1"),
            ("- R1：已编号\n2. 缺少编号", "L2"),
            ("- R1：已编号\n+ R2 缺少分隔符", "L2"),
            ("- R1：已编号\n+ **R1**：重复", "L2"),
            ("- R1：已有\n|代码|功能|\n|---|---|\n|R2|正文|", "L4"),
            ("|编号|要求|\n|---|---|\n|R1| |", "L3"),
        ):
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, line):
                flow.checklist(text)

    def test_each_checklist_item_still_requires_its_own_lookup(self):
        (self.prd / "extract/v1.md").write_text(
            "- R1：同单重复退分最多一笔。\n1. **R2**：导入失败时保留原文件。"
        )
        self.read()
        with self.assertRaisesRegex(ValueError, "R2"):
            self.command("ground")
        self.command("read", "R2", str(self.source))
        self.command("ground")

    def test_source_units_skip_background_and_keep_stable_line_numbers(self):
        original = (
            "# 项目\n## 背景\n- R6：历史说明。\n## 本期需求\n### 操作\n"
            "- 可查看空闲时段。\n  只显示可预约资源。\n"
            "### 示例\n- 示例占位。\n### 发布\n1、撤稿后隐藏公开页面。\n"
            "## 范围外\n- R9：下期再做。"
        )
        units = flow.source_items(original)
        self.assertEqual(list(units), ["L6", "L11"])
        self.assertIn("只显示可预约资源", units["L6"]["text"])
        self.assertEqual(flow.source_items("这是一段原始业务描述。\n没有明确的编号或列表。"), {})
        units = flow.source_items("# 排期\n| 编号 | 描述 |\n|:---|:---|\n| R7 | 预约需确认 |")
        self.assertEqual(units["L4"]["source_id"], "R7")
        self.assertEqual(
            flow.source_items("R1：\nR2：有效"), {"L2": {"text": "有效", "source_id": "R2"}}
        )
        examples = "## 示例\n### 本期需求\n- R8：排版例子。\n## 功能需求\n- R1：真实需求。"
        self.assertEqual(list(flow.source_items(examples)), ["L5"])
        self.assertEqual(flow.checklist(examples)[0], {"R1": "真实需求。"})
        pure = flow.source_items("1. 可预览草稿。\n2. 失败后保留原文件。")
        self.assertEqual([row["text"] for row in pure.values()], ["可预览草稿。", "失败后保留原文件。"])
        self.assertEqual(list(flow.source_items("|需求|条件|\n|---|---|\n|导入|已登录|")), ["L3"])
        self.assertEqual(
            flow.source_items("# 原始需求\n## 背景\n- 归档案例\n## 本期需求\n- 可预览草稿。").keys(),
            {"L5"},
        )
        nested, _ = flow.checklist("- R1：操作\n    - R2：预览\n    - R3：撤回")
        self.assertEqual(list(nested), ["R1", "R2", "R3"])

    def test_original_omission_blocks_ground_and_native_write(self):
        original = "## 本期需求\n- R1：支持批量导入。\n- R2：保留原文件。"
        self.case = "PRD-STRUCTURED"
        self.prd = self.root / "docs/prd" / self.case
        self.input.write_text(original)
        self.command("start", str(self.input))
        extract = self.prd / "extract/v1.md"
        extract.write_text("- R1：支持批量导入。")
        self.read()
        with self.assertRaisesRegex(ValueError, "L3 保留原文件"):
            self.command("ground")
        self.assertFalse((self.prd / "process/writer-input.json").exists())
        body = dict(
            tool_name="Write",
            cwd=str(self.root),
            tool_input=dict(file_path=str(self.prd / "draft/v1.md")),
        )
        with (
            patch.object(sys, "stdin", io.StringIO(json.dumps(body))),
            self.assertRaisesRegex(ValueError, "L3"),
        ):
            flow.hook("pre")
        for refs, err in (("L2,L4", "L4"), ("L3", "L2")):
            extract.write_text(f"- R1：支持批量导入。〔来源 {refs}〕")
            with self.subTest(refs=refs), self.assertRaisesRegex(ValueError, err):
                self.command("ground")
        extract.write_text("- R1：支持批量导入。\n* **R2**：保留原文件。")
        self.command("read", "R2", str(self.source))
        self.command("ground")
        with patch.object(sys, "stdin", io.StringIO(json.dumps(body))):
            flow.hook("pre")

    def test_review_requires_distinct_original_items_when_merged(self):
        from prd_quality import check_source_items

        original = "## 需求清单\n- 草稿必须可预览。\n- 草稿撤回后关闭公开页。"
        req, refs = flow.checklist("- R1：管理发布前后可见范围。〔来源 L2,L3〕")
        units = flow.source_map(flow.source_items(original), req, refs)
        package = {"files": {"extract/original-input.md": original}, "source_items": units}
        draft = "可预览草稿。撤回后关闭公开页。"
        row = dict(id="R1", input_quote="必须可预览", quote="可预览草稿")
        report = dict(decision="pass", coverage=[row], omitted_input=[])
        with self.assertRaisesRegex(ValueError, "L3"):
            check_source_items(report, package, draft)
        witness = dict(
            source="L3", rid="R1", input_quote="撤回后关闭公开页", draft_quote="撤回后关闭公开页"
        )
        report["source_checks"] = [witness]
        check_source_items(report, package, draft)
        for field, false_value in (
            ("rid", "R2"),
            ("input_quote", "草稿"),
            ("draft_quote", "始终公开"),
            ("source", "L8"),
        ):
            report["source_checks"] = [dict(witness, **{field: false_value})]
            with self.subTest(field=field), self.assertRaises(ValueError):
                check_source_items(report, package, draft)

    def test_unissued_legacy_review_must_reconcile_intake_before_delivery(self):
        self.read()
        self.review()
        statefile = self.prd / "process/run.json"
        state = json.loads(statefile.read_text())
        state.pop("intake_schema")
        flow.save(statefile, state)
        with self.assertRaisesRegex(ValueError, "旧回执"):
            self.command("deliver")
        with self.assertRaisesRegex(ValueError, "ground"):
            self.command("review")
        (self.prd / "extract/v2.md").write_text(
            "- R1：同单重复退分最多一笔。\n* **R2**：提供失败原因。"
        )
        with self.assertRaisesRegex(ValueError, "R2"):
            self.command("ground")
        self.assertNotIn("intake_schema", json.loads(statefile.read_text()))
        self.command("read", "R2", str(self.source))
        self.command("ground")
        self.assertEqual(json.loads(statefile.read_text())["intake_schema"], flow.CURRENT_INTAKE)
        with self.assertRaisesRegex(ValueError, "尚未通过"):
            self.command("deliver")

    def test_explicit_search_cannot_borrow_another_requirements_decision(self):
        self.case = "PRD-DECISION"
        self.prd = self.root / "docs/prd" / self.case
        a, b = "预览草稿保留3天。", "归档材料保留30天。"
        original = f"## 本期需求\n- R1：{a}\n- R2：{b}"
        self.input.write_text(original)
        self.command("start", str(self.input))
        (self.prd / "extract/v1.md").write_text(original)
        self.command("search", "R1", "预览草稿", "--input-quote", b)
        self.command("search", "R2", "归档材料", "--input-quote", b)
        with self.assertRaisesRegex(ValueError, "R1.*属于其他需求"):
            self.command("ground")
        self.command("search", "R1", "预览草稿", "--input-quote", a)
        self.command("ground")

    def test_global_and_multi_line_quotes_keep_their_actual_scope(self):
        a, b = "可预览草稿。", "关闭公开页面。"
        full = "两处均由编辑确认。"
        original = f"共用说明：{full}\n\n## 本期需求\n- R1：{a}\n  草稿链接仅用于预览。\n- R2：{b}\n  公开页撤回后移除。\n"
        rows, refs = flow.checklist(f"- R1：{a}\n- R2：{b}")
        units = flow.source_map(flow.source_items(original, with_ranges=True), rows, refs)
        for rid in rows:
            self.assertIn(full, flow.original_excerpt(original, units, rid, full))
        self.assertNotIn(b, flow.original_excerpt(original, units, "R1", a))
        for quote in (b, "公开页撤回后移除", a + "\n  草稿链接仅用于预览。\n- R2：" + b):
            with self.subTest(quote=quote):
                self.assertEqual(flow.original_excerpt(original, units, "R1", quote), "")
        self.assertIn("草稿链接", flow.original_excerpt(original, units, "R1", "草稿链接"))
        table = "|编号|需求|\n|---|---|\n|R1|可按条件预览。|\n|R2|按条件关闭公开页面。|"
        mapped = flow.source_map(flow.source_items(table, with_ranges=True), rows, refs)
        self.assertEqual(flow.original_excerpt(table, mapped, "R1", "关闭公开页面"), "")
        self.assertIn("按条件", flow.original_excerpt(table, mapped, "R1", "按条件"))

    def test_reviewer_cannot_justify_a_claim_from_a_sibling_requirement(self):
        from prd_quality import validate_claims

        a, b = "预约记录保留3天。", "历史归档保留30天。"
        original = f"## 本期需求\n- R1：{a}\n- R2：{b}"
        rows, refs = flow.checklist(original)
        units = flow.source_map(flow.source_items(original, with_ranges=True), rows, refs)
        draft = "预约记录保留30天。"
        package = dict(
            files={"extract/original-input.md": original},
            fact_policy=2,
            source_items=units,
            risk_items={"P1": dict(pending=False, text=draft)},
            evidence=[],
        )
        claim = dict(id="P1", rid="R1", source="original", source_quote=b)
        report = dict(decision="pass", coverage=[dict(id="R1"), dict(id="R2")], claims=[claim])
        with self.assertRaisesRegex(flow.EvidenceConflict, "其他需求"):
            validate_claims(report, package)
        package["risk_items"]["P1"]["text"] = a
        claim["source_quote"] = a
        validate_claims(report, package)

    def test_unread_stale_cross_run_and_missing_requirement(self):
        with self.assertRaises((ValueError, OSError)):
            self.command("ground")
        self.read()
        (self.prd / "extract/v1.md").write_text("- R1：同单重复退分最多一笔。\n- R2：原路退回。")
        with self.assertRaisesRegex(ValueError, "R2"):
            self.command("ground")
        self.command("read", "R2", str(self.source))
        self.command("ground")
        ledger = self.prd / "process/read-ledger.jsonl"
        rows = [json.loads(x) for x in ledger.read_text().splitlines()]
        rows[0]["run"] = "another-case"
        ledger.write_text("".join(json.dumps(row) + "\n" for row in rows))
        with self.assertRaisesRegex(ValueError, "其他需求"):
            self.command("ground")

    def test_semantic_receipt_covers_extra_section_and_uses_actual_source(self):
        self.read()
        self.command("ground")
        self.draft.write_text(self.draft.read_text() + "\n## 调整\n新增自动发券。")
        req, events, draft, payload = flow.packet(
            self.prd, json.loads((self.prd / "process/run.json").read_text())
        )
        packet = json.loads(payload)
        target = flow.sha(payload.encode())
        result = {
            "target": target,
            "decision": "pass",
            "reads": ["draft/v1.md"],
            "coverage": [
                {
                    "id": "R1",
                    "status": "covered",
                    "reason": "引用退分规则",
                    "quote": "重复退分返回首笔结果。",
                    "input_quote": "重复退分",
                    "basis": [{"id": "E1", "quote": "退分返回首笔结果"}],
                }
            ],
            "scope": [
                {
                    "part": "S1",
                    "ids": ["R1"],
                    "status": "grounded",
                    "reason": "退款",
                    "quote": "重复退分",
                }
            ],
            "omitted_input": [],
        }
        with self.assertRaisesRegex(ValueError, "逐段"):
            flow.check_review(result, req, draft.read_text(), target, packet)
        result["scope"].append(
            {"part": "S2", "ids": [], "status": "issue", "reason": "无授权", "quote": "新增自动发券"}
        )
        with self.assertRaisesRegex(ValueError, "无归属"):
            flow.check_review(result, req, draft.read_text(), target, packet)
        result["scope"][-1].update(ids=["R1"], status="proposal")
        result["coverage"][0]["basis"][0]["quote"] = "原文未提供这句话"
        with self.assertRaisesRegex(ValueError, "实际证据"):
            flow.check_review(result, req, draft.read_text(), target, packet)

    def test_first_ground_cannot_be_backfilled_after_drafting(self):
        self.read()
        self.draft.write_text("早已写完的正文")
        with self.assertRaisesRegex(ValueError, "首次 ground 前"):
            self.command("ground")
        self.assertFalse((self.prd / "process/writer-input.json").exists())

    def test_real_codex_command_shape_protects_markdown_and_word(self):
        for name in ("final.md", "final.docx"):
            patchtext = f"*** Begin Patch\n*** Add File: docs/prd/{self.case}/deliver/{name}\n+unapproved\n*** End Patch"
            body = dict(cwd=str(self.root), tool_name="apply_patch", tool_input={"command": patchtext})
            with (
                patch.object(sys, "stdin", io.StringIO(json.dumps(body))),
                self.assertRaisesRegex(ValueError, "deliver"),
            ):
                flow.hook("pre")

    def test_ground_returns_actual_project_template_to_writer(self):
        self.read()
        output = io.StringIO()
        with (
            patch.object(sys, "argv", ["flow", "ground", self.case]),
            contextlib.redirect_stdout(output),
        ):
            flow.main()
        self.assertIn((self.root / flow.TEMPLATE).read_text(), output.getvalue())

    def test_preparation_history_freezes_original_checklist_and_quotes(self):
        self.read()
        self.command("ground")
        file = self.prd / "process/writer-input.json"
        first = json.loads(file.read_text())["checkpoint"]
        (self.prd / "extract/v1.md").write_text("- R1：退款必须回到首笔。")
        self.command("read", "R1", str(self.source))
        self.command("ground")
        second = json.loads(file.read_text())["checkpoint"]
        self.assertNotEqual(first, second)
        old = json.loads((self.prd / "process/preparations" / (first + ".json")).read_text())
        self.assertIn("同单重复退分最多一笔", old["checklist_text"])
        self.assertEqual(old["selected_evidence"][0]["quote"], self.source.read_text().strip())
        (self.prd / "process/preparations" / (second + ".json")).unlink()
        with self.assertRaises(OSError):
            self.command("review")

    def test_review_emits_metrics_without_prompt_or_payload_content(self):
        self.read()
        self.review()
        path = self.prd / "process/review-telemetry.jsonl"
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        candidate = next(row for row in rows if row["event"] == "candidate_checks")
        independent = next(row for row in rows if row["event"] == "independent_review")
        self.assertEqual(candidate["status"], "passed")
        self.assertEqual(independent["status"], "pass")
        self.assertGreaterEqual(candidate["candidate_seconds"], 0)
        self.assertGreaterEqual(independent["independent_seconds"], 0)
        self.assertGreater(independent["payload_bytes"], 0)
        forbidden = {"prompt", "payload", "draft_text", "error"}
        self.assertTrue(all(forbidden.isdisjoint(row) for row in rows))

    def test_unchanged_rejected_draft_does_not_spend_second_review(self):
        self.read()
        self.command("ground")

        def reject(prompt, host, cwd):
            receipt = self.response(prompt, host, cwd)
            model = json.loads(receipt[-1]["item"]["text"])
            model["decision"] = "revise"
            receipt[-1]["item"]["text"] = json.dumps(model)
            return receipt

        with patch.object(flow, "independent_review", side_effect=reject) as reviewer:
            with self.assertRaisesRegex(ValueError, "待修正"):
                self.command("review")
            with self.assertRaisesRegex(ValueError, "当前稿已退回"):
                self.command("review")
            self.assertEqual(reviewer.call_count, 1)

    def test_prior_rejection_and_structured_omissions_remain_verifiable(self):
        self.read()
        self.command("ground")

        def reject(prompt, host, cwd):
            receipt = self.response(prompt, host, cwd)
            report = json.loads(receipt[-1]["item"]["text"])
            report.update(
                decision="revise",
                omitted_input=[{"原意": "退分", "遗漏位置": "初稿", "影响": "无法验收"}],
            )
            receipt[-1]["item"]["text"] = json.dumps(report)
            return receipt

        with (
            patch.object(flow, "independent_review", side_effect=reject),
            self.assertRaisesRegex(ValueError, "待修正"),
        ):
            self.command("review")
        self.assertIn("无法验收", (self.prd / "draft/review-log.md").read_text())
        self.draft.with_name("v2.md").write_text(self.draft.read_text() + "对账时核对原交易。")
        with patch.object(flow, "independent_review", side_effect=self.response):
            self.command("review")
        self.command("deliver")
        self.command("verify")
        archive = self.prd / "process/reviews"
        for path in (archive / "1.json", archive / "1/request.txt", archive / "1/writer-input.json"):
            data = path.read_bytes()
            path.unlink()
            with self.assertRaises((OSError, ValueError)):
                self.command("verify")
            path.write_bytes(data)

    def test_original_attachments_are_bound_to_review(self):
        self.case = "PRD-ATTACH"
        self.prd = self.root / "docs/prd" / self.case
        image = self.root / "evidence.png"
        image.write_bytes(b"illustration")
        self.command("start", str(self.input), "--attachment", str(image))
        (self.prd / "extract/v1.md").write_text("- R1：同单重复退分最多一笔。")
        self.read()
        self.command("ground")
        d = self.prd / "draft"
        d.mkdir()
        (d / "v1.md").write_text("重复退分返回首笔结果。")
        state = json.loads((self.prd / "process/run.json").read_text())
        package = json.loads(flow.packet(self.prd, state)[3])
        self.assertIn("extract/originals/evidence.png", package["original_files"])
        (self.prd / "extract/originals/evidence.png").write_bytes(b"different")
        with self.assertRaisesRegex(ValueError, "附件"):
            self.command("review")

    def test_skipping_writer_or_changing_checklist_requires_ground(self):
        self.read()
        with self.assertRaisesRegex(ValueError, "ground"):
            self.command("review")
        self.command("ground")
        with (self.prd / "extract/v1.md").open("a") as f:
            f.write("\n补充条件：取消当天有效。")
        with self.assertRaisesRegex(ValueError, "重新 ground"):
            self.command("review")

    def test_blank_heading_and_archive_receipt(self):
        self.source.write_text("# 目录索引\n---\n")
        self.read()
        with self.assertRaisesRegex(ValueError, "知识库"):
            self.command("ground")
        self.source.write_text("重复退分返回首笔结果。")
        self.read()
        self.review()
        self.command("deliver")
        self.command("verify")
        for file in (
            "process/reviews/1/request.txt",
            "process/release.json",
            "process/actions.jsonl",
            "process/writer-input.json",
        ):
            path = self.prd / file
            old = path.read_bytes()
            path.unlink()
            with self.assertRaises((ValueError, OSError)):
                self.command("verify")
            path.write_bytes(old)

    def test_precedent_alone_does_not_replace_project_kb_or_question(self):
        precedent = self.root / "docs/prd/PRD-OLD/deliver/final.md"
        precedent.parent.mkdir(parents=True)
        precedent.write_text("之前交付时的规则。")
        self.command("read", "R1", str(precedent))
        with self.assertRaisesRegex(ValueError, "项目知识库"):
            self.command("ground")
        self.read()
        self.command("ground")

    def test_recheck_range_and_allowed_roots(self):
        with self.assertRaises(ValueError):
            self.command("read", "R1", str(self.input))
        self.read()
        self.source.write_text("一个较新的业务规则")
        with self.assertRaisesRegex(ValueError, "来源已变"):
            self.command("ground")
        self.read()
        self.command("ground")

    def test_receipt_log_version_and_exact_delivery(self):
        self.read()
        self.command("ground")
        with self.assertRaisesRegex(ValueError, "尚未独立评审"):
            self.command("deliver")
        self.review()
        self.command("deliver")
        self.command("verify")
        final = self.prd / "deliver/final.md"
        self.assertEqual(final.read_bytes(), self.draft.read_bytes())
        for file in (
            final,
            self.draft,
            self.prd / "process/review-inputs/v1.md",
            self.prd / "draft/review-log.md",
            self.prd / "process/reviews/1.json",
        ):
            with self.subTest(file=file.name):
                saved = file.read_bytes()
                file.write_bytes(b"wrong")
                with self.assertRaises((OSError, ValueError)):
                    self.command("verify")
                file.write_bytes(saved)
        (self.draft.parent / "v2.md").write_text("新版本")
        with self.assertRaises(ValueError):
            self.command("deliver")

    def test_images_and_word_media(self):
        self.read()
        self.command("ground")
        path = self.root / "docs/prototypes/pixel.png"
        path.parent.mkdir(parents=True)
        path.write_bytes(
            base64.b64decode(
                "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+a58YAAAAASUVORK5CYII="
            )
        )
        self.draft.write_text(self.draft.read_text() + "\n![样图](docs/prototypes/pixel.png)\n")
        self.read()
        self.review()
        self.command("deliver")
        self.command("verify")
        word = self.prd / "deliver/final.docx"
        if hasattr(flow, "deliver_word"):
            self.assertTrue(word.is_file())
            saved = word.read_bytes()
            word.write_bytes(b"invalid")
            with self.assertRaises(ValueError):
                self.command("verify")
            word.write_bytes(saved)
        path.write_bytes(b"different")
        with self.assertRaisesRegex(ValueError, "未通过"):
            self.command("verify")

    def test_host_cooldown_preserves_two_business_rounds(self):
        self.read()
        self.command("ground")
        with patch.object(
            flow, "independent_review", side_effect=ValueError("host unavailable")
        ) as model:
            for _ in range(2):
                with self.assertRaisesRegex(ValueError, "未获有效"):
                    self.command("review")
            with self.assertRaisesRegex(ValueError, "技术重试暂缓"):
                self.command("review")
            self.assertEqual(model.call_count, 2)
        with patch.object(flow, "now", return_value="2099-01-01T00:00:00+00:00"):
            self.review()
        self.command("deliver")
        self.command("verify")
        state = json.loads((self.prd / "process/run.json").read_text())
        self.assertEqual([a["status"] for a in state["reviews"]], ["failed", "failed", "pass"])
        self.assertEqual(len(flow.review_budget(state["reviews"], [])[0]), 1)

    def test_technical_failure_between_two_business_reviews_keeps_the_limit(self):
        self.read()
        self.command("ground")

        def reject(prompt, host, cwd):
            receipt = self.response(prompt, host, cwd)
            report = json.loads(receipt[-1]["item"]["text"])
            report.update(decision="revise", summary="还需核对实际退还的交易。")
            receipt[-1]["item"]["text"] = json.dumps(report)
            return receipt

        with (
            patch.object(flow, "independent_review", side_effect=reject),
            self.assertRaisesRegex(ValueError, "待修正"),
        ):
            self.command("review")
        self.draft.with_name("v2.md").write_text(self.draft.read_text() + "请核对原交易。")
        with (
            patch.object(flow, "independent_review", side_effect=TimeoutError("网络超时")),
            self.assertRaisesRegex(ValueError, "未获有效"),
        ):
            self.command("review")
        with patch.object(flow, "independent_review", side_effect=reject) as reviewer:
            with self.assertRaisesRegex(ValueError, "待修正"):
                self.command("review")
            with self.assertRaisesRegex(ValueError, "两次审核"):
                self.command("review")
            self.assertEqual(reviewer.call_count, 1)
        self.assertFalse((self.prd / "deliver/final.md").exists())

    def test_manual_reopen_requires_new_user_message_identifying_case(self):
        self.read()
        self.command("ground")
        log = self.root / "codex/sessions/approval.jsonl"
        log.parent.mkdir(parents=True)

        def reject(prompt, host, cwd):
            receipt = self.response(prompt, host, cwd)
            report = json.loads(receipt[-1]["item"]["text"])
            report["decision"] = "revise"
            receipt[-1]["item"]["text"] = json.dumps(report)
            return receipt

        with patch.object(flow, "independent_review", side_effect=reject):
            with self.assertRaisesRegex(ValueError, "待修正"):
                self.command("review")
            self.draft.with_name("v2.md").write_text(self.draft.read_text() + "核对原交易。")
            with self.assertRaisesRegex(ValueError, "待修正"):
                self.command("review")
            with self.assertRaisesRegex(ValueError, "两次审核"):
                self.command("review")
        message = {
            "type": "response_item",
            "timestamp": flow.now(),
            "payload": {
                "role": "user",
                "id": "new",
                "content": [{"type": "input_text", "text": "重新审核 PRD-TEST"}],
            },
        }
        meta = {"type": "session_meta", "payload": {"id": "writer-session", "cwd": str(self.root)}}
        log.write_text(json.dumps(meta) + "\n" + json.dumps(message) + "\n")
        with self.assertRaises(ValueError):
            self.command("reopen", str(log), "new", "重新审核")
        self.command("reopen", str(log), "new", "重新审核 PRD-TEST")
        self.review()
        self.command("deliver")

    def test_native_hook_patch_and_dedup(self):
        payload = dict(
            cwd=str(self.root),
            tool_name="apply_patch",
            tool_use_id="1",
            session_id="writer-session",
            tool_input={"input": f"*** Update File: docs/prd/{self.case}/draft/v1.md\n"},
        )

        def hook(phase):
            with patch.object(sys, "stdin", io.StringIO(json.dumps(payload))):
                flow.hook(phase)

        with self.assertRaises((ValueError, OSError)):
            hook("pre")
        self.read()
        self.command("ground")
        hook("pre")
        hook("post")
        rows = [
            json.loads(l) for l in (self.prd / "process/hook-events.jsonl").read_text().splitlines()
        ]
        self.assertEqual([r["outcome"] for r in rows], ["blocked", "allowed", "observed"])
        hook("post")
        self.assertEqual(len((self.prd / "process/hook-events.jsonl").read_text().splitlines()), 3)
        payload["tool_input"] = {"file_path": str(self.prd / "deliver/final.md")}
        with self.assertRaisesRegex(ValueError, "deliver"):
            hook("pre")

    def test_transcript_cache_reuses_parse_and_detects_file_growth(self):
        transcript = self.root / "claude/projects/project/cache.jsonl"
        transcript.parent.mkdir(parents=True)
        patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")}).start()
        entry = dict(
            type="assistant",
            uuid="question",
            timestamp=flow.now(),
            cwd=str(self.root),
            sessionId="writer-session",
            message={
                "role": "assistant",
                "content": [{"type": "text", "text": "重复退分返回哪一笔？"}],
            },
        )
        transcript.write_text(json.dumps(entry) + "\n")
        args = argparse.Namespace(
            action="ask",
            rid="R1",
            transcript=str(transcript),
            event="question",
            quote="重复退分返回哪一笔？",
            nonblocking=False,
        )
        state = {"writer_session": "writer-session", "started": "2020-01-01T00:00:00+00:00"}
        first = flow.interaction(self.prd, state, args, [])
        with patch.object(flow.json, "loads", wraps=json.loads) as loads:
            second = flow.interaction(self.prd, state, args, [])
            self.assertEqual(loads.call_count, 0)
        self.assertEqual(first, second)
        extra = dict(entry, uuid="later", timestamp=flow.now())
        with transcript.open("a") as handle:
            handle.write(json.dumps(extra) + "\n")
        with patch.object(flow.json, "loads", wraps=json.loads) as loads:
            flow.interaction(self.prd, state, args, [])
            self.assertEqual(loads.call_count, 2)

    def test_ask_requires_actual_host_role_time_and_answer(self):
        transcript = self.root / "codex/sessions/sample.jsonl"
        transcript.parent.mkdir(parents=True)

        def event(role, ident, quote):
            return dict(
                type="response_item",
                timestamp=flow.now(),
                payload=dict(
                    type="message",
                    role=role,
                    id=ident,
                    content=[dict(type="input_text" if role == "user" else "output_text", text=quote)],
                ),
            )

        rows = [
            dict(type="session_meta", payload=dict(id="writer-session", cwd=str(self.root))),
            event("assistant", "question", "重复退分返回哪一笔？"),
            event("user", "reply", "返回首笔结果。"),
        ]
        transcript.write_text("".join(json.dumps(r) + "\n" for r in rows))
        with self.assertRaises(ValueError):
            self.command("ask", "R1", str(transcript), "reply", "返回首笔结果。")
        self.command("ask", "R1", str(transcript), "question", "重复退分返回哪一笔？")
        with self.assertRaisesRegex(ValueError, "项目知识库"):
            self.command("ground")
        self.command("search", "R1", "同单")
        self.command("ground")
        with self.assertRaisesRegex(ValueError, "阻塞"):
            self.command("review")
        for _ in range(2):
            self.command("answer", "R1", str(transcript), "reply", "返回首笔结果。", "--decided")
        self.command("ground")
        with self.assertRaises(ValueError):
            self.command("deliver")
        self.review()
        self.command("deliver")
        rows[2]["timestamp"] = "2000-01-01T00:00:00+00:00"
        transcript.write_text("".join(json.dumps(r) + "\n" for r in rows))
        with self.assertRaises(ValueError):
            self.command("ground")

    def test_codex_desktop_popup_binds_only_submitted_answer(self):
        log = self.root / "codex/sessions/l.jsonl"
        log.parent.mkdir(parents=True)
        patch.dict(os.environ, {"CODEX_HOME": str(self.root / "codex")}).start()
        qs = ["退款走哪笔？", "谁承担成本？"]
        (self.prd / "extract/v1.md").write_text("- R1：退款。\n- R2：成本。")
        rows = [dict(type="session_meta", payload=dict(id="writer-session", cwd=str(self.root)))]

        def event(payload):
            rows.append(dict(type="response_item", timestamp=flow.now(), payload=payload))

        event(
            dict(
                type="function_call",
                name="request_user_input_async",
                call_id="call_x",
                arguments=json.dumps({"questions": [{"title": q} for q in qs]}),
            )
        )
        event(dict(type="function_call_output", call_id="call_x", output='{"accepted":true}'))
        submitted = [
            dict(
                questionItemId=json.dumps(["request_user_input_async", "call_x", i]),
                question=q,
                answer=a,
            )
            for i, (q, a) in enumerate(zip(qs, ["首笔", "商家"]))
        ]
        wrapped = (
            "<send_user_message_question_reply>\n"
            + json.dumps(submitted)
            + "\n</send_user_message_question_reply>"
        )
        event(
            dict(
                type="message", id="reply", role="user", content=[dict(type="input_text", text=wrapped)]
            )
        )
        log.write_text("".join(json.dumps(row) + "\n" for row in rows))
        for i, q in enumerate(qs):
            self.command("read", f"R{i + 1}", str(self.source))
            self.command("ask", f"R{i + 1}", str(log), f"call_x:{i}", q)
        with self.assertRaisesRegex(ValueError, "不属于"):
            self.command("answer", "R1", str(log), "reply", "商家")
        self.command("answer", "R1", str(log), "reply", "首笔")
        self.command("answer", "R2", str(log), "reply", "商家")
        self.command("ground")

    def test_popup_cannot_close_another_requirement_in_same_message(self):
        log = self.root / "claude/projects/project/log.jsonl"
        log.parent.mkdir(parents=True)
        patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")}).start()
        questions = ["第一条是否退款？", "第二条谁承担成本？"]
        (self.prd / "extract/v1.md").write_text("- R1：退款。\n- R2：成本。\n")

        def message(role, uid, part, extra=None):
            return dict(
                type=role,
                uuid=uid,
                timestamp=flow.now(),
                cwd=str(self.root),
                sessionId="writer-session",
                message={"role": role, "content": [part]},
                **(extra or {}),
            )

        ask = message(
            "assistant",
            "ask",
            {
                "type": "tool_use",
                "name": "AskUserQuestion",
                "id": "popup",
                "input": {"questions": [{"question": q} for q in questions]},
            },
        )
        ans = message(
            "user",
            "ans",
            {"type": "tool_result", "tool_use_id": "popup"},
            {"toolUseResult": {"answers": dict(zip(questions, ["退款", "商家"]))}},
        )
        log.write_text(json.dumps(ask) + "\n" + json.dumps(ans) + "\n")
        for i, q in enumerate(questions, 1):
            self.command("read", f"R{i}", str(self.source))
            self.command("ask", "R" + str(i), str(log), "ask", q)
        with self.assertRaisesRegex(ValueError, "不属于"):
            self.command("answer", "R1", str(log), "ans", "商家")
        self.command("answer", "R1", str(log), "ans", "退款")
        self.command("ground")
        self.command("answer", "R2", str(log), "ans", "商家")
        self.command("ground")

    def test_relocated_read_and_explicit_replacement_preserve_other_citations(self):
        self.source.write_text("退款条件。\n退款额度。\n重试条件。\n")

        def read(start, *extra):
            self.command(
                "read", "R1", str(self.source), "--start", str(start), "--end", str(start), *extra
            )

        read(1)
        read(3)
        self.source.write_text("新标题\n退款条件。\n重试条件。\n")
        read(2)
        self.command("ground")
        state = json.loads((self.prd / "process/run.json").read_text())
        self.assertEqual(
            [(e["start"], e["quote"]) for e in flow.evidence(self.prd, state)[1]],
            [(3, "重试条件。"), (2, "退款条件。")],
        )
        self.source.write_text("新标题\n旧规则已淘汰。\n重试条件。\n退款必须原路退。\n")
        read(4)
        with self.assertRaisesRegex(ValueError, "来源已变"):
            self.command("ground")
        read(4, "--replaces-start", "2")
        self.command("ground")
        self.assertEqual({e["start"] for e in flow.evidence(self.prd, state)[1]}, {3, 4})
        self.assertGreater(len(flow.ledger(self.prd, state)), 2)

    def test_blocking_question_survives_rewording_pending_and_final_answer(self):
        p = self.root / "codex/sessions/answers.jsonl"
        p.parent.mkdir(parents=True)
        rows = [dict(type="session_meta", payload=dict(id="writer-session", cwd=str(self.root)))]

        def message(role, ident, text):
            rows.append(
                dict(
                    type="response_item",
                    timestamp=flow.now(),
                    payload=dict(
                        role=role,
                        id=ident,
                        content=[
                            dict(type="input_text" if role == "user" else "output_text", text=text)
                        ],
                    ),
                )
            )
            p.write_text("".join(json.dumps(row) + "\n" for row in rows))

        message("assistant", "q", "退款以哪笔为准？")
        self.command("ask", "R1", str(p), "q", "退款以哪笔为准？")
        (self.prd / "extract/v2.md").write_text("- R1：同一订单重复退款最多一笔。")
        self.read()
        self.command("ground")
        with self.assertRaisesRegex(ValueError, "阻塞"):
            self.command("review")
        message("user", "a", "还没有定，等财务确认后再说。")
        self.command("answer", "R1", str(p), "a", "还没有定，等财务确认后再说。")
        self.command("ground")
        with self.assertRaisesRegex(ValueError, "阻塞"):
            self.command("review")
        self.command("answer", "R1", str(p), "a", "还没有定，等财务确认后再说。", "--pending")
        self.command("ground")
        with self.assertRaisesRegex(ValueError, "阻塞"):
            self.command("review")
        message("user", "b", "财务确认，重复退分返回首笔结果。")
        self.command("answer", "R1", str(p), "b", "重复退分返回首笔结果。", "--question", "q")
        self.command("ground")
        with self.assertRaisesRegex(ValueError, "阻塞"):
            self.command("review")
        self.command(
            "answer", "R1", str(p), "b", "重复退分返回首笔结果。", "--question", "q", "--decided"
        )
        self.review()
        self.command("deliver")
        self.command("verify")
        state = json.loads((self.prd / "process/run.json").read_text())
        rows = flow.evidence(self.prd, state)[1]
        self.assertEqual(
            [r["ref"].split("#")[-1] for r in rows if r["kind"] == "answer"], ["a", "a", "b", "b"]
        )
        package = json.loads(flow.packet(self.prd, state, followup=True)[3])
        self.assertEqual(len(package["blocking_questions"]), 1)
        self.assertEqual(package["evidence"][-1]["reply_text"], "财务确认，重复退分返回首笔结果。")
        report = state["reviews"][-1]["report"]
        report["coverage"][0]["status"] = "open"
        with self.assertRaisesRegex(ValueError, "阻塞"):
            flow.validate_followup(report, package, self.draft.read_text())
        report["coverage"][0]["status"] = "covered"
        report["decisions"][0]["answer"] = "E3"
        with self.assertRaisesRegex(ValueError, "阻塞"):
            flow.validate_followup(report, package, self.draft.read_text())

    def test_revision_requires_a_disposition_for_each_removed_rule(self):
        self.read()
        self.command("ground")
        self.draft.write_text(
            "# 退款\n重复退分返回首笔结果。\n后台变更类型为发放。\n明确失败不记为成功。\n"
        )

        def reject(prompt, host, cwd):
            response = self.response(prompt, host, cwd)
            report = json.loads(response[-1]["item"]["text"])
            report.update(decision="revise", summary="补充重复退分时的核对。")
            response[-1]["item"]["text"] = json.dumps(report)
            return response

        with (
            patch.object(flow, "independent_review", side_effect=reject),
            self.assertRaisesRegex(ValueError, "待修正"),
        ):
            self.command("review")
        current = self.draft.with_name("v2.md")
        current.write_text("# 退款\n重复退分返回首笔结果。\n后台显示的变更类型为发放。\n")
        state = json.loads((self.prd / "process/run.json").read_text())
        pkg = json.loads(flow.packet(self.prd, state, followup=True)[3])
        self.assertEqual(
            pkg["revision"]["changed_rules"],
            {"L3": "后台变更类型为发放。", "L4": "明确失败不记为成功。"},
        )
        self.assertIn("核对", pkg["revision"]["feedback"])
        report = dict(
            decision="pass",
            coverage=[],
            revision_checks=[
                dict(id="L3", status="preserved", reason="措辞调整", draft_quote="变更类型为发放")
            ],
        )
        with self.assertRaisesRegex(ValueError, "revision_checks"):
            flow.validate_followup(report, pkg, current.read_text())
        report["revision_checks"].append(dict(id="L4", status="lost", reason="修订漏了失败分支"))
        with self.assertRaisesRegex(ValueError, "既有规则"):
            flow.validate_followup(report, pkg, current.read_text())
        report["revision_checks"][1].update(
            status="corrected", source="original", source_quote="与原文无关"
        )
        with self.assertRaisesRegex(ValueError, "既有规则"):
            flow.validate_followup(report, pkg, current.read_text())
        current.write_text(current.read_text() + "明确失败不记为成功。\n")

        def repaired(prompt, host, cwd):
            response = self.response(prompt, host, cwd)
            report = json.loads(response[-1]["item"]["text"])
            report["revision_checks"] = [
                dict(id="L3", status="preserved", reason="同一业务类型", draft_quote="变更类型为发放")
            ]
            response[-1]["item"]["text"] = json.dumps(report)
            return response

        with patch.object(flow, "independent_review", side_effect=repaired):
            self.command("review")
        self.command("deliver")
        self.command("verify")

    def test_real_search_miss_hit_stale_and_no_usable_kb(self):
        with self.assertRaisesRegex(ValueError, "需求中的业务词"):
            self.command("search", "R1", "无关操作")
        self.command("search", "R1", "同单")
        state = json.loads((self.prd / "process/run.json").read_text())
        event = flow.evidence(self.prd, state)[1][-1]
        self.assertEqual((event["hit_count"], event["file_count"]), (0, 1))
        self.source.write_text("同单重复退分返回首笔结果。")
        with self.assertRaisesRegex(ValueError, "重新 search"):
            self.command("ground")
        self.command("search", "R1", "同单")
        with self.assertRaisesRegex(ValueError, "检索有命中"):
            self.command("ground")
        self.read()
        self.assertIn("kb/cancel.md", flow.evidence(self.prd, state)[1][0]["quote"])
        self.command("ground")
        self.source.unlink()
        with self.assertRaisesRegex(ValueError, "没有可检索文件"):
            self.command("search", "R1", "同单")

    def test_table_header_background_and_real_table_rule(self):
        self.source.write_text("# 重试\n| 操作 | 处理 |\n| --- | --- |\n| 重复退分 | 返回首笔结果 |\n")
        self.command("read", "R1", str(self.source), "--start", "2", "--end", "2")
        with self.assertRaisesRegex(ValueError, "项目知识库"):
            self.command("ground")
        archive = self.source.parent / "training/policy.md"
        archive.parent.mkdir()
        archive.write_text("培训示例曾要求超过30天拒绝退款。")
        self.command("read", "R1", str(archive))
        with self.assertRaisesRegex(ValueError, "项目知识库"):
            self.command("ground")
        self.command("read", "R1", str(self.source), "--start", "2", "--end", "4")
        self.command("ground")
        state = json.loads((self.prd / "process/run.json").read_text())
        selected = json.loads(flow.packet(self.prd, state)[3])["evidence"]
        self.assertEqual([r["use"] for r in selected], ["reference", "business"])
        self.assertEqual(selected[-1]["fact_excerpt"], "| 重复退分 | 返回首笔结果 |")

    def test_same_paragraph_unsupported_limit_and_sourced_threshold(self):
        self.read()
        self.command("ground")
        policy = "超过30天的退款申请一律拒绝。"
        self.draft.write_text("# 本期变更\n重复退分返回首笔结果。" + policy)
        state = json.loads((self.prd / "process/run.json").read_text())
        req, _, _, raw = flow.packet(self.prd, state, followup=True)
        pkg = json.loads(raw)
        target = flow.sha(raw.encode())
        prompt = f"审稿摘要 {target}\n主流程提供原始输入、清单、证据摘录和待审正文。\n{raw}"
        report = flow.decode_receipt("codex", self.response(prompt, None, self.prd))[1]
        report["scope"][0].update(quote="重复退分返回首笔结果。", status="proposal")
        with self.assertRaisesRegex(ValueError, "claims"):
            flow.check_review(report, req, self.draft.read_text(), target, pkg)
        (key,) = pkg["risk_items"]
        check = dict(id=key, rid="R1", source="E1", source_quote="重复退分返回首笔结果。")
        report["claims"] = [check]
        with self.assertRaisesRegex(ValueError, "数值"):
            flow.check_review(report, req, self.draft.read_text(), target, pkg)
        for quote in ("超过130天一律拒绝。", "30天内允许申请退款。"):
            pkg["evidence"][0]["quote"] = check["source_quote"] = quote
            with self.assertRaises(ValueError):
                flow.validate_claims(report, pkg)
        pkg["evidence"][0]["quote"] = check["source_quote"] = policy
        flow.validate_claims(report, pkg)
        pkg["evidence"][0]["use"] = "reference"
        with self.assertRaisesRegex(ValueError, "可核实"):
            flow.validate_claims(report, pkg)

    def test_unasked_material_conflict_stops_before_host_but_layout_is_free(self):
        self.read()
        self.command("ground")
        self.draft.write_text("# 同日退还次序\n原扣豆明细 ID 升序或降序，尚缺当时线上版本记录。")
        with (
            patch.object(flow, "independent_review") as host,
            self.assertRaisesRegex(ValueError, "实际提问"),
        ):
            self.command("review")
        host.assert_not_called()
        state = json.loads((self.prd / "process/run.json").read_text())
        self.assertFalse(state["reviews"])
        self.draft.write_text("# 退分\n重复退分返回首笔结果。\n结果页建议分为两栏。")
        self.review()
        self.command("deliver")

    def test_explicit_new_request_can_use_original_after_real_search(self):
        self.command("search", "R1", "同单")
        self.command("ground")
        state = json.loads((self.prd / "process/run.json").read_text())
        req, _, _, raw = flow.packet(self.prd, state)
        pkg = json.loads(raw)
        digest = flow.sha(raw.encode())
        prompt = f"审稿摘要 {digest}\n主流程提供原始输入、清单、证据摘录和待审正文。\n{raw}"
        report = flow.decode_receipt("codex", self.response(prompt, None, self.prd))[1]
        with self.assertRaisesRegex(ValueError, "真实问答"):
            flow.check_review(report, req, self.draft.read_text(), digest, pkg)
        report["coverage"][0]["origin"] = "explicit_request"
        flow.check_review(report, req, self.draft.read_text(), digest, pkg)

    def test_miss_with_unanswered_material_question_and_reversible_design(self):
        (self.prd / "extract/v1.md").write_text("- R1：新的冻结资格待业务确认。")
        self.command("search", "R1", "冻结资格")
        with self.assertRaisesRegex(ValueError, "实际提问"):
            self.command("ground")
        for text in ("页面按名称升序展示。", "验收示例：退款金额为30元。"):
            self.assertFalse(flow.risk_items(text), text)
        self.assertTrue(flow.risk_items("验收示例：超过30天的退款一律拒绝。"))
        (self.prd / "extract/v2.md").write_text("- R1：同单再次提交退分不能多退。")
        self.command("search", "R1", "同单")
        with self.assertRaisesRegex(ValueError, "缺可用依据"):
            self.command("ground")
        with self.assertRaisesRegex(ValueError, "逐字"):
            self.command("search", "R1", "同单", "--input-quote", "杜撰的决定。")
        self.command("search", "R1", "同单", "--input-quote", self.input.read_text())
        self.command("ground")

    def test_material_question_needs_an_answer_about_this_business_event(self):
        demand = "退款超时后损失由谁承担，待财务确认。"
        (self.prd / "extract/v2.md").write_text("- R1：" + demand)
        for wrong in (
            "手册列表按更新时间排序。",
            "退款超时后的处理流程已登记。",
            "充值超时损失由商家承担。",
            "退款成功后损失由商家承担。",
            "退款超时后损失由商家承担？",
            "建议退款超时损失由商家承担。",
        ):
            with self.subTest(wrong=wrong):
                self.source.write_text(wrong)
                self.read()
                with self.assertRaisesRegex(ValueError, "实际提问"):
                    self.command("ground")
        self.source.write_text("退款超时后损失由商户承担。")
        self.read()
        self.command("ground")
        state = json.loads((self.prd / "process/run.json").read_text())
        package = json.loads(flow.packet(self.prd, state)[3])
        self.assertEqual(package["material_questions"][0]["facet"], "承担方")
        other = self.source.parent / "current.md"
        other.write_text("退款超时后损失由平台承担。")
        self.command("read", "R1", str(other))
        with self.assertRaisesRegex(ValueError, "不同承担方"):
            self.command("ground")

    def test_material_question_genuine_reply_and_receipt(self):
        demand = "退款超时损失由谁承担？"
        question = "请财务确认，退款超时损失由谁承担？"
        answer = "由商户承担。"
        landing = "退款超时损失由商家承担。"
        checklist = self.prd / "extract/v2.md"
        checklist.write_text("- R1：" + demand)
        log = self.root / "codex/sessions/facts.jsonl"
        log.parent.mkdir(parents=True)
        messages = [dict(type="session_meta", payload=dict(id="writer-session", cwd=str(self.root)))]

        def message(role, ident, content):
            part = dict(type="input_text" if role == "user" else "output_text", text=content)
            messages.append(
                dict(
                    type="response_item",
                    timestamp=flow.now(),
                    payload=dict(type="message", role=role, id=ident, content=[part]),
                )
            )
            log.write_text("".join(json.dumps(m) + "\n" for m in messages))

        self.read()
        unrelated = "退款超时后页面用什么颜色？"
        message("assistant", "u", unrelated)
        self.command("ask", "R1", str(log), "u", unrelated, "--nonblocking")
        with self.assertRaisesRegex(ValueError, "实际提问"):
            self.command("ground")
        message("assistant", "q", question)
        self.command("ask", "R1", str(log), "q", question)
        self.command("ground")
        with self.assertRaisesRegex(ValueError, "阻塞"):
            self.command("review")
        message("user", "a", answer)
        self.command("answer", "R1", str(log), "a", answer, "--question", "q", "--decided")
        self.command("ground")
        self.draft.write_text("# 本期改动\n" + landing)

        def receive(prompt, host, cwd):
            response = self.response(prompt, host, cwd)
            report = json.loads(response[-1]["item"]["text"])
            report["coverage"][0].update(quote=landing, input_quote=answer)
            report["decisions"][0]["draft_quote"] = landing
            report["claims"] = [dict(id="L2.1", rid="R1", source="E4", source_quote=answer)]
            response[-1]["item"]["text"] = json.dumps(report)
            return response

        with patch.object(flow, "independent_review", side_effect=receive):
            self.command("review")
        self.command("deliver")
        self.command("verify")
        package = json.loads(
            flow.packet(self.prd, json.loads((self.prd / "process/run.json").read_text()))[3]
        )
        report = json.loads((self.prd / "process/run.json").read_text())["reviews"][-1]["report"]
        self.assertEqual(package["fact_policy"], 2)
        audit = json.loads(
            flow.packet(
                self.prd, json.loads((self.prd / "process/run.json").read_text()), followup=True
            )[3]
        )
        audit["risk_items"]["L2.1"]["text"] = "退款超时损失由平台承担。"
        audit["evidence"][0].update(quote="退款超时损失由平台承担。")
        report["claims"][0].update(source="E1", source_quote="退款超时损失由平台承担。")
        with self.assertRaisesRegex(ValueError, "真人决定"):
            flow.validate_claims(report, audit)
        report["coverage"][0]["basis"] = [dict(id="E1", quote=self.source.read_text().strip())]
        with self.assertRaisesRegex(ValueError, "没有回答"):
            flow.check_review(report, {"R1": demand}, self.draft.read_text(), report["target"], package)

    def test_amount_boundary_scope_and_result_in_actual_citation(self):
        import prd_quality as q

        source = "单笔退款金额不得超过100元。"
        for equivalent in ("每笔退款金额最多一百元。", "单笔退款上限为100.00元。"):
            q.validate_rule_meaning("L1", equivalent, source, source)
        for wrong in (
            "单笔退款金额不得低于100元。",
            "单笔退款金额小于100元。",
            "单笔退款金额不得超过101元。",
            "累计退款金额不得超过100元。",
            "单笔充值金额不得超过100元。",
        ):
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                q.validate_rule_meaning("L1", wrong, source, source)
        with self.assertRaises(ValueError):
            q.validate_rule_meaning("L1", "单笔退款超过100元。", source, "超过100元")
        with self.assertRaises(ValueError):
            q.validate_rule_meaning(
                "L1", "退款超时损失由平台承担。", "退款超时损失由商家承担。", "商家承担"
            )
        with self.assertRaises(ValueError):
            q.validate_rule_meaning("L1", "会员可领取。", "非会员可领取。", "非会员可领取。")
        q.validate_rule_meaning(
            "L1",
            "退款失败时超过三十天一律拒绝。",
            "退款失败时超过30天一律拒绝。",
            "退款失败时超过30天一律拒绝。",
        )
        q.validate_rule_meaning(
            "L1", "单笔退款金额最多一千元。", "单笔退款上限为1,000元。", "单笔退款上限为1,000元。"
        )
        with self.assertRaises(ValueError):
            q.validate_rule_meaning(
                "L1",
                "单笔退款下限为100元。",
                "单笔退款上限为100元，充值下限为100元。",
                "单笔退款上限为100元，充值下限为100元。",
            )

    def test_material_asset_state_and_eligibility_remain_distinct(self):
        import prd_quality as quality

        for wrong, original in (
            ("退款失败时解冻余额。", "退款失败时冻结余额。"),
            ("仅会员可领取。", "会员可领取。"),
            ("单笔退款额度不得超过一万亿元。", "单笔退款额度不得超过一万元。"),
        ):
            with self.subTest(wrong=wrong):
                self.assertTrue(quality.risk_items(wrong))
                with self.assertRaises(ValueError):
                    quality.validate_rule_meaning("L1", wrong, original, original)
        issue = dict(rid="R1", text="退款超时损失由谁承担？", facet="承担方")
        self.assertFalse(quality.answers_issue(issue, "退款超时损失由平台或商家承担。"))

    def test_human_limit_overrides_stale_source_and_allows_other_scope(self):
        import prd_quality as quality

        old, decided = "单笔退款上限为200元。", "单笔退款上限为100元。"
        ask = dict(kind="ask", rid="R1", quote="本期单笔退款上限是多少？")
        answer = dict(quote=decided, reply_text=decided)
        check = dict(id="E2", decision_quote=decided, draft_quote=old)

        def validate(text):
            risks = quality.risk_items(text)
            report = dict(claims=[dict(rid="R1", id=k) for k in risks])
            quality.validate_decision_landing(check, ask, answer, report, dict(risk_items=risks), text)

        with self.assertRaisesRegex(ValueError, "没有落实"):
            validate(old)
        check["draft_quote"] = decided
        with self.assertRaisesRegex(ValueError, "最新真人决定"):
            validate(decided + "\n" + old)
        validate(decided + "\n每日累计退款上限为200元。")
        # An authentic single-value reply inherits the scope and direction of the question.
        check["decision_quote"] = answer["quote"] = answer["reply_text"] = "一百元"
        validate(decided)
        check["decision_quote"] = answer["quote"] = "200元"
        answer["reply_text"] = "原为200元，本期改为100元。"
        with self.assertRaisesRegex(ValueError, "暂定|决定"):
            validate(old)
        answer["quote"] = check["decision_quote"] = "单笔退款上限从200元调整为100元。"
        answer["reply_text"] = answer["quote"]
        validate(decided)

    def test_eligibility_and_asset_state_decisions_keep_the_actual_outcome(self):
        import prd_quality as quality

        for ask, reply, correct, wrong in (
            ("非会员是否可领取？", "不可以", "非会员不可领取。", "非会员可领取。"),
            (
                "退款失败后如何处理余额？",
                "退款失败后解冻余额。",
                "退款失败后解冻余额。",
                "退款失败后冻结余额。",
            ),
            ("退款申请的期限是多少天？", "30天", "退款申请的期限为30天。", "退款申请的期限为60天。"),
        ):
            with self.subTest(reply=reply):
                question = dict(kind="ask", rid="R1", quote=ask, ref="host#q")
                answer = dict(
                    kind="answer",
                    rid="R1",
                    resolution="decided",
                    question="host#q",
                    quote=reply,
                    reply_text=reply,
                )
                for text, should_pass in ((correct, True), (wrong, False)):
                    risks = quality.risk_items(text)
                    report = dict(
                        decision="pass",
                        coverage=[dict(id="R1")],
                        claims=[dict(rid="R1", id=k, source="E2", source_quote=reply) for k in risks],
                    )
                    package = dict(
                        review_rules=1, fact_policy=2, evidence=[question, answer], risk_items=risks
                    )
                    check = dict(id="E1", decision_quote=reply, draft_quote=text)
                    if should_pass:
                        quality.validate_claims(report, package)
                        quality.validate_decision_landing(
                            check, question, answer, report, package, text
                        )
                    else:
                        with self.assertRaises(ValueError):
                            quality.validate_decision_landing(
                                check, question, answer, report, package, text
                            )

    def test_revision_cannot_drop_values_or_reverse_failure_or_relabel_as_correction(self):
        original = "后台变更类型展示扣减、发放。"
        draft = "后台变更类型展示发放。"
        packet = dict(
            review_rules=1,
            files={"extract/original-input.md": original},
            evidence=[],
            revision={"changed_rules": {"L3": original}},
        )
        row = dict(id="L3", status="preserved", reason="已核对", draft_quote=draft)
        report = dict(decision="pass", coverage=[], revision_checks=[row])
        with self.assertRaisesRegex(ValueError, "扣减"):
            flow.validate_followup(report, packet, draft)
        row.update(status="corrected", source="original", source_quote=original)
        with self.assertRaises(ValueError):
            flow.validate_followup(report, packet, draft)
        row.update(
            status="preserved", draft_quotes=["后台变更类型展示发放。", "对应扣减操作显示扣减。"]
        )
        flow.validate_followup(report, packet, "\n".join(row["draft_quotes"]))
        for old, new in (
            ("支付渠道支持微信、银联。", "支付渠道支持银联。"),
            ("退款失败不记为成功。", "退款失败记为成功。"),
        ):
            packet["revision"]["changed_rules"]["L3"] = old
            row["draft_quotes"] = [new]
            with self.assertRaises(ValueError):
                flow.validate_followup(report, packet, new)
        # Expanding the current version and explicitly dropping only one confirmed branch is permitted.
        packet["revision"]["changed_rules"]["L3"] = original
        packet["files"]["extract/original-input.md"] = original
        packet["evidence"] = [
            dict(
                kind="answer",
                rid="R1",
                resolution="decided",
                quote="本期不再展示扣减。",
                question="host#q",
            )
        ]
        row.update(
            status="corrected", source="E1", source_quote="本期不再展示扣减。", draft_quotes=[draft]
        )
        flow.validate_followup(report, packet, draft)

    def test_correction_only_replaces_the_decided_value(self):
        import prd_quality as quality

        question = "单笔退款上限是多少？"
        old = "单笔退款上限为200元。后台类型为扣减、发放。"
        current = "单笔退款上限为100元。后台类型为扣减、发放。"
        quality.require_correction("L3", old, "100元", [current], question)
        with self.assertRaisesRegex(ValueError, "未变更"):
            quality.require_correction(
                "L3", old, "100元", ["单笔退款上限为100元。后台类型为发放。"], question
            )

    def test_search_snapshot_tracks_matches_across_the_preview_boundary(self):
        for i in range(15):
            (self.source.parent / f"match-{i:02}.md").write_text("同单核对")
        self.command("search", "R1", "同单")
        self.read()
        (self.source.parent / "unrelated.md").write_text("布局规范")
        self.command("ground")
        (self.source.parent / "match-14.md").rename(self.source.parent / "match-20.md")
        with self.assertRaisesRegex(ValueError, "重新 search"):
            self.command("ground")
        self.command("search", "R1", "同单")
        self.command("ground")

    def test_missing_local_skill_and_frozen_intake(self):
        self.read()
        for p in (self.root / ".agents/skills").glob("*prd-writer/SKILL.md"):
            p.unlink()
        with self.assertRaisesRegex(ValueError, "缺少本项目"):
            self.command("ground")
        self.input.write_text("another topic")
        with self.assertRaisesRegex(ValueError, "其他输入"):
            self.command("start", str(self.input))

    def test_scope_quote_may_flatten_table_separator(self):
        import prd_quality as quality

        body = (
            "## 规则\n"
            "| 条件 | 结果 |\n"
            "|---|---|\n"
            "| 港澳地址 | 不返回福粒 |\n"
            "| 非港澳 | 正常返回 |\n"
            "福粒之外的资产不在本期范围。\n"
        )
        sections = quality.sections(body)
        text = sections["S1"][2]
        # 逐字命中（含分隔行）和压平表格（省略表头与 |---|---|）都应通过。
        for quote in (
            "| 港澳地址 | 不返回福粒 |\n| 非港澳 | 正常返回 |\n福粒之外的资产不在本期范围。",
            "| 条件 | 结果 |\n|---|---|\n| 港澳地址 | 不返回福粒 |",
        ):
            self.assertTrue(quality.quote_hits(text, quote), repr(quote))
        # 打乱或篡改单元格顺序则不能命中，防止拿无关正文糊弄。
        self.assertFalse(
            quality.quote_hits(text, "| 非港澳 | 正常返回 |\n| 港澳地址 | 不返回福粒 |")
        )
        self.assertFalse(quality.quote_hits(text, "| 港澳地址 | 返回福粒 |"))

    def test_flattened_table_quote_passes_claim_checks(self):
        from prd_quality import validate_claims

        # 证据里表格的数据行之间有空行（真实排版）；reviewer 引用时把空行压掉了，
        # 此时精确子串匹配必然失败，只有规范化匹配能命中。
        table = "| 条件 | 结果 |\n|---|---|\n| 港澳地址 | 不返回福粒 |\n\n| 非港澳 | 正常返回 |"
        flat = "| 港澳地址 | 不返回福粒 |\n| 非港澳 | 正常返回 |"
        self.assertNotIn(flat, table)  # 前提：精确匹配确实不命中
        package = dict(
            files={"extract/original-input.md": ""},
            fact_policy=2,
            source_items={},
            risk_items={"P1": dict(pending=False, text="港澳地址不返回福粒。")},
            evidence=[dict(kind="read", rid="R1", use="business", quote=table, fact_excerpt=table)],
        )
        report = dict(
            decision="pass",
            coverage=[dict(id="R1")],
            claims=[dict(id="P1", rid="R1", source="E1", source_quote=flat)],
        )
        # 压掉空行的引文应命中证据，不再被误判为「须引用可核实规则原话」。
        validate_claims(report, package)
        # 篡改表格结果（港澳/非港澳对调）仍必须拒绝，防止规范化被滥用。
        tampered = "| 港澳地址 | 正常返回 |\n| 非港澳 | 不返回福粒 |"
        report["claims"][0]["source_quote"] = tampered
        with self.assertRaisesRegex(ValueError, "可核实"):
            validate_claims(report, package)


if __name__ == "__main__":
    unittest.main()
