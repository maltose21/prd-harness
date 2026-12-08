#!/usr/bin/env bash
# Query the L0 card index (knowledge/_index/cards.json) — the precise entry point
# for "minimal, exact knowledge fetching" (最小·最精确获取).
# Read-only against knowledge sources. If the index file is missing, it is built
# once (that write is to the derived _index/ artifact, not knowledge facts).
#
# Usage:
#   hooks/query-cards.sh <keyword> [keyword2 ...]     # match id/title/tags/summary/anchor/domain
#   hooks/query-cards.sh --id REC-JDG-001             # exact card by id
#   hooks/query-cards.sh --domain recommendation      # all cards of a domain
#   hooks/query-cards.sh --grep <keyword>             # fallback: grep knowledge body text,
#                                                     #   resolve each hit line to its section
#
# Output: one line per hit, TSV: path <TAB> line <TAB> end_line <TAB> id <TAB> title
# Ready to consume: Read(path, offset=line, limit=end_line-line+1)
# Exit 0 with hits; exit 1 with no hits (caller falls back to whole-file load).
set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
KNOWLEDGE_ROOT="${CARD_INDEX_ROOT:-$REPO_ROOT/knowledge}"
INDEX="$KNOWLEDGE_ROOT/_index/cards.json"

if [ ! -f "$INDEX" ]; then
  echo "index missing, building..." >&2
  bash "$REPO_ROOT/hooks/build-card-index.sh" "$KNOWLEDGE_ROOT" >&2 || exit 1
fi

ARGS=("$@")
if [ "${#ARGS[@]}" -eq 0 ]; then
  echo "usage: $0 <keyword...> | --id <card-id> | --domain <domain> | --grep <keyword>" >&2
  echo "error: no arguments" >&2
  exit 1
fi

MODE="match"
QUERY=()
for a in "${ARGS[@]}"; do
  case "$a" in
    --id) MODE="id" ;;
    --domain) MODE="domain" ;;
    --grep) MODE="grep" ;;
    *) QUERY+=("$a") ;;
  esac
done

if [ "${#QUERY[@]}" -eq 0 ] || [ -z "${QUERY[0]}" ]; then
  echo "usage: $0 <keyword...> | --id <card-id> | --domain <domain> | --grep <keyword>" >&2
  echo "error: empty query" >&2
  exit 1
fi

python3 - "$INDEX" "$MODE" "$KNOWLEDGE_ROOT" "${QUERY[@]}" <<'PY'
import json
import sys
from pathlib import Path

index_path, mode, kroot = sys.argv[1], sys.argv[2], sys.argv[3]
queries = [q.lower() for q in sys.argv[4:]]

data = json.loads(Path(index_path).read_text(errors="ignore"))
cards = data.get("cards", [])

def out(path, line, end, cid, title):
    print(f"{path}\t{line}\t{end}\t{cid}\t{title}")

hits = []
if mode == "grep":
    # body-text fallback: grep knowledge sources, resolve each hit line to its section
    kroot = Path(kroot)
    sections = [c for c in cards if c.get("type") == "section"]
    judgments = [c for c in cards if c.get("type") == "judgment"]
    seen = set()
    globs = ["core/*.md", "product-facts/*.md", "domain/*.md", "modules/global.md", "judgment-cards/*.md"]
    files = []
    for g in globs:
        files.extend(sorted(kroot.glob(g)))
    for f in files:
        if f.name == "README.md":
            continue
        rel = f.relative_to(kroot).as_posix()
        for ln, line in enumerate(f.read_text(errors="ignore").splitlines(), 1):
            low = line.lower()
            if all(q in low for q in queries):
                # resolve to containing section
                best = None
                for s in sections:
                    if s["path"] == rel and s["line"] <= ln <= s["end_line"]:
                        best = s
                        break
                if best is None:
                    # inside frontmatter/head of a judgment card
                    for j in judgments:
                        if j["path"] == rel:
                            best = j
                            break
                if best is not None:
                    key = (best["path"], best["line"])
                    if key not in seen:
                        seen.add(key)
                        hits.append(best)
                else:
                    key = (rel, ln)
                    if key not in seen:
                        seen.add(key)
                        hits.append({"path": rel, "line": ln, "end_line": ln, "id": f"{rel}:{ln}", "title": "(正文命中,无节锚点)"})
else:
    for c in cards:
        if mode == "id":
            if c.get("id", "").lower() == queries[0]:
                hits.append(c)
        elif mode == "domain":
            if c.get("domain", "") == queries[0]:
                hits.append(c)
        else:
            # all queries must hit somewhere (AND), case-insensitive substring
            hayfields = " ".join([
                str(c.get("id", "")), c.get("title", ""), c.get("anchor", ""),
                c.get("summary", ""), c.get("domain", ""),
                " ".join(c.get("tags", []) or []),
            ]).lower()
            if all(q in hayfields for q in queries):
                hits.append(c)

if not hits:
    sys.exit(1)

# stable order: judgment cards first (densest curated facts), then sections by path,line
hits.sort(key=lambda c: (0 if c.get("type") == "judgment" else 1, c.get("path", ""), c.get("line", 0)))

for c in hits:
    out(c.get("path", ""), c.get("line", 1), c.get("end_line", c.get("line", 1)), c.get("id", ""), c.get("title", ""))
PY
