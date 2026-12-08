#!/usr/bin/env python3
"""_lib.py — shared parsing/pricing/transcript helpers for prd-metrics.

Originally extracted from the Phase-1 collect.py, then hardened with targeted parser fixes
as real review-report variants exposed false greens/false skips. Shared metric modules call
this one implementation so parser and pricing behavior stays consistent across metrics.

Pure stdlib. No business-line names live here — this is framework code.
"""
import os, re, json, glob


def natural_version_key(value):
    """Natural sort key for versioned artifacts like review-report-v2/v10.

    Lexicographic order puts v10 before v2, which makes "latest quality level" and
    repeat-error version lists lie once a PRD crosses 9 review rounds. Split digit runs
    into integers so v1 < v2 < v10 while keeping non-version text stable.
    """
    return [int(part) if part.isdigit() else part.lower()
            for part in re.split(r"(\d+)", str(value or ""))]

# ---- price table (source: claude-api skill, cached 2026-06-24; per 1M tokens) ----
PRICES = {
    "opus":   {"in": 5.0,  "out": 25.0},
    "sonnet": {"in": 3.0,  "out": 15.0},
    "haiku":  {"in": 1.0,  "out": 5.0},
}
CACHE_READ_MULT = 0.10
CACHE_WRITE_MULT = 1.25  # default 5-minute TTL (transcripts don't record TTL)


def price_family(model):
    """Map a raw transcript model string to a price family, or None if unknown."""
    if not model:
        return None
    m = model.lower()
    if "opus" in m:
        return "opus"
    if "sonnet" in m:
        return "sonnet"
    if "haiku" in m:
        return "haiku"
    return None  # e.g. 'mco-6', '<synthetic>' -> unpriced, must not guess


# PRD id pattern: `PRD-<4-digit-year>-<3-digit-seq>`. Year-agnostic (not hardcoded to one
# year) so the framework works across product lines / years. Overridable via env
# PRD_METRICS_ID_RE for projects whose ids differ.
PRD_RE = re.compile(os.environ.get("PRD_METRICS_ID_RE", r"PRD-\d{4}-\d{3}"))

REVIEW_PARSE_OK_STATUSES = {"ok", "no_active_findings"}


def review_parse_issues(report_meta):
    """Return report-meta entries whose findings count is unknown, not truly zero."""
    return [m for m in (report_meta or [])
            if m.get("parse_status") and m.get("parse_status") not in REVIEW_PARSE_OK_STATUSES]


# ---- 6-category attribution -------------------------------------------------
_ATTR_RULES = [
    ("pm_preference",     r"PM\s*定|PM\s*改|偏好|主观意图|需确认:?产品|需人定", None),
    ("gate_uncovered",    r"重犯|第\s*[0-9一二三四五六七八九十]+\s*次|同类错|闸(?:门)?未|gate|again|未进\s*qualityGate", None),
    ("kb_gap",            r"KB\s*(?:未|无|缺|过期|不一致)|过期\s*KB|KB\s*记录|知识库\s*(?:未|无|缺|过期|不一致)|未表态|无记录|未收录|待补|尚未沉淀", None),
    ("input_inaccurate",  r"extract\s*(?:自称|漏|误)|上游|甩出|当\s*\[?需确认|需求表述|输入(?:不准|有误)|喂给", None),
    ("skill_harness_weak",
     r"误读|误\s*attribution|误attribution|造假|code-?fact|过度声明|自相矛盾|与.{0,8}矛盾|方向可能反|方向反|虚标"
     r"|泄漏|泄露|技术词|技术术语|类名|含\s*(?:DAO|SQL|worker|id)|码空间|溯源(?:含|稍弱|排)|可换纯?业务语言|去技术化|措辞",
     None),
    ("planning_weak",     r"未穷尽|不穷尽|漏|未覆盖|缺失|未枚举|遗漏|未想|未扫|竞态|未落|未闭环|未确认|补.{0,6}追问|复核|顺序可调|未写|未交代|衔接", r"D4|D5|D7|D8|L1|L2|结构"),
]

_DIM_IN_TEXT_RE = re.compile(r"\bD[0-9]\b|L[0-2]-[0-9]+|STK[0-9]|LIM[0-9]|CN[0-9]|SM[0-9]|COMP[0-9]|DISP[0-9]|AUTH|AMEND|OWN?\b|E[0-9]|P[0-9]{1,2}\b|M1[0-9]|T[0-9]")
_DIM_KEYWORD_FALLBACKS = [
    ("D2", re.compile(r"措辞|业务语言|技术词|技术术语|file:line|类名|接口名|字段名|去技术化")),
    ("D4", re.compile(r"维度分解|需求维度|拆分轴|类型判定")),
    ("D9", re.compile(r"按钮|控件|页面|交互|红字|字段|表单|入口|列表|弹窗|可开工")),
    ("D6", re.compile(r"知识库变更|知识沉淀|§9|一致性|衔接")),
    ("D5", re.compile(r"遗漏|漏改|漏写|边界|互斥|不冲突|保留原")),
]


def classify_finding(finding):
    """Return (category, signal) for one finding dict."""
    text = finding.get("text", "") or ""
    dim_field = finding.get("dimension", "") or ""
    sev_raw = finding.get("severity_raw", "") or ""
    dim_codes = set(_DIM_IN_TEXT_RE.findall(dim_field + " " + text))
    dim = dim_field + " " + " ".join(sorted(dim_codes))
    hay = f"{text} {dim} {sev_raw}"
    for cat, kw, dimpat in _ATTR_RULES:
        kw_hit = re.search(kw, hay, re.I)
        dim_ok = True if dimpat is None else bool(re.search(dimpat, dim, re.I))
        if kw_hit and dim_ok:
            return cat, kw_hit.group(0)
        if dimpat is not None and re.search(dimpat, dim, re.I) and not kw_hit:
            return cat, "dim:" + (re.search(dimpat, dim, re.I).group(0))
    return "planning_weak", "default(unmatched)"


