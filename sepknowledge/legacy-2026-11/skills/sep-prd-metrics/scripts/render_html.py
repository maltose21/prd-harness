#!/usr/bin/env python3
"""render_html.py — render metrics.json into a single, offline, self-contained HTML report.

Usage: python3 render_html.py <metrics.json> <output.html> [metrics.meta.json]

Phase-2: the report is ADAPTIVE to what the project actually has. It reads the probe manifest
+ metric registry from the meta file (written by `collect.py --meta-out`) and:
  - shows a data-source panel (which sources are present, which are absent),
  - renders a metric block ONLY when its source is available; when a metric was skipped it
    shows an explicit "本项目无 <源>，此指标跳过" card — never a blank or a fake 0,
  - lists EVERY discovered metric module in a registry panel, so a brand-new metric module
    appears here with no change to this file (plugin-value proof).

All numbers come from collect.py's real output; nothing is hardcoded or mocked. Charts are
pure CSS / inline SVG — opens offline, no CDN. Degrades gracefully if no meta file is found.
"""
import sys, os, re, json, html


def _short_variant(pid):
    """Compact a PRD id for a chip label by stripping a leading `PRD-<year>-` prefix
    (year-agnostic). Falls back to the full id if the pattern doesn't match."""
    return re.sub(r"^PRD-\d{4}-", "", pid) or pid

CAT_LABELS = {
    "input_inaccurate":   "① 输入不准",
    "skill_harness_weak": "② skill/harness 弱",
    "kb_gap":             "③ 知识库缺",
    "planning_weak":      "④ 规划弱",
    "pm_preference":      "⑤ PM 偏好变化(不扣分)",
    "gate_uncovered":     "⑥ 闸门未覆盖(重犯)",
}
CAT_COLORS = {
    "input_inaccurate":   "#e07a5f",
    "skill_harness_weak": "#c1440e",
    "kb_gap":             "#e9c46a",
    "planning_weak":      "#457b9d",
    "pm_preference":      "#8d99ae",
    "gate_uncovered":     "#9d4edd",
}
SEV_COLORS = {"red": "#c1440e", "yellow": "#e9c46a", "green": "#5a8f5a", "unknown": "#adb5bd"}
GATE_COLORS = {"PASS": "#5a8f5a", "WARN": "#e9a92e", "FAIL": "#c1440e", "SKIP": "#999"}
DELIVER_FAILURE_LABELS = {
    "final_md_gate": "final.md 当前硬闸失败",
    "final_md_technical_terms": "final.md 含技术细节",
    "final_md_source_markers": "final.md 残留来源/置信度",
    "final_md_inference_markers": "final.md 残留推断标记",
    "final_md_draft_decision_markers": "final.md 残留代拍口吻",
    "final_md_product_pending": "final.md 残留产品待确认",
    "final_md_missing_3a": "final.md 缺 §3A",
    "final_md_missing_proto_png": "§3A 缺原型 PNG",
    "final_md_proto_exempt_conflict": "§3A 豁免与页面内容冲突",
    "final_md_foreign_proto_png": "§3A 跨 PRD 借图",
    "final_md_invalid_proto_png": "§3A 原型 PNG 不可用",
    "final_md_halfdone": "final.md 半成品标记",
    "missing_docx": "缺 final.docx",
    "invalid_docx": "final.docx 无效",
    "docx_missing_media": "Word 未嵌图",
    "docx_incomplete_media": "Word 少嵌图",
    "docx_media_mismatch": "Word 嵌错图",
    "prototype_html_missing": "原型缺同名 HTML",
    "missing_final": "deliver 缺 final.md",
}

# human labels for probe sources + metric modules
SOURCE_LABELS = {
    "review_report": "审查报告 (review-report)", "process_metrics": "过程指标 (metrics.md)",
    "meta": "元数据 (meta.yaml)", "deliver": "交付目录 (deliver 目录/终版文档)",
    "prd_dirs": "PRD 目录", "git": "Git 历史", "otel": "OTEL 遥测", "transcripts": "会话文件",
}
METRIC_LABELS = {
    "quality": "质量 (纠错/层级)", "attribution": "6 类归因", "rounds": "Writer-Reviewer 轮次",
    "adoption": "采纳状态", "efficiency": "效率 (token/成本)", "repeat_error": "重复出错 (Sentry 指纹)",
    "quality_score": "质量打分 (LLM-as-Judge)", "severity_density": "缺陷密度+门禁 (SonarQube)",
    "deliver_validation": "交付版当前闸门合规",
}


def esc(s):
    return html.escape(str(s if s is not None else ""))


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def aggregate(prds):
    agg = {
        "prd_total": len(prds),
        "prd_with_reports": sum(1 for p in prds if p.get("report_files")),
        "prd_missing_reports": sum(1 for p in prds if p.get("quality_report_missing")),
        "prd_parse_issues": sum(1 for p in prds if p.get("quality_report_parse_issue")),
        "corrections": sum((p.get("correction_count") or 0) for p in prds),
        "severity": {"red": 0, "yellow": 0, "green": 0, "unknown": 0},
        "levels": {}, "adoption": {}, "categories": {},
        "tokens": {"input": 0, "output": 0, "cache_read": 0, "cache_creation": 0},
        "cost_usd": 0.0, "cost_known_prds": 0,
        "elapsed_seconds": 0.0, "elapsed_known_prds": 0,
        "sessions": 0, "session_known_prds": 0, "session_missing_prds": 0, "rounds_vals": [],
    }
    for p in prds:
        sev = p.get("severity") or {}
        for k in ("red", "yellow", "green", "unknown"):
            agg["severity"][k] += sev.get(k, 0)
        if p.get("quality_report_missing"):
            lvl = "缺报告"
        elif p.get("quality_report_parse_issue"):
            lvl = "解析告警"
        else:
            lvl = p.get("quality_level") or "未判定"
        agg["levels"][lvl] = agg["levels"].get(lvl, 0) + 1
        adl = (p.get("adoption") or {}).get("label", "unknown")
        agg["adoption"][adl] = agg["adoption"].get(adl, 0) + 1
        for cat, n in (p.get("category_breakdown") or {}).items():
            agg["categories"][cat] = agg["categories"].get(cat, 0) + n
        for k in agg["tokens"]:
            v = (p.get("tokens") or {}).get(k)
            if v:
                agg["tokens"][k] += v
        if p.get("cost_usd") is not None:
            agg["cost_usd"] += p["cost_usd"]
            agg["cost_known_prds"] += 1
        if p.get("elapsed_seconds") is not None:
            agg["elapsed_seconds"] += p["elapsed_seconds"]
            agg["elapsed_known_prds"] += 1
        sessions = p.get("sessions") or 0
        agg["sessions"] += sessions
        if sessions:
            agg["session_known_prds"] += 1
        else:
            agg["session_missing_prds"] += 1
        if p.get("writer_reviewer_rounds") is not None:
            agg["rounds_vals"].append(p["writer_reviewer_rounds"])
    return agg


