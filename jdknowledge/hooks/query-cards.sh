#!/usr/bin/env bash
# Query the L0 card index (knowledge/_index/cards.json) — 京豆知识库精确获取入口。
# 渐进式披露：先查索引拿 (path, line, end_line)，再按范围 Read，不整文件加载。
# 双语言通道（AI Native 落地实践 §2.2）：
#   业务关键词（RAG 通道）→ 匹配 id/title/tags/summary/anchor/domain/repo
#   --anchor 代码符号（Grep 通道）→ 反查规则卡的 code_anchor
# 维度可组合（AND）：--repo/--domain/--source 作过滤器，可与关键词、彼此叠加。
#   例: bash hooks/query-cards.sh --repo jifen-soa 过期        # 仓内按关键词
#       bash hooks/query-cards.sh --domain finance --source TRD-批次3  # 域内按批次
# 用法:
#   bash hooks/query-cards.sh <关键词> [关键词2 ...]   # 多词 AND
#   bash hooks/query-cards.sh --grep <正文词>            # 正文兜底：grep全文折算到节
#   bash hooks/query-cards.sh --id jifen-soa-R003      # 按稳定ID查（子串语义，R003 查所有仓的 R003）
#   bash hooks/query-cards.sh --anchor deduct          # 按代码符号反查
#   bash hooks/query-cards.sh --repo jifen-soa         # 按仓筛选
#   bash hooks/query-cards.sh --domain finance         # 按域筛选
#   bash hooks/query-cards.sh --source TRD-批次3       # 按来源批次筛选
#   bash hooks/query-cards.sh --limit 5 <查询>         # 限制输出条数
# 输出: TSV—— path <TAB> line <TAB> end_line <TAB> id <TAB> title
#       可直接喂 Read(path, offset=line, limit=end_line-line+1)
# 退出码: 0=有命中; 1=无命中（调用方回退 Grep 全文或整文件加载）。
set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INDEX="$REPO_ROOT/knowledge/_index/cards.json"

if [ ! -f "$INDEX" ] || ! python3 -c "import json,sys; json.load(open('$INDEX'))" 2>/dev/null; then
  echo "index missing or broken, building..." >&2
  bash "$REPO_ROOT/hooks/build-card-index.sh" >&2 || exit 1
fi

ARGS=("$@")
if [ "${#ARGS[@]}" -eq 0 ]; then
  echo "usage: $0 <关键词...> | --id <id> | --anchor <symbol> | --repo <repo> | --domain <domain> | --source <src> [--limit N]" >&2
  echo "error: no arguments" >&2
  exit 1
fi