# ---- severity normalization -------------------------------------------------
def norm_severity(raw):
    if raw is None:
        return None
    s = str(raw)
    compact = re.sub(r"[\s`*_\[\]【】()（）:：\-]+", "", s).upper()
    if ("🔴" in s or "严重" in s or "SEVERE" in s.upper() or "HIGH" in s.upper()
            or "必修" in s or "MUST" in s.upper() or "must-fix" in s.lower()
            or "阻塞" in s or compact in ("P0", "P1", "S0", "S1", "高", "重", "RED", "BLOCKER")):
        return "red"
    if ("🟡" in s or "一般" in s or "MEDIUM" in s.upper() or "MED" in s.upper()
            or compact in ("P2", "S2", "中", "YELLOW")):
        return "yellow"
    if ("🟢" in s or "提醒" in s or "LOW" in s.upper() or "SHOULD" in s.upper()
            or "nit" in s.lower() or "建议" in s or compact in ("P3", "S3", "低", "轻", "GREEN")):
        return "green"
    return None


_INLINE_SEV_RE = re.compile(
    r"(?:\[\s*(严重|一般|提醒|高|中|低|P[0-3]|S[0-3])\s*\]|【\s*([重中轻高低]|P[0-3]|S[0-3])\s*】|\b(SEVERE|HIGH|MEDIUM|MED|LOW|MUST(?:-?FIX)?|SHOULD)\b)",
    re.I,
)


def _severity_token(text):
    """Return the first explicit severity token in a free-form cell/line."""
    if not text:
        return None
    m = _INLINE_SEV_RE.search(text)
    if not m:
        return None
    return next((g for g in m.groups() if g), m.group(0))


