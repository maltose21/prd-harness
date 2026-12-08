#!/usr/bin/env python3
"""Knowledge-card v2.0 migration, indexing, reading, writing and linting.

The legacy index and source documents remain authoritative evidence. Migration only
creates tentative cards; it never promotes a card to confirmed.
"""
from __future__ import annotations

import argparse
import copy
import datetime as dt
import difflib
import hashlib
import json
import os
import re
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

import yaml

REQUIRED_FIELDS = [
    "schema_version", "id", "type", "title", "domain", "tags", "summary",
    "confidence", "source_refs", "owner", "effective_from", "last_verified",
    "review_cycle_days", "version", "related", "fields", "code_refs", "gaps",
]
TYPE_REGISTRY = {
    "glossary": {"dir": "10-glossary", "code": "GLS", "slots": ["定义", "结构", "边界", "路由"], "required": ["定义", "结构", "路由"], "keys": ["term", "scope", "primary_field", "formula_field"]},
    "integration": {"dir": "20-integration", "code": "INT", "slots": ["定义", "结构", "边界", "动作", "路由"], "required": ["定义", "结构", "边界", "路由"], "keys": ["upstream", "downstream", "sink_flag"]},
    "business-rule": {"dir": "30-business-rules", "code": "RULE", "slots": ["定义", "结构", "边界", "动作", "路由"], "required": ["定义", "结构", "边界", "路由"], "keys": ["rule_type", "trigger", "conclusion", "exception", "failure"]},
    "change-item": {"dir": "40-change-points", "code": "CHG", "slots": ["定义", "结构", "边界", "动作", "路由"], "required": ["定义", "结构", "边界", "路由"], "keys": ["change_type", "trigger_ref", "owner", "downstream_owner", "status"]},
    "program": {"dir": "50-programs", "code": "PROG", "slots": ["定义", "结构", "边界", "动作", "路由"], "required": ["定义", "结构", "边界", "路由"], "keys": ["program_type", "affected_systems", "domain_variance"]},
    "case": {"dir": "60-cases", "code": "CASE", "slots": ["背景", "做法", "结果", "复用点"], "required": ["背景", "做法", "复用点"], "keys": ["scene", "verdict"]},
    "faq": {"dir": "70-faq", "code": "FAQ", "slots": ["问", "答", "依据"], "required": ["问", "答", "依据"], "keys": ["question_pattern"]},
    "open-question": {"dir": "80-open-questions", "code": "OQ", "slots": ["问题", "现状", "待定", "影响"], "required": ["问题", "现状", "待定"], "keys": ["blocking", "ask_to"]},
}
ID_RE = re.compile(r"^[A-Z0-9]+-[A-Z]{2,4}-\d{3}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CODE_REF_RE = re.compile(r"^(?:[^\s]+/[^\s]+:\d+(?:-\d+)?|[A-Za-z_][\w]*\.[A-Za-z_][\w]*)$")
VAGUE_RE = re.compile(r"视情况|一般|可能")


def today() -> str:
    return dt.date.today().isoformat()


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds")


def clean_text(value: object) -> str:
    text = str(value or "")
    text = re.sub(r"!\[[^]]*]\([^)]*\)", "", text)
    text = re.sub(r"\[([^]]+)]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*_>#|]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def clipped(value: object, limit: int) -> str:
    text = clean_text(value)
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def unique(values: list[object]) -> list[str]:
    result: list[str] = []
    seen: set[str] = set()
    for value in values:
        text = str(value or "").strip()
        if text and text not in seen:
            seen.add(text)
            result.append(text)
    return result


def iso_or(value: object, fallback: str) -> tuple[str, str]:
    text = str(value or "")[:10]
    if DATE_RE.match(text):
        try:
            dt.date.fromisoformat(text)
            return text, "legacy_last_verified"
        except ValueError:
            pass
    return fallback, "legacy_index_generated_at"


def resolve_source(project_root: Path, kb_root: Path, rel: str) -> Path:
    for candidate in (project_root / rel, kb_root / rel):
        if candidate.is_file():
            return candidate
    return project_root / rel


def source_excerpt(path: Path, start: object, end: object) -> str:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
        first = max(1, int(start or 1))
        last = min(len(lines), int(end or first))
        if last < first:
            last = first
        return "\n".join(lines[first - 1:last]).strip()
    except (OSError, ValueError):
        return ""


def classify(card: dict) -> str:
    old_type = str(card.get("type") or "section")
    blob = " ".join(str(card.get(k) or "") for k in ("path", "anchor", "title")).lower()
    # Explicit legacy types outrank incidental words in their source section.
    if old_type in {"term", "enum"}:
        return "glossary"
    if old_type == "case":
        return "case"
    if old_type == "faq":
        return "faq"
    if old_type in {"open-question", "open_question"}:
        return "open-question"
    if old_type in {"rule", "principle", "learned", "cross_module", "error_code", "judgment"}:
        return "business-rule"
    if any(x in blob for x in ("glossary", "terms_and_concepts", "术语")):
        return "glossary"
    if "golden" in blob or "案例" in blob:
        return "case"
    if any(x in blob for x in ("待定", "待确认", "open-question")):
        return "open-question"
    if "faq" in blob:
        return "faq"
    if any(x in blob for x in ("cross-calls", "capabilities", "responsibilities", "events", "architecture", "上下游", "依赖", "调用", "集成")):
        return "integration"
    return "business-rule"


def domain_prefix(domain: str) -> str:
    value = re.sub(r"[^A-Z0-9]", "", domain.upper())
    return value or "SHARED"


def source_ref_for(project_root: Path, kb_root: Path, card: dict) -> str:
    rel = str(card.get("path") or "")
    path = resolve_source(project_root, kb_root, rel)
    try:
        rel = path.relative_to(project_root).as_posix()
    except ValueError:
        rel = path.as_posix()
    anchor = re.sub(r"\s+", " ", str(card.get("anchor") or "")).strip()
    if anchor:
        return f"{rel}#{anchor}"
    line = card.get("line") or 1
    end = card.get("end_line") or line
    return f"{rel}#L{line}-L{end}"


def related_refs(new_id: str, related: list[str]) -> str:
    if not related:
        return "无库内关联卡；核对时使用下方原始来源。"
    return "\n".join(f"- `{rid}`" for rid in related)


def make_sections(kind: str, title: str, summary: str, excerpt: str, source_ref: str, fields: dict, related: list[str]) -> tuple[dict[str, str], list[str]]:
    # Source excerpts may contain H1/H2 headings; demote them so they remain content
    # inside the declared slot instead of becoming accidental card slots.
    original = re.sub(r"^(#{1,4})\s+", lambda m: "#" * (len(m.group(1)) + 2) + " ", excerpt.strip(), flags=re.M) or summary
    route = f"| 类型 | 入口 |\n|---|---|\n| 原始来源 | `{source_ref}` |\n"
    if related:
        route += "\n关联卡：\n" + related_refs("", related) + "\n"
    boundary = (
        "| 情形 | 结论 |\n|---|---|\n"
        "| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |\n"
        "| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |"
    )
    if kind == "glossary":
        definition = original + "\n\n禁用说法：不使用脱离上述来源语境的同义简称替代本术语。"
        structure = (
            "| 键 | 值 |\n|---|---|\n"
            f"| term | {clean_text(fields.get('term'))} |\n"
            f"| scope | {clean_text(fields.get('scope'))} |\n"
            f"| primary_field | `{clean_text(fields.get('primary_field'))}` |"
        )
        sections = {"定义": definition, "结构": structure, "路由": route}
    elif kind == "integration":
        sections = {"定义": summary, "结构": original, "边界": boundary, "路由": route}
    elif kind == "business-rule":
        sections = {"定义": summary, "结构": original, "边界": boundary, "路由": route}
    elif kind == "case":
        sections = {
            "背景": f"来源：`{source_ref}`\n\n{summary}",
            "做法": original,
            "复用点": "仅在 `scene` 与原文条件一致时复用；条件不一致时新建待确认卡，不直接套用。",
        }
    elif kind == "faq":
        sections = {"问": title, "答": original, "依据": f"原始依据：`{source_ref}`"}
    elif kind == "open-question":
        sections = {"问题": title, "现状": original, "待定": f"由 `{fields.get('ask_to', '待确认')}` 对应负责人核对原始来源后给出结论。"}
    else:
        sections = {"定义": summary, "结构": original, "边界": boundary, "路由": route}
    gaps = [slot for slot in TYPE_REGISTRY[kind]["slots"] if slot not in sections]
    return sections, gaps


def render_card(meta: dict, sections: dict[str, str]) -> str:
    yaml_text = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=120).strip()
    chunks = ["---\n" + yaml_text + "\n---", f"# {meta['title']}"]
    for slot in TYPE_REGISTRY[meta["type"]]["slots"]:
        if slot in sections:
            chunks.append(f"## {slot}\n{sections[slot].strip()}")
    return "\n\n".join(chunks).rstrip() + "\n"


def parse_card(path: Path, text: str | None = None) -> tuple[dict, dict[str, str], str]:
    if text is None:
        text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("unterminated frontmatter")
    meta = yaml.safe_load(text[4:end])
    if not isinstance(meta, dict):
        raise ValueError("frontmatter is not a map")
    body = text[end + 5:]
    sections: dict[str, list[str]] = {}
    current = None
    for line in body.splitlines():
        match = re.match(r"^##\s+(.+?)\s*$", line)
        if match:
            current = match.group(1)
            sections[current] = []
        elif current is not None:
            sections[current].append(line)
    return meta, {k: "\n".join(v).strip() for k, v in sections.items()}, body


def migrate(args: argparse.Namespace) -> int:
    project_root = Path(args.project_root).resolve()
    kb_root = Path(args.kb_root).resolve()
    legacy_path = Path(args.legacy_index).resolve()
    cards_root = kb_root / "cards"
    if cards_root.exists() and any(cards_root.rglob("*.md")):
        print("ERROR: cards already exist; refusing to overwrite human edits", file=sys.stderr)
        return 2
    legacy = json.loads(legacy_path.read_text(encoding="utf-8"))
    old_cards = sorted(legacy.get("cards") or [], key=lambda c: (str(c.get("path")), int(c.get("line") or 0), str(c.get("id"))))
    if not old_cards:
        print("ERROR: legacy index has no cards", file=sys.stderr)
        return 2
    fallback_date = str(legacy.get("generated_at") or today())[:10]
    if not DATE_RE.match(fallback_date):
        fallback_date = today()

    sequences: defaultdict[tuple[str, str], int] = defaultdict(int)
    old_to_new: dict[str, list[str]] = defaultdict(list)
    prepared: list[dict] = []
    used_titles: set[str] = set()
    for old in old_cards:
        kind = classify(old)
        domain = re.sub(r"[^a-z0-9-]+", "-", str(old.get("domain") or "shared").lower()).strip("-") or "shared"
        prefix = domain_prefix(domain)
        key = (prefix, kind)
        sequences[key] += 1
        new_id = f"{prefix}-{TYPE_REGISTRY[kind]['code']}-{sequences[key]:03d}"
        old_id = str(old.get("id") or "")
        old_to_new[old_id].append(new_id)
        source_path = resolve_source(project_root, kb_root, str(old.get("path") or ""))
        excerpt = source_excerpt(source_path, old.get("line"), old.get("end_line"))
        base_title = clipped(old.get("title") or old.get("summary") or old_id, 34) or new_id
        title = base_title
        suffix_n = 1
        while title in used_titles:
            suffix_n += 1
            suffix = f"（{suffix_n}）"
            title = clipped(base_title, 40 - len(suffix)) + suffix
        used_titles.add(title)
        summary = clipped(old.get("summary") or excerpt or title, 160)
        verified, verified_basis = iso_or(old.get("last_verified"), fallback_date)
        code_anchor = str(old.get("code_anchor") or "")
        fields: dict = {
            "legacy_id": old_id,
            "legacy_type": str(old.get("type") or "section"),
            "legacy_path": str(old.get("path") or ""),
            "legacy_line": old.get("line") or 1,
            "legacy_end_line": old.get("end_line") or old.get("line") or 1,
            "last_verified_basis": verified_basis,
        }
        for key_name in ("code_anchor", "source", "repo", "arch"):
            if old.get(key_name) not in (None, ""):
                fields[key_name] = old[key_name]
        if kind == "glossary":
            fields.update({"term": title, "scope": domain, "primary_field": code_anchor or old_id, "formula_field": "不适用"})
        elif kind == "integration":
            fields.update({"upstream": str(old.get("repo") or old.get("arch") or "见原文"), "downstream": "见原文", "sink_flag": "待确认"})
        elif kind == "business-rule":
            fields.update({"rule_type": str(old.get("type") or "section"), "trigger": str(old.get("anchor") or "见原文"), "conclusion": summary, "exception": "原文未列条件待确认", "failure": "条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认"})
        elif kind == "case":
            fields.update({"scene": domain, "verdict": summary})
        elif kind == "faq":
            fields.update({"question_pattern": title})
        elif kind == "open-question":
            fields.update({"blocking": True, "ask_to": "待确认"})
        tags = unique(list(old.get("tags") or []) + [domain, code_anchor, old_id])[:8]
        if len(tags) < 2:
            tags = unique(tags + [domain, old_id or new_id])
        code_refs = [str(x) for x in (old.get("code_refs") or []) if CODE_REF_RE.match(str(x))]
        prepared.append({"old": old, "id": new_id, "type": kind, "domain": domain, "title": title, "summary": summary, "last_verified": verified, "fields": fields, "tags": tags, "code_refs": code_refs, "excerpt": excerpt, "source_ref": source_ref_for(project_root, kb_root, old)})

    # Related links are emitted only when the legacy id has one unambiguous target.
    for item in prepared:
        old = item["old"]
        related: list[str] = []
        for old_related in old.get("related") or []:
            targets = old_to_new.get(str(old_related), [])
            if len(targets) == 1 and targets[0] != item["id"]:
                related.append(targets[0])
        item["related"] = unique(related)

    cards_root.mkdir(parents=True, exist_ok=True)
    (kb_root / "_usage").mkdir(parents=True, exist_ok=True)
    for item in prepared:
        kind = item["type"]
        sections, gaps = make_sections(kind, item["title"], item["summary"], item["excerpt"], item["source_ref"], item["fields"], item["related"])
        meta = {
            "schema_version": 1,
            "id": item["id"],
            "type": kind,
            "title": item["title"],
            "domain": item["domain"],
            "tags": item["tags"],
            "summary": item["summary"],
            "confidence": "tentative",
            "source_refs": [item["source_ref"]],
            "owner": "待确认",
            "effective_from": "待确认",
            "last_verified": item["last_verified"],
            "review_cycle_days": 60 if kind == "business-rule" else 180 if kind == "glossary" else 90,
            "version": 1,
            "related": item["related"],
            "fields": item["fields"],
            "code_refs": item["code_refs"],
            "gaps": gaps,
        }
        path = cards_root / TYPE_REGISTRY[kind]["dir"] / f"{item['id']}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_card(meta, sections), encoding="utf-8")

    write_static_files(kb_root, len(prepared))
    probes = []
    # Freeze the real exact hit sets as regression fixtures; references from other
    # cards are legitimate and must not be mislabeled as grep failures.
    rendered = [(item["id"], (cards_root / TYPE_REGISTRY[item["type"]]["dir"] / f"{item['id']}.md").read_text(encoding="utf-8")) for item in prepared]
    for item in prepared:
        legacy_id = item["fields"]["legacy_id"]
        if legacy_id:
            expected = sorted(card_id for card_id, text in rendered if legacy_id in text)
            probes.append({"query": legacy_id, "expected": expected})
    # At most four evenly distributed probes keep lint fast and deterministic.
    if len(probes) > 4:
        indexes = sorted({round(i * (len(probes) - 1) / 3) for i in range(4)})
        probes = [probes[i] for i in indexes]
    (kb_root / "grep-fixtures.json").write_text(json.dumps({"probes": probes}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    rebuild(kb_root)
    print(json.dumps({"ok": True, "migrated": len(prepared), "kb_root": str(kb_root)}, ensure_ascii=False))
    return 0


def write_static_files(kb_root: Path, count: int) -> None:
    registry = {name: {"directory": spec["dir"], "id_code": spec["code"], "slots": spec["slots"], "required_slots": spec["required"], "fields_required": spec["keys"]} for name, spec in TYPE_REGISTRY.items()}
    (kb_root / "type-registry.json").write_text(json.dumps({"schema_version": 1, "types": registry}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    scenes = {
        "schema_version": 1,
        "scenes": {
            "prd-review": {"types": ["glossary", "business-rule", "integration"], "slots": ["定义", "边界", "路由"], "confirmed_only": False},
            "brd-review": {"types": ["business-rule", "change-item"], "slots": ["定义", "结构", "动作"], "confirmed_only": False},
            "impact-analysis": {"types": ["integration", "program", "change-item"], "slots": ["结构", "边界", "动作"], "confirmed_only": False},
            "change-list": {"types": ["change-item", "business-rule"], "slots": ["结构", "动作", "路由"], "confirmed_only": False},
            "newcomer-qa": {"types": ["glossary", "faq", "case"], "slots": ["定义", "答"], "confirmed_only": True},
            "incident-triage": {"types": ["integration", "faq"], "slots": ["结构", "边界"], "confirmed_only": False},
        },
    }
    (kb_root / "scenes.json").write_text(json.dumps(scenes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    owners = ["# OWNERS", "", "所有批量迁移卡当前均为 `tentative`，初始 owner 为 `待确认`；领域 owner 评审后方可改为 `confirmed`。", "", "| 路径 | owner |", "|---|---|"]
    owners += [f"| `cards/{spec['dir']}/` | 待确认 |" for spec in TYPE_REGISTRY.values()]
    (kb_root / "OWNERS.md").write_text("\n".join(owners) + "\n", encoding="utf-8")
    changelog = f"""# Changelog

本项目遵循 Keep a Changelog 分类，使用 `Unreleased` 接收未发布变更。

## Unreleased

### Added

- 按《知识卡片知识库通用方案 v2.0》从旧索引迁移 {count} 张卡；保留旧 ID、原文行区间、来源与代码符号。
- 新增类型/场景注册表、机器索引、槽位反查、append-only 使用日志及读写校验工具。
- 所有迁移卡均为 tentative；自动迁移不代表人工确认，last_verified_basis 标明日期来源。
"""
    (kb_root / "CHANGELOG.md").write_text(changelog, encoding="utf-8")
    (kb_root / "_usage" / "usage.jsonl").write_text("", encoding="utf-8")
    readme = f"""# 知识卡片库 v2.0

规范来源：JoySpace《知识卡片知识库通用方案 v2.0》（pageId=hN82IVEYpqsvxgz26p5F）。

- `cards/`：{count} 张独立卡，文件名等于 frontmatter id；批量迁移卡均为 tentative。
- `type-registry.json`：8 类卡的有序槽位、必填槽位和字段契约。
- `index.json` / `slot-map.json` / `_usage/usage-agg.json`：机器派生物，不手改。
- `scenes.json`：场景到类型、槽位和 confirmed_only 的配置。
- `_usage/usage.jsonl`：真实读写事件只追加，不写入卡片。
- 旧知识文档与旧索引不删除，继续承担 L2 原文核对和兼容读取。

## 命令

```bash
python3 <hooks>/kb_v2.py lint --project-root <项目根> --kb-root <本库根>
python3 <hooks>/kb_v2.py rebuild --project-root <项目根> --kb-root <本库根>
python3 <hooks>/kb_v2.py read --project-root <项目根> --kb-root <本库根> --query "关键词" --scene prd-review
```

写操作仅接受 frontmatter 白名单字段与指定 H2 槽位的局部 patch；新建卡强制 tentative，写后自动升 version、追加 CHANGELOG 与 usage 日志并跑校验。
"""
    (kb_root / "KB_V2.md").write_text(readme, encoding="utf-8")


def card_files(kb_root: Path) -> list[Path]:
    return sorted((kb_root / "cards").rglob("*.md"))


def scan_cards(kb_root: Path) -> list[dict]:
    """Read and parse each card once; records are reusable only within this process."""
    records = []
    for path in card_files(kb_root):
        record = {"path": path, "text": "", "bytes": 0, "error": None}
        try:
            record["text"] = path.read_text(encoding="utf-8")
            record["bytes"] = len(record["text"].encode("utf-8"))
            meta, sections, body = parse_card(path, record["text"])
            record.update(meta=meta, sections=sections, body=body)
        except Exception as exc:
            record["error"] = str(exc)
        records.append(record)
    return records


def atomic_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def build_indexes(kb_root: Path, scanned: list[dict] | None = None) -> tuple[dict, dict, list[str]]:
    entries = []
    slots: defaultdict[str, list[dict]] = defaultdict(list)
    errors: list[str] = []
    records = scan_cards(kb_root) if scanned is None else scanned
    for record in records:
        path = record["path"]
        if record["error"]:
            errors.append(f"{path}: {record['error']}")
            continue
        try:
            meta, sections = record["meta"], record["sections"]
            rel = path.relative_to(kb_root).as_posix()
            entry = {key: meta.get(key) for key in ["id", "type", "title", "domain", "tags", "summary", "confidence", "owner", "last_verified", "version", "related"]}
            entry.update({"sections": list(sections), "path": rel, "bytes": record["bytes"]})
            entries.append(entry)
            for slot in sections:
                slots[f"{meta.get('type')}:{slot}"].append({"id": meta.get("id"), "path": rel})
        except Exception as exc:
            errors.append(f"{path}: {exc}")
    entries.sort(key=lambda x: str(x["id"]))
    index = {"schema_version": 1, "generated_from": "cards/**/*.md", "generated_at": now_iso(), "count": len(entries), "cards": entries}
    slot_map = {"schema_version": 1, "generated_from": "cards/**/*.md", "count": len(slots), "slots": {key: slots[key] for key in sorted(slots)}}
    return index, slot_map, errors


def rebuild(kb_root: Path, scanned: list[dict] | None = None, *, aggregate: bool = True) -> None:
    index, slot_map, errors = build_indexes(kb_root, scanned)
    if errors:
        raise ValueError("refusing to rebuild from invalid cards: " + "; ".join(errors[:10]))
    atomic_json(kb_root / "index.json", index)
    atomic_json(kb_root / "slot-map.json", slot_map)
    if aggregate:
        aggregate_usage(kb_root)


def aggregate_usage(kb_root: Path) -> dict:
    path = kb_root / "_usage" / "usage.jsonl"
    events = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                events.append(json.loads(line))
    per_card: defaultdict[str, Counter] = defaultdict(Counter)
    for event in events:
        card_id = str(event.get("card_id") or "")
        per_card[card_id]["events"] += 1
        if event.get("event") == "read" and event.get("result") == "hit":
            per_card[card_id]["reads"] += 1
        if event.get("result") == "miss_section":
            per_card[card_id]["miss"] += 1
        if event.get("feedback") == "up":
            per_card[card_id]["up"] += 1
        if event.get("feedback") == "down":
            per_card[card_id]["down"] += 1
    cards = {}
    for card_id, counts in per_card.items():
        score = 50 + 10 * counts["up"] - 15 * counts["down"] - 10 * counts["miss"] + min(counts["reads"], 10)
        cards[card_id] = {**dict(counts), "priority_score": score}
    result = {"schema_version": 1, "generated_at": now_iso(), "event_count": len(events), "cards": cards, "note": "分数仅用于修复优先级，不是知识质量或考核指标"}
    atomic_json(kb_root / "_usage" / "usage-agg.json", result)
    return result


def append_usage(kb_root: Path, event: dict) -> None:
    path = kb_root / "_usage" / "usage.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps({"ts": now_iso(), **event}, ensure_ascii=False) + "\n")


def normalized_index(index: dict) -> dict:
    value = copy.deepcopy(index)
    value["generated_at"] = "<normalized>"
    return value


def lint(kb_root: Path, scope: str | None = None, scanned: list[dict] | None = None) -> dict:
    checks = []
    warnings: list[str] = []
    records = scan_cards(kb_root) if scanned is None else scanned
    selected = [r for r in records if not scope or r["path"].stem == scope]
    files = [r["path"] for r in selected]
    parse_errors = [f"{r['path']}: {r['error']}" for r in selected if r["error"]]
    parsed = [(r["path"], r["meta"], r["sections"], r["body"]) for r in selected if not r["error"]]
    checks.append({"id": 1, "name": "卡片文件可发现", "pass": not parse_errors and (bool(files) if scope else True), "count": len(files), "errors": parse_errors})
    errors = []
    ids = []
    titles = []
    for path, meta, sections, body in parsed:
        missing = [key for key in REQUIRED_FIELDS if key not in meta]
        if missing:
            errors.append(f"{path}: missing {missing}")
        if path.stem != str(meta.get("id")):
            errors.append(f"{path}: filename != id")
        if not ID_RE.match(str(meta.get("id"))):
            errors.append(f"{path}: invalid id {meta.get('id')}")
        if meta.get("type") not in TYPE_REGISTRY:
            errors.append(f"{path}: invalid type")
        if not isinstance(meta.get("tags"), list) or not 2 <= len(meta.get("tags") or []) <= 8:
            errors.append(f"{path}: tags must have 2-8 items")
        if meta.get("confidence") not in {"confirmed", "tentative", "deprecated"}:
            errors.append(f"{path}: invalid confidence")
        if not DATE_RE.match(str(meta.get("last_verified"))):
            errors.append(f"{path}: invalid last_verified")
        if meta.get("confidence") == "confirmed" and (meta.get("owner") == "待确认" or meta.get("gaps")):
            errors.append(f"{path}: confirmed requires concrete owner and empty gaps")
        if meta.get("confidence") == "tentative" and not meta.get("source_refs") and meta.get("owner") != "待确认":
            errors.append(f"{path}: unsourced tentative owner must be 待确认")
        ids.append(str(meta.get("id")))
        titles.append(str(meta.get("title")))
    errors += [f"duplicate id: {x}" for x, n in Counter(ids).items() if n > 1]
    errors += [f"duplicate title: {x}" for x, n in Counter(titles).items() if n > 1]
    checks.append({"id": 2, "name": "18个必填键/YAML/文件名=id", "pass": not errors, "errors": errors})
    errors = []
    for path, meta, sections, body in parsed:
        kind = meta.get("type")
        if kind not in TYPE_REGISTRY:
            continue
        spec = TYPE_REGISTRY[kind]
        sequence = list(sections)
        expected = [x for x in spec["slots"] if x in sequence]
        unknown = [x for x in sequence if x not in spec["slots"]]
        if sequence != expected or unknown:
            errors.append(f"{path}: invalid/unknown slots {sequence}")
        for slot in spec["required"]:
            if slot not in sections:
                errors.append(f"{path}: required slot missing {slot}")
        for slot in spec["slots"]:
            if slot not in sections and slot not in (meta.get("gaps") or []):
                errors.append(f"{path}: omitted slot not in gaps {slot}")
        for gap in meta.get("gaps") or []:
            if gap in sections or gap not in spec["slots"]:
                errors.append(f"{path}: invalid gap {gap}")
        for key in spec["keys"]:
            if key not in (meta.get("fields") or {}):
                errors.append(f"{path}: fields missing {key}")
        if kind == "glossary" and "禁用说法" not in sections.get("定义", ""):
            errors.append(f"{path}: glossary lacks 禁用说法")
        if kind == "business-rule" and not (meta.get("fields") or {}).get("failure"):
            errors.append(f"{path}: business-rule lacks failure")
        if "边界" in sections and not ("错误" in sections["边界"] and "正确" in sections["边界"]):
            errors.append(f"{path}: 边界 lacks 错误→正确")
        if "动作" in sections and not re.search(r"^\d+\.\s+\S+", sections["动作"], re.M):
            errors.append(f"{path}: 动作 lacks numbered steps")
        for slot, text in sections.items():
            if VAGUE_RE.search(text):
                warnings.append(f"{path}#{slot}: 含需人工条件化的表述（迁移原文保留）")
    checks.append({"id": 3, "name": "H2有序槽位/必填/gaps/类型字段", "pass": not errors, "errors": errors})
    errors = []
    chunks = 0
    for path, meta, sections, body in parsed:
        if len(str(meta.get("summary") or "")) > 160:
            errors.append(f"{path}: summary >160")
        if len(str(meta.get("title") or "")) > 40:
            errors.append(f"{path}: title >40")
        for slot, text in sections.items():
            if not text.strip():
                errors.append(f"{path}#{slot}: empty")
            else:
                chunks += 1
    checks.append({"id": 4, "name": "summary/title/非空节", "pass": not errors, "errors": errors})
    # Related references are validated against the full library even for scoped lint.
    known = {r["path"].stem for r in records}
    errors = []
    for path, meta, sections, body in parsed:
        for related in meta.get("related") or []:
            if related not in known:
                errors.append(f"{path}: dangling related {related}")
    checks.append({"id": 5, "name": "related无悬空", "pass": not errors, "errors": errors})
    grep_results = []
    fixture = kb_root / "grep-fixtures.json"
    if fixture.exists() and not scope:
        texts = {r["path"].stem: r["text"] for r in selected}
        for probe in json.loads(fixture.read_text(encoding="utf-8")).get("probes", []):
            actual = sorted(card_id for card_id, text in texts.items() if probe["query"] in text)
            expected = sorted(probe.get("expected") or [])
            grep_results.append({"query": probe["query"], "expected": expected, "actual": actual, "pass": actual == expected})
    checks.append({"id": 6, "name": "grep精确集合", "pass": all(x["pass"] for x in grep_results), "results": grep_results})
    checks.append({"id": 7, "name": "H2切块非空", "pass": chunks > 0 and not any("empty" in e for c in checks[3]["errors"] for e in [c]), "chunks": chunks})
    expected_index, expected_slots, index_errors = build_indexes(kb_root, records)
    errors = list(index_errors)
    if not scope:
        try:
            actual_index = json.loads((kb_root / "index.json").read_text(encoding="utf-8"))
            if normalized_index(actual_index) != normalized_index(expected_index):
                errors.append("index.json 与 cards 不一致")
            if actual_index.get("count") != len(files):
                errors.append("index count != file count")
        except Exception as exc:
            errors.append(str(exc))
    checks.append({"id": 8, "name": "index全量生成/顺序稳定", "pass": not errors, "errors": errors})
    # Usage/rating tests run in a temporary library so real append-only logs stay clean.
    try:
        with tempfile.TemporaryDirectory(prefix="kb-v2-lint-") as tmp:
            temp_kb = Path(tmp)
            (temp_kb / "_usage").mkdir()
            sample = files[0] if files else None
            before = hashlib.sha256(sample.read_bytes()).hexdigest() if sample else ""
            (temp_kb / "_usage" / "usage.jsonl").write_text("", encoding="utf-8")
            for i in range(4):
                append_usage(temp_kb, {"card_id": "TEST-RULE-001", "skill": "kb-lint", "event": "read", "scene": "lint", "query": "self-test", "result": "hit", "feedback": "up" if i == 0 else None, "note": "isolated self-test"})
            after = hashlib.sha256(sample.read_bytes()).hexdigest() if sample else ""
            lines = (temp_kb / "_usage" / "usage.jsonl").read_text(encoding="utf-8").splitlines()
            usage_ok = len(lines) == 4 and before == after
            agg = aggregate_usage(temp_kb)
            rating_ok = agg["event_count"] == 4 and agg["cards"]["TEST-RULE-001"]["priority_score"] == 64
    except Exception as exc:
        usage_ok = rating_ok = False
        warnings.append(f"usage self-test: {exc}")
    checks.append({"id": 9, "name": "使用记录追加且卡片哈希不变（隔离自测）", "pass": usage_ok})
    checks.append({"id": 10, "name": "评级可由日志重算（隔离自测）", "pass": rating_ok})
    errors = []
    if not scope:
        try:
            actual_slots = json.loads((kb_root / "slot-map.json").read_text(encoding="utf-8"))
            if actual_slots != expected_slots:
                errors.append("slot-map.json 与 cards 不一致")
        except Exception as exc:
            errors.append(str(exc))
    checks.append({"id": 11, "name": "slot-map可生成且一致", "pass": not errors, "errors": errors, "keys": expected_slots.get("count", 0)})
    return {"ok": all(c["pass"] for c in checks), "scope": scope or "all", "card_count": len(files), "checks": checks, "warnings": warnings[:200], "warning_count": len(warnings), "warnings_truncated": max(0, len(warnings) - 200)}


def read_cards(args: argparse.Namespace) -> int:
    kb_root = Path(args.kb_root).resolve()
    index = json.loads((kb_root / "index.json").read_text(encoding="utf-8"))
    scenes = json.loads((kb_root / "scenes.json").read_text(encoding="utf-8"))["scenes"]
    scene = scenes.get(args.scene, {}) if args.scene else {}
    if args.scene and not scene:
        print(f"ERROR: unknown scene {args.scene}", file=sys.stderr)
        return 2
    terms = [x.lower() for x in re.split(r"\s+", args.query.strip()) if x] if args.query else []
    hits = []
    for entry in index["cards"]:
        if args.id and entry["id"] != args.id:
            continue
        if entry["confidence"] == "deprecated" and args.scene:
            continue
        if scene.get("confirmed_only") and entry["confidence"] != "confirmed":
            continue
        if scene.get("types") and entry["type"] not in scene["types"]:
            continue
        blob = json.dumps([entry["title"], entry["summary"], entry["tags"], entry["id"]], ensure_ascii=False).lower()
        if terms and not all(term in blob for term in terms):
            continue
        hits.append(entry)
        if len(hits) >= args.max_cards:
            break
    output = []
    hints = []
    wanted_slots = [args.slot] if args.slot else scene.get("slots") or []
    for entry in hits:
        path = kb_root / entry["path"]
        meta, sections, _ = parse_card(path)
        selected = {slot: sections[slot] for slot in wanted_slots if slot in sections}
        if not wanted_slots:
            selected = {}
        last = dt.date.fromisoformat(str(meta["last_verified"]))
        stale = last + dt.timedelta(days=int(meta["review_cycle_days"])) < dt.date.today()
        output.append({"id": meta["id"], "title": meta["title"], "type": meta["type"], "confidence": meta["confidence"], "last_verified": meta["last_verified"], "stale": stale, "sections": selected, "source_refs": meta["source_refs"], "code_refs": meta["code_refs"]})
        if meta["confidence"] == "tentative":
            hints.append(f"{meta['id']} 为待确认卡")
        if stale:
            hints.append(f"{meta['id']} 已过期，最后核对于 {meta['last_verified']}")
        append_usage(kb_root, {"card_id": meta["id"], "skill": "kb-reader", "event": "read", "scene": args.scene or "", "query": args.query or args.id or "", "result": "hit" if selected or not wanted_slots else "miss_section", "feedback": None, "note": ""})
    if not output:
        append_usage(kb_root, {"card_id": "MISS", "skill": "kb-reader", "event": "miss", "scene": args.scene or "", "query": args.query or args.id or "", "result": "miss_section", "feedback": None, "note": "no matching card"})
    aggregate_usage(kb_root)
    print(json.dumps({"cards": output, "hint": "；".join(hints)}, ensure_ascii=False, indent=2))
    return 0


def write_card(args: argparse.Namespace) -> int:
    kb_root = Path(args.kb_root).resolve()
    patch = json.loads(args.patch)
    if set(patch) - {"frontmatter", "sections"}:
        raise ValueError("patch only allows frontmatter and sections")
    allowed_meta = set(REQUIRED_FIELDS) - {"schema_version", "id", "version", "last_verified"}
    if set(patch.get("frontmatter") or {}) - allowed_meta:
        raise ValueError("frontmatter patch contains non-whitelisted field")
    if args.intent == "create":
        if not args.id or not ID_RE.match(args.id):
            raise ValueError("create requires valid --id")
        target = kb_root / "cards" / TYPE_REGISTRY[patch["frontmatter"]["type"]]["dir"] / f"{args.id}.md"
        if target.exists():
            raise ValueError("card already exists")
        meta = copy.deepcopy(patch["frontmatter"])
        meta.update({"schema_version": 1, "id": args.id, "version": 0, "confidence": "tentative", "last_verified": today()})
        sections = patch.get("sections") or {}
        old_text = ""
    else:
        matches = [p for p in card_files(kb_root) if p.stem == args.id]
        if len(matches) != 1:
            raise ValueError("update/deprecate/add-gap requires one existing --id")
        target = matches[0]
        old_text = target.read_text(encoding="utf-8")
        meta, sections, _ = parse_card(target)
        if args.intent == "deprecate":
            meta["confidence"] = "deprecated"
        elif args.intent == "add-gap":
            meta["gaps"] = unique(list(meta.get("gaps") or []) + list((patch.get("frontmatter") or {}).get("gaps") or []))
        meta.update({k: v for k, v in (patch.get("frontmatter") or {}).items() if k in allowed_meta})
        for slot, text in (patch.get("sections") or {}).items():
            if slot not in TYPE_REGISTRY[meta["type"]]["slots"]:
                raise ValueError(f"unknown slot {slot}")
            sections[slot] = text
            meta["gaps"] = [x for x in meta.get("gaps") or [] if x != slot]
    meta["version"] = int(meta.get("version") or 0) + 1
    meta["last_verified"] = today()
    new_text = render_card(meta, sections)
    # Validate the candidate in isolation before touching the real card.
    with tempfile.TemporaryDirectory(prefix="kb-v2-write-") as tmp:
        candidate = Path(tmp) / target.name
        candidate.write_text(new_text, encoding="utf-8")
        candidate_meta, candidate_sections, _ = parse_card(candidate)
        missing = [x for x in REQUIRED_FIELDS if x not in candidate_meta]
        required_missing = [x for x in TYPE_REGISTRY[candidate_meta["type"]]["required"] if x not in candidate_sections]
        if missing or required_missing:
            raise ValueError(f"candidate invalid: fields={missing}, slots={required_missing}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(new_text, encoding="utf-8")
    scanned = scan_cards(kb_root)
    rebuild(kb_root, scanned, aggregate=False)
    result = lint(kb_root, scope=args.id, scanned=scanned)
    if not result["ok"]:
        target.write_text(old_text, encoding="utf-8") if old_text else target.unlink()
        rebuild(kb_root)
        print(json.dumps({"ok": False, "rolled_back": True, "lint": result}, ensure_ascii=False))
        return 1
    with (kb_root / "CHANGELOG.md").open("a", encoding="utf-8") as handle:
        handle.write(f"\n- {today()} {args.intent} `{args.id}` by {args.operator}: {args.reason}\n")
    append_usage(kb_root, {"card_id": args.id, "skill": "kb-writer", "event": "write", "scene": "", "query": "", "result": "ok", "feedback": None, "note": args.reason})
    aggregate_usage(kb_root)
    diff = "".join(difflib.unified_diff(old_text.splitlines(True), new_text.splitlines(True), fromfile="before", tofile="after"))
    print(json.dumps({"ok": True, "id": args.id, "version": meta["version"], "diff": diff}, ensure_ascii=False, indent=2))
    return 0


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["migrate", "rebuild", "lint", "read", "write"])
    p.add_argument("--project-root")
    p.add_argument("--kb-root", required=True)
    p.add_argument("--legacy-index")
    p.add_argument("--scope")
    p.add_argument("--query", default="")
    p.add_argument("--scene", default="")
    p.add_argument("--id", default="")
    p.add_argument("--slot", default="")
    p.add_argument("--max-cards", type=int, default=3)
    p.add_argument("--intent", choices=["create", "update", "deprecate", "add-gap"], default="update")
    p.add_argument("--patch", default="{}")
    p.add_argument("--operator", default="unknown")
    p.add_argument("--reason", default="")
    return p


def main() -> int:
    args = parser().parse_args()
    kb_root = Path(args.kb_root).resolve()
    if args.command == "migrate":
        if not args.project_root or not args.legacy_index:
            print("migrate requires --project-root and --legacy-index", file=sys.stderr)
            return 2
        return migrate(args)
    if args.command == "rebuild":
        rebuild(kb_root)
        print(json.dumps({"ok": True, "count": json.loads((kb_root / "index.json").read_text())["count"]}, ensure_ascii=False))
        return 0
    if args.command == "lint":
        report = lint(kb_root, args.scope)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report["ok"] else 1
    if args.command == "read":
        return read_cards(args)
    if args.command == "write":
        try:
            return write_card(args)
        except Exception as exc:
            print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
            return 2
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
