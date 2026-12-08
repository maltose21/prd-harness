#!/usr/bin/env bash
# Deterministic L0 quality gate for finished PRDs — runs at Stop.
# Hard-blocks (exit 2) only objective, non-gameable defects so the model
# self-corrects before the turn ends; semantic checks stay in the Stop agent.
#
# Scope: validates the latest artifact of every recently-touched PRD dir.
#   draft/vN.md / draft/vN.N.md -> full draft contract (§0..§10 + matrix + §8 sources)
#   draft sidecars such as vN.reasoning.md are ignored.
#   deliver/final.md -> trimmed deliver contract (§1..§6, no sources/matrix)
# No PRD present -> exit 0 (nothing to gate).
#
# Design notes (see plan idempotent-cuddling-hearth.md):
# - Section EXISTENCE is hard-gated; "is the prose real or placeholder" is
#   semantic and left to the Stop agent (anti-Goodhart: don't gate non-empty).
# - L0-3 tech-term recheck EXCLUDES §8/§9 (source citations legitimately name
#   code classes as internal verification anchors per CLAUDE.md).
# - Matrix row-vs-functionpoint arithmetic is a SOFT warning, not a hard block
#   (real PRDs use "explicit-not-doing" function points that break the count).
# Exit 0 = pass (warnings may print to stderr), Exit 2 = block.

set -uo pipefail