def _clean_finding_text(text):
    text = re.sub(r"<br\s*/?>", " ", text, flags=re.I)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\*\*|__", "", text)
    text = re.sub(r"^\s*[-*]?\s*\d*\.?\s*", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _infer_dimension(*texts, keyword_fallback=True):
    """Infer a compact dimension/factor label from heading/body text.

    Older review reports often put dimensions in prose headings such as
    `HIGH-2 ...（D1/D6）` or `## D1 findings` instead of a table column. Keeping
    correction counts unchanged, this fills the dimension field so trend analysis
    can attribute repeated issues to the right quality gate.
    """
    seen = []
    hay = " ".join(t or "" for t in texts)
    for token in _DIM_IN_TEXT_RE.findall(hay):
        if token not in seen:
            seen.append(token)
    if not seen and keyword_fallback:
        for dim, pattern in _DIM_KEYWORD_FALLBACKS:
            if pattern.search(hay):
                seen.append(dim)
                break
    return "/".join(seen)


def parse_level(text):
    """Extract quality level L0/L1/L2 from the report header. None if absent."""
    m = re.search(r"质量层级[^\n：:]*[：:]\s*[*_\s]*?(L[0-2])\b", text)
    if m:
        return m.group(1)
    m = re.search(r"层级判定[^\n：:]*[：:]\s*[*_\s]*?(L[0-2])\b", text)
    if m:
        return m.group(1)
    m = re.search(r"Quality\s*Judgment[^\n:：]*[:：]\s*[*_\s]*?(L[0-2])\b", text, re.I)
    if m:
        return m.group(1)
    m = re.search(r"\bVerdict\b[^\n:：]*[:：]\s*[*_\s]*?(L[0-2])\b", text, re.I)
    if m:
        return m.group(1)
    m = re.search(r"\bLevel\s*[:：]\s*[*_\s]*?(L[0-2])\b", text)
    if m:
        return m.group(1)
    return None


def _split_table_row(line):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    return cells


def _clean_header_cell(value):
    return re.sub(r"[\s`*_（）()：:]+", "", str(value or "")).lower()


def _table_col_idx(header, *names, exact=False, exclude=()):
    for idx, h in enumerate(header):
        raw = str(h or "")
        clean = _clean_header_cell(raw)
        if any(token in raw or token in clean for token in exclude):
            continue
        for n in names:
            needle = _clean_header_cell(n)
            if (exact and clean == needle) or (not exact and needle in clean):
                return idx
    return None


def _findings_table_columns(header):
    id_i = _table_col_idx(header, "ID", "编号", "序号")
    sev_i = _table_col_idx(header, "Severity", "严重度", "严重", "等级", "级别", "优先级", "类型")
    direct_find_i = _table_col_idx(header, "Finding", "发现", "问题描述", "缺陷描述", "审查问题")
    if direct_find_i is None:
        direct_find_i = _table_col_idx(header, "问题", "缺陷", exact=True)
    result_i = _table_col_idx(header, "结论", "结果")
    loc_i = _table_col_idx(header, "Location", "位置", "章节", "落点")
    dim_i = _table_col_idx(header, "Dimension", "维度")
    advice_i = _table_col_idx(header, "修复建议", "处理建议", "建议", "Suggestion", "Action")
    # `结论` is too broad: review-round tables like
    # `| ID | 严重度 | 上轮问题 | v2 落点 | 结论 |` use it for "fixed/not fixed".
    # Treat a `结论/结果` column as the finding text only when the table also has
    # the canonical findings-table anchors (severity + dimension + location).
    result_is_finding = (result_i is not None and sev_i is not None
                         and dim_i is not None and loc_i is not None)
    find_i = direct_find_i if direct_find_i is not None else (result_i if result_is_finding else None)
    return {"id": id_i, "severity": sev_i, "finding": find_i,
            "result": result_i, "location": loc_i, "dimension": dim_i,
            "advice": advice_i}


def _looks_like_table_header(line):
    return line.lstrip().startswith("|") and not re.match(r"^\s*\|[\s:|-]+\|\s*$", line)


def _looks_like_findings_table_header(line):
    if not _looks_like_table_header(line):
        return False
    cols = _findings_table_columns(_split_table_row(line))
    return cols["id"] is not None and cols["severity"] is not None and cols["finding"] is not None


def _row_cell(row, idx, default=""):
    return row[idx] if idx is not None and idx < len(row) else default


def _is_data_row_id(value):
    if value is None:
        return False
    cleaned = re.sub(r"\s+", "", str(value))
    if not cleaned:
        return False
    if re.match(r"^[\s:|-]+$", cleaned):
        return False
    return not _clean_header_cell(cleaned) in ("id", "编号", "序号")


def _is_empty_finding(s):
    if not s:
        return True
    stripped = re.sub(r"[。.\s、,，;；:：]+$", "", s).strip()
    return stripped in ("无", "none", "None", "N/A")


def _is_non_finding(text, severity_raw=None):
    """Return True for audit/recap rows that are not active Reviewer corrections."""
    hay = f"{severity_raw or ''} {text or ''}"
    if re.search(r"非\s*缺陷|不是\s*缺陷|不算\s*缺陷|非\s*findings?", hay, re.I):
        return True
    if norm_severity(severity_raw) is None and re.search(r"✅\s*修好|已修复|已修好", hay):
        return True
    stripped = re.sub(r"\s+", "", text or "")
    return stripped in ("✅修好", "已修复", "已修好", "修好")


def _parse_findings_table(text):
    """Strategy A: a `| ID | ...Severity... | ... | Finding |` markdown table."""
    lines = text.splitlines()
    findings = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if _looks_like_findings_table_header(line):
            header = _split_table_row(line)
            cols = _findings_table_columns(header)
            sev_i = cols["severity"]
            find_i = cols["finding"]
            if cols["id"] is None or sev_i is None or find_i is None:
                i += 1
                continue
            j = i + 1
            if j < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[j]):
                j += 1
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                row = _split_table_row(lines[j])
                if len(row) >= len(header) and not re.match(r"^[\s:|-]+$", lines[j].strip().strip("|")):
                    fid = _row_cell(row, cols["id"], None)
                    if _is_data_row_id(fid):
                        sev_raw = _row_cell(row, sev_i, None)
                        find_txt = _row_cell(row, find_i, "")
                        advice_txt = _row_cell(row, cols["advice"], "").strip()
                        loc_txt = _row_cell(row, cols["location"], "")
                        dim_txt = _row_cell(row, cols["dimension"], "")
                        find_txt = find_txt.strip()
                        if (advice_txt and find_txt and not _is_empty_finding(advice_txt)
                                and not re.search(r"建议|Suggestion|Fix", find_txt, re.I)):
                            find_txt = f"{find_txt} 建议：{advice_txt}"
                        if (find_txt and not _is_empty_finding(find_txt)
                                and not _is_non_finding(find_txt, sev_raw)):
                            if not dim_txt:
                                dim_txt = _infer_dimension(find_txt, loc_txt)
                            findings.append({
                                "id": fid,
                                "severity": norm_severity(sev_raw),
                                "severity_raw": sev_raw,
                                "location": loc_txt,
                                "dimension": dim_txt,
                                "text": find_txt,
                            })
                j += 1
            i = j
        else:
            i += 1
    return findings


def _parse_dimension_conclusion_table(text):
    """Strategy B: review tables like `| 维度 | 结论 |` where findings live in the conclusion cell.

    Some real review reports summarize D1-D6 in a dimension/result table instead of the
    canonical Findings table. Count only rows with an explicit severity token (must-fix,
    should, [一般], etc.) so PASS/checklist rows do not become false findings.
    """
    lines = text.splitlines()
    findings = []
    seen = set()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("|") and ("维度" in line or "Dimension" in line) and any(n in line for n in ("结论", "Result", "核验")):
            header = _split_table_row(line)

            def col_idx(*names):
                for idx, h in enumerate(header):
                    for n in names:
                        if n.lower() in h.lower():
                            return idx
                return None
            dim_i = col_idx("维度", "Dimension")
            result_i = col_idx("结论", "Result", "核验")
            j = i + 1
            if j < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[j]):
                j += 1
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                row = _split_table_row(lines[j])
                if len(row) >= len(header) and result_i is not None and result_i < len(row):
                    raw = row[result_i]
                    sev_raw = _severity_token(raw)
                    if sev_raw:
                        txt = _clean_finding_text(raw)
                        if (txt and not _is_empty_finding(txt)
                                and not _is_non_finding(txt, sev_raw) and txt not in seen):
                            seen.add(txt)
                            findings.append({"id": None,
                                             "severity": norm_severity(sev_raw),
                                             "severity_raw": sev_raw,
                                             "location": "",
                                             "dimension": row[dim_i] if dim_i is not None and dim_i < len(row) else "",
                                             "text": txt})
                j += 1
            i = j
        else:
            i += 1
    return findings


