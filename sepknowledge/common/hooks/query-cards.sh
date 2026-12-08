#!/usr/bin/env bash
# Query the L0 card index (domains/finance/knowledge/_index/cards.json) — 积分商城知识库精确获取入口。
# 渐进式披露：先查索引拿 (path, line, end_line)，再按范围 Read，不整文件加载。
# 双语言通道（AI Native 落地实践 §2.2）：
#   业务关键词（RAG 通道）→ 匹配 id/title/tags/summary/anchor/domain
#   --anchor 代码符号（Grep 通道）→ 反查规则卡的 code_anchor
# 维度过滤（可与关键词、彼此叠加 AND）：
#   --domain finance|common|exchange|ware-stock|point-pay   按域筛
#   --arch jd-sep|fin-point-mall|jifen-soa|...              按系统归属筛
#   --type rule|term|principle|section|case|learned|cross_module|judgment|error_code  按卡型筛
# 用法:
#   bash common/hooks/query-cards.sh <关键词> [关键词2 ...]          # 多词 AND
#   bash common/hooks/query-cards.sh --id finance-R001                # 按稳定ID精确查
#   bash common/hooks/query-cards.sh --anchor submitExchange          # 按代码符号反查
#   bash common/hooks/query-cards.sh --domain exchange 限购            # 仓内按关键词（过滤器）
#   bash common/hooks/query-cards.sh --type term --domain finance      # 维度可组合
#   bash common/hooks/query-cards.sh --limit 5 兑换                    # 限制输出条数
# 输出: TSV—— path <TAB> line <TAB> end_line <TAB> id <TAB> title
#       可直接喂 Read(path, offset=line, limit=end_line-line+1)
# 退出码: 0=有命中; 1=无命中（调用方回退整文件加载）。
set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
INDEX="$REPO_ROOT/domains/finance/knowledge/_index/cards.json"

if [ ! -f "$INDEX" ]; then
  echo "index missing, building..." >&2
  bash "$REPO_ROOT/common/hooks/build-card-index.sh" >&2 || exit 1
fi

# S10 防静默旧索引：索引比任一知识文件旧 → stderr 提醒重建（不阻塞，仍可用旧索引回答）
python3 - "$REPO_ROOT" 2>&1 <<'STALE_PY' | head -1 >&2 || true
import sys
from pathlib import Path
root = Path(sys.argv[1])
idx = root / "domains/finance/knowledge/_index/cards.json"
idx_m = idx.stat().st_mtime
for pat in ["domains/finance/knowledge/*.md", "applications/*/knowledge/*.md", "common/knowledge/*.md"]:
    for f in root.glob(pat):
        if f.stat().st_mtime > idx_m + 1:
            print(f"⚠️ 索引可能过期（{f.name} 比索引新）——建议 bash common/hooks/build-card-index.sh 重建后查询", file=sys.stderr)
            raise SystemExit(0)
STALE_PY

ARGS=("$@")
if [ "${#ARGS[@]}" -eq 0 ]; then
  echo "usage: $0 <关键词...> | --id <id> | --anchor <symbol> | --domain <mod> | --arch <sys> | --type <t> [--limit N]" >&2
  echo "error: no arguments" >&2
  exit 1
fi

