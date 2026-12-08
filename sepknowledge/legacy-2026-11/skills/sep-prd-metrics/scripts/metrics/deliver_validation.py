#!/usr/bin/env python3
"""deliver_validation — replay current delivery gates against final.md + final.docx.

Purpose: historical reports can look green while their final PRD no longer satisfies the
current hard gates. This metric makes that drift visible instead of silently relying on
old review reports.
"""
import os
import re
import hashlib
import subprocess
import zipfile


NAME = "deliver_validation"
ORDER = 75
REQUIRES = ["deliver"]
FIELDS = ["deliver_validation"]


def _prd_dir(ctx, pid):
    for prd_dir in ctx.get("prd_dirs", []):
        if os.path.basename(os.path.normpath(prd_dir)) == pid:
            return prd_dir
    return os.path.join(ctx["root"], "docs", "prd", pid)


def _first_nonempty_line(text):
    for line in (text or "").splitlines():
        line = line.strip()
        if line:
            return line
    return ""


def _classify_validator_failure(stderr):
    """Map validate-prd-write.sh stderr to a stable actionable failure kind.

    The hook intentionally emits human-readable BLOCK messages. Metrics need a stable
    taxonomy so the report can show whether failures are language, source-marker,
    prototype, or unfinished-delivery problems instead of lumping all into final_md_gate.
    """
    text = stderr or ""
    rules = [
        ("final_md_technical_terms", ["PRD中包含技术细节"]),
        ("final_md_source_markers", ["交付版仍含来源/置信度标注"]),
        ("final_md_inference_markers", ["交付版仍含推断/推测标记"]),
        ("final_md_draft_decision_markers", ["交付版仍含 draft 阶段的代拍/口语化决策标记"]),
        ("final_md_product_pending", ["交付版仍含产品待确认项"]),
        ("final_md_missing_3a", ["交付版缺 §3A", "但缺 §3A「交互与页面」章节"]),
        ("final_md_missing_proto_png", ["§3A 缺真实渲染截图", "§3A 引用的真实渲染截图文件不存在"]),
        ("final_md_proto_exempt_conflict", ["§3A 同时包含「无页面变更」豁免和页面/交互内容"]),
        ("final_md_foreign_proto_png", ["§3A 引用的原型截图不属于当前 PRD"]),
        ("final_md_invalid_proto_png", ["§3A 引用的真实渲染截图不可用"]),
        ("prototype_html_missing", ["§3A 引用的原型截图缺少同名 HTML 存证"]),
        ("final_md_halfdone", ["交付版含半成品标记"]),
    ]
    for kind, needles in rules:
        if any(needle in text for needle in needles):
            return kind
    return "final_md_gate"


def _append_failure_once(failures, kind, summary):
    if any(item.get("kind") == kind for item in failures):
        return
    failures.append({"kind": kind, "summary": summary})


def _count_regex(pattern, text):
    return len(re.findall(pattern, text or "", flags=re.MULTILINE))


def _final_text_marker_failures(markdown_text):
    """Detect grep-stable deliver residue even when the hook exits on the first issue."""
    checks = [
        (
            "final_md_source_markers",
            r'\[[\s]*(from|source|来源|出处|依据|参考|ref)[\s]*[:：][^\]]+\]|【[\s]*(from|source|来源|出处|依据|参考|ref)[\s]*[:：][^】]+】|置信度|置信[\s]*[:：]',
            "final.md 残留来源/置信度标注",
        ),
        (
            "final_md_inference_markers",
            r'⚠️[\s]*(\[(推断|推测)[^\]]*\]|【(推断|推测)[^】]*】)|\[(推断|推测)[:：][^\]]+\]|【(推断|推测)[:：][^】]+】|推断文案|推断展示',
            "final.md 残留推断/推测标记",
        ),
        (
            "final_md_draft_decision_markers",
            r'代拍决策|不对就改|我替你定的',
            "final.md 残留 draft 阶段代拍/口语化决策标记",
        ),
        (
            "final_md_product_pending",
            r'\[[^\]]*(待确认|需确认)[\s]*[:：]?[\s]*产品[^\]]*\]|【[^】]*(待确认|需确认)[\s]*[:：]?[\s]*产品[^】]*】|\[[\s]*产品[\s]*\][^\n]*(待确认|需确认)|【[\s]*产品[\s]*】[^\n]*(待确认|需确认)|(待确认|需确认)[\s]*[:：][^\n]*产品|需[\s]*产品[\s]*确认|待[\s]*产品[\s]*确认|产品[\s]*(待确认|需确认)',
            "final.md 残留产品待确认项（待确认:产品/需确认:产品）",
        ),
        (
            "final_md_halfdone",
            r'待补|暂缺|待渲染|待补真图|评审前补|TODO|TBD|占位图|先这样',
            "final.md 残留半成品/占位标记",
        ),
    ]
    found = []
    for kind, pattern, summary in checks:
        count = _count_regex(pattern, markdown_text)
        if count:
            found.append({"kind": kind, "summary": f"{summary}（{count} 处）"})
    return found