MODE="match"
QUERY=()
LIMIT=0
i=0
while [ $i -lt ${#ARGS[@]} ]; do
  a="${ARGS[$i]}"
  case "$a" in
    --id) MODE="id"; i=$((i+1)); [ $i -lt ${#ARGS[@]} ] && QUERY+=("${ARGS[$i]}") ;;
    --anchor) MODE="anchor"; i=$((i+1)); [ $i -lt ${#ARGS[@]} ] && QUERY+=("${ARGS[$i]}") ;;
    --grep) MODE="grep"; i=$((i+1)); [ $i -lt ${#ARGS[@]} ] && QUERY+=("${ARGS[$i]}") ;;
    --repo) [ $((i+1)) -lt ${#ARGS[@]} ] && FILTER_REPO="${ARGS[$((i+1))]}"; i=$((i+1)) ;;
    --domain) [ $((i+1)) -lt ${#ARGS[@]} ] && FILTER_DOMAIN="${ARGS[$((i+1))]}"; i=$((i+1)) ;;
    --source) [ $((i+1)) -lt ${#ARGS[@]} ] && FILTER_SOURCE="${ARGS[$((i+1))]}"; i=$((i+1)) ;;
    --limit) [ $((i+1)) -lt ${#ARGS[@]} ] && LIMIT="${ARGS[$((i+1))]}"; i=$((i+1)) ;;
    *) QUERY+=("$a") ;;
  esac
  i=$((i+1))
done

# zsh/bash 数组展开兜底（set -u 下空数组直接 ${QUERY[@]} 会 unbound）
QUERY_STR="${QUERY[*]:-}"

if [ -z "$QUERY_STR" ] && [ -z "${FILTER_REPO:-}" ] && [ -z "${FILTER_DOMAIN:-}" ] && [ -z "${FILTER_SOURCE:-}" ]; then
  echo "usage: $0 <关键词...> | --id <id> | --anchor <symbol> | --repo <repo> | --domain <domain> | --source <src>" >&2
  echo "error: empty query" >&2
  exit 1
fi

if [ -n "${FILTER_REPO:-}" ]; then export QCARDS_REPO="$FILTER_REPO"; fi
if [ -n "${FILTER_DOMAIN:-}" ]; then export QCARDS_DOMAIN="$FILTER_DOMAIN"; fi
if [ -n "${FILTER_SOURCE:-}" ]; then export QCARDS_SOURCE="$FILTER_SOURCE"; fi

# 关键词走环境变量（IFS 分隔），绕开 shell glob/词切分——'*' 等元字符关键词不被偷换
export QCARDS_QUERY="$QUERY_STR"

case "$LIMIT" in ''|*[!0-9]*) LIMIT=0;; esac   # 非数字 limit 归 0（不限制）

python3 - "$INDEX" "$MODE" "$LIMIT" "$REPO_ROOT" <<'PY'
import json
import os
import sys
from pathlib import Path

index_path, mode, limit = sys.argv[1], sys.argv[2], int(sys.argv[3])
repo_root = sys.argv[4]
queries = [q.lower() for q in os.environ.get("QCARDS_QUERY", "").split() if q.strip()]  # 空串/纯空白词丢弃，防 blob 空格恒真
f_repo = os.environ.get("QCARDS_REPO", "")
f_domain = os.environ.get("QCARDS_DOMAIN", "")
f_source = os.environ.get("QCARDS_SOURCE", "")

try:
    data = json.loads(Path(index_path).read_text(encoding="utf-8"))
    cards = data["cards"]
except Exception as e:
    print(f"index broken, fallback to grep whole files: {e}", file=sys.stderr)
    cards = []
    if mode != "grep" and queries:
        mode = "grep"  # 索引不可用时降级为正文 grep，不静默 exit 0

def dim_ok(c):
    if f_repo and c["repo"] != f_repo:
        return False
    if f_domain and c["domain"] != f_domain:
        return False
    if f_source and not c.get("source", "").startswith(f_source):
        return False
    return True

hits = []
if mode == "grep":
    # 正文兜底：grep system_facts 全文，把命中行折算到所在节（输出节锚点范围）
    import subprocess
    pat = queries[0] if queries else ""
    if not pat:
        print("error: empty grep pattern", file=sys.stderr)
        raise SystemExit(1)
    procs = subprocess.run(
        ["grep", "-rni", "--include=*.md", pat, os.path.join(repo_root, os.environ.get("QC_APPS", "applications"))],
        capture_output=True, text=True)
    seen = set()
    for line in procs.stdout.splitlines():
        path, lineno, _ = line.split(":", 2)
        rel = os.path.relpath(path, repo_root)  # grep 输出绝对路径 → 索引相对路径
        # 找该行所属的节锚点（从索引的 section 卡反查）
        best = None
        for c in cards:
            if c["type"] == "section" and c["path"] == rel and c["line"] <= int(lineno) <= c["end_line"]:
                best = c
                break
        if best:
            key = (best["path"], best["line"])
            if key not in seen:
                seen.add(key)
                hits.append(best)
elif mode in ("id", "anchor"):
    field = "id" if mode == "id" else "code_anchor"
    for c in cards:
        if not queries:
            break
        v = c.get(field, "") or (c["id"] if field == "id" else "")
        if v and all(q in v.lower() for q in queries) and dim_ok(c):
            hits.append(c)
else:
    # 业务关键词：多词 AND，跨字段命中（queries 空说明 bash 端只传了纯空白词）
    if not queries and not (f_repo or f_domain or f_source):
        raise SystemExit(1)
    for c in cards:
        blob = " ".join(filter(None, [
            c["id"], c["title"], c.get("summary", ""), c.get("anchor", ""),
            c["domain"], c["repo"],
            " ".join(c.get("tags", [])),
            c.get("code_anchor", ""),
        ])).lower()
        if all(q in blob for q in queries) and dim_ok(c):
            hits.append(c)

if not hits:
    print(f"no hits for queries={queries} repo={f_repo} domain={f_domain} source={f_source}", file=sys.stderr)
    raise SystemExit(1)

if limit > 0:
    hits = hits[:limit]

for c in hits:
    print('\t'.join([
        c["path"], str(c["line"]), str(c["end_line"]), c["id"], c["title"]
    ]))
PY
