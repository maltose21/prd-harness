#!/usr/bin/env bash
# Unit test: deliver_validation metric replays the current final.md hard gate.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP_ROOT="$(mktemp -d /tmp/sep-deliver-validation.XXXXXX)"
trap 'rm -rf "$TMP_ROOT"' EXIT

mkdir -p "$TMP_ROOT/common/hooks"
cp "$SCRIPT_DIR/common/hooks/validate-prd-write.sh" "$TMP_ROOT/common/hooks/validate-prd-write.sh"
chmod +x "$TMP_ROOT/common/hooks/validate-prd-write.sh"

mkdir -p "$TMP_ROOT/docs/prd/PRD-OK/deliver" \
         "$TMP_ROOT/docs/prd/PRD-BAD/deliver" \
         "$TMP_ROOT/docs/prd/PRD-NODOCX/deliver" \
         "$TMP_ROOT/docs/prd/PRD-BADDOCX/deliver" \
         "$TMP_ROOT/docs/prd/PRD-NOMEDIA/deliver" \
         "$TMP_ROOT/docs/prd/PRD-LOWMEDIA/deliver" \
         "$TMP_ROOT/docs/prd/PRD-DUPPATH/deliver" \
         "$TMP_ROOT/docs/prd/PRD-WRONGMEDIA/deliver" \
         "$TMP_ROOT/docs/prd/PRD-NOHTML/deliver" \
         "$TMP_ROOT/docs/prd/PRD-OUTSIDEPNG/deliver" \
         "$TMP_ROOT/docs/prd/PRD-MULTIMARKERS/deliver" \
         "$TMP_ROOT/docs/prd/PRD-EMPTYDELIVER/deliver" \
         "$TMP_ROOT/docs/prd/PRD-MISSING" \
         "$TMP_ROOT/docs/prototypes/PRD-NOMEDIA" \
         "$TMP_ROOT/docs/prototypes/PRD-LOWMEDIA" \
         "$TMP_ROOT/docs/prototypes/PRD-DUPPATH" \
         "$TMP_ROOT/docs/prototypes/PRD-WRONGMEDIA" \
         "$TMP_ROOT/docs/prototypes/PRD-NOHTML" \
         "$TMP_ROOT/docs/prototypes/PRD-OUTSIDEPNG"
cat > "$TMP_ROOT/docs/prd/PRD-OK/deliver/final.md" <<'MD'
# 交付版 PRD：通过样例

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。

## 3A. 用户交互与页面
本需求无页面变更。
MD
cat > "$TMP_ROOT/docs/prd/PRD-BAD/deliver/final.md" <<'MD'
# 交付版 PRD：失败样例
# （2026-09-14 B 改后 hook 只在"新增页面/控件"信号时强制 §3A；此 fixture 须含信号词才 fail）

## 3. 功能需求
- 业务规则：新增页面展示兑换记录列表。
MD
cat > "$TMP_ROOT/docs/prd/PRD-NODOCX/deliver/final.md" <<'MD'
# 交付版 PRD：缺 Word 样例

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。

## 3A. 用户交互与页面
本需求无页面变更。
MD
cat > "$TMP_ROOT/docs/prd/PRD-BADDOCX/deliver/final.md" <<'MD'
# 交付版 PRD：坏 Word 样例

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。

## 3A. 用户交互与页面
本需求无页面变更。
MD
cat > "$TMP_ROOT/docs/prd/PRD-NOMEDIA/deliver/final.md" <<'MD'
# 交付版 PRD：Word 未嵌图样例

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
- 真图：![帧1](docs/prototypes/PRD-NOMEDIA/frame-01.png)
MD
cat > "$TMP_ROOT/docs/prd/PRD-LOWMEDIA/deliver/final.md" <<'MD'
# 交付版 PRD：Word 少嵌图样例

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
- 真图：![帧1](docs/prototypes/PRD-LOWMEDIA/frame-01.png)
- 真图：![帧2](docs/prototypes/PRD-LOWMEDIA/frame-02.png)
MD
cat > "$TMP_ROOT/docs/prd/PRD-DUPPATH/deliver/final.md" <<'MD'
# 交付版 PRD：同图双路径样例

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
- 真图：![帧1](docs/prototypes/PRD-DUPPATH/frame-01.png)
- 真图：![帧1重复](../../../prototypes/PRD-DUPPATH/frame-01.png)
MD
cat > "$TMP_ROOT/docs/prd/PRD-WRONGMEDIA/deliver/final.md" <<'MD'
# 交付版 PRD：Word 嵌错图样例

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
- 真图：![帧1](docs/prototypes/PRD-WRONGMEDIA/frame-01.png)
MD
cat > "$TMP_ROOT/docs/prd/PRD-NOHTML/deliver/final.md" <<'MD'
# 交付版 PRD：缺 HTML 存证样例

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
- 真图：![帧1](docs/prototypes/PRD-NOHTML/frame-01.png)
MD
cat > "$TMP_ROOT/docs/prd/PRD-OUTSIDEPNG/deliver/final.md" <<'MD'
# 交付版 PRD：§3A 外图片样例

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。