def _png_refs(markdown_text):
    return re.findall(r'[^\s()"\]]*prototypes/[^\s()"\]]*\.png', markdown_text or "")


def _section_3a(markdown_text):
    """Extract the §3A/交互与页面 section, matching validate-prd-write.sh scope.

    The hard hook only treats prototype PNGs inside §3A as delivery interaction evidence.
    Metrics must mirror that scope; otherwise an appendix image outside §3A can create a
    false `prototype_html_missing` / docx-media failure that the hook would not enforce.
    """
    lines = (markdown_text or "").splitlines()
    start = None
    level = None
    heading_re = re.compile(r'^#{1,6}\s*(?:3A(?:[.．、:：]|\s|$)|§3A(?:[.．、:：]|\s|$)|用户交互与页面|交互与页面)')
    for idx, line in enumerate(lines):
        if heading_re.search(line):
            start = idx
            level = len(re.match(r'^#+', line).group(0))
            break
    if start is None:
        return ""
    end = len(lines)
    for idx in range(start + 1, len(lines)):
        match = re.match(r'^(#{1,6})\s+', lines[idx])
        if match and len(match.group(1)) <= level:
            end = idx
            break
    return "\n".join(lines[start:end])


def _resolve_png_ref(root, final_path, png_ref):
    """Resolve an image ref the same way validate-prd-write.sh does.

    `docs/prototypes/...` is project-root relative; `../../../prototypes/...` is
    final.md-directory relative; absolute paths stay absolute. Counting unique physical
    paths avoids false failures when the same PNG is referenced with two equivalent strings.
    """
    if os.path.isabs(png_ref):
        return os.path.realpath(png_ref)
    if png_ref.startswith("docs/"):
        return os.path.realpath(os.path.join(root, png_ref))
    return os.path.realpath(os.path.join(os.path.dirname(final_path), png_ref))


def _unique_png_refs(root, final_path, markdown_text):
    return sorted({_resolve_png_ref(root, final_path, ref) for ref in _png_refs(markdown_text)})


def _docx_media_count(docx_path):
    try:
        with zipfile.ZipFile(docx_path) as zf:
            return sum(1 for name in zf.namelist() if name.startswith("word/media/"))
    except zipfile.BadZipFile:
        return None


def _docx_media_hashes(docx_path):
    try:
        with zipfile.ZipFile(docx_path) as zf:
            hashes = set()
            for name in zf.namelist():
                if name.startswith("word/media/"):
                    hashes.add(hashlib.sha256(zf.read(name)).hexdigest())
            return hashes
    except zipfile.BadZipFile:
        return None


def _file_hash(path):
    try:
        with open(path, "rb") as handle:
            return hashlib.sha256(handle.read()).hexdigest()
    except OSError:
        return None


