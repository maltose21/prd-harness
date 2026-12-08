#!/usr/bin/env bash
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1
pass=0; fail=0
ck() { if eval "$2"; then pass=$((pass+1)); echo "✅ $1"; else fail=$((fail+1)); echo "❌ $1"; fi; }

require_card_index() {
  [ -f "$ROOT/knowledge/_index/cards.json" ] || {
    echo "真实索引缺失，停止校验，避免查询脚本重建真实索引" >&2
    return 1
  }
  python3 -c 'import json,sys; json.load(open(sys.argv[1]))' "$ROOT/knowledge/_index/cards.json"
}

check_card_index() {
  local sandbox="$VERIFY_TMP/index-build"
  local log="$VERIFY_TMP/build-card-index.log"
  local rc
  mkdir -p "$sandbox/hooks" "$sandbox/knowledge/_index" || return 1
  cp "$ROOT/hooks/build-card-index.sh" "$sandbox/hooks/build-card-index.sh" || return 1
  ln -s "$ROOT/applications" "$sandbox/applications" || return 1
  ln -s "$ROOT/capability-map" "$sandbox/capability-map" || return 1
  ln -s "$ROOT/product-prd-framework" "$sandbox/product-prd-framework" || return 1
  bash "$sandbox/hooks/build-card-index.sh" >"$log" 2>&1
  rc=$?
  cat "$log"
  [ "$rc" -eq 0 ] || return "$rc"
  if grep -q 'WARNING' "$log"; then
    echo "索引构建包含 WARNING" >&2
    return 1
  fi
  cmp "$ROOT/knowledge/_index/cards.json" "$sandbox/knowledge/_index/cards.json"
}

check_skill_frontmatter() {
  local f
  local count=0
  for f in "$ROOT"/skills/*/SKILL.md; do
    [ -f "$f" ] || return 1
    head -1 "$f" | grep -q '^---' || return 1
    count=$((count+1))
  done
  [ "$count" -eq 6 ]
}

check_freshness() {
  local log="$VERIFY_TMP/freshness.log"
  local rc
  bash "$ROOT/hooks/check-freshness.sh" >"$log" 2>&1
  rc=$?
  cat "$log"
  [ "$rc" -eq 0 ] || return "$rc"
  grep -q '✅' "$log"
}

# 允许直接测试校验函数；作为命令执行时才创建临时目录并运行全部检查。
if [[ "${BASH_SOURCE[0]}" != "$0" ]]; then
  return 0
fi
VERIFY_TMP="$(mktemp -d "${TMPDIR:-/tmp}/verify-all.XXXXXX")" || exit 1
trap 'rm -rf "$VERIFY_TMP"' EXIT

require_card_index || exit 1
ck "build 索引零漂移无告警（隔离副本）" "check_card_index"
ck "query 关键词通道" "bash hooks/query-cards.sh 过期 营销豆"
ck "query anchor 通道" "bash hooks/query-cards.sh --anchor rollbackeBeans"
ck "query id 通道" "bash hooks/query-cards.sh --id marketingbeans-R004"
ck "query repo 组合" "bash hooks/query-cards.sh --repo jifen-soa 过期"
ck "query domain+source 组合" "bash hooks/query-cards.sh --domain finance --source TRD-批次5"
ck "query grep 兜底" "bash hooks/query-cards.sh --grep noBillingFilterCondition"
ck "freshness TTL(零超期)" "check_freshness"
ck "settings.json 合法" "python3 -c 'import json; json.load(open(\".claude/settings.json\"))'"
ck "hooks.json 合法" "python3 -c 'import json; json.load(open(\"hooks/hooks.json\"))'"
ck "index.yaml 合法" "python3 -c 'import yaml; yaml.safe_load(open(\"product-prd-framework/_meta/index.yaml\"))'"
ck "route_index 合法" "python3 -c 'import yaml; yaml.safe_load(open(\"product-prd-framework/00_global/route_index.yaml\"))'"
ck "6 skill frontmatter" "check_skill_frontmatter"
ck "skill 路径无断链" "bash hooks/check-skill-refs.sh"
ck "_meta 7 文件齐" "ls product-prd-framework/_meta/index.yaml product-prd-framework/_meta/source-registry.yaml product-prd-framework/_meta/freshness.yaml product-prd-framework/_meta/evolution-log.md product-prd-framework/_meta/conflicts.md product-prd-framework/_meta/scope-filter-log.md product-prd-framework/_meta/graph.md"
ck "E枚举卡可查" "bash hooks/query-cards.sh --id marketingbeans-E001"
ck "README↔正文锚点零漂移" "bash hooks/check-anchor-drift.sh"
ck "卡片健康(domain/source/anchor/id)" "bash hooks/check-card-health.sh"
ck "对抗样本规则卡可达" "for id in bean-deduction-rule-R009 jifen-soa-R003 jifen-soa-R010 jifen-soa-R012 jifen-soa-R013 jingbean-core-R013 marketingbeans-R004; do bash hooks/query-cards.sh --id \$id; done"

echo ""
echo "===== 结果: $pass 通过 / $fail 失败 ====="
[ $fail -eq 0 ]