## 3A. 用户交互与页面
本需求无页面变更。

## 附录
- 历史说明图：![附录图](docs/prototypes/PRD-OUTSIDEPNG/frame-01.png)
MD
cat > "$TMP_ROOT/docs/prd/PRD-MULTIMARKERS/deliver/final.md" <<'MD'
# 交付版 PRD：多残留样例

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。[from:demo]
- 业务规则：结果页展示处理状态。[source:code]
- 业务规则：失败后保留原状态。【依据：历史 PRD】
- 业务规则：⚠️[推断] 每天凌晨处理。
- 业务规则：【推断：文案待坐实】失败提示为“稍后再试”。
- 业务规则：代拍决策：失败后不补，不对就改。
- 业务规则：【需确认：产品】是否展示历史结果。
- TODO：评审前补充边界。

## 3A. 用户交互与页面
本需求无页面变更。
MD
python3 - <<'PY' "$TMP_ROOT"
from pathlib import Path
import base64
import sys
import zipfile

root = Path(sys.argv[1])
png = root / "docs/prototypes/PRD-NOMEDIA/frame-01.png"
png_bytes = base64.b64decode(
    'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/p9sAAAAASUVORK5CYII='
)
png.write_bytes(png_bytes)
for name in ["frame-01.png", "frame-02.png"]:
    (root / "docs/prototypes/PRD-LOWMEDIA" / name).write_bytes(png_bytes)
(root / "docs/prototypes/PRD-DUPPATH/frame-01.png").write_bytes(png_bytes)
(root / "docs/prototypes/PRD-WRONGMEDIA/frame-01.png").write_bytes(png_bytes)
(root / "docs/prototypes/PRD-NOHTML/frame-01.png").write_bytes(png_bytes)
(root / "docs/prototypes/PRD-OUTSIDEPNG/frame-01.png").write_bytes(png_bytes)
for rel in [
    "docs/prototypes/PRD-NOMEDIA/frame-01.html",
    "docs/prototypes/PRD-LOWMEDIA/frame-01.html",
    "docs/prototypes/PRD-LOWMEDIA/frame-02.html",
    "docs/prototypes/PRD-DUPPATH/frame-01.html",
    "docs/prototypes/PRD-WRONGMEDIA/frame-01.html",
]:
    (root / rel).write_text("<html><body>prototype evidence</body></html>", encoding="utf-8")
for rel in ["docs/prd/PRD-OK/deliver/final.docx", "docs/prd/PRD-NOMEDIA/deliver/final.docx"]:
    with zipfile.ZipFile(root / rel, "w") as zf:
        zf.writestr("word/document.xml", "<w:document/>")
(root / "docs/prd/PRD-BADDOCX/deliver/final.docx").write_text("not a zip", encoding="utf-8")
with zipfile.ZipFile(root / "docs/prd/PRD-LOWMEDIA/deliver/final.docx", "w") as zf:
    zf.writestr("word/document.xml", "<w:document/>")
    zf.writestr("word/media/image1.png", png_bytes)
with zipfile.ZipFile(root / "docs/prd/PRD-DUPPATH/deliver/final.docx", "w") as zf:
    zf.writestr("word/document.xml", "<w:document/>")
    zf.writestr("word/media/image1.png", png_bytes)
with zipfile.ZipFile(root / "docs/prd/PRD-WRONGMEDIA/deliver/final.docx", "w") as zf:
    zf.writestr("word/document.xml", "<w:document/>")
    zf.writestr("word/media/image1.png", b"different image bytes")
with zipfile.ZipFile(root / "docs/prd/PRD-NOHTML/deliver/final.docx", "w") as zf:
    zf.writestr("word/document.xml", "<w:document/>")
    zf.writestr("word/media/image1.png", png_bytes)