def _parse_inline_severity_items(text):
    """Strategy E: free-form bullets/paragraphs with explicit `[严重]` / `[一般]` / `[提醒]` tags.

    This catches reviewer prose such as `**[一般] BR-3.3 ...**` under a `D1 findings`
    paragraph. To avoid double-counting recap sections, ignore content after `## 总判`.
    """
    scan_text = re.split(r"^##\s*总判\b", text, maxsplit=1, flags=re.M)[0]
    findings = []
    seen = set()
    current_dim = ""
    for line in scan_text.splitlines():
        heading = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if heading:
            current_dim = _infer_dimension(heading.group(1))
            continue
        if not _INLINE_SEV_RE.search(line):
            continue
        if re.search(r"无\s*(?:新增)?\s*(?:严重|一般|提醒|阻塞|finding|缺陷|severe|high|medium|med|low|red|yellow|green)", line, re.I):
            continue
        sev_raw = _severity_token(line)
        txt = _clean_finding_text(line)
        if not txt or _is_empty_finding(txt) or _is_non_finding(txt, sev_raw):
            continue
        key = re.sub(r"\W+", "", txt.lower())[:160]
        if key in seen:
            continue
        seen.add(key)
        findings.append({"id": None,
                         "severity": norm_severity(sev_raw),
                         "severity_raw": sev_raw,
                         "location": "",
                         "dimension": _infer_dimension(txt, keyword_fallback=False) or current_dim or _infer_dimension(txt),
                         "text": txt})
    return findings


def _parse_emoji_headings(text):
    """Strategy B: `### 🔴 HIGH-1 — ...` style headings (PRD-003)."""
    findings = []
    for m in re.finditer(r"^#{2,4}\s*(?:✅\s*)?(🔴|🟡|🟢)\s*([^\n]+)$", text, re.M):
        emoji, title = m.group(1), m.group(2).strip()
        findings.append({
            "id": None,
            "severity": norm_severity(emoji),
            "severity_raw": emoji,
            "location": "",
            "dimension": _infer_dimension(title),
            "text": title,
        })
    return findings


def _has_only_nonfinding_table(text):
    """True when a canonical findings table exists but every populated row is non-active.

    Examples: rows explicitly marked `非缺陷`, `已修复`, or placeholder `无`. This is
    stronger evidence than a generic sentence like "无 severe finding".
    """
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not _looks_like_findings_table_header(line):
            i += 1
            continue
        header = _split_table_row(line)
        cols = _findings_table_columns(header)
        sev_i = cols["severity"]
        find_i = cols["finding"]
        if cols["id"] is None or find_i is None:
            i += 1
            continue
        j = i + 1
        if j < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[j]):
            j += 1
        populated = 0
        active = 0
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            row = _split_table_row(lines[j])
            if len(row) >= len(header) and not re.match(r"^[\s:|-]+$", lines[j].strip().strip("|")):
                fid = _row_cell(row, cols["id"], None)
                if _is_data_row_id(fid):
                    sev_raw = _row_cell(row, sev_i, None)
                    find_txt = _row_cell(row, find_i, "")
                    find_txt = find_txt.strip()
                    if find_txt and not _is_empty_finding(find_txt):
                        populated += 1
                        if not _is_non_finding(find_txt, sev_raw):
                            active += 1
            j += 1
        if populated and active == 0:
            return True
        i = j
    return False


def _has_no_active_finding_evidence(text):
    """Return True when the report explicitly says there are no active/new findings.

    This is intentionally separate from "parser found zero rows": zero parsed rows can mean
    either a clean incremental review or a parser miss. Only explicit no-new/no-active text
    lets downstream metrics treat the count as a real 0.
    """
    if not text:
        return False
    if _has_only_nonfinding_table(text):
        return True
    patterns = [
        r"无\s*(?:新增)?\s*(?:active|new|open)?\s*(?:finding|findings|缺陷|问题)",
        r"无\s*新增\s*(?:严重|一般|提醒|阻塞|severe|high|medium|med|low|red|yellow|green)\s*(?:[/、和及或与]*\s*(?:严重|一般|提醒|阻塞|severe|high|medium|med|low|red|yellow|green))*\s*(?:finding|findings|缺陷|问题)",
        r"(?:finding|findings|问题)\s*全部\s*(?:修复|收口|关闭)",
        r"无\s*(?:新增)?\s*回归",
        r"Action\s*items?\s*for\s*Writer\s*[:：]?\s*0\b",
        r"Action\s*items?\s*[:：]?\s*0\b",
        r"0\s*项\s*(?:待修|待改|Action|action)",
    ]
    return any(re.search(pat, text, re.I) for pat in patterns)


def _has_unparsed_finding_cues(text):
    """Heuristic cue that a report contains a findings section/table we failed to parse."""
    if not text:
        return False
    cues = [
        r"^#{1,6}\s+.*\bFindings?\b",
        r"^#{1,6}\s+.*(?:发现|问题|纠错|修复|复查)",
        r"(?:必须|建议)修复|Must-?fix|Nits?",
        r"^\s*\|.*(?:\bID\b|编号|序号).*(?:Finding|发现|问题|结论|核验|建议)",
    ]
    return any(re.search(pat, text, re.I | re.M) for pat in cues)


def _iter_sections(text):
    """Yield (heading_text, body_text) for each ##/### section in the document."""
    matches = list(re.finditer(r"^(#{2,4})\s*(.+?)\s*$", text, re.M))
    for idx, m in enumerate(matches):
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        yield m.group(2), text[start:end]


