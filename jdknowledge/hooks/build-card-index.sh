#!/usr/bin/env bash
# Build L0 card index: knowledge/_index/cards.json
# 京豆 PRD 知识库的规则级/节级 L0 索引（渐进式披露第 0 层）。
# 数据源（全部为既有登记，不新造事实）：
#   1. applications/<repo>/system_facts/README.md 的稳定ID索引表（权威登记）
#   2. applications/<repo>/system_facts/*.md 的规则行与节级锚点（## 标题 + 行号范围）
#   3. capability-map/repo-domain-registry.yaml（repo → domain 归属）
# 产物只写 knowledge/_index/（派生索引，不是知识事实本体）。
# 用法: bash hooks/build-card-index.sh
# 退出码: 0=构建成功; 1=扫描失败。
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_DIR="$REPO_ROOT/knowledge/_index"
OUT_FILE="$OUT_DIR/cards.json"
REGISTRY="$REPO_ROOT/capability-map/repo-domain-registry.yaml"
APPS_ROOT="$REPO_ROOT/applications"

mkdir -p "$OUT_DIR"

python3 - "$APPS_ROOT" "$REGISTRY" "$OUT_FILE" <<'PY'
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path

apps_root = Path(sys.argv[1])
registry_path = Path(sys.argv[2])
out_file = Path(sys.argv[3])

if not apps_root.is_dir():
    print(f"ERROR: applications root not found: {apps_root}", file=sys.stderr)
    raise SystemExit(1)

# ---------- repo -> domain from registry ----------
repo_domain: dict[str, str] = {}
cur_domain = None
KNOWN_DOMAINS = {"finance", "budget", "jobs", "board", "sep", "shoppingbeans", "mall"}
seen_domain_keys = 0
for line in registry_path.read_text(encoding="utf-8").splitlines():
    # 域键形如 "  finance:"（恰 2 空格缩进的已知域名；4 空格是子键如 repos:，不认）
    dm = re.match(r"^  ([a-z]+):\s*$", line)
    if dm:
        if dm.group(1) not in KNOWN_DOMAINS:
            continue  # 未知域键告警但跳过，不中断
        cur_domain = dm.group(1)
        seen_domain_keys += 1
        continue
    rm = re.match(r"^\s*- \{ name: ([^,]+),", line)
    if rm and cur_domain:
        repo_domain[rm.group(1)] = cur_domain
if seen_domain_keys == 0:
    print("ERROR: registry 域键零命中（缩进或格式变化），repo→domain 归属会全空", file=sys.stderr)
    raise SystemExit(1)
if any(not d for d in repo_domain.values()):
    print(f"WARNING: {sum(1 for d in repo_domain.values() if not d)} 个仓 domain 为空", file=sys.stderr)

# ---------- route_index aliases → 仓级检索别名 ----------
# 别名按 route 的 required_sources 命中的仓注入（不是 domain 全仓）：
# "验资"只应打到 jd-sep/fin-point-mall 的卡，不能污染 bean-deduction-rule。
route_repo_aliases: dict[str, list[str]] = {}   # repo -> [别名...]
route_path = apps_root.parent / "product-prd-framework" / "00_global" / "route_index.yaml"
try:
    import yaml
    ri = yaml.safe_load(route_path.read_text(encoding="utf-8")) or {}
    REPO_IN_PATH = re.compile(r"applications/([A-Za-z0-9_.\-]+)/system_facts")
    for entry in ri.get("entries", []):
        words = [w for w in (entry.get("aliases") or []) if len(w) >= 2]
        if not words:
            continue
        for src in entry.get("required_sources", []) or []:
            m = REPO_IN_PATH.match(str(src.get("path", "")))
            if m:
                route_repo_aliases.setdefault(m.group(1), []).extend(words)
        for src in entry.get("optional_sources", []) or []:
            m = REPO_IN_PATH.match(str(src.get("path", "")))
            if m:
                route_repo_aliases.setdefault(m.group(1), []).extend(words)
except Exception as e:  # route_index 缺失/损坏不阻塞索引构建
    print(f"NOTE: route_index aliases 未注入: {e}", file=sys.stderr)
domain_alias_words: dict[str, set[str]] = {}
for repo, words in route_repo_aliases.items():
    seen: set[str] = set()
    ordered = []
    for w in words:
        if len(w) >= 2 and w not in seen:
            seen.add(w)
            ordered.append(w)
    domain_alias_words[f"__repo__{repo}"] = ordered

