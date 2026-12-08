"""Read explicit Markdown requirement lists and bind them to the frozen input."""

import re

CURRENT_INTAKE = 2

LIST = re.compile(r"^( *)(?:(?:[-*+]|\d+[.)])\s+|\d+、\s*|（\d+）\s*)(?:\[[ xX]\]\s+)?(.*)$")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
DIVIDER = re.compile(r":?-{2,}:?")
ID = re.compile(r"^(R[1-9]\d*)\s*[:：]\s*(.*)$")
START_ID = re.compile(r"^R\s*\d", re.I)
SOURCE_REF = re.compile(r"\s*〔来源\s+([^〕]+)〕\s*$")
SCOPE = {
    "需求",
    "原始需求",
    "需求列表",
    "本期需求",
    "本期范围",
    "需求清单",
    "功能需求",
    "验收条件",
    "requirements",
    "in scope",
    "acceptance criteria",
}
BODY = {
    "需求",
    "需求原意",
    "需求描述",
    "要求",
    "需求内容",
    "验收条件",
    "requirement",
    "requirements",
    "description",
}
ID_COLUMN = {"编号", "序号", "需求编号", "id", "requirement id"}


def visible_lines(text):
    fence = ""
    comment = False
    for number, raw in enumerate(text.splitlines(), 1):
        match = FENCE.match(raw)
        if fence:
            if (
                match
                and match[1][0] == fence[0]
                and len(match[1]) >= len(fence)
                and not match[2].strip()
            ):
                fence = ""
            yield number, ""
            continue
        if not comment and match:
            fence = match[1]
            yield number, ""
            continue
        line = raw
        if comment:
            _, end, line = line.partition("-->")
            comment = not end
        while "<!--" in line:
            before, tail = line.split("<!--", 1)
            _, end, after = tail.partition("-->")
            line = before + after
            if not end:
                comment = True
                break
        yield number, "" if line.lstrip().startswith(">") else line


def cells(line):
    if "|" not in line:
        return []
    parts = re.split(r"(?<!\\)\|", line.strip())
    if len(parts) == 1:
        return []
    if parts[0] == "":
        parts = parts[1:]
    if parts and parts[-1] == "":
        parts = parts[:-1]
    return [part.strip() for part in parts]


def unstyle(text):
    # Remove emphasis around the identifier only. Preserve the wording of the requirement.
    text = text.strip()
    for marker in ("**", "__"):
        if (
            text.startswith(marker)
            and text.endswith(marker)
            and ID.match(text[len(marker) : -len(marker)])
        ):
            return text[len(marker) : -len(marker)]
    return re.sub(r"^(?:\*\*|__|\x60)(R\s*\d+[:：]?)(?:\*\*|__|\x60)", r"\1", text.strip())


def entries(text, *, source=False):
    """Return each item’s first line, external ID, text and last line in the frozen Markdown."""
    lines = list(visible_lines(text))
    headers = [HEADING.match(line) for _, line in lines]
    # A lone document title may precede an explicitly numbered list.
    single_title = sum(bool(m) for m in headers) == 1
    body_lines = [line for (_, line), header in zip(lines, headers) if line.strip() and not header]
    # A pasted standalone list or requirement table is already a checklist without a heading.
    only_list = all(LIST.match(line) or line.startswith("  ") for line in body_lines)
    only_table = all(cells(line) for line in body_lines)
    bare = True
    scope_level = None
    excluded_level = None
    scoped = False
    table = None
    active = None
    active_indent = 0
    result = []

    for i, (number, raw) in enumerate(lines):
        text = raw.strip()
        if headers[i]:
            depth = len(headers[i][1])
            title = re.sub(r"^\d+(?:[.、)]|\s)\s*", "", headers[i][2]).strip("* ").casefold()
            if excluded_level is not None and depth <= excluded_level:
                excluded_level = None
            if excluded_level is None:
                if title in SCOPE and not (title == "原始需求" and depth == 1 and not single_title):
                    scope_level = depth
                elif scope_level is not None and depth <= scope_level:
                    scope_level = None
            if excluded_level is None and title in {
                "示例",
                "格式示例",
                "背景",
                "历史需求",
                "非目标",
                "不在本期",
                "范围外",
                "examples",
                "out of scope",
            }:
                excluded_level = depth
            scoped = scope_level is not None and excluded_level is None
            bare = single_title and depth == 1 and excluded_level is None
            active = table = None
            continue
        if excluded_level is not None:
            continue
        if not text:
            table = None
            # A list item may continue after a blank line with an indented paragraph.
            if (
                i + 1 == len(lines)
                or len(lines[i + 1][1]) - len(lines[i + 1][1].lstrip()) <= active_indent
            ):
                active = None
            continue

        columns = cells(raw)
        if columns and i + 1 < len(lines):
            separator = cells(lines[i + 1][1])
            if len(separator) == len(columns) and all(DIVIDER.fullmatch(s) for s in separator):
                names = [s.strip("*\x60 ").casefold() for s in columns]
                body_col = next((j for j, v in enumerate(names) if v in BODY), None)
                id_col = next((j for j, v in enumerate(names) if v in ID_COLUMN), None)
                if body_col is None and id_col is not None and len(names) == 2:
                    body_col = 1 - id_col
                table = (id_col, body_col) if body_col is not None else None
                active = None
                continue
        if columns and all(DIVIDER.fullmatch(s) for s in columns):
            continue
        if table and columns:
            id_col, body_col = table
            rid = unstyle(columns[id_col]) if id_col is not None and id_col < len(columns) else ""
            if not source and not START_ID.match(rid):
                if id_col is not None or scoped or bare:
                    raise ValueError(f"清单 L{number} 缺少有效需求编号")
                continue
            if source and not (scoped or bare and (START_ID.match(rid) or only_table)):
                continue
            if body_col >= len(columns) or not columns[body_col]:
                if source:
                    continue
                raise ValueError(f"L{number} 的需求表格缺少正文")
            # Retain additional columns such as exceptions and acceptance criteria.
            body = " | ".join(
                [columns[body_col]]
                + [v for j, v in enumerate(columns) if j not in (id_col, body_col) and v]
            )
            result.append([number, rid, body, number])
            active = None
            continue
        table = None
        if not source and columns and any(re.fullmatch(r"R\d+", unstyle(v)) for v in columns):
            raise ValueError(f"清单 L{number} 表格需有编号、需求描述两列，或改为 - R1：需求原意")
        bullet = LIST.match(raw)
        value = unstyle(bullet[2] if bullet else raw)
        labelled = ID.match(value)
        indent = len(raw) - len(raw.lstrip(" "))
        if active is not None and indent > active_indent and not labelled and not START_ID.match(value):
            active[3] = number
            active[2] += " " + (bullet[2] if bullet else text)
            continue
        if indent >= 4 and (active is None or not bullet):
            # Literal indentation outside a list is a code block.
            active = None
            continue
        if not source and START_ID.match(value) and not labelled:
            raise ValueError(f"清单 L{number} 的需求编号或分隔符不完整，请写为 - R1：需求原意")
        if labelled and (not source or scoped or bare):
            if not source and not labelled[2].strip():
                raise ValueError(f"L{number} 的 {labelled[1]} 缺少需求正文")
            active = [number, labelled[1], labelled[2], number]
        elif source and (scoped or bare and only_list) and bullet:
            active = [number, "", bullet[2].strip(), number]
        elif not source and bullet and (scoped or bare or active is not None):
            raise ValueError(f"清单 L{number} 的列表项缺少需求编号，请写为 - R1：需求原意")
        elif active is not None and not bullet and not columns and not text.startswith(("#", "---")):
            active[3] = number
            active[2] += " " + text
            continue
        else:
            active = None
            continue
        result.append(active)
        active_indent = indent
    return [item for item in result if item[2].strip()]