# ---- chart primitives (inline SVG, no deps) --------------------------------
def donut(segments, size=180, thickness=28, center_label=""):
    total = sum(v for _, v, _ in segments) or 1
    r = (size - thickness) / 2
    cx = cy = size / 2
    import math
    circ = 2 * math.pi * r
    offset = 0.0
    parts = [f'<svg viewBox="0 0 {size} {size}" width="{size}" height="{size}" role="img">']
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#eee" stroke-width="{thickness}"/>')
    for label, value, color in segments:
        if value <= 0:
            continue
        frac = value / total
        dash = frac * circ
        gap = circ - dash
        parts.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" '
            f'stroke-width="{thickness}" stroke-dasharray="{dash:.2f} {gap:.2f}" '
            f'stroke-dashoffset="{-offset:.2f}" transform="rotate(-90 {cx} {cy})">'
            f'<title>{esc(label)}: {value}</title></circle>')
        offset += dash
    if center_label:
        parts.append(f'<text x="{cx}" y="{cy-2}" text-anchor="middle" font-size="26" '
                     f'font-weight="700" fill="#222">{esc(center_label)}</text>')
    parts.append('</svg>')
    return "".join(parts)


def hbar_row(label, value, maxv, color, suffix=""):
    pct = (value / maxv * 100) if maxv else 0
    return (f'<div class="bar-row"><span class="bar-lab">{esc(label)}</span>'
            f'<span class="bar-track"><span class="bar-fill" style="width:{pct:.1f}%;'
            f'background:{color}"></span></span>'
            f'<span class="bar-val">{esc(value)}{esc(suffix)}</span></div>')


def legend(segments):
    items = []
    for label, value, color in segments:
        items.append(f'<span class="lg"><span class="sw" style="background:{color}"></span>'
                     f'{esc(label)} <b>{value}</b></span>')
    return '<div class="legend">' + "".join(items) + '</div>'


def fmt_dur(seconds):
    if seconds is None:
        return "—"
    s = float(seconds)
    if s < 3600:
        return f"{s/60:.0f} 分钟"
    if s < 86400:
        return f"{s/3600:.1f} 小时"
    return f"{s/86400:.1f} 天"


def fmt_tokens(n):
    if n is None:
        return "—"
    if n >= 1_000_000:
        return f"{n/1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n/1_000:.1f}k"
    return str(n)


CSS = """
:root{--bg:#faf8f3;--card:#fff;--ink:#2b2b2b;--mut:#6b6b6b;--line:#e6e1d6;--accent:#c1440e;}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB",sans-serif;
  line-height:1.5;-webkit-font-smoothing:antialiased}
.wrap{max-width:1080px;margin:0 auto;padding:32px 24px 64px}
header h1{font-size:26px;margin:0 0 4px}
header .sub{color:var(--mut);font-size:14px;margin-bottom:24px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-bottom:28px}
.kpi{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.kpi .n{font-size:28px;font-weight:700}
.kpi .l{font-size:12px;color:var(--mut);margin-top:2px}
.kpi .h{font-size:11px;color:#a08c6a;margin-top:6px}
section{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px 24px;margin-bottom:22px}
section h2{font-size:17px;margin:0 0 4px;display:flex;align-items:center;gap:8px}
section h2 .tag{font-size:11px;font-weight:600;color:#fff;background:var(--accent);border-radius:6px;padding:2px 8px}
section .desc{color:var(--mut);font-size:13px;margin:0 0 16px}
.row{display:flex;flex-wrap:wrap;gap:28px;align-items:center}
.row .col{flex:1;min-width:240px}
.bar-row{display:flex;align-items:center;gap:10px;margin:7px 0;font-size:13px}
.bar-lab{width:150px;text-align:right;color:var(--mut);flex-shrink:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bar-track{flex:1;background:#f0ece2;border-radius:6px;height:16px;overflow:hidden}
.bar-fill{display:block;height:100%;border-radius:6px;transition:width .4s}
.bar-val{width:56px;font-variant-numeric:tabular-nums;font-weight:600}
.legend{display:flex;flex-wrap:wrap;gap:14px;margin-top:12px;font-size:12px;color:var(--mut)}
.lg{display:inline-flex;align-items:center;gap:5px}
.sw{width:11px;height:11px;border-radius:3px;display:inline-block}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:11px;text-transform:uppercase;letter-spacing:.04em;color:var(--mut);cursor:pointer;user-select:none}
tbody tr:hover{background:#faf7f0}
td.num{font-variant-numeric:tabular-nums;text-align:right}
.pill{display:inline-block;font-size:11px;font-weight:600;padding:2px 8px;border-radius:20px}
.L0{background:#f4d6cf;color:#8a2b12}.L1{background:#f3e6c4;color:#7a5a10}.L2{background:#d6ebd6;color:#2f6b2f}
.none{background:#eee;color:#888}
.dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:3px}
.warn{background:#fff6e6;border:1px solid #f0d9a8;border-radius:10px;padding:10px 14px;font-size:12px;color:#7a5a10;margin-top:14px}
.skip{background:#f3f1ea;border:1px dashed #cfc7b5;border-radius:10px;padding:12px 16px;font-size:13px;color:#8a8172}
details{margin-top:6px}summary{cursor:pointer;font-size:12px;color:var(--accent)}
.fnd{font-size:12px;color:#444;padding:4px 0 4px 14px;border-left:2px solid var(--line);margin:4px 0}
.fix{color:#2f6b2f;font-size:11px;margin-left:14px}
footer{color:var(--mut);font-size:11px;text-align:center;margin-top:24px}
.center{display:flex;flex-direction:column;align-items:center;gap:6px}
.srcgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}
.srccard{border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-size:12px}
.srccard.on{background:#f2f8f2;border-color:#cfe3cf}.srccard.off{background:#f7f5f0}
.srccard .nm{font-weight:600;font-size:13px}.srccard .dt{color:var(--mut);margin-top:3px}
.gate{display:inline-block;font-size:11px;font-weight:700;padding:2px 8px;border-radius:6px;color:#fff}
"""