def _extract_items(body):
    """Pull discrete finding items from a fix-section body."""
    items = []
    seen = set()
    consumed_spans = []
    for m in re.finditer(r"^\s*\d+\.\s*(\S.*)$", body, re.M):
        title = m.group(1).strip()
        title = re.sub(r"\*\*", "", title).strip()
        if title and title not in seen:
            seen.add(title)
            items.append(title)
            consumed_spans.append((m.start(), m.end()))
    for m in re.finditer(r"^\s*[-*]?\s*\*\*(.+?)\*\*", body, re.M):
        if any(s <= m.start() < e for s, e in consumed_spans):
            continue
        title = m.group(1).strip()
        if title and title not in seen:
            seen.add(title)
            items.append(title)
    return items


def _classify_fix_heading(heading):
    """Return 'red' | 'green' | None for a section heading."""
    h = re.sub(r"^\s*\d+\.\s*", "", heading).strip()
    if re.match(r"(必修问题|必须修复|Must-?fix)", h, re.I):
        return "red"
    if re.match(r"(建议问题|建议修复|Nit)", h, re.I):
        return "green"
    return None


_SEV_TAG_RE = re.compile(r"\[\s*(SEVERE|HIGH|MEDIUM|MED|LOW)\b|【\s*([重中轻])", re.I)


def _item_severity(title, section_default):
    m = _SEV_TAG_RE.search(title)
    if not m:
        return section_default
    tag = (m.group(1) or "").upper()
    cn = m.group(2) or ""
    if tag in ("SEVERE", "HIGH") or cn == "重":
        return "red"
    if tag in ("MEDIUM", "MED") or cn == "中":
        return "yellow"
    if tag == "LOW" or cn == "轻":
        return "green"
    return section_default


def _parse_prose_sections(text):
    """Strategy C: section-scoped must-fix / suggested-fix blocks."""
    findings = []
    for heading, body in _iter_sections(text):
        sev = _classify_fix_heading(heading)
        if sev is None:
            continue
        for title in _extract_items(body):
            if _is_empty_finding(title):
                continue
            findings.append({"id": None,
                             "severity": _item_severity(title, sev),
                             "severity_raw": heading.strip(),
                             "location": "", "dimension": _infer_dimension(title, heading), "text": title})
    return findings


def _parse_bold_label_severity(text):
    """Strategy D: `**严重**：无` / `**一般（…）**：` / `**提醒（…）**：` labels."""
    section_body = None
    for heading, body in _iter_sections(text):
        if re.match(r"(Findings|问题清单|问题)\b", heading.strip(), re.I) or "Findings" in heading:
            section_body = body
            break
    if section_body is None:
        return []
    findings = []
    label_re = re.compile(r"\*\*(严重|一般|提醒)[^*]*\*\*\s*[:：]\s*(.*)", re.M)
    sev_map = {"严重": "red", "一般": "yellow", "提醒": "green"}
    matches = list(label_re.finditer(section_body))
    for idx, m in enumerate(matches):
        sev = sev_map[m.group(1)]
        inline = m.group(2).strip()
        block_start = m.end()
        block_end = matches[idx + 1].start() if idx + 1 < len(matches) else len(section_body)
        block = section_body[block_start:block_end]
        items = [t.strip() for t in re.findall(r"^\s*\d+\.\s*(\S.*)$", block, re.M)]
        if not items:
            if inline and not _is_empty_finding(inline):
                items = [inline]
        for it in items:
            it = re.sub(r"\*\*", "", it).strip()
            if it and not _is_empty_finding(it):
                findings.append({"id": None, "severity": sev, "severity_raw": m.group(1),
                                 "location": "", "dimension": _infer_dimension(it), "text": it})
    return findings


# ---- fix_suggestion extraction (Phase-2 task 3.2) --------------------------
# Pull the FULL "建议/改成什么" text for a finding — not a 120-char truncation.
# Two shapes: emoji-heading reports keep the fix on a `- **建议**：…` bullet inside the
# finding block; table reports fold it into the Finding cell after a 建议/fix marker.
# The keyword and the colon may be separated by markdown bold markers / whitespace
# (`- **建议**：…`), so we allow `*_ ` between the keyword and the `：/:`.
_FIX_MARKER_RE = re.compile(
    r"(?:建议|改为|应改|修复建议|Fix|Suggestion|改成)\s*[*_\s]*[：:]\s*(.+)", re.I | re.S)
# inline fallback: a `建议<verb>…` clause with no colon (e.g. "建议增\"已过期\"终态…"),
# common when the suggestion is folded into the finding sentence rather than a labeled line.
# Anchored to 建议 + a CJK char so "建议问题"(heading) / "提为建议必做" don't trigger falsely;
# captures to the end of the clause (sentence-final punctuation or end of text).
_FIX_INLINE_RE = re.compile(r"建议([一-鿿“\"].+)", re.S)


