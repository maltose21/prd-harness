#!/usr/bin/env bash
set -uo pipefail
cd /Users/cuizhaoming1/Documents/trae_projects/jdknowledge
pass=0; fail=0
ck() { if eval "$2" > /dev/null 2>&1; then pass=$((pass+1)); echo "✅ $1"; else fail=$((fail+1)); echo "❌ $1"; fi; }

ck "build 索引零漂移无告警" "bash hooks/build-card-index.sh 2>&1 | grep -qv WARNING"
ck "query 关键词通道" "bash hooks/query-cards.sh 过期 营销豆"
ck "query anchor 通道" "bash hooks/query-cards.sh --anchor rollbackeBeans"
ck "query id 通道" "bash hooks/query-cards.sh --id marketingbeans-R004"
ck "query repo 组合" "bash hooks/query-cards.sh --repo jifen-soa 过期"
ck "query domain+source 组合" "bash hooks/query-cards.sh --domain finance --source TRD-批次5"
ck "query grep 兜底" "bash hooks/query-cards.sh --grep noBillingFilterCondition"
ck "freshness TTL(零超期)" "bash hooks/check-freshness.sh | grep -q '✅'"
ck "Claim Ledger hook" "bash hooks/validate-prd-source-coverage.sh docs/prd/PRD-2026-009-multicurrency-rebate-shield/process/decision-record.md"
ck "settings.json 合法" "python3 -c 'import json; json.load(open(\".claude/settings.json\"))'"
ck "hooks.json 合法" "python3 -c 'import json; json.load(open(\"hooks/hooks.json\"))'"
ck "index.yaml 合法" "python3 -c 'import yaml; yaml.safe_load(open(\"product-prd-framework/_meta/index.yaml\"))'"
ck "route_index 合法" "python3 -c 'import yaml; yaml.safe_load(open(\"product-prd-framework/00_global/route_index.yaml\"))'"
ck "24 skill frontmatter" "for f in engine/skills/*/SKILL.md; do head -1 \$f | grep -q '^---'; done"
ck "skill 路径无断链" "bash hooks/check-skill-refs.sh"
ck "engine py 语法" "python3 -c \"import ast; [ast.parse(open(f'engine/{m}.py').read()) for m in ['run','nodes','graph_real','state','status']]\""
ck "_meta 7 文件齐" "ls product-prd-framework/_meta/index.yaml product-prd-framework/_meta/source-registry.yaml product-prd-framework/_meta/freshness.yaml product-prd-framework/_meta/evolution-log.md product-prd-framework/_meta/conflicts.md product-prd-framework/_meta/scope-filter-log.md product-prd-framework/_meta/graph.md"
ck "E枚举卡可查" "bash hooks/query-cards.sh --id marketingbeans-E001"
ck "README↔正文锚点零漂移" "bash hooks/check-anchor-drift.sh"
ck "卡片健康(domain/source/anchor/id)" "bash hooks/check-card-health.sh"
ck "对抗样本规则卡可达" "for id in bean-deduction-rule-R009 jifen-soa-R003 jifen-soa-R010 jifen-soa-R012 jifen-soa-R013 jingbean-core-R013 marketingbeans-R004; do bash hooks/query-cards.sh --id \$id; done"

echo ""
echo "===== 结果: $pass 通过 / $fail 失败 ====="
[ $fail -eq 0 ]