# ---------- parse README 稳定ID索引表 (权威登记) ----------
# 表头: | ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
README_TABLE = re.compile(
    r"^\|\s*\[([A-Za-z0-9_.\-]+)-R(\d+)\]\s*\|\s*(.*?)\s*\|\s*(\S+)\s*\|\s*(.*?)\s*\|\s*([\d\-]+)\s*\|$"
)
# E 枚举表（data-model 状态枚举）: | [E001] | 名称 | 文件 | 代码枚举名 | 日期 |
ENUM_TABLE = re.compile(
    r"^\|\s*\[(E\d+)\]\s*\|\s*(.*?)\s*\|\s*(\S+)\s*\|\s*(.*?)\s*\|\s*([\d\-]+)\s*\|$"
)

registry_entries: dict[str, dict] = {}  # id -> entry from README table
for readme in sorted(apps_root.glob("*/system_facts/README.md")):
    repo = readme.parent.parent.name
    for line in readme.read_text(encoding="utf-8").splitlines():
        m = README_TABLE.match(line)
        if m:
            rid = f"{repo}-R{m.group(2)}"
            registry_entries[rid] = {
                "title": m.group(3),
                "file": m.group(4),
                "code_anchor": m.group(5),
                "last_verified": m.group(6),
            }
            continue
        em = ENUM_TABLE.match(line)
        if em:
            registry_entries[f"{repo}-{em.group(1)}"] = {
                "title": em.group(2),
                "file": em.group(3),
                "code_anchor": em.group(4),
                "last_verified": em.group(5),
            }

# ---------- scan system_facts files: rule lines + section anchors ----------
RULE_LINE = re.compile(r"^-\s*\[([A-Za-z0-9_.\-]+)-R(\d+)\]\s*(.*)$")
ENUM_LINE = re.compile(r"^-\s*\[(E\d+)\]\s*(.*)$")
SECTION = re.compile(r"^(#{2,3})\s+(.+?)\s*$")
TRD_SEC = re.compile(r"^(TRD-批次\d+)")

cards: list[dict] = []
errors: list[str] = []

for repo_dir in sorted(apps_root.iterdir()):
    sf = repo_dir / "system_facts"
    if not sf.is_dir():
        continue
    repo = repo_dir.name
    domain = repo_domain.get(repo, "")
    blocked = repo in ("asset", "asset-shop")

    for md in sorted(sf.glob("*.md")):
        if md.name == "README.md":
            continue
        rel = f"applications/{repo}/system_facts/{md.name}"
        lines = md.read_text(encoding="utf-8").splitlines()

        cur_anchor = ""
        cur_section_line = 0
        sections: list[dict] = []
        for i, text in enumerate(lines, start=1):
            sm = SECTION.match(text)
            if sm:
                if sections and sections[-1]["end_line"] == len(lines):
                    sections[-1]["end_line"] = i - 1
                cur_anchor = sm.group(2).strip()
                # TRD 节标题形如 "[TRD-批次3-jifen-soa]"，剥掉方括号取批次标记
                cur_anchor = cur_anchor.lstrip("[").rstrip("]")
                cur_section_line = i
                m2s = TRD_SEC.match(cur_anchor)
                sections.append({
                    "id": f"{repo}:{md.stem}#{cur_anchor}",
                    "title": f"{repo} · {md.stem} · {cur_anchor}",
                    "repo": repo,
                    "domain": domain,
                    "type": "section",
                    "path": rel,
                    "anchor": cur_anchor,
                    "line": i,
                    "end_line": len(lines),
                    "tags": [md.stem, cur_anchor],
                    "summary": "",
                    "source": m2s.group(1) if m2s else "code",
                    "last_verified": "",
                    "confidence": "blocked" if blocked else "",
                })
                continue
            rm = RULE_LINE.match(text)
            if not rm:
                # 行首 [E###] 或行内嵌 [E###]（jifen-soa 格式: "- ForceBalance: [E013]1=禁止, [E014]2=允许"），一行多 E 拆多卡
                EMBED_E = re.compile(r"\[(E\d+)\]")
                for em in EMBED_E.finditer(text):
                    eid = f"{repo}-{em.group(1)}"
                    ereg = registry_entries.get(eid)
                    esummary = re.sub(r"\(last_verified:[\d\-]+\)[。.]?\s*$", "", text.split("]", 1)[1] if "]" in text else em.group(0)).strip()[:80]
                    cards.append({
                        "id": eid,
                        "repo": repo,
                        "domain": domain,
                        "type": "enum",
                        "path": rel,
                        "anchor": cur_anchor,
                        "line": i,
                        "end_line": i,
                        "title": ereg["title"] if ereg else esummary[:40],
                        "tags": (ereg["title"] if ereg else esummary).split("，")[:3],
                        "summary": esummary,
                        "code_anchor": ereg["code_anchor"] if ereg else "",
                        "source": source if "source" in dir() else "code",
                        "last_verified": ereg["last_verified"] if ereg else "",
                    })
                    if ereg:
                        ereg["_located"] = True
                continue
            rid = f"{repo}-R{rm.group(2)}"
            body = rm.group(3)
            reg = registry_entries.get(rid)
            # 整段括号包裹的 body（R017/R018 格式）先剥外层
            if body.startswith("(") and body.rstrip("。. ").endswith(")"):
                body = body.lstrip("(").rstrip(")").rstrip("。. ")
            summary = re.sub(r"\(last_verified:[\d\-]+\)[。.]?\s*$", "", body).strip()
            summary = re.sub(r"^`[^`]+`[:：]?", "", summary).strip()
            summary = re.sub(r"\(来源:[^)]*\)[。.]?\s*$", "", summary).strip()
            summary = re.sub(r",?\s*last_verified:[\d\-]+[。.]?\s*$", "", summary).strip()
            # 来源标记：正文 (来源:TRD-批次N...) 优先，其次所在 TRD 节，默认 code
            trd = re.search(r"来源:(TRD-批次\d+)", text)
            if trd:
                source = trd.group(1)
            else:
                m2 = TRD_SEC.match(cur_anchor)
                source = m2.group(1) if m2 else "code"
            code_m = re.match(r"`([^`]+)`", body)
            base_tags = (reg["title"] if reg else summary).split("，")[:3]
            # 注入仓级路由别名（受限）：按别名声明顺序保序注入，防 set 无序截断丢高频词
            repo_al = domain_alias_words.get(f"__repo__{repo}", [])
            summary_lower = summary.lower()
            extra = []
            for w in repo_al:
                if w not in summary_lower and w not in rid and w not in extra:
                    extra.append(w)
                if len(extra) >= 12:
                    break
            cards.append({
                "id": rid,
                "repo": repo,
                "domain": domain,
                "type": "rule",
                "path": rel,
                "anchor": cur_anchor,
                "line": i,
                "end_line": i,
                "title": reg["title"] if reg else summary[:40],
                "tags": base_tags + extra,
                "summary": summary,
                "code_anchor": reg["code_anchor"] if reg else (code_m.group(1) if code_m else ""),
                "source": source,
                "last_verified": reg["last_verified"] if reg else "",
            })
            if reg:
                reg["_located"] = True
        cards.extend(sections)