def extract_fix_suggestion(text):
    """Given a finding's full source text/block, return the complete fix-suggestion string
    (everything after the 建议/Fix marker up to the next bullet/blank line, whitespace-
    collapsed) or '' if none. NOT truncated — the whole suggestion body is captured.

    When the block has multiple `- **建议**：` bullets (one per finding in an emoji report),
    only the FIRST is returned by the caller-scoped body; here we stop at the next top-level
    `- **` bullet so a suggestion doesn't bleed into the next finding's 位置/问题 lines.
    Falls back to an inline `建议<verb>…` clause when there is no colon-delimited marker."""
    if not text:
        return ""
    m = _FIX_MARKER_RE.search(text)
    if not m:
        # inline fallback, but skip the heading word "建议问题/建议修复" (not a suggestion body)
        m2 = _FIX_INLINE_RE.search(text)
        if not m2 or re.match(r"(问题|修复)", m2.group(1)):
            return ""
        tail = "建议" + m2.group(1)
        tail = re.sub(r"^建议", "", tail)
    else:
        tail = m.group(1)
    # cut at the next markdown bullet that starts a new labeled line (- **位置** / - **问题**
    # / - **建议** / a new heading), so we grab exactly this finding's full suggestion.
    cut = re.search(r"\n\s*(?:- \*\*|#{2,4}\s)", tail)
    if cut:
        tail = tail[:cut.start()]
    tail = re.sub(r"\s+", " ", tail).strip()
    tail = re.sub(r"^[*\-\s：:]+", "", tail).strip()
    return tail


def parse_review_report(path):
    """Parse one review-report .md into level + findings list.
    Tries table -> dimension table -> emoji -> prose-sections -> bold-label -> inline tags,
    keeping the first non-empty.
    For emoji reports each finding also gets fix_suggestion mined from its block body."""
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return {"level": None, "findings": [], "parse_status": "unreadable"}
    level = parse_level(text)
    strategy = "none"
    for strat_name, fn in (("table", _parse_findings_table),
                           ("dimension_table", _parse_dimension_conclusion_table),
                           ("emoji", _parse_emoji_headings),
                           ("prose", _parse_prose_sections),
                           ("bold_label", _parse_bold_label_severity),
                           ("inline_severity", _parse_inline_severity_items)):
        findings = fn(text)
        if findings:
            strategy = strat_name
            break
    else:
        findings, strategy = [], "none"
    if findings:
        status = "ok"
    elif _has_no_active_finding_evidence(text):
        status = "no_active_findings"
    elif _has_unparsed_finding_cues(text):
        status = "findings_unparsed"
    else:
        status = "no_findings_parsed"
    # attach fix_suggestion. For emoji/heading reports the fix lives in the block body
    # under the heading; for table reports it may be inside the Finding cell text.
    _attach_fix_suggestions(text, findings, strategy)
    for fd in findings:
        fd["source_file"] = os.path.relpath(path)
    return {"level": level, "findings": findings, "parse_status": status, "parse_strategy": strategy}


def _attach_fix_suggestions(text, findings, strategy):
    """Populate each finding['fix_suggestion'] with the FULL fix text.
    - table/prose/bold_label: the finding text itself may carry a 建议：… tail.
    - emoji: the fix sits on a `- **建议**：…` line within the finding's heading block,
      so we walk sections and match the finding title to its block."""
    # default: mine the finding's own text
    for fd in findings:
        fd["fix_suggestion"] = extract_fix_suggestion(fd.get("text", "") or "")
    if strategy != "emoji":
        return
    # emoji: map each heading block body, then extract the 建议 bullet from it
    sections = list(_iter_sections(text))
    for fd in findings:
        title = (fd.get("text") or "").strip()
        for heading, body in sections:
            if title and title in heading:
                fix = extract_fix_suggestion(body)
                if fix:
                    fd["fix_suggestion"] = fix
                break


# ---- metrics.md: Writer-Reviewer round count -------------------------------
def parse_rounds(path):
    """Extract Writer-Reviewer round count from a process/metrics.md. None if absent."""
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return None
    m = re.search(r"Writer-?Reviewer\s*轮次\s*[|｜]\s*(\d+)", text)
    if m:
        return int(m.group(1))
    m = re.search(r"轮次\s*[:：]\s*(\d+)", text)
    if m:
        return int(m.group(1))
    return None


# ---- meta.yaml: adoption status --------------------------------------------
def parse_status(path):
    """Read the `status:` field from a meta.yaml (plain scan, no yaml dep). None if absent."""
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                m = re.match(r"^\s*status\s*:\s*(.+?)\s*$", line)
                if m:
                    return m.group(1).strip()
    except OSError:
        pass
    return None


def adoption_from(prd_id, status, root):
    """Derive an adoption proxy signal. Returns (label, evidence)."""
    label, evidence = "unknown", []
    if status:
        s = status.lower()
        if "deliver" in s:
            label = "delivered"
            evidence.append(f"meta.status={status}")
        elif "progress" in s or "extract" in s:
            label = "in_progress"
            evidence.append(f"meta.status={status}")
        else:
            evidence.append(f"meta.status={status}")
    final_doc = os.path.join(root, "docs", "prd", prd_id, "deliver", "final.md")
    if os.path.isfile(final_doc):
        if label in ("unknown", "in_progress"):
            label = "delivered"
        evidence.append("deliver/final.md exists")
    final_dir = os.path.join(root, "docs", "prd", prd_id + "-final")
    if os.path.isdir(final_dir):
        if label in ("unknown", "in_progress"):
            label = "finalized_rerun"
        evidence.append(f"{prd_id}-final/ exists")
    return label, evidence


# ---- transcripts / sessions: token / time / cost aggregation ---------------
def transcript_dir(root):
    """Claude stores transcripts under ~/.claude/projects/<slug>/ where slug is the
    absolute project path with every non-alphanumeric char replaced by '-'. Derived."""
    abspath = os.path.abspath(root)
    slug = re.sub(r"[^A-Za-z0-9]", "-", abspath)
    projects = os.path.join(os.path.expanduser("~"), ".claude", "projects")
    exact = os.path.join(projects, slug)
    if os.path.isdir(exact):
        return exact
    leaf = re.sub(r"[^A-Za-z0-9]", "-", os.path.basename(abspath.rstrip(os.sep)))
    cands = [d for d in glob.glob(os.path.join(projects, "*" + leaf))
             if os.path.isdir(d)]
    if len(cands) == 1:
        return cands[0]
    return exact