def _skip_card(metric_name, missing):
    src = "、".join(SOURCE_LABELS.get(m, m) for m in missing)
    return (f'<div class="skip">⏭️ <b>{esc(METRIC_LABELS.get(metric_name, metric_name))}</b>：'
            f'本项目无 <b>{esc(src)}</b> 数据源，此指标跳过（未静默算 0）。</div>')


def _avail(registry, name):
    """(available, missing) for a metric name from the registry meta; default available."""
    for m in registry.get("metrics", []):
        if m["name"] == name:
            return m["available"], m.get("missing", [])
    return True, []


def data_source_panel(manifest):
    if not manifest:
        return ""
    srcs = manifest.get("sources", {})
    cards = []
    for name in sorted(srcs):
        s = srcs[name]
        on = s.get("available")
        cards.append(
            f'<div class="srccard {"on" if on else "off"}">'
            f'<div class="nm">{"✅" if on else "—"} {esc(SOURCE_LABELS.get(name, name))}</div>'
            f'<div class="dt">{esc(s.get("detail",""))}</div></div>')
    n_av = manifest.get("n_available", 0)
    return f"""
    <section>
      <h2><span class="tag">探测</span>数据源探测 — 用前先扫描</h2>
      <p class="desc">本报告按项目实际拥有的数据源自适应渲染：{n_av}/{len(srcs)} 个源可用。缺失的源对应指标会显式标"跳过"，绝不假装有数据。</p>
      <div class="srcgrid">{"".join(cards)}</div>
    </section>"""


def metric_registry_panel(registry):
    """Lists EVERY discovered metric module + availability. A new metrics/*.py module appears
    here automatically — no edit to this render file. That's the plugin-value proof."""
    if not registry or not registry.get("metrics"):
        return ""
    rows = []
    for m in registry["metrics"]:
        on = m["available"]
        runtime = m.get("runtime_status") or "active"
        miss = "、".join(SOURCE_LABELS.get(x, x) for x in m.get("missing", [])) or "—"
        req = "、".join(SOURCE_LABELS.get(x, x) for x in m.get("requires", []))
        if not on:
            icon = "⏭️"
            status = "跳过：缺 " + miss
        elif runtime != "active":
            icon = "⚠️"
            status = (m.get("runtime_note") or runtime)
        else:
            icon = "✅"
            status = "可用"
        rows.append(
            f'<tr><td>{icon} {esc(METRIC_LABELS.get(m["name"], m["name"]))}'
            f'</td><td>{esc(m["name"])}</td><td>{esc(req)}</td>'
            f'<td>{esc(status)}</td></tr>')
    return f"""
    <section>
      <h2><span class="tag">插件</span>指标模块登记表</h2>
      <p class="desc">每个指标是 scripts/metrics/ 下一个模块。新增指标=丢一个文件，自动出现在此表——本表不硬编码任何指标名。</p>
      <table><thead><tr><th>指标</th><th>模块</th><th>需要数据源</th><th>状态</th></tr></thead>
      <tbody>{"".join(rows)}</tbody></table>
    </section>"""