HOOK_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=/dev/null
. "$HOOK_DIR/lib-prd-tech-scan.sh"
# shellcheck source=/dev/null
. "$HOOK_DIR/lib-prd-deliver-scan.sh"
REPO_ROOT="$(cd "$HOOK_DIR/.." && pwd)"
CALLER_DIR="$PWD"
# Environment targets keep the historical repo-relative convention; positional
# targets are caller-relative, so invoking this gate from another cwd is safe.
EXPLICIT_TARGET="${PRD_L0_TARGET:-${1:-}}"
if [ -n "$EXPLICIT_TARGET" ] && [[ "$EXPLICIT_TARGET" != /* ]]; then
  if [ -n "${PRD_L0_TARGET:-}" ]; then
    EXPLICIT_TARGET="$REPO_ROOT/$EXPLICIT_TARGET"
  else
    EXPLICIT_TARGET="$CALLER_DIR/$EXPLICIT_TARGET"
  fi
fi
if [ -n "$EXPLICIT_TARGET" ] && { [ ! -f "$EXPLICIT_TARGET" ] || [ ! -r "$EXPLICIT_TARGET" ]; }; then
  printf 'BLOCK: 指定的 PRD 不存在或不可读：%s\n' "$EXPLICIT_TARGET" >&2
  exit 2
fi
cd "$REPO_ROOT" || exit 2

# --- Locate targets ---
# Tests/callers may pin an explicit file via PRD_L0_TARGET (absolute or repo-rel).
# Otherwise gate each PRD dir's latest artifact if that artifact was modified in
# the recent window. This catches edits to a non-newest PRD dir while avoiding
# historical draft versions that predate today's L0 contract.
declare -a TARGETS=()
if [ -n "$EXPLICIT_TARGET" ]; then
  TARGETS+=("$EXPLICIT_TARGET")
else
  while IFS= read -r target; do
    [ -n "$target" ] && TARGETS+=("$target")
  done < <(python3 - <<'PY'
from __future__ import annotations

import os
import re
import time
from pathlib import Path

try:
    recent_minutes = int(os.environ.get("PRD_L0_RECENT_MINUTES", "30"))
except ValueError:
    recent_minutes = 30
cutoff = time.time() - max(recent_minutes, 1) * 60

prd_root = Path(os.environ.get("PRD_L0_PRD_ROOT", "docs/prd"))
if not prd_root.exists():
    raise SystemExit(0)

recent_targets: list[Path] = []
all_artifacts: list[Path] = []
official_draft_re = re.compile(r"^v\d+(?:\.\d+)?\.md$")
for prd_dir in sorted(path for path in prd_root.iterdir() if path.is_dir()):
    draft_dir = prd_dir / "draft"
    candidates = [
        path for path in draft_dir.glob("v*.md")
        if official_draft_re.match(path.name)
    ] if draft_dir.is_dir() else []
    final = prd_dir / "deliver" / "final.md"
    if final.is_file():
        candidates.append(final)
    candidates = [path for path in candidates if path.is_file()]
    if not candidates:
        continue
    latest = max(candidates, key=lambda path: path.stat().st_mtime)
    all_artifacts.extend(candidates)
    if latest.stat().st_mtime >= cutoff:
        recent_targets.append(latest)

targets = recent_targets
if not targets and all_artifacts:
    targets = [max(all_artifacts, key=lambda path: path.stat().st_mtime)]

for target in targets:
    print(target)
PY
  )
fi

[ "${#TARGETS[@]}" -eq 0 ] && exit 0   # no PRD artifact — nothing to gate

all_violations=""   # hard (exit 2), accumulated per target
all_warnings=""     # soft (printed, exit 0), accumulated per target

for TARGET in "${TARGETS[@]}"; do
  [ -f "$TARGET" ] || continue

  case "$TARGET" in
    */draft/*|draft/*)
      target_name="${TARGET##*/}"
      if [[ ! "$target_name" =~ ^v[0-9]+([.][0-9]+)?[.]md$ ]]; then
        continue
      fi
      ;;
  esac

  KIND=""

# Classify by path. Prefer explicit /draft/ and /deliver/ directories; only fall
# back to a *deliver* fixture filename outside docs/prd. This avoids misclassing
# docs/prd/PRD-deliverable/draft/v1.md as deliver just because the PRD id contains
# the word "deliver".
case "$TARGET" in
  */draft/*)   KIND="draft" ;;
  */deliver/*) KIND="deliver" ;;
  *deliver*)   KIND="deliver" ;;
  *)           KIND="draft" ;;
esac

[ -f "$TARGET" ] || continue
content="$(normalize_prd_text "$(cat "$TARGET")")"

violations=""   # hard (exit 2)
warnings=""     # soft (printed, exit 0)

# Helper: does an exact "## N" / "## N." section heading exist?
# Use dot+space as the dotted-heading boundary so §0.5 cannot satisfy §0.
has_section() { echo "$content" | grep -qE "^## ${1}(\.[[:space:]]|[[:space:]]|\$)"; }

# ============================================================
# L0-1  Section completeness (EXISTENCE only — hard)
# ============================================================
if [ "$KIND" = "draft" ]; then
  # Draft contract: §0, §0.5, §1..§10
  required=("0" "0\.5" "1" "2" "3" "4" "5" "6" "7" "8" "9" "10")
  missing=""
  for s in "${required[@]}"; do
    if ! has_section "$s"; then
      # de-escape for display
      disp="${s//\\/}"
      missing="${missing} §${disp}"
    fi
  done
  if [ -n "$missing" ]; then
    violations="${violations}\n❌ [L0-1] draft 版缺少必需章节:${missing}（draft 须含 §0~§10，见 draft-template）"
  fi
else
  # Reading-copy chapter numbers are continuous and content-driven.
  missing=""
  if ! printf '%s\n' "$content" | grep -qE '^##[[:space:]]+([0-9]+\.?[[:space:]]+)?(需求)?背景'; then
    missing="${missing} 背景"
  fi
  if ! printf '%s\n' "$content" | grep -qE '^##[[:space:]]+([0-9]+\.?[[:space:]]+)?(功能|需求内容|业务规则)'; then
    missing="${missing} 功能正文"
  fi
  if [ -n "$missing" ]; then
    violations="${violations}\n❌ [L0-1] deliver 版缺少必需章节:${missing}（按标题识别背景与功能正文；其余章节按需，不为凑目录复制规则）"
  fi

  deliver_leaks="$(scan_prd_deliver_leaks "$content")"
  if [ -n "$deliver_leaks" ]; then
    violations="${violations}\n❌ [L0-2] deliver 版残留 draft/design 分析层内容（按内容裁剪内部分析、feature list 引用、@reasoning、来源/置信度标注和分析标签，不按旧章节号裁剪）：${deliver_leaks}"
  fi
fi

# ============================================================
# L0-4  Source-record section (draft only — hard on existence+non-empty)
# ============================================================
if [ "$KIND" = "draft" ]; then
  # §8 溯源记录 must exist AND have at least one content line before next "## "
  sec8="$(echo "$content" | awk '/^## 8[\. ]/{f=1;next} /^## /{f=0} f{print}')"
  sec8_body="$(echo "$sec8" | grep -vE '^\s*$' | grep -vE '^---\s*$' || true)"
  if ! has_section "8"; then
    violations="${violations}\n❌ [L0-4] draft 版缺少 §8 溯源记录章节"
  elif [ -z "$sec8_body" ]; then
    violations="${violations}\n❌ [L0-4] §8 溯源记录章节为空（须逐条记录规则来源）"
  fi
fi

# ============================================================
# L0-5  Combination matrix (draft only)
#   Hard: "### 组合矩阵" heading must exist.
#   Soft: matrix data-row count vs §3.N function-point count (±1).
# ============================================================
if [ "$KIND" = "draft" ]; then
  if ! echo "$content" | grep -qE '^### 组合矩阵'; then
    violations="${violations}\n❌ [L0-5] draft 版缺少 §0.5 的「### 组合矩阵」（维度分解必须含组合矩阵；单一场景请在矩阵后注明依据）"
  else
    # Soft arithmetic — scoped strictly to the matrix block.
    fp_count="$(echo "$content" | grep -cE '^### 3\.[0-9]')"
    matrix_block="$(echo "$content" | awk '/^### 组合矩阵/{f=1;next} f&&/^### /{exit} f{print}')"
    # data rows = table rows that reference a §3.N (exclude header/separator)
    matrix_rows="$(echo "$matrix_block" | grep -E '^\|' | grep -E '§?3\.[0-9]' | grep -cvE '^\|\s*-+' || true)"
    distinct_fps="$(echo "$matrix_block" | grep -oE '3\.[0-9]+' | sort -u | wc -l | tr -d ' ')"
    if [ "$fp_count" -gt 0 ] && [ "$distinct_fps" -gt 0 ]; then
      diff=$(( fp_count - distinct_fps ))
      if [ "$diff" -gt 1 ] || [ "$diff" -lt -1 ]; then
        warnings="${warnings}\n⚠️ [L0-5] 组合矩阵覆盖的功能点数(${distinct_fps}) 与 §3.N 功能点数(${fp_count}) 差异>1，请核对矩阵是否漏覆盖（软提醒，未阻断）"
      fi
    fi
  fi

  # Soft feature-list provenance check — current drafts should show that
  # feature splitting came from /design instead of being re-split inside draft.
  # Historical §0.6 blueprints are still checked if present, but missing §0.6 is
  # no longer a warning after Phase 1.5 /design became the source of truth.
  feature_list_refs="$(echo "$content" | grep -nE 'docs/prd/.*/design/feature-list-v[0-9]+([.][0-9]+)?\.md|design/feature-list-v\{N\}\.md|feature-list-v[0-9]+([.][0-9]+)?\.md|feature-list-v\{N\}\.md' || true)"
  fp_count_for_blueprint="$(echo "$content" | grep -cE '^### 3\.[0-9]')"
  if [ -z "$feature_list_refs" ] && [ "${fp_count_for_blueprint:-0}" -gt 0 ]; then
    warnings="${warnings}\n⚠️ [P2-1] draft 版缺少 design feature list 引用（当前流程要求 /design 产出功能点清单，draft 照清单写正文；历史稿仅软提醒，未阻断）"
  fi

  feature_list_alignment_warnings="$(python3 - "$TARGET" <<'PY'
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path


def normalize(text: str) -> str:
    hidden = {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"}
    text = unicodedata.normalize("NFKC", text)
    return "".join(ch for ch in text if ch not in hidden)


def split_table_row(line: str) -> list[str] | None:
    if not line.lstrip().startswith("|"):
        return None
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    compact = [cell.replace(" ", "") for cell in cells]
    if cells and all(re.fullmatch(r":?-+:?", cell or "-") for cell in compact):
        return None
    return cells


def section_lines(lines: list[str], heading_pattern: str) -> list[str]:
    start_index = None
    for index, line in enumerate(lines):
        if re.match(heading_pattern, line):
            start_index = index + 1
            break
    if start_index is None:
        return []
    result: list[str] = []
    for line in lines[start_index:]:
        if re.match(r"^##\s+", line):
            break
        result.append(line)
    return result


def parse_version(path: Path) -> tuple[int, ...]:
    match = re.search(r"feature-list-v(\d+(?:\.\d+)*)\.md$", path.name)
    if not match:
        return (0,)
    return tuple(int(part) for part in match.group(1).split("."))


def display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(Path.cwd()))
    except ValueError:
        return str(path)


def title_key(title: str) -> str:
    return re.sub(r"[\s\x60*_《》<>（）()：:，,。；;、/\\|-]+", "", title).lower()


draft_path = Path(sys.argv[1])
if not draft_path.is_absolute():
    draft_path = Path.cwd() / draft_path

try:
    draft_text = normalize(draft_path.read_text(errors="ignore"))
except OSError:
    raise SystemExit(0)

if draft_path.parent.name != "draft":
    raise SystemExit(0)

prd_dir = draft_path.parent.parent
design_dir = prd_dir / "design"
referenced_names = re.findall(r"feature-list-v\d+(?:\.\d+)?\.md", draft_text)
referenced_name = referenced_names[-1] if referenced_names else ""

feature_path: Path | None = None
if referenced_name:
    candidate = design_dir / referenced_name
    if candidate.is_file():
        feature_path = candidate
    else:
        print(f"⚠️ [P2-1] draft 引用的 design feature list 不存在：{display_path(candidate)}（软提醒，未阻断）")
        raise SystemExit(0)
else:
    candidates = sorted(design_dir.glob("feature-list-v*.md"), key=parse_version)
    if candidates:
        feature_path = candidates[-1]

if feature_path is None or not feature_path.is_file():
    raise SystemExit(0)

try:
    feature_text = normalize(feature_path.read_text(errors="ignore"))
except OSError:
    raise SystemExit(0)

draft_headings: dict[str, str] = {}
for match in re.finditer(r"^###\s+3\.(\d+)\s+(.+?)\s*$", draft_text, flags=re.M):
    draft_headings[f"3.{match.group(1)}"] = match.group(2).strip()

feature_lines = section_lines(feature_text.splitlines(), r"^##\s+功能点清单\s*$")
header: list[str] = []
feature_rows: dict[str, str] = {}
for line in feature_lines:
    cells = split_table_row(line)
    if not cells:
        continue
    if not header and "#" in cells and "功能点" in cells:
        header = cells
        continue
    if not header:
        continue
    row = {header[index]: cells[index] if index < len(cells) else "" for index in range(len(header))}
    raw_id = row.get("#", "").strip()
    title = row.get("功能点", "").strip()
    if not raw_id or not title:
        continue
    id_match = re.search(r"(?:§\s*)?(3\.\d+)|^\s*(\d+)\s*$", raw_id)
    if not id_match:
        continue
    feature_id = id_match.group(1) or f"3.{id_match.group(2)}"
    feature_rows[feature_id] = title

if not feature_rows or not draft_headings:
    raise SystemExit(0)

missing = [feature_id for feature_id in feature_rows if feature_id not in draft_headings]
extra = [feature_id for feature_id in draft_headings if feature_id not in feature_rows]
renamed = []
for feature_id in feature_rows.keys() & draft_headings.keys():
    design_title = title_key(feature_rows[feature_id])
    draft_title = title_key(draft_headings[feature_id])
    if design_title and draft_title and design_title not in draft_title and draft_title not in design_title:
        renamed.append(f"{feature_id}（design: {feature_rows[feature_id]} / draft: {draft_headings[feature_id]}）")

details: list[str] = []
if missing:
    details.append("draft 缺少 " + "、".join(missing[:8]))
if extra:
    details.append("draft 多出 " + "、".join(extra[:8]))
if renamed:
    details.append("标题不一致 " + "；".join(renamed[:5]))

if details:
    print(
        "⚠️ [P2-1] draft 与 design feature list 对齐异常（"
        + display_path(feature_path)
        + "）："
        + "；".join(details)
        + "（软提醒，未阻断）"
    )
PY
  )"
  if [ -n "$feature_list_alignment_warnings" ]; then
    warnings="${warnings}\n${feature_list_alignment_warnings}"
  fi

  blueprint_block="$(echo "$content" | awk '/^## 0\.6([\. ]|$)/{f=1;next} f&&/^## /{exit} f{print}')"
  if [ -n "$blueprint_block" ]; then
    blueprint_refs="$(echo "$blueprint_block" | grep -oE '3\.[0-9]+' | sort -u | wc -l | tr -d ' ')"
    if [ "${blueprint_refs:-0}" -eq 0 ]; then
      blueprint_refs="$(echo "$blueprint_block" | grep -E '^\|' | grep -vE '^\|[[:space:]]*-+' | grep -vcE '^\|[[:space:]]*#?[[:space:]]*\|[[:space:]]*功能点' || true)"
    fi
    if [ "${fp_count_for_blueprint:-0}" -gt 0 ]; then
      projection_diff=$(( fp_count_for_blueprint - blueprint_refs ))
      if [ "$projection_diff" -ne 0 ]; then
        warnings="${warnings}\n⚠️ [P2-1] 历史 §0.6 功能点蓝图数量(${blueprint_refs}) 与 §3.N 功能点数(${fp_count_for_blueprint}) 不一致，请核对是否漏写或多写功能点（软提醒，未阻断）"
      fi
    fi
  fi

  risk_warnings="$(python3 - "$TARGET" <<'PY'
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    text = Path(sys.argv[1]).read_text(errors="ignore")
except OSError:
    raise SystemExit(0)