def _transcript_file_specs(source):
    """Normalize transcript/session source shapes to [(provider, file), ...].

    Backward compatible inputs:
    - str dir: legacy Claude transcript directory
    - dict: probe.py's transcripts manifest with providers.{claude,codex}.files
    - list/tuple: explicit files, provider inferred from path
    """
    specs = []
    if isinstance(source, dict):
        providers = source.get("providers") or {}
        for provider, pdata in providers.items():
            for fpath in pdata.get("files") or []:
                specs.append((provider, fpath))
        if not specs:
            for fpath in source.get("files") or []:
                provider = "codex" if f"{os.sep}.codex{os.sep}" in fpath else "claude"
                specs.append((provider, fpath))
    elif isinstance(source, (list, tuple)):
        for fpath in source:
            provider = "codex" if f"{os.sep}.codex{os.sep}" in fpath else "claude"
            specs.append((provider, fpath))
    else:
        tdir = source
        specs = [("claude", fpath) for fpath in sorted(glob.glob(os.path.join(tdir, "*.jsonl")))]

    seen = set()
    out = []
    for provider, fpath in specs:
        key = (provider, os.path.abspath(fpath))
        if key in seen:
            continue
        seen.add(key)
        out.append((provider, fpath))
    return out


def _new_tx_agg():
    return {
        "sessions": 0, "assistant_turns": 0,
        "input_tokens": 0, "output_tokens": 0,
        "cache_read_tokens": 0, "cache_creation_tokens": 0,
        "cost_usd": 0.0, "cost_priced_turns": 0, "cost_unpriced_turns": 0,
        "ts_min": None, "ts_max": None,
        "providers": {},
    }


def _iso_to_epoch(ts):
    """Parse an ISO-8601 timestamp (with trailing Z) to epoch seconds, or None."""
    if not ts:
        return None
    try:
        import datetime as _dt
        t = ts.replace("Z", "+00:00")
        return _dt.datetime.fromisoformat(t).timestamp()
    except (ValueError, TypeError):
        return None


def _add_ts(agg, ts):
    if ts is None:
        return
    agg["ts_min"] = ts if agg["ts_min"] is None else min(agg["ts_min"], ts)
    agg["ts_max"] = ts if agg["ts_max"] is None else max(agg["ts_max"], ts)


def _add_turn_cost(agg, unpriced, model, it, ot, cr, cc):
    fam = price_family(model)
    if fam is None:
        agg["cost_unpriced_turns"] += 1
        if model:
            unpriced[model] = unpriced.get(model, 0) + 1
        return
    p = PRICES[fam]
    turn_cost = (
        it * p["in"]
        + cr * p["in"] * CACHE_READ_MULT
        + cc * p["in"] * CACHE_WRITE_MULT
        + ot * p["out"]
    ) / 1_000_000.0
    agg["cost_usd"] += turn_cost
    agg["cost_priced_turns"] += 1