def repeat_error_block(prds, registry):
    av, miss = _avail(registry, "repeat_error")
    if not av:
        return _skip_card("repeat_error", miss)
    repeat_rows = [(p["prd_id"], p["repeat_error"]) for p in prds if p.get("repeat_error")]
    fams = [(pid, r) for pid, r in repeat_rows if r.get("n_versions", 0) >= 1]
    missing_fams = [(pid, r) for pid, r in repeat_rows if r.get("n_versions", 0) == 0]
    parse_issue_fams = [(pid, r) for pid, r in repeat_rows if r.get("coverage_status") == "parse_issue"]
    multi = [(pid, r) for pid, r in fams
             if r.get("n_versions", 0) > 1 and r.get("coverage_status") != "parse_issue"]
    if not fams and not missing_fams:
        return _skip_card("repeat_error", ["review_report"])
    rows = []
    for pid, r in sorted(multi, key=lambda x: -(x[1].get("repeat_rate") or 0)):
        clusters = "".join(
            f'<div class="fnd"><b>{esc(c["fingerprint"])}</b> — {c["n_versions"]} 轮评审重现 '
            f'({esc("、".join(_short_variant(v) for v in c["versions"]))})<br>'
            f'<span style="color:#888">{esc((c["examples"][0] if c["examples"] else "")[:80])}</span></div>'
            for c in r.get("clusters", []))
        detail = f'<details><summary>{r["recurring_fingerprints"]} 类重现</summary>{clusters}</details>' if r.get("clusters") else "—"
        rows.append(f"""<tr>
          <td>{esc(pid)}</td>
          <td class="num">{r["n_versions"]}</td>
          <td class="num">{r["total_findings"]}</td>
          <td class="num">{r["recurring_fingerprints"]}</td>
          <td class="num">{r["repeat_rate"]*100:.1f}%</td>
          <td class="num">{r["regression_rate"]*100:.1f}%</td>
          <td>{detail}</td>
        </tr>""")
    body = (f"""<table><thead><tr><th>base PRD</th><th>评审版本数</th><th>finding 总</th>
        <th>重现类</th><th>重复出错率</th><th>回归率</th><th>重现明细</th></tr></thead>
        <tbody>{"".join(rows)}</tbody></table>"""
            if multi else
            '<div class="skip">有报告的 base_id 均为单轮评审，无跨版本重现信号可算（诚实报告）。</div>')
    unknown_bits = []
    if missing_fams:
        unknown_bits.append(f'{len(missing_fams)} 个 base_id 缺 review-report')
    if parse_issue_fams:
        unknown_bits.append(f'{len(parse_issue_fams)} 个 base_id 报告解析告警')
    coverage = (f'<div class="warn">⚠️ repeat_error 覆盖：{len(fams)} 个 base_id 有 review-report，'
                f'{"，".join(unknown_bits)}；未知样本不按 0 复发计算。</div>'
                if unknown_bits else
                f'<div style="font-size:12px;color:var(--mut);margin-top:8px">repeat_error 覆盖：{len(fams)} 个 base_id 有 review-report。</div>')
    return f"""
    <section>
      <h2><span class="tag">重复坑</span>重复出错指纹 — Sentry 式</h2>
      <p class="desc">指纹 = 维度码+归因类别（不是易变的文案）。同一 base PRD 多轮 review-report 间同指纹重现 = 闸门反复漏的那类错。重复出错率 = 重现数/总数，回归率 = 重现指纹/唯一指纹。判据见 references/metrics-spec.md。</p>
      {body}
      {coverage}
    </section>"""


def quality_score_block(prds, registry):
    av, miss = _avail(registry, "quality_score")
    if not av:
        return _skip_card("quality_score", miss)
    scored = [(p["prd_id"], p["quality_score"]) for p in prds
              if p.get("quality_score") and p["quality_score"].get("status") == "sample"]
    n_null = sum(1 for p in prds if p.get("quality_score") and p["quality_score"].get("value") is None)
    if not scored:
        return (f'<div class="skip">⏭️ <b>质量打分 (LLM-as-Judge)</b>：本期未接入判模型（需换模型判，'
                f'见 references/quality-judge-rubric.md）。{n_null} 篇标 judge_not_wired，未算 0。'
                f'样例判分见 references/quality-judge-sample.json。</div>')
    cards = []
    for pid, q in scored:
        dims = "".join(hbar_row(k, v, 100, "#457b9d") for k, v in q["scores"].items())
        cards.append(f"""<div class="col">
          <div style="font-weight:600">{esc(pid)} — 总分 {q["overall"]} <span class="pill {q['band']}">{q['band']}</span></div>
          <div style="font-size:11px;color:#888;margin:2px 0 8px">judge={esc(q.get('judge_model'))} ｜ generator={esc(q.get('generator_model'))} ｜ {'⚠️同模型无效' if q.get('invalid') else '✅换模型判'}</div>
          {dims}</div>""")
    return f"""
    <section>
      <h2><span class="tag">判分</span>质量打分 — LLM-as-Judge（契约+样例）</h2>
      <p class="desc">4 维加权 rubric（来源标注率/字段覆盖/业务语言/风险闭环）。本期为契约+样例判分（换模型硬要求），{n_null} 篇待接真判模型。overall 由权重重算，不信 fixture 自报。</p>
      <div class="row">{"".join(cards)}</div>
    </section>"""


def severity_density_block(prds, registry):
    av, miss = _avail(registry, "severity_density")
    if not av:
        return _skip_card("severity_density", miss)
    vals = [(p["prd_id"], p["severity_density"]) for p in prds if p.get("severity_density")]
    if not vals:
        return _skip_card("severity_density", ["deliver"])
    gate_counts = {"PASS": 0, "WARN": 0, "FAIL": 0, "SKIP": 0}
    for _, s in vals:
        g = s.get("gate")
        if g in gate_counts:
            gate_counts[g] += 1
    rows = []
    gate_order = {"FAIL": 0, "WARN": 1, "SKIP": 2, "PASS": 3}
    def row_sort(item):
        pid, s = item
        density = s.get("weighted_density")
        return (gate_order.get(s.get("gate"), 9), -(density if density is not None else -1), pid)
    for pid, s in sorted(vals, key=row_sort):
        gate = s["gate"]
        reasons = "; ".join(s.get("gate_reasons") or [])
        size = s.get("size_lines") if s.get("size_lines") is not None else "—"
        weighted_density = s.get("weighted_density") if s.get("weighted_density") is not None else "—"
        raw_density = s.get("raw_density") if s.get("raw_density") is not None else "—"
        rows.append(f"""<tr>
          <td>{esc(pid)}</td>
          <td class="num">{esc(size)}</td>
          <td class="num">{esc(weighted_density)}</td>
          <td class="num">{esc(raw_density)}</td>
          <td><span class="gate" style="background:{GATE_COLORS.get(gate,'#999')}">{esc(gate)}</span></td>
          <td style="font-size:12px;color:#888">{esc(reasons)}</td>
        </tr>""")
    gate_segs = [(g, gate_counts[g], GATE_COLORS[g]) for g in ("PASS", "WARN", "FAIL", "SKIP") if gate_counts[g]]
    return f"""
    <section>
      <h2><span class="tag">密度</span>缺陷密度 + 质量门禁 — SonarQube 式</h2>
      <p class="desc">加权密度 = (🔴×3+🟡×1+🟢×0.3) / final.md 行数 × 100。门禁：任意🔴→FAIL，密度超阈值→WARN；无 final.md 且无🔴→SKIP，不假装 PASS。阈值见 references/severity-gate.json。</p>
      <div class="row"><div class="col center">{donut(gate_segs, center_label=str(sum(gate_counts.values())))}{legend(gate_segs)}</div>
      <div class="col"><table><thead><tr><th>PRD</th><th>行数</th><th>加权密度</th><th>原始密度</th><th>门禁</th><th>原因</th></tr></thead>
      <tbody>{"".join(rows)}</tbody></table></div></div>
    </section>"""