section_match = re.search(r"^## 3([\. ]|$).*$(.*?)(?=^## [4-9]|^## 10|\Z)", text, flags=re.M | re.S)
if not section_match:
    raise SystemExit(0)
section_3 = re.sub(r"<!--\s*@reasoning\b.*?-->", "", section_match.group(0), flags=re.S)
headings = list(re.finditer(r"^### 3\.([0-9]+)\s*(.*)$", section_3, flags=re.M))
risk_re = re.compile(r"金额|额度|权益|余额|赠金|本金|抵扣|扣减|扣款|充值|返卡|核销|发放|档位|面额|资损")
warnings: list[str] = []
for index, heading in enumerate(headings):
    end = headings[index + 1].start() if index + 1 < len(headings) else len(section_3)
    block = section_3[heading.start():end]
    if not risk_re.search(block):
        continue
    title = heading.group(0).replace("### ", "", 1).strip()
    missing_parts = []
    if "资损高危" not in block:
        missing_parts.append("资损高危")
    if "对照基准" not in block:
        missing_parts.append("对照基准")
    if not re.search(r"出错场景|错误场景|风险场景", block):
        missing_parts.append("产品可定义的金额/权益出错场景")
    if missing_parts:
        warnings.append(f"⚠️ [P2-4] §3.{heading.group(1)} {title} 涉金额/权益/资产计量，请补 {'、'.join(missing_parts)}（软提醒，未阻断）")