def collect(ctx):
    root = ctx["root"]
    validator = os.path.join(root, "common", "hooks", "validate-prd-write.sh")
    result = {}
    validator_available = os.path.isfile(validator) and os.access(validator, os.X_OK)

    for pid in ctx["prd_ids"]:
        deliver_dir = os.path.join(_prd_dir(ctx, pid), "deliver")
        final_path = os.path.join(deliver_dir, "final.md")
        if not os.path.isfile(final_path):
            deliver_dir_exists = os.path.isdir(deliver_dir)
            result[pid] = {"deliver_validation": {
                "status": "missing_final",
                "gate": "FAIL" if deliver_dir_exists else "SKIP",
                "exit_code": None,
                "summary": "deliver/ 目录存在但 final.md 不存在" if deliver_dir_exists else "deliver/final.md 不存在",
                "stderr": "missing_final: deliver/ 目录存在但 final.md 不存在" if deliver_dir_exists else "",
                "failures": ([{"kind": "missing_final", "summary": "deliver/ 目录存在但 final.md 不存在"}]
                             if deliver_dir_exists else []),
            }}
            continue

        if not validator_available:
            result[pid] = {"deliver_validation": {
                "status": "validator_missing",
                "gate": "SKIP",
                "exit_code": None,
                "summary": "validate-prd-write.sh 不存在或不可执行",
                "stderr": "",
            }}
            continue

        final_text = open(final_path, encoding="utf-8", errors="replace").read()
        env = os.environ.copy()
        env["CODEX_PROJECT_DIR"] = root
        env["CODEX_FILE_PATH"] = final_path
        proc = subprocess.run(
            [validator],
            input=final_text.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
            timeout=20,
        )
        stderr = proc.stderr.decode("utf-8", errors="replace")
        failures = []
        if proc.returncode != 0:
            failures.append({
                "kind": _classify_validator_failure(stderr),
                "summary": _first_nonempty_line(stderr) or "final.md 未通过当前 validate-prd-write.sh",
            })
        for marker_failure in _final_text_marker_failures(final_text):
            _append_failure_once(failures, marker_failure["kind"], marker_failure["summary"])

        docx_path = os.path.join(_prd_dir(ctx, pid), "deliver", "final.docx")
        docx_media_count = None
        section_3a = _section_3a(final_text)
        refs = _png_refs(section_3a)
        unique_refs = _unique_png_refs(root, final_path, section_3a)
        missing_html = [path for path in unique_refs if not os.path.isfile(os.path.splitext(path)[0] + ".html")]
        if missing_html:
            failures.append({
                "kind": "prototype_html_missing",
                "summary": f"§3A 引用 {len(missing_html)} 张原型 PNG 缺少同名 HTML 存证",
            })
        if not os.path.isfile(docx_path):
            failures.append({
                "kind": "missing_docx",
                "summary": "deliver/final.docx 不存在",
            })
        else:
            docx_media_count = _docx_media_count(docx_path)
            if docx_media_count is None:
                failures.append({
                    "kind": "invalid_docx",
                    "summary": "deliver/final.docx 不是有效 Word 文件",
                })
            elif refs and docx_media_count == 0:
                failures.append({
                    "kind": "docx_missing_media",
                    "summary": "§3A 引用了原型图，但 final.docx 未嵌入任何图片 media",
                })
            elif unique_refs and docx_media_count < len(unique_refs):
                failures.append({
                    "kind": "docx_incomplete_media",
                    "summary": f"§3A 引用 {len(unique_refs)} 张唯一原型图，但 final.docx 仅嵌入 {docx_media_count} 个图片 media",
                })
            elif unique_refs:
                media_hashes = _docx_media_hashes(docx_path) or set()
                ref_hashes = {h for h in (_file_hash(path) for path in unique_refs) if h}
                missing_hashes = ref_hashes - media_hashes
                if missing_hashes:
                    failures.append({
                        "kind": "docx_media_mismatch",
                        "summary": f"final.docx 的图片 media 未包含 §3A 引用的 {len(missing_hashes)} 张原型 PNG 文件内容",
                    })

        ok = not failures
        summary = "通过当前 final.md + final.docx 交付闸门" if ok else failures[0]["summary"]
        detail_lines = [f"{item['kind']}: {item['summary']}" for item in failures]
        if stderr:
            detail_lines.append(stderr[:3000])
        result[pid] = {"deliver_validation": {
            "status": "pass" if ok else "fail",
            "gate": "PASS" if ok else "FAIL",
            "exit_code": proc.returncode,
            "summary": summary,
            "stderr": "\n".join(detail_lines)[:4000],
            "docx_exists": os.path.isfile(docx_path),
            "docx_media_count": docx_media_count,
            "png_refs": len(refs),
            "unique_png_refs": len(unique_refs),
            "prototype_html_missing_count": len(missing_html),
            "failures": failures,
        }}
    return result
