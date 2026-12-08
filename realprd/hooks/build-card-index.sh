#!/usr/bin/env bash
# Build L0 card index: knowledge/_index/cards.json
# Deterministic scan of card-level files (judgment-cards frontmatter) and
# section-level anchors in big knowledge files (core/product-facts/domain).
# Exit 0 = index built; exit 1 = scan failure.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
KNOWLEDGE_ROOT="${CARD_INDEX_ROOT:-${1:-$REPO_ROOT/knowledge}}"
OUT_DIR="$KNOWLEDGE_ROOT/_index"
OUT_FILE="$OUT_DIR/cards.json"

python3 - "$KNOWLEDGE_ROOT" "$OUT_FILE" <<'PY'
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
out_file = Path(sys.argv[2])

if not root.is_dir():
    print(f"❌ knowledge root not found: {root}", file=sys.stderr)
    raise SystemExit(1)

cards: list[dict] = []
errors: list[str] = []

# ---------- 1. Card-level files: judgment-cards with frontmatter ----------
CARD_FILE_GLOBS = ["judgment-cards/*.md"]

def parse_frontmatter(text: str) -> dict:
    """Minimal YAML frontmatter parser for flat keys + simple lists.
    Nested list-of-dicts (e.g. code_refs: [{symbol, grep_hint}]) is flattened:
    each dict becomes "symbol: X | grep_hint: Y" string. Returns {} if absent/invalid."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    raw = text[3:end]
    meta: dict = {}
    key = None
    sub: list = []  # collects "- k: v" items for the current list key

    def flush_sub():
        # merge collected code_refs dict lines: "symbol: X" + "grep_hint: Y" → "symbol: X | grep_hint: Y"
        nonlocal sub
        if not sub:
            return
        merged = []
        for s in sub:
            if merged and (s.startswith("grep_hint:") or s.startswith("file:")):
                merged[-1] = merged[-1] + " | " + s
            else:
                merged.append(s)
        if key and isinstance(meta.get(key), list):
            meta[key] = meta[key] + merged
        sub = []

    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indented = len(line) - len(line.lstrip()) > 0
        m = re.match(r"^([A-Za-z_][\w]*)\s*:\s*(.*)$", stripped)
        if m and not indented:
            if key and sub and isinstance(meta.get(key), list):
                # flush pending nested items before switching keys (same merge as EOF flush)
                flush_sub()
            key = m.group(1)
            val = m.group(2).strip()
            if val == "":
                meta[key] = []  # may be filled by following list items
            elif val.startswith("[") and (val.endswith("]") or re.match(r"^\[[^\]]*\]\s*#", val)):
                # inline list: [a, b, c] / []  (trailing "# comment" tolerated)
                val = re.sub(r"\]\s*#.*$", "]", val)
                inner = val[1:-1].strip()
                meta[key] = [] if not inner else [
                    item.strip().strip('"').strip("'")
                    for item in inner.split(",") if item.strip()
                ]
            else:
                meta[key] = val.strip('"').strip("'")
        elif stripped.startswith("- ") and key:
            if not isinstance(meta.get(key), list):
                meta[key] = []
            item = stripped[2:].strip().strip('"').strip("'")
            if item.startswith(("symbol:", "grep_hint:", "file:")):
                # nested list-of-dict item (code_refs): collect "k: v" lines, merged below
                sub.append(item)
                continue
            meta[key].append(item)
        elif m and indented and sub:
            # continuation field of the previous "- k: v" dict item (e.g. "  grep_hint: ...")
            sub.append(stripped)
    flush_sub()
    return meta

for pattern in CARD_FILE_GLOBS:
    for path in sorted(root.glob(pattern)):
        if path.name == "README.md":
            continue
        rel = path.relative_to(root).as_posix()
        text = path.read_text(errors="ignore")
        meta = parse_frontmatter(text)
        if not meta:
            # non-card markdown without frontmatter — not a knowledge card
            continue
        title_match = re.search(r"^#\s+(.+?)\s*$", text, flags=re.M)
        total_lines = len(text.splitlines())
        # flatten code_refs [{symbol, grep_hint}] into index-searchable strings
        code_refs_flat = []
        cr = meta.get("code_refs", [])
        if isinstance(cr, list):
            for item in cr:
                s = str(item)
                # "symbol: doDecideCalMode" (flat parse) or dict-like residue — keep as-is
                code_refs_flat.append(s)
        cards.append({
            "id": meta.get("id") or rel,
            "title": meta.get("title") or (title_match.group(1) if title_match else path.stem),
            "domain": meta.get("domain", "global"),
            "type": meta.get("type", "judgment"),
            "path": rel,
            "anchor": "",
            "line": 1,
            "end_line": total_lines,
            "tags": meta.get("tags", []) if isinstance(meta.get("tags"), list) else ([meta["tags"]] if "tags" in meta else []),
            "summary": meta.get("summary", ""),
            "confidence": meta.get("confidence", ""),
            "code_refs": code_refs_flat,
        })

# ---------- 2. Section-level anchors: big module/domain files ----------
SECTION_FILE_GLOBS = [
    "core/*.md",
    "core/_aggregate/*.md",
    "product-facts/*.md",
    "product-prd-framework/03_domain_packs/*/*.md",
    "domain/*.md",
    "modules/global.md",
]

for pattern in SECTION_FILE_GLOBS:
    for path in sorted(root.glob(pattern)):
        if path.name == "README.md":
            continue
        rel = path.relative_to(root).as_posix()
        lines = path.read_text(errors="ignore").splitlines()
        # collect all ## headings first, then compute section end lines;
        # skip fenced code blocks (``` toggles in-fence state) so example
        # "## xxx" inside fences never becomes a phantom section anchor
        in_fence = False
        heading_lines = []
        for lineno, line in enumerate(lines, start=1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            m = re.match(r"^##\s+(.+?)\s*$", line)
            if m:
                heading_lines.append((lineno, m.group(1).strip()))
        for idx, (lineno, heading) in enumerate(heading_lines):
            end_line = heading_lines[idx + 1][0] - 1 if idx + 1 < len(heading_lines) else len(lines)
            if path.parent.name == "core":
                domain = path.stem
            elif path.parent.name == "product-facts":
                domain = path.stem
            elif path.parent.name == "_aggregate":
                domain = "aggregate"
            elif path.parent.parent.name == "03_domain_packs":
                domain = path.parent.name
            else:
                # domain/, modules/global.md: cross-cutting — keep slug (business-rules/learned-rules/…)
                # so "domain=recharge" filters can still hit rules named after a module, plus "global" files
                domain = path.stem if path.stem not in ("global", "index") else "global"
            cards.append({
                "id": f"{path.stem}:{heading}",
                "title": f"{path.stem} · {heading}",
                "domain": domain,
                "type": "section",
                "path": rel,
                "anchor": heading,
                "line": lineno,
                "end_line": end_line,
                "tags": [w for w in re.split(r"[\s/·、,，()（）]", heading) if w],
                "summary": "",
                "confidence": "",
            })

# ---------- write (atomic: tmp + rename, so concurrent readers never see a torn index) ----------
out_file.parent.mkdir(parents=True, exist_ok=True)
payload = {
    "schema_version": 1,
    "generated_at": __import__("datetime").date.today().isoformat(),
    "count": len(cards),
}
# one compact line per card: keeps full file within the Read tool's 2000-line
# default so consumers (loader/writer/reviewer) can load the whole L0 index
# in a single Read without silent truncation.
lines_out = ["{"]
for k, v in payload.items():
    lines_out.append(f'"{k}": {json.dumps(v, ensure_ascii=False)},')  # cards array always follows
lines_out.append('"cards": [')
for i, c in enumerate(cards):
    tail = "," if i < len(cards) - 1 else ""
    lines_out.append(json.dumps(c, ensure_ascii=False, separators=(",", ":")) + tail)
lines_out.append("]")
lines_out.append("}")
tmp = out_file.with_suffix(f".json.{__import__('os').getpid()}.tmp")
tmp.write_text("\n".join(lines_out) + "\n")
tmp.replace(out_file)
print(f"✅ 卡片索引已生成: {out_file} ({len(cards)} 条目, {len(lines_out)} 行)")
if len(lines_out) > 1900:
    print(f"⚠️ 索引已超 {len(lines_out)} 行，逼近 Read 工具 2000 行默认上限——消费者一次 Read 读不全会静默截断。考虑收窄 SECTION_FILE_GLOBS 或压缩条目字段。", file=sys.stderr)
PY