def checklist(text):
    rows, refs = {}, {}
    for line, rid, body, _ in entries(text):
        if not re.fullmatch(r"R[1-9]\d*", rid) or rid in rows:
            raise ValueError(f"清单 L{line} 需求编号无效或重复：{rid}")
        ref = SOURCE_REF.search(body)
        if ref:
            keys = re.split(r"[\s,，、]+", ref[1].strip())
            if not all(re.fullmatch(r"L[1-9]\d*", key) for key in keys):
                raise ValueError(f"清单 L{line} 来源格式应为〔来源 L3,L5〕")
            refs[rid] = keys
            body = body[: ref.start()].strip()
        if not body or "〔来源" in body:
            raise ValueError(f"清单 L{line} 的需求正文或来源标注不完整")
        rows[rid] = body
    if not rows:
        raise ValueError("清单需要唯一编号，每条单独一行：- R1：需求原意")
    return rows, refs


def source_items(original, *, with_ranges=False):
    units = {}
    for line, rid, body, end in entries(original, source=True):
        unit = {"text": body.strip(), "source_id": rid}
        if with_ranges:
            unit["end_line"] = end
        units[f"L{line}"] = unit
    return units


def original_excerpt(original, units, rid, quote):
    """Return only original passages where this requirement can use the quoted decision."""
    if not isinstance(quote, str) or not quote.strip() or quote not in original:
        return ""
    if not units or "end_line" not in next(iter(units.values())):
        return original  # Preserve the source contract of previously issued receipts.
    lines = original.splitlines(keepends=True)
    start = 0
    fragments = []
    # JSON packets sort keys lexically, while physical lines must be traversed numerically.
    for key in sorted(units, key=lambda ref: int(ref[1:])):
        unit = units[key]
        if rid not in unit["ids"]:
            fragments.append("".join(lines[start : int(key[1:]) - 1]))
            start = unit["end_line"]
    fragments.append("".join(lines[start:]))
    return "\n\n".join(part for part in fragments if quote in part)


def source_map(units, rows, refs):
    for rid, keys in refs.items():
        unknown = set(keys) - set(units)
        if unknown:
            raise ValueError(f"{rid} 标注了不存在的原始清单项：{', '.join(sorted(unknown))}")
    missing = []
    for key, unit in units.items():
        ids = [rid for rid in rows if key in refs.get(rid, [])]
        ids += [
            rid
            for rid, body in rows.items()
            if rid not in refs and (rid == unit["source_id"] or unit["text"] in body)
        ]
        unit["ids"] = ids
        if not ids:
            missing.append(f"{key} {unit['text'][:70]}")
    if missing:
        raise ValueError(
            "原始需求清单尚有未关联项："
            + "；".join(missing)
            + "\n请补齐编号需求，转述或合并时在对应行末标注〔来源 L行号〕"
        )
    return units
