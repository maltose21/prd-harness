#!/usr/bin/env bash
# Shared deliver-PRD draft-leak scanner.
# Prints grouped leak findings to stdout; empty stdout means pass.

if ! declare -F normalize_prd_text >/dev/null; then
  normalize_prd_text() {
    local text="$1"
    printf '%s' "$text" | python3 -c '
from __future__ import annotations

import sys
import unicodedata

text = unicodedata.normalize("NFKC", sys.stdin.read())
hidden = {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"}
sys.stdout.write("".join(ch for ch in text if ch not in hidden))
'
  }
fi

scan_prd_deliver_leaks() {
  local content="$1"
  local deliver_leaks=""
  local hits=""

  # Normalize Unicode so full-width brackets/@ markers and invisible characters
  # cannot hide design/draft intermediate annotations in deliver PRDs.
  content="$(normalize_prd_text "$content")"

  # Analysis is identified by its heading, not by a discarded draft number:
  # a legitimate seventh business chapter must not be treated as leakage.
  hits="$(printf '%s\n' "$content" | grep -nE '^#{2,6}[[:space:]]+([0-9]+(\.[0-9]+)*\.?[[:space:]]+)?(BRD[[:space:]]*(原文|充分性)|需求充分性|维度分解|三方路由问题|溯源记录|知识库变更提议|迭代状态|功能点蓝图)' || true)"
  if [ -n "$hits" ]; then
    deliver_leaks="${deliver_leaks}\n❌ draft分析章节泄漏:\n${hits}"
  fi

  hits="$(printf '%s\n' "$content" | grep -n '<!--[[:space:]]*@reasoning' || true)"
  if [ -n "$hits" ]; then
    deliver_leaks="${deliver_leaks}\n❌ @reasoning决策注释泄漏:\n${hits}"
  fi

  hits="$(printf '%s\n' "$content" | grep -nE '(\[([Ff][Rr][Oo][Mm]|[Rr][Ee][Ff]|来源)[:：][^]]*\]|\[(已确认|代码验证|高置信|需验证|AI提取|待PM补充)[^]]*\]|\[推测[:：][^]]*\])' || true)"
  local confirm_hits=""
  confirm_hits="$(printf '%s\n' "$content" | grep -nE '\[需确认[:：][[:space:]]*产品\]' || true)"
  confirm_hits="$(printf '%s\n' "$confirm_hits" | sed '/^$/d')"
  if [ -n "$confirm_hits" ]; then
    if [ -n "$hits" ]; then
      hits="${hits}
${confirm_hits}"
    else
      hits="$confirm_hits"
    fi
  fi
  if [ -n "$hits" ]; then
    deliver_leaks="${deliver_leaks}\n❌ 来源/确认标注泄漏:\n${hits}"
  fi

  hits="$(printf '%s\n' "$content" | grep -nE '(M-IMPACT|@reasoning|AI-loop|Reviewer|Writer|交叉验证|溯源记录|知识库变更提议|功能点蓝图|feature-list|feature list|功能点清单|/design)' || true)"
  if [ -n "$hits" ]; then
    deliver_leaks="${deliver_leaks}\n❌ 分析层标签/过程痕迹泄漏:\n${hits}"
  fi

  printf '%b' "$deliver_leaks"
}