with zipfile.ZipFile(root / "docs/prd/PRD-OUTSIDEPNG/deliver/final.docx", "w") as zf:
    zf.writestr("word/document.xml", "<w:document/>")
with zipfile.ZipFile(root / "docs/prd/PRD-MULTIMARKERS/deliver/final.docx", "w") as zf:
    zf.writestr("word/document.xml", "<w:document/>")
PY

python3 - <<'PY' "$SCRIPT_DIR" "$TMP_ROOT"
from pathlib import Path
import importlib.util
import sys

repo = Path(sys.argv[1])
root = Path(sys.argv[2])
metric_path = repo / "common/skills/sep-prd-metrics/scripts/metrics/deliver_validation.py"
render_path = repo / "common/skills/sep-prd-metrics/scripts/render_html.py"

spec = importlib.util.spec_from_file_location("deliver_validation", metric_path)
metric = importlib.util.module_from_spec(spec)
spec.loader.exec_module(metric)

classifier_cases = {
    "BLOCK: PRD中包含技术细节，请使用业务语言重写": "final_md_technical_terms",
    "BLOCK: 交付版仍含来源/置信度标注。": "final_md_source_markers",
    "BLOCK: 交付版仍含推断/推测标记。": "final_md_inference_markers",
    "BLOCK: 交付版仍含 draft 阶段的代拍/口语化决策标记。": "final_md_draft_decision_markers",
    "BLOCK: 交付版仍含产品待确认项。": "final_md_product_pending",
    "BLOCK: 交付版缺 §3A「交互与页面」章节。": "final_md_missing_3a",
    "BLOCK: §3A 缺真实渲染截图。": "final_md_missing_proto_png",
    "BLOCK: §3A 同时包含「无页面变更」豁免和页面/交互内容": "final_md_proto_exempt_conflict",
    "BLOCK: §3A 引用的原型截图不属于当前 PRD。": "final_md_foreign_proto_png",
    "BLOCK: §3A 引用的真实渲染截图不可用。": "final_md_invalid_proto_png",
    "BLOCK: 交付版含半成品标记，不具备评审条件": "final_md_halfdone",
}
for message, expected in classifier_cases.items():
    assert metric._classify_validator_failure(message) == expected
assert metric._classify_validator_failure("BLOCK: 未知新闸门") == "final_md_gate"

