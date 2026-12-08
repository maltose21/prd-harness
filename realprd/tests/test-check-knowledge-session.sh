#!/usr/bin/env bash
# Test suite for hooks/check-knowledge-session.sh
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CHECKER="$SCRIPT_DIR/hooks/check-knowledge-session.sh"
TMP_DIR="$(mktemp -d)"
PASS=0
FAIL=0

cleanup() { rm -rf "$TMP_DIR"; }
trap cleanup EXIT

check() {
  local desc="$1" cmd="$2"
  if eval "$cmd" >/dev/null 2>&1; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc"
    FAIL=$((FAIL + 1))
  fi
}

make_repo() {
  local root="$1"
  mkdir -p "$root/knowledge/core" "$root/knowledge/modules" "$root/knowledge/_meta" "$root/knowledge/domain" "$root/knowledge/process"
  : > "$root/knowledge/core/global.md"
  : > "$root/knowledge/modules/global.md"
  cat > "$root/knowledge/_meta/freshness.yaml" <<'YAML'
ttl:
  code_context: "30d or commit_change"
  modules: "30d"
  business_rules: "180d_no_reference"
YAML
}

run_checker() {
  local root="$1" today="$2"
  REALPRD_ROOT="$root" REALPRD_TODAY="$today" "$CHECKER"
}

FRESH="$TMP_DIR/fresh"
make_repo "$FRESH"
cat > "$FRESH/knowledge/index.md" <<'MD'
| 知识源 | 层级 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|------|--------|---------|--------|------|
| Core 代码知识 | Core | 1 | 2026-08-01 | 30天 | ✅ 有效 |
| 产品认知知识库 | Product | 1 | 2026-08-01 | 30天 | ✅ 有效 |
| 业务宪法(Constitution) | Product | 1 | 2026-01-01 | 不过期 | ✅ 有效 |
| 客服 QA | — | 0 | — | 90天 | ⬜ 空（待导入） |
MD

STALE="$TMP_DIR/stale"
make_repo "$STALE"
cat > "$STALE/knowledge/index.md" <<'MD'
| 知识源 | 层级 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|------|--------|---------|--------|------|
| Core 代码知识 | Core | 1 | 2026-07-01 | 30天 | ✅ 有效 |
| Core 横切聚合 | Core | 1 | 2026-07-01 | 随core | ✅ 有效 |
| 已学习规则 | Product | 1 | 2026-07-01 | 180天未引用 | ✅ 有效 |
MD
printf '%s\n' '[AI提取] 待确认' > "$STALE/knowledge/domain/learned-rules.md"
printf '%s\n' '说明示例：[AI提取] 不能作为判定依据。' > "$STALE/knowledge/process/prd-rules-detail.md"

CONFIRMED="$TMP_DIR/confirmed"
make_repo "$CONFIRMED"
cat > "$CONFIRMED/knowledge/index.md" <<'MD'
| 知识源 | 层级 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|------|--------|---------|--------|------|
| Core 代码知识 | Core | 1 | 2026-07-01 | 30天 | ✅ 有效 |
| Core 横切聚合 | Core | 1 | 2026-07-01 | 随core | ✅ 有效 |
| 代码知识索引 | Core | 1 | 2026-07-01 | 30天 | ✅ 有效 |
| 产品认知知识库 | Product | 1 | 2026-07-01 | 30天 | ✅ 有效 |
MD
cat > "$CONFIRMED/knowledge/_meta/freshness.yaml" <<'YAML'
ttl:
  code_context: "30d or commit_change"
  modules: "30d"
modules:
  global:
    status: fresh
    last_sync: "2026-07-01"
    code_ref: "virtual-card-sdk @ abc"
    last_confirmed: "2026-08-16"
  recharge:
    status: fresh
    last_sync: "2026-07-01"
    code_ref: "virtual-card-sdk @ abc"
    last_confirmed: "2026-08-16"
YAML

MISSING="$TMP_DIR/missing"
make_repo "$MISSING"
rm -f "$MISSING/knowledge/modules/global.md"
cat > "$MISSING/knowledge/index.md" <<'MD'
| 知识源 | 层级 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|------|--------|---------|--------|------|
| Core 代码知识 | Core | 1 | 2026-08-01 | 30天 | ✅ 有效 |
MD

echo "=== Test Suite: check-knowledge-session.sh ==="

echo ""
echo "--- Advisory behavior ---"
check "script exists" "test -f '$CHECKER'"
check "script is executable" "test -x '$CHECKER'"
check "script exits 0 even when stale" "run_checker '$STALE' 2026-08-16 >/dev/null"

echo ""
echo "--- Readiness and freshness ---"
check "fresh repo reports ready" "run_checker '$FRESH' 2026-08-16 | grep -q '知识库已就绪'"
check "fresh repo reports within TTL" "run_checker '$FRESH' 2026-08-16 | grep -q '全部在保鲜期内'"
check "empty source is reported" "run_checker '$FRESH' 2026-08-16 | grep -q '待导入知识源：客服 QA'"
check "stale repo reports core expired" "run_checker '$STALE' 2026-08-16 | grep -q 'Core 代码知识.*46天.*TTL 30天'"
check "随core inherits core TTL" "run_checker '$STALE' 2026-08-16 | grep -q 'Core 横切聚合.*TTL 30天'"
check "freshness confirmation suppresses core stale warning" "! run_checker '$CONFIRMED' 2026-08-16 | grep -q 'Core 代码知识.*46天.*TTL 30天'"
check "freshness confirmation is reported" "run_checker '$CONFIRMED' 2026-08-16 | grep -q 'last_confirmed=2026-08-16'"
check "unconfirmed product source can still expire" "run_checker '$CONFIRMED' 2026-08-16 | grep -q '产品认知知识库.*46天.*TTL 30天'"
check "product-only stale advice does not suggest sync-core" "! run_checker '$CONFIRMED' 2026-08-16 | grep -q '优先运行 /sync-core'"
check "product-only stale advice asks PM review" "run_checker '$CONFIRMED' 2026-08-16 | grep -q 'Product 层请 PM 复核'"
check "product-only stale advice routes by evidence source" "run_checker '$CONFIRMED' 2026-08-16 | grep -q '按证据来源通过 /learn、/distill、/intake'"
check "product-only stale advice avoids harvest" "! run_checker '$CONFIRMED' 2026-08-16 | grep -q '/harvest 补充'"
check "180-day learned rules do not expire at 46 days" "! run_checker '$STALE' 2026-08-16 | grep -q '已学习规则.*TTL 180天'"
check "AI extraction marker count is reported" "run_checker '$STALE' 2026-08-16 | grep -q '1 处 \[AI提取\]'"
check "AI extraction examples in process docs are ignored" "! run_checker '$STALE' 2026-08-16 | grep -q '2 处 \[AI提取\]'"
check "missing product global reports not ready" "run_checker '$MISSING' 2026-08-16 | grep -q '知识库未就绪.*knowledge/modules/global.md'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
