#!/usr/bin/env bash
# Card schema validator (评测方法地图·方法九：规则/Schema 自动校验).
# Validates card-level knowledge files (frontmatter-bearing, e.g. judgment-cards)
# against knowledge/templates/card-template.md contract.
# Advisory: exit 0 always unless the script itself fails; findings go to /ground-check.
set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
KNOWLEDGE_ROOT="${CARD_SCHEMA_ROOT:-${1:-$REPO_ROOT/knowledge}}"

python3 - "$KNOWLEDGE_ROOT" <<'PY'
from __future__ import annotations

import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
findings: list[str] = []

REQUIRED_FIELDS = ["schema_version", "id", "type", "title", "domain", "summary", "confidence", "source_refs", "last_verified"]
ALLOWED_TYPES = {"judgment", "glossary", "business-rule", "integration", "case", "faq", "learned"}
ALLOWED_CONFIDENCE = {"confirmed", "code_backed", "inferred", "stale"}
DOMAIN_CODES = {"SET", "MYC", "REC", "TRA", "CLM", "SHD", "MEA", "GLB"}
ID_RE = re.compile(r"^(SET|MYC|REC|TRA|CLM|SHD|MEA|GLB)-(JDG|GLS|RUL|INT|CASE|FAQ|LR)-\d{3}$")

def parse_frontmatter(text: str) -> tuple[dict, bool]:
    if not text.startswith("---"):
        return {}, False
    end = text.find("\n---", 3)
    if end < 0:
        return {}, False
    raw = text[3:end]
    meta: dict = {}
    key = None
    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_][\w]*)\s*:\s*(.*)$", stripped)
        if m:
            key = m.group(1)
            val = m.group(2).strip()
            if val == "":
                meta[key] = []
            elif val.startswith("[") and (val.endswith("]") or re.match(r"^\[[^\]]*\]\s*#", val)):
                # inline list: [a, b, c] / []  (trailing "# comment" tolerated)
                val = re.sub(r"\]\s*#.*$", "]", val)
                inner = val[1:-1].strip()
                meta[key] = [] if not inner else [
                    item.strip().strip('"').strip("'")
                    for item in inner.split(",") if item.strip()
                ]
            else:
                # strip surrounding quotes for scalars
                v = val
                if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                    v = v[1:-1]
                meta[key] = v
        elif stripped.startswith("- ") and key:
            if not isinstance(meta.get(key), list):
                meta[key] = []
            item = stripped[2:].strip()
            if len(item) >= 2 and item[0] == item[-1] and item[0] in "\"'":
                item = item[1:-1]
            meta[key].append(item)
    return meta, True

card_files = sorted(root.glob("judgment-cards/*.md"))
all_ids: dict[str, str] = {}
stats = {"checked": 0, "with_fm": 0}