print("\n".join(warnings))
PY
  )"
  if [ -n "$risk_warnings" ]; then
    warnings="${warnings}\n${risk_warnings}"
  fi
fi

# ============================================================
# L0-3  Tech-term recheck (hard) — EXCLUDING source/citation zones
#   §8 溯源记录 / §9 知识库变更提议 legitimately cite code class names as
#   internal verification anchors (allowed by CLAUDE.md). Strip them first.
# ============================================================
# Body under L0-3 jurisdiction = everything EXCEPT §8 and §9.
# Draft: strip @reasoning blocks (decision rationale legitimately names code
# classes; draft-only). Deliver: do NOT strip — a leaked @reasoning in a
# delivered PRD must be caught by the full-text term scan (safety net, spec §4.2).
if [ "$KIND" = "draft" ]; then
	body="$(echo "$content" | awk '
	    /<!--[[:space:]]*@reasoning/{rskip=1}
	    rskip{if(/-->/){rskip=0}; next}
    /^## 8[\. ]/{skip=1}
    /^## 9[\. ]/{skip=1}
    /^## 10[\. ]/{skip=0}
    /^## [0-7]([\. ]|$)/{skip=0}
    !skip{print}
  ')"
else
  # No citation exemption exists in a reading copy, irrespective of numbering.
  body="$content"
fi

term_hits="$(scan_prd_tech_terms "$body")"

if [ -n "$term_hits" ]; then
  violations="${violations}\n❌ [L0-3] 正文含技术术语（§8/§9 溯源区已豁免），请用业务语言重写：${term_hits}"
fi

if [ -n "$warnings" ]; then
  all_warnings="${all_warnings}\nL0 软提醒（不阻断）[$KIND: $TARGET]:${warnings}"
fi

if [ -n "$violations" ]; then
  all_violations="${all_violations}\nBLOCK: PRD L0 门禁未通过 [$KIND: $TARGET]，请修复后再结束：${violations}"
fi
done

# ============================================================
# Verdict
# ============================================================
if [ -n "$all_warnings" ]; then
  echo -e "$all_warnings" >&2
fi

if [ -n "$all_violations" ]; then
  echo -e "$all_violations" >&2
  exit 2
fi

exit 0