def deliver_validation_block(prds, registry):
    av, miss = _avail(registry, "deliver_validation")
    if not av:
        return _skip_card("deliver_validation", miss)
    vals = [(p["prd_id"], p.get("deliver_validation")) for p in prds if p.get("deliver_validation")]
    if not vals:
        return _skip_card("deliver_validation", ["deliver"])
    counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
    failure_counts = {}
    for _, v in vals:
        gate = v.get("gate") or "SKIP"
        counts[gate] = counts.get(gate, 0) + 1
        for item in v.get("failures") or []:
            kind = item.get("kind") or "unknown"
            failure_counts[kind] = failure_counts.get(kind, 0) + 1
    rows = []
    for pid, v in sorted(vals, key=lambda x: (x[1].get("gate") != "FAIL", x[0])):
        if v.get("gate") == "PASS":
            continue
        gate = v.get("gate") or "SKIP"
        color = GATE_COLORS.get(gate, "#999")
        details = esc((v.get("stderr") or v.get("summary") or "")[:1200])
        rows.append(f"""<tr>
          <td>{esc(pid)}</td>
          <td><span class="gate" style="background:{color}">{esc(gate)}</span></td>
          <td>{esc(v.get("status"))}</td>
          <td>{esc(v.get("summary"))}</td>
          <td><details><summary>日志</summary><pre style="white-space:pre-wrap;font-size:12px">{details}</pre></details></td>
        </tr>""")
    body = (f"""<table><thead><tr><th>PRD</th><th>门禁</th><th>状态</th><th>摘要</th><th>详情</th></tr></thead>
        <tbody>{"".join(rows)}</tbody></table>""" if rows else
        '<div class="skip">所有有 deliver/final.md 的 PRD 均通过当前 final.md + final.docx 交付闸门。</div>')
    failure_body = ""
    if failure_counts:
        max_fail = max(failure_counts.values()) or 1
        failure_body = "".join(
            hbar_row(
                DELIVER_FAILURE_LABELS.get(kind, kind),
                count,
                max_fail,
                "#c1440e" if kind.startswith("final_md_") or kind == "missing_final" else "#e9a92e",
                f"  {esc(kind)}",
            )
            for kind, count in sorted(failure_counts.items(), key=lambda item: (-item[1], item[0]))
        )
        failure_body = f'<div style="margin-bottom:14px"><h3 style="margin:0 0 8px">失败类型分布</h3>{failure_body}</div>'
    segs = [(k, v, GATE_COLORS.get(k, "#999")) for k, v in counts.items() if v]
    return f"""
    <section>
      <h2><span class="tag">交付闸门</span>final.md + final.docx 当前合规性</h2>
      <p class="desc">逐篇用当前 common/hooks/validate-prd-write.sh 重放终版 PRD，并检查 Word 双版是否存在、§3A 有图时 docx 是否嵌入且覆盖唯一原型图数、每张原型 PNG 是否有同名 HTML 存证。它暴露“历史产物通过旧流程、但不符合当前交付闸门”的假绿，不参与旧 review-report 纠错数。</p>
      <div class="row"><div class="col center">{donut(segs, center_label=str(sum(counts.values())))}{legend(segs)}</div><div class="col">{failure_body}{body}</div></div>
    </section>"""