ctx = {
    "root": str(root),
    "prd_ids": ["PRD-OK", "PRD-BAD", "PRD-NODOCX", "PRD-BADDOCX", "PRD-NOMEDIA", "PRD-LOWMEDIA", "PRD-DUPPATH", "PRD-WRONGMEDIA", "PRD-NOHTML", "PRD-OUTSIDEPNG", "PRD-MULTIMARKERS", "PRD-EMPTYDELIVER", "PRD-MISSING"],
    "prd_dirs": [
        str(root / "docs/prd/PRD-OK"),
        str(root / "docs/prd/PRD-BAD"),
        str(root / "docs/prd/PRD-NODOCX"),
        str(root / "docs/prd/PRD-BADDOCX"),
        str(root / "docs/prd/PRD-NOMEDIA"),
        str(root / "docs/prd/PRD-LOWMEDIA"),
        str(root / "docs/prd/PRD-DUPPATH"),
        str(root / "docs/prd/PRD-WRONGMEDIA"),
        str(root / "docs/prd/PRD-NOHTML"),
        str(root / "docs/prd/PRD-OUTSIDEPNG"),
        str(root / "docs/prd/PRD-MULTIMARKERS"),
        str(root / "docs/prd/PRD-EMPTYDELIVER"),
        str(root / "docs/prd/PRD-MISSING"),
    ],
}
res = metric.collect(ctx)
assert res["PRD-OK"]["deliver_validation"]["status"] == "pass"
assert res["PRD-OK"]["deliver_validation"]["gate"] == "PASS"
assert res["PRD-BAD"]["deliver_validation"]["status"] == "fail"
assert res["PRD-BAD"]["deliver_validation"]["gate"] == "FAIL"
assert res["PRD-BAD"]["deliver_validation"]["failures"][0]["kind"] == "final_md_missing_3a"
assert "缺 §3A" in res["PRD-BAD"]["deliver_validation"]["stderr"]
assert res["PRD-NODOCX"]["deliver_validation"]["status"] == "fail"
assert res["PRD-NODOCX"]["deliver_validation"]["failures"][0]["kind"] == "missing_docx"
assert res["PRD-BADDOCX"]["deliver_validation"]["status"] == "fail"
assert any(item["kind"] == "invalid_docx" for item in res["PRD-BADDOCX"]["deliver_validation"]["failures"])
assert res["PRD-NOMEDIA"]["deliver_validation"]["status"] == "fail"
assert any(item["kind"] == "docx_missing_media" for item in res["PRD-NOMEDIA"]["deliver_validation"]["failures"])
assert res["PRD-LOWMEDIA"]["deliver_validation"]["status"] == "fail"
assert res["PRD-LOWMEDIA"]["deliver_validation"]["unique_png_refs"] == 2
assert any(item["kind"] == "docx_incomplete_media" for item in res["PRD-LOWMEDIA"]["deliver_validation"]["failures"])
assert res["PRD-DUPPATH"]["deliver_validation"]["status"] == "pass"
assert res["PRD-DUPPATH"]["deliver_validation"]["png_refs"] == 2
assert res["PRD-DUPPATH"]["deliver_validation"]["unique_png_refs"] == 1
assert res["PRD-WRONGMEDIA"]["deliver_validation"]["status"] == "fail"
assert any(item["kind"] == "docx_media_mismatch" for item in res["PRD-WRONGMEDIA"]["deliver_validation"]["failures"])
assert res["PRD-NOHTML"]["deliver_validation"]["status"] == "fail"
assert any(item["kind"] == "prototype_html_missing" for item in res["PRD-NOHTML"]["deliver_validation"]["failures"])
assert res["PRD-OUTSIDEPNG"]["deliver_validation"]["status"] == "pass"
assert res["PRD-OUTSIDEPNG"]["deliver_validation"]["png_refs"] == 0
assert res["PRD-OUTSIDEPNG"]["deliver_validation"]["unique_png_refs"] == 0
multi_kinds = {item["kind"] for item in res["PRD-MULTIMARKERS"]["deliver_validation"]["failures"]}
assert res["PRD-MULTIMARKERS"]["deliver_validation"]["status"] == "fail"
assert {"final_md_source_markers", "final_md_inference_markers", "final_md_draft_decision_markers", "final_md_product_pending", "final_md_halfdone"}.issubset(multi_kinds)
assert res["PRD-EMPTYDELIVER"]["deliver_validation"]["status"] == "missing_final"
assert res["PRD-EMPTYDELIVER"]["deliver_validation"]["gate"] == "FAIL"
assert any(item["kind"] == "missing_final" for item in res["PRD-EMPTYDELIVER"]["deliver_validation"]["failures"])
assert res["PRD-MISSING"]["deliver_validation"]["status"] == "missing_final"
assert res["PRD-MISSING"]["deliver_validation"]["gate"] == "SKIP"

spec = importlib.util.spec_from_file_location("render_html", render_path)
render = importlib.util.module_from_spec(spec)
spec.loader.exec_module(render)
records = []
for pid in ctx["prd_ids"]:
    records.append({"prd_id": pid, **res[pid], "severity": {"red": 0, "yellow": 0, "green": 0, "unknown": 0}})
html = render.build_html(records, {"registry": {"metrics": [{"name": "deliver_validation", "available": True, "missing": []}]}})
assert "交付闸门" in html
assert "交付闸门失败" in html
assert "失败类型分布" in html
assert "final.md 缺 §3A" in html
assert "final_md_missing_3a" in html
assert "原型缺同名 HTML" in html
assert "prototype_html_missing" in html
assert "Word 嵌错图" in html
assert "PRD-BAD" in html
assert "PRD-NODOCX" in html
assert "PRD-BADDOCX" in html
assert "PRD-NOMEDIA" in html
assert "PRD-LOWMEDIA" in html
assert "PRD-WRONGMEDIA" in html
assert "PRD-NOHTML" in html
assert "PRD-MULTIMARKERS" in html
assert "final.md 残留来源/置信度" in html
assert "final.md 残留推断标记" in html
assert "final.md 半成品标记" in html
assert "PRD-EMPTYDELIVER" in html
assert "PRD-MISSING" in html
assert "缺 §3A" in html
print("  ✅ PASS: deliver_validation metric and HTML block covered")
PY
