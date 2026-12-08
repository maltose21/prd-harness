#!/usr/bin/env bash
# 京豆 PRD 来源覆盖校验 hook（留痕层：把"靠AI自报"变"机器当场拦"）
# 对标 财经PRD-Harness-2 规则2/4：留痕必须机器记录，缺来源必须显式暴露。
# 用法：PRD 产出后运行 `bash hooks/validate-prd-source-coverage.sh <prd.md>`
# 退出码：0=通过或仅告警；1=有 unsupported/contradicted 未放行项（硬阻断）。

set -uo pipefail

FILE="${1:-}"
if [ -z "$FILE" ] || [ ! -f "$FILE" ]; then
  echo "用法: bash hooks/validate-prd-source-coverage.sh <prd文件.md>" >&2
  exit 2
fi

content="$(cat "$FILE")"
warn=0
block=0

echo "=== PRD 来源覆盖校验: $FILE ==="

# 检查1: 是否有 Claim Ledger 段落
if ! echo "$content" | grep -qE "Claim Ledger|claim_ledger|claim_id"; then
  echo "❌ [阻断] 未找到 Claim Ledger 段落。PRD 必须含可溯源结论表（见 06_prd_templates/main_prd_template.md 第9节）。"
  block=1
else
  echo "✅ Claim Ledger 段落存在"

  # 检查2: 提取 claim 行（以 C 开头的表格行），逐条查 source
  claim_lines="$(echo "$content" | grep -E "^\|[[:space:]]*C[0-9]{3}" || true)"
  claim_count="$(echo "$claim_lines" | grep -c "C[0-9]" || true)"

  if [ "$claim_count" -eq 0 ]; then
    echo "⚠️ [告警] Claim Ledger 有表头但无 claim 条目（C001...）。关键结论未入表 = 溯源空转。"
    warn=$((warn+1))
  else
    echo "✅ Claim Ledger 有 $claim_count 条 claim"

    # 检查3: 每条 claim 是否有 source（非空、非 "-"、非 "待补"）
    no_source="$(echo "$claim_lines" | awk -F'|' '{
      # source 通常在第6列(claim_id|prd_section|claim_text|claim_type|source|...)
      src=$6
      gsub(/^[ \t]+|[ \t]+$/,"",src)
      if (src=="" || src=="-" || src ~ /待补|TODO|待填/) print $2
    }' || true)"
    if [ -n "$no_source" ]; then
      echo "❌ [阻断] 以下 claim 缺 source（无法溯源）:"
      echo "$no_source" | sed 's/^/     claim /'
      block=1
    else
      echo "✅ 所有 claim 都有 source"
    fi

    # 检查3.5: source 指向的文件路径是否真实存在（防瞎编来源/写错路径）
    # 提取 source 里形如 `path/to/file.md` 或 path/to/file.md#Lxx 的仓库相对路径
    src_paths="$(echo "$claim_lines" | awk -F'|' '{print $6}' | grep -oE '[A-Za-z0-9_./-]+\.(md|yaml|java|json)' | sort -u || true)"
    missing_src=""
    for p in $src_paths; do
      # 去掉 #Lxx 锚点和行号后缀
      clean="$(echo "$p" | sed 's/#.*//')"
      # 只跳过外部代码引用(~/jd-repos 的 Java 类名,不在本库);docs/training 等库内路径一律真检查
      case "$clean" in
        *OcsServiceImpl*|*AllowanceInfo*|*.java) continue ;;
      esac
      if [ ! -f "$clean" ]; then
        missing_src="$missing_src $clean"
      fi
    done
    if [ -n "$missing_src" ]; then
      echo "❌ [阻断] 以下 source 路径在知识库中不存在（疑似瞎编/路径写错）:"
      for m in $missing_src; do echo "     $m"; done
      block=1
    else
      echo "✅ source 路径存在性校验通过（库内路径都真实存在）"
    fi

    # 检查3.6: source 里引用的稳定ID(Rxxx/Exxx)是否真在其指向的文件里(防锚点飘/内容对不上)
    # 逐条 claim：若 source 同时含"库内文件路径"和"稳定ID"，去该文件 grep 这个ID
    anchor_bad=""
    while IFS= read -r line; do
      [ -z "$line" ] && continue
      src="$(echo "$line" | awk -F'|' '{print $6}')"
      # 该 claim source 引用的稳定ID(如 R031 / admin.shoppingbeans.jd.local-R029)
      ids="$(echo "$src" | grep -oE '[A-Za-z0-9_.-]*-R[0-9]{3}|[^A-Za-z]R[0-9]{3}|[^A-Za-z]E[0-9]{3}' | grep -oE 'R[0-9]{3}|E[0-9]{3}' | sort -u || true)"
      [ -z "$ids" ] && continue
      # 该 claim source 引用的库内 .md 文件
      f="$(echo "$src" | grep -oE '[A-Za-z0-9_./-]+\.md' | grep -v 'docs/training' | head -1 | sed 's/#.*//')"
      [ -z "$f" ] || [ ! -f "$f" ] && continue
      for id in $ids; do
        if ! grep -qE "\[?[A-Za-z0-9_.-]*$id\]?" "$f"; then
          cid="$(echo "$line" | awk -F'|' '{print $2}' | tr -d ' ')"
          anchor_bad="$anchor_bad ${cid}:${id}未在${f}"
        fi
      done
    done <<< "$claim_lines"
    if [ -n "$anchor_bad" ]; then
      echo "❌ [阻断] 以下 claim 的稳定ID锚点在 source 文件里找不到（内容对不上/锚点飘）:"
      for a in $anchor_bad; do echo "     $a"; done
      block=1
    else
      echo "✅ 稳定ID锚点内容比对通过（引用的Rxxx/Exxx都在source文件里）"
    fi

    # 检查4: review_status = unsupported/contradicted 不允许放行
    bad_status="$(echo "$claim_lines" | grep -iE "unsupported|contradicted" || true)"
    if [ -n "$bad_status" ]; then
      echo "❌ [阻断] 存在 review_status=unsupported/contradicted 的 claim，不允许放行:"
      echo "$bad_status" | sed 's/^/     /' | cut -c1-80
      block=1
    fi

    # 检查5: derived_claim 必须有 reasoning_note 和 counterexample_check
    derived_no_reason="$(echo "$claim_lines" | awk -F'|' '{
      type=$5; gsub(/^[ \t]+|[ \t]+$/,"",type)
      if (type=="derived_claim") {
        reason=$12; check=$13
        gsub(/^[ \t]+|[ \t]+$/,"",reason); gsub(/^[ \t]+|[ \t]+$/,"",check)
        if (reason=="" || reason=="-" || check=="" || check=="-") print $2
      }
    }' || true)"
    if [ -n "$derived_no_reason" ]; then
      echo "⚠️ [告警] 以下 derived_claim 缺 reasoning_note 或 counterexample_check:"
      echo "$derived_no_reason" | sed 's/^/     claim /'
      warn=$((warn+1))
    fi
  fi
fi

# 检查6: 高风险词出现但无待确认标记
if echo "$content" | grep -qE "资损|资金|不可逆|删除能力|下线" && ! echo "$content" | grep -qE "待确认|human_confirm|needs_confirmation|BLOCKED"; then
  echo "⚠️ [告警] PRD 含高风险词（资损/不可逆等）但无任何待确认标记，可能把高风险结论写成了确定事实。"
  warn=$((warn+1))
fi

echo "=== 结果: 告警 $warn 项，阻断 $block 项 ==="
if [ "$block" -gt 0 ]; then
  echo "❌ 校验未通过：有阻断项，PRD 不可放行，请补齐来源/移除无依据结论。"
  exit 1
fi
if [ "$warn" -gt 0 ]; then
  echo "⚠️ 校验通过但有告警：建议补齐后再交付。"
fi
echo "✅ 来源覆盖校验通过。"
exit 0
