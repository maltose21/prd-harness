#!/usr/bin/env bash
# Advisory post-write health scan for knowledge files.
# Runs after Write/Edit/MultiEdit/apply_patch. Exit 0 always: owning commands decide fixes.

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
# shellcheck source=/dev/null
. "$SCRIPT_DIR/lib-hook-input.sh"

payload="$(hook_read_stdin)"
FILE_PATHS=()
while IFS= read -r path; do
  [ -n "$path" ] && FILE_PATHS+=("$path")
done < <(hook_extract_file_paths "$payload" "${CLAUDE_FILE_PATH:-${1:-}}")
[ "${#FILE_PATHS[@]}" -gt 0 ] || exit 0

CARD_INDEX_REFRESH_NEEDED=0
CARD_INDEX_REFRESH_PATHS=()
for FILE_PATH in "${FILE_PATHS[@]}"; do

case "$FILE_PATH" in
  knowledge/*|*/knowledge/*) ;;
  *) continue ;;
esac

rel_path="$FILE_PATH"
case "$rel_path" in
  "$REPO_ROOT"/*) rel_path="${rel_path#"$REPO_ROOT"/}" ;;
  */knowledge/*) rel_path="knowledge/${rel_path#*/knowledge/}" ;;
  /*) rel_path="$FILE_PATH" ;;
  *) rel_path="$FILE_PATH" ;;
esac

path_type="知识库其他路径"
route_advice="先用 /ground-check 定位影响；Core 走 /sync-core；Product/domain 按证据来源走 /learn、/distill、/intake，只有终版 PRD 已评审通过且上线落地才走 /harvest；冲突未裁决前不改知识。"
case "$rel_path" in
  knowledge/core/*)
    path_type="Core 事实层"
    route_advice="Core 修复走 /sync-core；只接收代码或研发文档可验证事实，不用 PM 口述直接补 Core。"
    ;;
  knowledge/code-context/*)
    path_type="Core 证据/研发文档层"
    route_advice="代码上下文修复走 /sync-core；若反向影响产品口径，只输出待确认，不直接改 Product。"
    ;;
  knowledge/modules/*|knowledge/product-facts/*)
    path_type="Product 模块认知层"
    route_advice="Product/Domain 修复按证据来源走 /learn、/distill、/intake；只有终版 PRD 已评审通过且上线落地才走 /harvest；不得承载代码事实或技术实现口径。"
    ;;
  knowledge/domain/business-rules.md|knowledge/domain/card-platform-constitution.md|knowledge/domain/learned-rules.md|knowledge/domain/cross-module-rules.md|knowledge/domain/glossary.md|knowledge/domain/thinking-factors.md)
    path_type="Product 规则/术语层"
    route_advice="Product/Domain 修复按证据来源走 /learn、/distill、/intake；只有终版 PRD 已评审通过且上线落地才走 /harvest；规则、术语、思考因子必须有确认来源。"
    ;;
  knowledge/judgment-cards/*)
    path_type="判断依据层"
    route_advice="判断卡只从真实深查沉淀；更新前先跑 /ground-check 或对应 PRD 复核，证据不足不补卡。卡片必须带 frontmatter（schema_version/id/type/title/domain/summary/confidence/source_refs/last_verified，规范见 knowledge/templates/card-template.md）；confidence=confirmed/code_backed 必须带可解析的 source_refs（可用 hooks/validate-card-schema.sh 校验）。"
    ;;
  knowledge/process/*|knowledge/templates/*)
    path_type="流程/模板层"
    route_advice="流程或模板改动需同步 commands、skills 与 tests；不作为 PRD 阶段业务事实写入知识库。"
    ;;
  knowledge/_meta/graph.md)
    path_type="知识图谱元数据"
    route_advice="图谱修复需先确认规则映射关系；未裁决的 learned-rule 只保留提示，不静默补边。"
    ;;
  knowledge/_meta/*|knowledge/index.md)
    path_type="知识状态/元数据层"
    route_advice="状态台账只记录已确认同步或复核结果；不要为了消除告警而刷新日期。"
    ;;
  knowledge/customer-qa/*|knowledge/meetings/*|knowledge/competitors/*|knowledge/prd-archive/*)
    path_type="外部输入素材层"
    route_advice="素材入库后先蒸馏再沉淀；原始材料走 /distill，外部对话走 /intake，终版 PRD 已评审通过且上线落地才走 /harvest，禁止直接升级为规则。"
    ;;
esac

printf '知识写后健康检查（advisory，不自动修改）：%s\n' "$rel_path"
printf '路径类型：%s\n' "$path_type"
printf '说明：以下扫描只报告当前写入相关风险；%s\n' "$route_advice"

run_scan() {
  local label="$1"
  local command="$2"
  local output
  local rc
  output="$($command 2>&1)"
  rc=$?
  local summary
  summary="$(printf '%s\n' "$output" | grep -E '^(知识格式检查|知识边界检查|✅ 知识图谱校验通过|❌ 知识图谱校验失败|⚠️ 知识图谱提示|卡中台知识库已就绪|⚠️ 知识新鲜度告警|📎 Core 新鲜度|ℹ️ 待导入知识源|建议：|汇总：|告警分流：|-[[:space:]]|[⚠️❌]+[[:space:]])' | head -12)"
  if [ -z "$summary" ]; then
    summary="$(printf '%s\n' "$output" | head -5)"
  fi
  if [ "$rc" -eq 0 ]; then
    printf '\n[%s] 状态：exit 0\n%s\n' "$label" "$summary"
  else
    printf '\n[%s] 状态：exit %s（advisory 已捕获，最终摘要必须说明修复路由）\n%s\n' "$label" "$rc" "$summary"
  fi
}

run_boundary() {
  local had_focus=0
  local old_focus=""
  if [ "${KNOWLEDGE_BOUNDARY_FOCUS+x}" = x ]; then
    had_focus=1
    old_focus="$KNOWLEDGE_BOUNDARY_FOCUS"
  fi

  export KNOWLEDGE_BOUNDARY_FOCUS="$rel_path"
  run_scan "boundary" "$SCRIPT_DIR/check-knowledge-boundary.sh"

  if [ "$had_focus" -eq 1 ]; then
    export KNOWLEDGE_BOUNDARY_FOCUS="$old_focus"
  else
    unset KNOWLEDGE_BOUNDARY_FOCUS
  fi
}

run_format() {
  local had_focus=0
  local old_focus=""
  if [ "${KNOWLEDGE_FORMAT_FOCUS+x}" = x ]; then
    had_focus=1
    old_focus="$KNOWLEDGE_FORMAT_FOCUS"
  fi

  export KNOWLEDGE_FORMAT_FOCUS="$rel_path"
  run_scan "format" "$SCRIPT_DIR/check-knowledge-format.sh"

  if [ "$had_focus" -eq 1 ]; then
    export KNOWLEDGE_FORMAT_FOCUS="$old_focus"
  else
    unset KNOWLEDGE_FORMAT_FOCUS
  fi
}

run_graph_if_relevant() {
  case "$rel_path" in
    knowledge/_meta/graph.md|knowledge/domain/business-rules.md|knowledge/domain/card-platform-constitution.md|knowledge/domain/learned-rules.md|knowledge/modules/global.md)
      run_scan "graph" "$SCRIPT_DIR/validate-knowledge-graph.sh"
      ;;
  esac
}

# Card index refresh is deferred so one multi-file patch rebuilds at most once.
run_card_index_refresh() {
  case "$rel_path" in
    knowledge/core/*|knowledge/product-facts/*|knowledge/domain/*|knowledge/modules/global.md|knowledge/judgment-cards/*|knowledge/core/_aggregate/*|knowledge/product-prd-framework/03_domain_packs/*)
      CARD_INDEX_REFRESH_NEEDED=1
      CARD_INDEX_REFRESH_PATHS+=("$rel_path")
      ;;
  esac
}

# Card schema validation (评测方法九) for card-level writes (advisory).
run_card_schema_check() {
  case "$rel_path" in
    knowledge/judgment-cards/*)
      out="$(bash "$SCRIPT_DIR/validate-card-schema.sh" 2>&1)" && rc=0 || rc=$?
      if [ "$rc" -eq 0 ]; then
        printf '\n[card-schema] 状态：exit 0\n卡片 Schema 校验通过\n'
      elif [ "$rc" -eq 3 ]; then
        printf '\n[card-schema] 状态：exit 3（advisory：仅 ⚠️ 提醒如 last_verified 超 30 天未复核，判『真新增』前回源码复核）\n%s\n' "$out"
      else
        printf '\n[card-schema] 状态：exit %s（advisory，按 knowledge/templates/card-template.md 修复后再写）\n%s\n' "$rc" "$out"
      fi
      ;;
  esac
}

case "$rel_path" in
  knowledge/core/*|knowledge/modules/*|knowledge/product-facts/*)
    run_format
    run_boundary
    run_graph_if_relevant
    run_card_index_refresh
    run_scan "session" "$SCRIPT_DIR/check-knowledge-session.sh"
    ;;
  knowledge/product-prd-framework/03_domain_packs/*)
    run_boundary
    run_card_index_refresh
    run_scan "session" "$SCRIPT_DIR/check-knowledge-session.sh"
    ;;
  knowledge/_meta/graph.md)
    run_boundary
    run_scan "graph" "$SCRIPT_DIR/validate-knowledge-graph.sh"
    run_scan "session" "$SCRIPT_DIR/check-knowledge-session.sh"
    ;;
  knowledge/judgment-cards/*)
    run_boundary
    run_graph_if_relevant
    run_card_schema_check
    run_card_index_refresh
    run_scan "session" "$SCRIPT_DIR/check-knowledge-session.sh"
    ;;
  knowledge/domain/*|knowledge/process/*|knowledge/templates/*|knowledge/code-context/*|knowledge/customer-qa/*|knowledge/meetings/*|knowledge/competitors/*|knowledge/prd-archive/*)
    run_boundary
    run_graph_if_relevant
    run_card_index_refresh
    run_scan "session" "$SCRIPT_DIR/check-knowledge-session.sh"
    ;;
  knowledge/_meta/*.md)
    run_boundary
    run_graph_if_relevant
    run_scan "session" "$SCRIPT_DIR/check-knowledge-session.sh"
    ;;
  knowledge/_meta/*|knowledge/index.md)
    run_scan "session" "$SCRIPT_DIR/check-knowledge-session.sh"
    ;;
  *)
    run_boundary
    run_graph_if_relevant
    run_scan "session" "$SCRIPT_DIR/check-knowledge-session.sh"
    ;;
esac

done

if [ "$CARD_INDEX_REFRESH_NEEDED" -eq 1 ]; then
  if bash "$SCRIPT_DIR/build-card-index.sh" >/dev/null 2>&1; then
    printf '\n[card-index] 状态：exit 0\n已重生成 knowledge/_index/cards.json（本次写入 %s 影响索引层，共 %s 个文件，合并为一次重建）\n' "${CARD_INDEX_REFRESH_PATHS[*]}" "${#CARD_INDEX_REFRESH_PATHS[@]}"
  else
    printf '\n[card-index] 状态：重建失败（advisory）\n%s 写入后卡片索引重生成失败，请手动跑 bash hooks/build-card-index.sh\n' "${CARD_INDEX_REFRESH_PATHS[*]}"
  fi
fi

exit 0