# README 表里登记但正文没定位到的规则：告警（登记与正文漂移）
for rid, reg in registry_entries.items():
    if "_located" not in reg:
        errors.append(f"{rid} README登记↔正文漂移：登记未定位")

# 反向漂移：正文有规则行但 README 表未登记（补料忘登记 → last_verified 空、不可追溯）
registered = set(registry_entries)
for c in cards:
    if c["type"] == "rule" and c["id"] not in registered:
        errors.append(f"{c['id']} README登记↔正文漂移：正文有但未登记（补料忘登记）")

# 日期漂移：正文 last_verified 与 README 登记不一致（README 优先入索引——不一致即索引吃旧值）
DATE_TAIL = re.compile(r"last_verified:\s*([\d\-]+)")
for c in cards:
    if c["type"] != "rule":
        continue
    reg = registry_entries.get(c["id"])
    if not reg:
        continue
    try:
        rule_text = Path(c["path"]).read_text(encoding="utf-8").splitlines()[c["line"] - 1]
    except (OSError, IndexError):
        continue
    m = DATE_TAIL.search(rule_text)
    if m and m.group(1) != reg["last_verified"]:
        errors.append(f"{c['id']} 日期漂移：正文 {m.group(1)} vs README {reg['last_verified']}（不一致时索引取 README 旧值）")

# 原子写：PID 唯一临时文件 + rename，并发 build 互不干扰
import os
tmp_file = out_file.with_suffix(f".json.{os.getpid()}.tmp")
with tmp_file.open("w", encoding="utf-8") as f:
    f.write("{\n")
    f.write(f'"schema_version": 1,\n"generated_at": "{date.today().isoformat()}",\n')
    f.write(f'"count": {len(cards)},\n"repos": {json.dumps(sorted(repo_domain), ensure_ascii=False)},\n"cards": [\n')
    f.write(",\n".join(json.dumps(c, ensure_ascii=False) for c in cards))
    f.write("\n]\n}\n")
os.replace(tmp_file, out_file)

rule_n = sum(1 for c in cards if c["type"] == "rule")
sec_n = sum(1 for c in cards if c["type"] == "section")
print(f"cards: {len(cards)} (rule={rule_n}, section={sec_n})")
print(f"index: {out_file}")
if errors:
    print(f"WARNING: {len(errors)} 条 README 登记未在正文定位:", file=sys.stderr)
    for e in errors[:20]:
        print(f"  - {e}", file=sys.stderr)
PY