def build_html(data, meta):
    prds = data
    agg = aggregate(prds)
    manifest = meta.get("probe") or {}
    registry = meta.get("registry") or {}

    avail_quality, miss_quality = _avail(registry, "quality")
    avail_adopt, miss_adopt = _avail(registry, "adoption")
    avail_eff, miss_eff = _avail(registry, "efficiency")
    avail_attr, miss_attr = _avail(registry, "attribution")
    avail_deliver, _ = _avail(registry, "deliver_validation")

    avg_rounds = (sum(agg["rounds_vals"]) / len(agg["rounds_vals"])) if agg["rounds_vals"] else None
    deliver_gate_counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
    if avail_deliver:
        for prd in prds:
            gate = ((prd.get("deliver_validation") or {}).get("gate") or "SKIP")
            deliver_gate_counts[gate] = deliver_gate_counts.get(gate, 0) + 1
    kpis = [
        (agg["prd_total"], "PRD 总数", f'{agg["prd_with_reports"]} 篇有审查报告'),
        (agg["corrections"], "纠错总数", f'🔴{agg["severity"]["red"]} 🟡{agg["severity"]["yellow"]} 🟢{agg["severity"]["green"]}'),
        (deliver_gate_counts["FAIL"] if avail_deliver else "—", "交付闸门失败", f'{deliver_gate_counts["PASS"]} 过 / {deliver_gate_counts["SKIP"]} 跳过' if avail_deliver else '缺 deliver_validation'),
        (f'{avg_rounds:.1f}' if avg_rounds is not None else "—", "平均 W-R 轮次", f'{len(agg["rounds_vals"])} 篇有记录'),
        (f'${agg["cost_usd"]:,.0f}' if agg["cost_known_prds"] else "—", "总成本 (估)", f'{agg["cost_known_prds"]}/{agg["session_known_prds"]} 篇有 session 可计价'),
        (fmt_tokens(agg["tokens"]["input"] + agg["tokens"]["output"]), "总 token (in+out)", f'{agg["sessions"]} 个 session / {agg["session_known_prds"]} 篇有归属'),
    ]
    kpi_html = "".join(
        f'<div class="kpi"><div class="n">{esc(n)}</div><div class="l">{esc(l)}</div>'
        f'<div class="h">{esc(h)}</div></div>' for n, l, h in kpis)

    # ---- QUALITY ----
    if avail_quality:
        lvl_order = ["L0", "L1", "L2", "未判定", "解析告警", "缺报告"]
        lvl_segs = [(lv, agg["levels"].get(lv, 0),
                     {"L0": "#c1440e", "L1": "#e9c46a", "L2": "#5a8f5a", "未判定": "#adb5bd", "解析告警": "#d97706", "缺报告": "#6c757d"}[lv])
                    for lv in lvl_order if agg["levels"].get(lv, 0)]
        quality = f"""
        <section>
          <h2><span class="tag">质量</span>Quality — 纠错率 & 质量层级</h2>
          <p class="desc">每篇 PRD 的 Reviewer 纠错数（按严重度分档）与最终质量层级 L0/L1/L2。数据源：docs/prd/*/draft/review-report-v*.md；单篇缺 review-report 显示为“缺报告”，报告存在但未解析出可信 finding 显示为“解析告警”，二者都不按 0 纠错计算。</p>
          <div class="row">
            <div class="col center">{donut(lvl_segs, center_label=str(agg["prd_total"]))}<div style="font-size:12px;color:var(--mut)">质量层级分布（{agg["prd_with_reports"]} 篇有报告 / {agg["prd_missing_reports"]} 篇缺报告 / {agg["prd_parse_issues"]} 篇解析告警）</div>{legend(lvl_segs)}</div>
            <div class="col">{"".join(hbar_row(f"{k} 严重度", agg["severity"][k], max(agg["severity"].values()) or 1, SEV_COLORS[k]) for k in ("red","yellow","green","unknown"))}
              <div style="font-size:12px;color:var(--mut);margin-top:8px">纠错严重度总量（🔴red / 🟡yellow / 🟢green）</div></div>
          </div>
        </section>"""
    else:
        quality = f"<section>{_skip_card('quality', miss_quality)}</section>"

    # ---- ADOPTION ----
    ad_label_cn = {"delivered": "已交付", "finalized_rerun": "终版重跑", "in_progress": "进行中", "unknown": "未知"}
    ad_colors = {"delivered": "#5a8f5a", "finalized_rerun": "#457b9d", "in_progress": "#e9c46a", "unknown": "#adb5bd"}
    if avail_adopt:
        ad_segs = [(ad_label_cn.get(k, k), v, ad_colors.get(k, "#ccc")) for k, v in sorted(agg["adoption"].items(), key=lambda x: -x[1])]
        adoption = f"""
        <section>
          <h2><span class="tag">采纳</span>Adoption — 采纳状态（代理信号）</h2>
          <p class="desc">历史 PRD 无机器可读采纳字段，用代理信号近似：deliver/final.md 或 meta.yaml status 含 deliver → 已交付；存在 &lt;PRD&gt;-final/ 目录 → 终版重跑。<b>二版建议 meta.yaml 加 adoption 字段做精确统计。</b></p>
          <div class="row">
            <div class="col center">{donut(ad_segs, center_label=str(agg["prd_total"]))}{legend(ad_segs)}</div>
            <div class="col">{"".join(hbar_row(lab, val, max((v for _,v,_ in ad_segs), default=1), col) for lab,val,col in ad_segs)}</div>
          </div>
        </section>"""
    else:
        adoption = f"<section>{_skip_card('adoption', miss_adopt)}</section>"

    # ---- EFFICIENCY ----
    if avail_eff:
        tok = agg["tokens"]
        tok_segs = [("输入", tok["input"], "#457b9d"), ("输出", tok["output"], "#c1440e"),
                    ("缓存读", tok["cache_read"], "#8ab0c4"), ("缓存写", tok["cache_creation"], "#e9c46a")]
        maxtok = max(v for _, v, _ in tok_segs) or 1
        eff_unknown_bits = []
        if agg["session_missing_prds"]:
            eff_unknown_bits.append(f'{agg["session_missing_prds"]} 篇无独立 session 归属（含 canonical owner 去重后的变体）')
        unpriced_prds = max(agg["session_known_prds"] - agg["cost_known_prds"], 0)
        if unpriced_prds:
            eff_unknown_bits.append(f'{unpriced_prds} 篇有 session 但成本不可计价')
        efficiency_coverage = (
            f'<div class="warn">⚠️ 效率覆盖：{agg["session_known_prds"]}/{agg["prd_total"]} 篇有 session；'
            f'{"，".join(eff_unknown_bits)}。总 token/耗时/成本只覆盖有 session 的样本，未知样本未按 0 计算。</div>'
            if eff_unknown_bits else
            f'<div style="font-size:12px;color:var(--mut);margin-top:8px">效率覆盖：{agg["session_known_prds"]}/{agg["prd_total"]} 篇有 session，成本可计价 {agg["cost_known_prds"]} 篇。</div>'
        )
        efficiency = f"""
        <section>
          <h2><span class="tag">效率</span>Efficiency — token / 耗时 / 成本</h2>
          <p class="desc">按 PRD 编号归属的 session 累加。成本 = model×token×价目表（opus $5/$25, sonnet $3/$15, haiku $1/$5 每 1M；缓存读 0.1×，写 1.25×）；Codex/GPT 等未匹配模型只统计 token/耗时，成本留空并标注。数据源：~/.claude/projects transcript + ~/.codex/sessions 会话。OTEL 未开时此为文件解析兜底。</p>
          <div class="row">
            <div class="col">{"".join(hbar_row(lab, val, maxtok, col, "") for lab,val,col in tok_segs)}
              <div style="font-size:12px;color:var(--mut);margin-top:8px">token 构成（总 { fmt_tokens(sum(v for _,v,_ in tok_segs)) }）</div></div>
            <div class="col">
              <div class="bar-row"><span class="bar-lab">总成本(估)</span><span class="bar-val" style="width:auto">${agg["cost_usd"]:,.2f}</span></div>
              <div class="bar-row"><span class="bar-lab">总耗时(session跨度)</span><span class="bar-val" style="width:auto">{fmt_dur(agg["elapsed_seconds"])}</span></div>
              <div class="bar-row"><span class="bar-lab">session 总数</span><span class="bar-val" style="width:auto">{agg["sessions"]}</span></div>
            </div>
          </div>
          {"".join(f'<div class="warn">⚠️ 成本口径：{esc(str(cnt))} 个 turn 使用未定价 model <b>{esc(mdl)}</b>，已排除出成本（假设未验证）。</div>' for mdl,cnt in (meta.get("unpriced_models") or {}).items())}
          {efficiency_coverage}
        </section>"""
    else:
        efficiency = f"<section>{_skip_card('efficiency', miss_eff)}</section>"

    # ---- 6-CATEGORY ATTRIBUTION ----
    attr_missing = sum(1 for p in prds if p.get("attribution_report_missing") or p.get("quality_report_missing"))
    attr_parse_issue = sum(1 for p in prds if p.get("attribution_report_parse_issue") or p.get("quality_report_parse_issue"))
    attr_unknown = attr_missing + attr_parse_issue
    attr_known = len(prds) - attr_unknown
    if avail_attr and (agg["categories"] or attr_unknown):
        cat_order = ["input_inaccurate", "skill_harness_weak", "kb_gap", "planning_weak", "pm_preference", "gate_uncovered"]
        cat_total = sum(agg["categories"].values()) or 1
        cat_segs = [(CAT_LABELS[c], agg["categories"].get(c, 0), CAT_COLORS[c]) for c in cat_order if agg["categories"].get(c, 0)]
        cat_bars = "".join(hbar_row(CAT_LABELS[c], agg["categories"].get(c, 0), max(agg["categories"].values()) or 1, CAT_COLORS[c],
                                    f'  ({agg["categories"].get(c,0)/cat_total*100:.0f}%)') for c in cat_order if agg["categories"].get(c, 0))
        attr_body = (f"""<div class="row">
            <div class="col center">{donut(cat_segs, center_label=str(cat_total))}</div>
            <div class="col">{cat_bars}</div>
          </div>
          {legend(cat_segs)}""" if agg["categories"] else
          '<div class="skip">有 review-report 的 PRD 未解析到 active finding；归因分布为空，但不代表缺报告样本无问题。</div>')
        attr_unknown_bits = []
        if attr_missing:
            attr_unknown_bits.append(f'{attr_missing} 篇缺 review-report')
        if attr_parse_issue:
            attr_unknown_bits.append(f'{attr_parse_issue} 篇报告解析告警')
        attr_coverage = (f'<div class="warn">⚠️ 归因覆盖：{attr_known} 篇可归因，{"，".join(attr_unknown_bits)}；未知样本不进入 6 类分布。</div>'
                         if attr_unknown_bits else
                         f'<div style="font-size:12px;color:var(--mut);margin-top:8px">归因覆盖：{attr_known} 篇有 review-report。</div>')
        attribution = f"""
        <section>
          <h2><span class="tag">归因</span>6 类纠错归因分布</h2>
          <p class="desc">每条纠错归且仅归一类。⑤ PM 偏好变化不计 AI 错。单篇缺 review-report 或报告未解析时归因为未知，不按 0 纠错纳入分布。判据详见 references/metrics-spec.md §2。</p>
          {attr_body}
          {attr_coverage}
        </section>"""
    elif not avail_attr:
        attribution = f"<section>{_skip_card('attribution', miss_attr)}</section>"
    else:
        attribution = ""

    # ---- new metric blocks ----
    repeat_block = repeat_error_block(prds, registry)
    qscore_block = quality_score_block(prds, registry)
    density_block = severity_density_block(prds, registry)
    deliver_gate_block = deliver_validation_block(prds, registry)

    # ---- PER-PRD DETAIL TABLE ----
    rows = []
    for p in sorted(prds, key=lambda x: x["prd_id"]):
        if p.get("quality_report_missing"):
            lvl_label = "缺报告"
        elif p.get("quality_report_parse_issue"):
            lvl_label = "解析告警"
        else:
            lvl_label = p.get("quality_level") or "未判定"
        lvl = p.get("quality_level") or "none"
        lvl_cls = lvl if lvl in ("L0", "L1", "L2") else "none"
        sev = p.get("severity") or {"red": 0, "yellow": 0, "green": 0}
        sev_html = "—" if (p.get("quality_report_missing") or p.get("quality_report_parse_issue")) else (
                    f'<span class="dot" style="background:{SEV_COLORS["red"]}"></span>{sev.get("red",0)} '
                    f'<span class="dot" style="background:{SEV_COLORS["yellow"]}"></span>{sev.get("yellow",0)} '
                    f'<span class="dot" style="background:{SEV_COLORS["green"]}"></span>{sev.get("green",0)}')
        if p.get("attribution_report_missing") or p.get("quality_report_missing"):
            cat_html = '<span class="pill none">缺报告</span>'
        elif p.get("attribution_report_parse_issue") or p.get("quality_report_parse_issue"):
            cat_html = '<span class="pill none">解析告警</span>'
        else:
            cat_html = " ".join(f'<span class="dot" style="background:{CAT_COLORS[c]}" title="{esc(CAT_LABELS[c])}"></span>{n}'
                                for c, n in sorted((p.get("category_breakdown") or {}).items(), key=lambda x: -x[1]))
        fnd_details = "".join(
            f'<div class="fnd"><span class="dot" style="background:{CAT_COLORS.get(f.get("category"),"#ccc")}"></span>'
            f'<b>{esc(CAT_LABELS.get(f.get("category"),f.get("category","")).split(" ")[0])}</b> {esc((f.get("source_quote") or "")[:120])}'
            + (f'<div class="fix">→ 改法：{esc(f.get("fix_suggestion"))}</div>' if f.get("fix_suggestion") else "")
            + '</div>'
            for f in p.get("findings", []))
        if p.get("attribution_report_missing") or p.get("quality_report_missing"):
            detail = '<span class="pill none">缺报告</span>'
        elif p.get("attribution_report_parse_issue") or p.get("quality_report_parse_issue"):
            issues = p.get("quality_report_parse_issues") or []
            issue_files = "、".join(esc((it.get("file") or "").split("/")[-1]) for it in issues) or "review-report"
            detail = f'<span class="pill none" title="{issue_files}">解析告警</span>'
        else:
            detail = (f'<details><summary>{len(p.get("findings",[]))} 条 finding</summary>{fnd_details}</details>') if p.get("findings") else "—"
        cost = f'${p["cost_usd"]:,.2f}' if p.get("cost_usd") is not None else '<span title="'+esc(p.get("cost_flag") or "")+'">—</span>'
        tk = p.get("tokens") or {}
        corr_sort = -1 if p.get('correction_count') is None else p.get('correction_count')
        rows.append(f"""<tr>
          <td>{esc(p["prd_id"])}</td>
          <td><span class="pill {lvl_cls}">{esc(lvl_label)}</span></td>
          <td class="num" data-sort="{corr_sort}">{esc(p.get('correction_count') if p.get('correction_count') is not None else '—')}</td>
          <td>{sev_html}</td>
          <td class="num" data-sort="{p.get('writer_reviewer_rounds') or -1}">{esc(p.get('writer_reviewer_rounds') if p.get('writer_reviewer_rounds') is not None else '—')}</td>
          <td>{esc(ad_label_cn.get((p.get("adoption") or {}).get("label"), (p.get("adoption") or {}).get("label","")))}</td>
          <td class="num" data-sort="{tk.get('input') or 0}">{fmt_tokens(tk.get('input'))}/{fmt_tokens(tk.get('output'))}</td>
          <td class="num" data-sort="{p.get('cost_usd') or 0}">{cost}</td>
          <td>{cat_html or '—'}</td>
          <td>{detail}</td>
        </tr>""")
    table = f"""
    <section>
      <h2>每篇 PRD 明细</h2>
      <p class="desc">点表头排序。悬停归因色点看类别。展开 finding 可见完整"改法/建议"（非截断）。</p>
      <table id="tbl"><thead><tr>
        <th>PRD</th><th>层级</th><th>纠错</th><th>严重度</th><th>轮次</th><th>采纳</th>
        <th>token(in/out)</th><th>成本</th><th>归因</th><th>findings</th>
      </tr></thead><tbody>{"".join(rows)}</tbody></table>
    </section>"""

    sort_js = """
    <script>
    document.querySelectorAll('#tbl th').forEach((th,i)=>{th.addEventListener('click',()=>{
      const tb=document.querySelector('#tbl tbody');const rows=[...tb.rows];
      const asc=th.dataset.asc!=='1';th.dataset.asc=asc?'1':'0';
      rows.sort((a,b)=>{const x=a.cells[i],y=b.cells[i];
        const xv=x.dataset.sort!==undefined?parseFloat(x.dataset.sort):x.innerText;
        const yv=y.dataset.sort!==undefined?parseFloat(y.dataset.sort):y.innerText;
        if(typeof xv==='number'&&!isNaN(xv))return asc?xv-yv:yv-xv;
        return asc?String(xv).localeCompare(yv):String(yv).localeCompare(xv);});
      rows.forEach(r=>tb.appendChild(r));});});
    </script>"""

    root = esc(meta.get("root", ""))
    source_panel = data_source_panel(manifest)
    registry_panel = metric_registry_panel(registry)
    return f"""<!DOCTYPE html><html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>PRD 流水线监控报告</title><style>{CSS}</style></head>
<body><div class="wrap">
<header><h1>AI 生成 PRD 流水线 · 监控报告</h1>
<div class="sub">项目根：{root} ｜ {agg['prd_total']} 篇 PRD ｜ 数据来自 collect.py 真实产出（probe 自适应 + review-report + 会话文件）</div></header>
<div class="kpis">{kpi_html}</div>
{source_panel}{quality}{adoption}{efficiency}{attribution}{repeat_block}{qscore_block}{density_block}{deliver_gate_block}{registry_panel}{table}
<footer>由 prd-metrics skill 生成 · 价目表来源 claude-api skill(cached 2026-06-24) · 指标口径见 references/metrics-spec.md</footer>
</div>{sort_js}</body></html>"""