MODE="match"
QUERY=()
LIMIT=0
FILTER_DOMAIN=""
FILTER_ARCH=""
FILTER_TYPE=""
i=0
while [ $i -lt ${#ARGS[@]} ]; do
  a="${ARGS[$i]}"
  case "$a" in
    --id) MODE="id"; i=$((i+1)); [ $i -lt ${#ARGS[@]} ] && QUERY+=("${ARGS[$i]}") ;;
    --anchor) MODE="anchor"; i=$((i+1)); [ $i -lt ${#ARGS[@]} ] && QUERY+=("${ARGS[$i]}") ;;
    --domain) i=$((i+1)); [ $i -lt ${#ARGS[@]} ] && FILTER_DOMAIN="${ARGS[$i]}" ;;
    --arch) i=$((i+1)); [ $i -lt ${#ARGS[@]} ] && FILTER_ARCH="${ARGS[$i]}" ;;
    --type) i=$((i+1)); [ $i -lt ${#ARGS[@]} ] && FILTER_TYPE="${ARGS[$i]}" ;;
    --limit) if [ $((i+1)) -lt ${#ARGS[@]} ]; then LIMIT="${ARGS[$((i+1))]}"; i=$((i+1)); else echo "error: --limit requires a value" >&2; exit 1; fi ;;
    *) QUERY+=("$a") ;;
  esac
  i=$((i+1))
done

# --limit 值必须是非负整数（bash 层校验，防 python 裸 traceback——B2 红队 F#1）
if [ -n "${LIMIT:-}" ]; then
  case "$LIMIT" in
    ''|*[!0-9]*) echo "error: --limit requires a non-negative integer, got '$LIMIT'" >&2; exit 1 ;;
  esac
fi

# 空查询词过滤：空串不是查询（防「"" 命中全部卡」的全量泄露——B2 红队 F#2）。
# set -u 下空数组展开会 unbound：统一用 _NOQUERY_ 哨兵传递，python 侧剔除。
NONEMPTY=()
for q in ${QUERY[@]+"${QUERY[@]}"}; do
  [ -n "$q" ] && NONEMPTY+=("$q")
done
HAS_QUERY=0
[ "${#NONEMPTY[@]}" -gt 0 ] && HAS_QUERY=1

if [ "$HAS_QUERY" -eq 0 ] && [ -z "${FILTER_DOMAIN:-}" ] && [ -z "${FILTER_ARCH:-}" ] && [ -z "${FILTER_TYPE:-}" ]; then
  echo "usage: $0 <关键词...> | --id <id> | --anchor <symbol> | --domain <mod> | --arch <sys> | --type <t> [--limit N]" >&2
  echo "error: empty query" >&2
  exit 1
fi

if [ "$HAS_QUERY" -eq 1 ]; then
  QUERY_PASSED=("${NONEMPTY[@]}")
else
  QUERY_PASSED=("_NOQUERY_")
fi

FILTER_DOMAIN="$FILTER_DOMAIN" FILTER_ARCH="$FILTER_ARCH" FILTER_TYPE="$FILTER_TYPE" \
python3 - "$INDEX" "$MODE" "$LIMIT" "${QUERY_PASSED[@]}" <<'PY'
import json
import os
import sys
from pathlib import Path

index_path, mode, limit = sys.argv[1], sys.argv[2], int(sys.argv[3])
queries = [q.lower() for q in sys.argv[4:] if q and q != "_NOQUERY_"]
f_domain = os.environ.get("FILTER_DOMAIN", "")
f_arch = os.environ.get("FILTER_ARCH", "")
f_type = os.environ.get("FILTER_TYPE", "")
if not queries and not (f_domain or f_arch or f_type):
    print("error: empty query", file=sys.stderr)
    raise SystemExit(1)

# 业务同义词映射（PM 口语 → 知识库措辞）。命中口语词时补规范词做 OR 扩展，
# 规范词命中也补口语词——双向。B1 红队证实纯子串匹配在口语问法上 miss。
SYNONYMS = {
    "积分不够": ["积分不足"],
    "积分不足": ["积分不够"],
    "退钱": ["退款", "现金退款"],
    "退款": ["退钱"],
    "余额不准": ["回源延迟", "余额查询"],
    "余额显示": ["回源延迟", "余额查询"],
    "没更新": ["回源延迟"],
    "刷新": ["回源延迟"],
    "实物": ["京东商品", "sku"],
    "扣成负": ["超扣", "为负"],
    "超扣": ["扣成负"],
    "补库存": ["追加库存", "库存追加"],
    "定时自动补": ["定时追加库存"],
    "自动补": ["定时追加库存", "追加"],
}

# 索引损坏 → 人话报错 + exit 1（不裸 traceback——B2 红队 F#3；loader 靠 exit 1 触发回退）
try:
    data = json.loads(Path(index_path).read_text(encoding="utf-8"))
    cards = data["cards"]
except (json.JSONDecodeError, KeyError, OSError) as e:
    print(f"error: card index unreadable ({e}); run bash common/hooks/build-card-index.sh to rebuild", file=sys.stderr)
    raise SystemExit(1)

def dim_ok(c):
    """维度过滤器（--domain/--arch/--type）：可组合，AND 叠加。"""
    if f_domain and c["domain"] != f_domain:
        return False
    if f_arch and c.get("arch", "") != f_arch:
        return False
    if f_type and c["type"] != f_type:
        return False
    return True

hits = []
if mode in ("id", "anchor"):
    field = "id" if mode == "id" else "code_anchor"
    for c in cards:
        if not queries:
            break
        v = c.get(field, "") or (c["id"] if field == "id" else "")
        if v and all(q in v.lower() for q in queries) and dim_ok(c):
            hits.append(c)
else:
    # 业务关键词：多词 AND，跨字段命中（RAG 通道）。
    # 同义词扩展：每个查询词扩出同组词，卡命中「任一同组词」即算该词命中。
    # 无查询词但带维度过滤器 → 纯过滤输出（--domain exchange 等）。
    expanded = []
    for q in queries:
        group = [q] + [s for s in SYNONYMS.get(q, [])]
        expanded.append(group)
    for c in cards:
        if expanded:
            blob = " ".join(filter(None, [
                c["id"], c["title"], c.get("summary", ""), c.get("anchor", ""),
                c["domain"],
                " ".join(c.get("tags", [])),
                c.get("code_anchor", ""),
                c.get("arch", ""),
            ])).lower()
            if not (all(any(g in blob for g in group) for group in expanded) and dim_ok(c)):
                continue
        else:
            if not dim_ok(c):
                continue
        hits.append(c)

if not hits:
    print(f"no hits for queries={queries} domain={f_domain} arch={f_arch} type={f_type}", file=sys.stderr)
    raise SystemExit(1)

if limit > 0:
    hits = hits[:limit]

for c in hits:
    print('\t'.join([
        c["path"], str(c["line"]), str(c["end_line"]), c["id"], c["title"]
    ]))
PY