def _scan_claude_rows(fpath):
    prd_counts = {}
    rows = []
    try:
        with open(fpath, encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                rows.append(obj)
                for mm in PRD_RE.findall(line):
                    prd_counts[mm] = prd_counts.get(mm, 0) + 1
    except OSError:
        return {}, []
    return prd_counts, rows


def _scan_codex_rows(fpath):
    prd_counts = {}
    rows = []
    current_model = None
    try:
        with open(fpath, encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                for mm in PRD_RE.findall(line):
                    prd_counts[mm] = prd_counts.get(mm, 0) + 1
                payload = obj.get("payload") or {}
                if obj.get("type") in ("session_meta", "turn_context"):
                    current_model = payload.get("model") or current_model
                if obj.get("type") == "event_msg" and payload.get("type") == "token_count":
                    info = payload.get("info") or {}
                    usage = info.get("last_token_usage") or {}
                    total = sum((usage.get(k) or 0) for k in (
                        "input_tokens", "cached_input_tokens", "cache_write_input_tokens",
                        "output_tokens", "reasoning_output_tokens"))
                    if total > 0:
                        rows.append({"timestamp": obj.get("timestamp"), "usage": usage,
                                     "response_id": payload.get("response_id") or info.get("response_id"),
                                     "model": current_model})
                else:
                    rows.append({"timestamp": obj.get("timestamp"), "usage": None,
                                 "model": current_model})
    except OSError:
        return {}, []
    return prd_counts, rows


def _codex_usage_parts(usage):
    """Map Codex token_count usage to the Claude-shaped token buckets.

    Codex records cached/cache-write tokens as subsets of input_tokens, while Claude's
    message.usage exposes uncached input/cache-read/cache-write as separate buckets. Keep
    the public metric shape consistent by subtracting the cache subsets from input.
    """
    input_total = usage.get("input_tokens") or 0
    cache_read = usage.get("cached_input_tokens") or 0
    cache_write = usage.get("cache_write_input_tokens") or 0
    uncached_input = max(input_total - cache_read - cache_write, 0)
    output = usage.get("output_tokens") or 0
    return uncached_input, output, cache_read, cache_write


def dedupe_usage_rows(rows, provider):
    """Aggregate usage only; never discard original transcript content blocks.

    Same response id may carry cumulative snapshots: use field maxima and expose
    conflicts. Missing response ids remain observed, explicitly not deduplicated.
    """
    kept, indexes = [], {}
    coverage = {"usage_rows": 0, "duplicates": 0, "unique_responses": 0,
                "unidentified_rows": 0, "conflicting_snapshots": 0}
    for obj in rows:
        if provider == "codex":
            message, usage = obj, obj.get("usage") or {}
            response = obj.get("response_id")
        else:
            if obj.get("type") != "assistant":
                continue
            message = obj.get("message") or {}
            usage = message.get("usage") or {}
            response = message.get("id") or obj.get("response_id")
        if not usage:
            continue
        coverage["usage_rows"] += 1
        # A session id prevents equal provider response names in different runs colliding.
        key = (obj.get("sessionId") or obj.get("session_id"), response) if response else None
        if key is not None and key in indexes:
            coverage["duplicates"] += 1
            old = kept[indexes[key]]
            old_usage = old["usage"] if provider == "codex" else old["message"]["usage"]
            if old_usage != usage:
                coverage["conflicting_snapshots"] += 1
                for name, value in usage.items():
                    if isinstance(value, (int, float)) and not isinstance(value, bool):
                        old_usage[name] = max(old_usage.get(name) or 0, value)
            continue
        copy = dict(obj)
        if provider == "codex":
            copy["usage"] = dict(usage)
        else:
            copy["message"] = dict(message, usage=dict(usage))
        if key is None:
            coverage["unidentified_rows"] += 1
        else:
            indexes[key] = len(kept)
            coverage["unique_responses"] += 1
        kept.append(copy)
    coverage["dedup_complete"] = bool(coverage["usage_rows"] and not coverage["unidentified_rows"])
    return kept, coverage


def human_message_rows(rows):
    """Recognize real user messages, not tool loading/retry/system injections."""
    out, seen = [], set()
    for row in rows:
        if row.get("type") != "user" or row.get("isMeta") or row.get("isAutomated"):
            continue
        message = row.get("message") or {}
        content = message.get("content", "")
        if isinstance(content, list):
            content = "\n".join(x.get("text", "") for x in content
                                if isinstance(x, dict) and x.get("type") == "text")
        if not isinstance(content, str):
            continue
        content = re.sub(r"<(system-reminder|task-notification|agent-message|skill_context)[^>]*>.*?</\1>",
                         "", content, flags=re.S).strip()
        if not content or content in ("Tool loaded.", "Tool loaded") or content.startswith("Base directory for this skill:"):
            continue
        mid = row.get("uuid") or row.get("id") or message.get("id")
        if not mid:
            out.append({"id": None, "text": content, "category": "unknown"})
        elif mid not in seen:
            seen.add(mid)
            out.append({"id": mid, "text": content, "category": row.get("category", "unknown")})
    return out


def scan_transcripts(source):
    """Scan transcripts. Response dedup and directory attribution are separate."""
    by_prd, unpriced = {}, {}
    for provider, fpath in _transcript_file_specs(source):
        prd_counts, rows = _scan_codex_rows(fpath) if provider == "codex" else _scan_claude_rows(fpath)
        if not prd_counts:
            continue
        owner = max(prd_counts, key=prd_counts.get)
        agg = by_prd.setdefault(owner, _new_tx_agg())
        agg["sessions"] += 1
        agg["providers"][provider] = agg["providers"].get(provider, 0) + 1
        for obj in rows:
            _add_ts(agg, _iso_to_epoch(obj.get("timestamp")))
        unique, coverage = dedupe_usage_rows(rows, provider)
        for name, value in coverage.items():
            if name != "dedup_complete":
                agg[name] = agg.get(name, 0) + value
        agg["dedup_complete"] = not agg.get("unidentified_rows", 0)
        for obj in unique:
            message = obj if provider == "codex" else obj["message"]
            usage = message["usage"]
            if provider == "codex":
                it, ot, cr, cc = _codex_usage_parts(usage)
            else:
                it, ot = usage.get("input_tokens") or 0, usage.get("output_tokens") or 0
                cr, cc = usage.get("cache_read_input_tokens") or 0, usage.get("cache_creation_input_tokens") or 0
            agg["assistant_turns"] += 1
            agg["input_tokens"] += it
            agg["output_tokens"] += ot
            agg["cache_read_tokens"] += cr
            agg["cache_creation_tokens"] += cc
            _add_turn_cost(agg, unpriced, message.get("model"), it, ot, cr, cc)
    return by_prd, unpriced


# ---- directory/base-id grouping --------------------------------------------
def prd_id_of(prd_dir):
    """Base PRD id (full directory name)."""
    return os.path.basename(prd_dir.rstrip(os.sep))


def base_id_of(prd_id):
    """Strip -final/-rerun/-iso suffixes to the bare `PRD-<year>-<seq>` id (or the name
    itself if it doesn't match the id pattern)."""
    base = PRD_RE.search(prd_id)
    return base.group(0) if base else prd_id


def canonical_owners(prd_dirs):
    """Pick the canonical transcript-owner directory per base_id. Transcripts only mention
    the bare base id, so a base_id's shared transcript pool must be attributed to exactly
    ONE directory — else grand totals count the same tokens/cost N times. Prefer the dir
    whose name IS the bare base_id; else the shortest name; ties lexicographic."""
    owner = {}
    for prd_dir in prd_dirs:
        pid = prd_id_of(prd_dir)
        bid = base_id_of(pid)
        cur = owner.get(bid)
        if cur is None:
            owner[bid] = pid
            continue

        def rank(name, bid=bid):
            return (0 if name == bid else 1, len(name), name)
        if rank(pid) < rank(cur):
            owner[bid] = pid
    return owner