def main():
    if len(sys.argv) < 3:
        sys.stderr.write("usage: render_html.py <metrics.json> <output.html> [metrics.meta.json]\n")
        sys.exit(1)
    src, out = sys.argv[1], sys.argv[2]
    data = load(src)
    if not isinstance(data, list) or not data:
        sys.stderr.write(f"ERROR: {src} is not a non-empty JSON list of PRD records. "
                         f"Refusing to render an empty report.\n")
        sys.exit(2)
    # meta: explicit 3rd arg > sibling .meta.json > sibling metrics.meta.json > minimal
    meta = {}
    cands = []
    if len(sys.argv) >= 4:
        cands.append(sys.argv[3])
    cands += [src.replace(".json", ".meta.json"),
              os.path.join(os.path.dirname(src) or ".", "metrics.meta.json")]
    for cand in cands:
        if cand and os.path.isfile(cand):
            try:
                meta = load(cand)
            except (OSError, json.JSONDecodeError):
                pass
            break
    if not meta:
        meta = {"root": data[0].get("base_id", ""), "unpriced_models": {}}
    html_text = build_html(data, meta)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_text)
    sys.stderr.write(f"wrote {out} ({len(html_text)} bytes) from {len(data)} PRD records\n")


if __name__ == "__main__":
    main()