for path in card_files:
    rel = path.relative_to(root).as_posix()
    if path.name == "README.md":
        continue
    stats["checked"] += 1
    text = path.read_text(errors="ignore")
    meta, has_fm = parse_frontmatter(text)
    if not has_fm:
        findings.append(f"❌ 缺 frontmatter: {rel}")
        continue
    stats["with_fm"] += 1

    # required fields
    for field in REQUIRED_FIELDS:
        if field not in meta:
            findings.append(f"❌ 必填字段缺失 {rel}: {field}")
    if findings and findings[-1].startswith(f"❌ 必填字段缺失 {rel}: schema_version"):
        pass  # keep collecting other findings

    cid = meta.get("id", "")
    if isinstance(cid, list):
        findings.append(f"❌ id 字段格式错误 {rel}: 值为列表（frontmatter 键值结构被破坏，如键行被删但列表项残留）")
        continue
    if not cid:
        continue
    if not ID_RE.match(str(cid)):
        findings.append(f"❌ id 格式不合法 {rel}: {cid}（应为 域缩写-类型缩写-序号，如 REC-JDG-001）")
    if cid in all_ids:
        findings.append(f"❌ id 重复 {rel}: {cid} 已用于 {all_ids[cid]}")
    else:
        all_ids[cid] = rel

    if isinstance(meta.get("type"), list) or isinstance(meta.get("confidence"), list):
        findings.append(f"❌ 枚举字段值异常（列表）{rel}: frontmatter 键值结构被破坏")
    elif meta.get("type") and meta["type"] not in ALLOWED_TYPES:
        findings.append(f"❌ type 枚举不合法 {rel}: {meta['type']}")
    elif meta.get("confidence") and meta["confidence"] not in ALLOWED_CONFIDENCE:
        findings.append(f"❌ confidence 枚举不合法 {rel}: {meta['confidence']}")
    if meta.get("domain") and str(meta.get("domain")) not in {"settlement","my-cards","recommendation","transfer-gift","claim-fund","shop-display","meal-card","global"}:
        findings.append(f"⚠️ domain 非已知模块 {rel}: {meta['domain']}（对照 modules/global.md 模块地图）")

    # evidence gate (评测方法三): confirmed/code_backed must carry source_refs
    conf = meta.get("confidence", "")
    if isinstance(conf, list):
        conf = ""  # already reported as 键值结构被破坏 above; skip gate to avoid TypeError
    srcs = meta.get("source_refs", [])
    if conf in {"confirmed", "code_backed"} and not srcs:
        findings.append(f"❌ {conf} 卡必须带 source_refs {rel}")
    if conf == "code_backed":
        has_core_ref = any("core/" in str(s) for s in srcs) if isinstance(srcs, list) else False
        if not has_core_ref:
            findings.append(f"❌ code_backed 卡 source_refs 应指向 Core 层文件 {rel}")

    # source_refs must resolve (证据反查·可自动部分)
    # refs are repo-relative ("knowledge/core/...") — resolve against knowledge root, then repo root
    if isinstance(srcs, list):
        for s in srcs:
            s = str(s)
            m = re.match(r"^(.+)#(.+)$", s)
            ref_path = m.group(1) if m else s
            target = root / ref_path
            if not target.is_file():
                target = root.parent / ref_path
            if not target.is_file():
                findings.append(f"❌ source_ref 文件不存在 {rel}: {s}")
            elif m and m.group(2) not in target.read_text(errors="ignore"):
                findings.append(f"⚠️ source_ref 锚点未命中 {rel}: {s}")

# second pass: related dangling refs (needs all ids collected)
for path in card_files:
    if path.name == "README.md":
        continue
    rel = path.relative_to(root).as_posix()
    text = path.read_text(errors="ignore")
    meta, _ = parse_frontmatter(text)
    rels = meta.get("related", [])
    for r in rels if isinstance(rels, list) else []:
        r = str(r)
        if r in all_ids:
            continue
        # legacy in-file links like [[core/xxx]] or knowledge paths are allowed
        if r.startswith("[[") or "/" in r:
            continue
        findings.append(f"⚠️ related 悬空引用 {rel}: {r}")

# third pass: last_verified staleness (judgment_cards ttl = 30d or code_ref_change)
import datetime
today = datetime.date.today()
for path in card_files:
    if path.name == "README.md":
        continue
    rel = path.relative_to(root).as_posix()
    meta, _ = parse_frontmatter(path.read_text(errors="ignore"))
    lv = str(meta.get("last_verified", "")).split("#")[0].strip()
    if lv:
        try:
            age = (today - datetime.date.fromisoformat(lv)).days
            if age > 30:
                findings.append(f"⚠️ last_verified 已超 30 天未复核（{lv}，{age} 天）{rel} — 判『真新增』前建议回源码复核（freshness.yaml judgment_cards ttl）")
        except ValueError:
            findings.append(f"⚠️ last_verified 日期格式不合法 {rel}: {lv}（应为 YYYY-MM-DD）")

print(f"卡片 Schema 校验：检查 {stats['checked']} 张卡（{stats['with_fm']} 张带 frontmatter）")
if findings:
    print("发现问题：")
    for f in findings:
        print(f"  {f}")
    hard = [f for f in findings if f.startswith("❌")]
    sys.exit(2 if hard else 3)  # 2 = 阻断性 schema 错误; 3 = 仅 ⚠️ advisory（stale/悬空等）
print("✅ 未发现 Schema 问题")
PY
