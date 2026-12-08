#!/usr/bin/env bash
# Soft deterministic structure feedback for design feature lists and non-decision
# draft PRD feature points. Conservative by design: only warns on explicit
# structural contract gaps. Exit 0 always; semantic judgment stays with reviewer.

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=/dev/null
. "$SCRIPT_DIR/lib-hook-input.sh"

payload="$(hook_read_stdin)"
FILE_PATH="${CLAUDE_FILE_PATH:-${1:-}}"
FILE_PATH="$(hook_extract_file_path "$payload" "$FILE_PATH")"
READ_PATH="$(hook_resolve_file_path "$FILE_PATH")"

KIND=""
if hook_is_prd_draft_artifact_path "$FILE_PATH"; then
  KIND="draft"
elif hook_is_prd_design_feature_list_artifact_path "$FILE_PATH"; then
  KIND="design"
fi

if [ -z "$KIND" ]; then
  exit 0
fi

if [ ! -f "$READ_PATH" ]; then
  exit 0
fi

content="$(cat "$READ_PATH" | python3 -c '
from __future__ import annotations

import sys
import unicodedata

text = unicodedata.normalize("NFKC", sys.stdin.read())
hidden = {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"}
sys.stdout.write("".join(ch for ch in text if ch not in hidden))
	')"

if [ "$KIND" = "design" ]; then
  python3 - "$READ_PATH" <<'PY'
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

path = Path(sys.argv[1])
try:
    raw_content = path.read_text(errors="ignore")
except OSError:
    raise SystemExit(0)

content = unicodedata.normalize("NFKC", raw_content)
hidden = {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"}
content = "".join(ch for ch in content if ch not in hidden)
lines = content.splitlines()


def has_heading(pattern: str) -> bool:
    return any(re.match(pattern, line) for line in lines)


def section_after(heading_pattern: str) -> list[tuple[int, str]]:
    start_index = None
    for index, line in enumerate(lines):
        if re.match(heading_pattern, line):
            start_index = index + 1
            break
    if start_index is None:
        return []
    result: list[tuple[int, str]] = []
    for index in range(start_index, len(lines)):
        line = lines[index]
        if re.match(r"^#{2,3}\s+", line):
            break
        result.append((index + 1, line))
    return result


warnings: list[str] = []
required_headings = [
    (r"^## 需求池映射", "缺少 ## 需求池映射"),
    (r"^## 功能点清单\s*$", "缺少 ## 功能点清单"),
    (r"^### 拆分决策注释", "缺少 ### 拆分决策注释"),
    (r"^## 迭代状态\s*$", "缺少 ## 迭代状态"),
]
for pattern, message in required_headings:
    if not has_heading(pattern):
        warnings.append(message)

feature_section = section_after(r"^## 功能点清单\s*$")
table_rows = [
    (line_no, line)
    for line_no, line in feature_section
    if re.match(r"^\s*\|", line)
]
header_cells: list[str] = []
data_rows: list[tuple[int, list[str]]] = []
for line_no, line in table_rows:
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    if all(re.fullmatch(r"[-: ]+", cell or " ") for cell in cells):
        continue
    if not header_cells and any(cell in {"#", "功能点"} for cell in cells):
        header_cells = cells
        continue
    data_rows.append((line_no, cells))

required_columns = ["#", "功能点", "需求类型", "主拆分轴", "输入业务信息", "输出业务结果", "复用/配置/真新增", "来源"]
if not header_cells:
    warnings.append("功能点清单表缺少表头行")
else:
    missing_columns = [column for column in required_columns if column not in header_cells]
    if missing_columns:
        warnings.append("功能点清单表缺少表头列：" + "、".join(missing_columns))

if not data_rows:
    warnings.append("功能点清单表缺少功能点数据行")
else:
    for line_no, cells in data_rows:
        if header_cells and len(cells) < len(header_cells):
            warnings.append(f"功能点清单表第 {line_no} 行列数不足")
            continue
        cell_by_column = {header_cells[index]: cells[index] if index < len(cells) else "" for index in range(len(header_cells))}
        empty_columns = [column for column in required_columns if column in cell_by_column and not cell_by_column[column].strip()]
        if empty_columns:
            warnings.append(f"功能点清单表第 {line_no} 行缺少：" + "、".join(empty_columns))

iteration_section = section_after(r"^## 迭代状态\s*$")
if iteration_section and not any("是否可进入 Phase 2" in line for _, line in iteration_section):
    warnings.append("迭代状态缺少是否可进入 Phase 2（draft）结论")

if warnings:
    print("feature list 结构检查：发现结构缺口（软提醒，不阻断）：")
    for warning in warnings:
        print(f"- {warning}")
else:
    print(f"feature list 结构检查：✅ 结构完整（{len(data_rows)} 个功能点条目）。")

raise SystemExit(0)
PY
  exit 0
fi

section3="$(echo "$content" | awk '
  /^## 3([\. ]|$)/{in_section=1; next}
  /^## [0-9]+([\. ]|$)/{if(in_section){in_section=0}}
  in_section{print}
')"

# Strip @reasoning blocks: these can mention factors/classes that are not output blocks.
section3="$(echo "$section3" | awk '
  /<!--[[:space:]]*@reasoning/{skip=1}
  skip{if(/-->/){skip=0}; next}
  {print}
')"

tmpdir="$(mktemp -d)"
trap 'rm -rf "$tmpdir"' EXIT

printf '%s\n' "$section3" | awk -v dir="$tmpdir" '
  /^### 3\.[0-9]+/{idx++; file=sprintf("%s/feature_%03d.txt", dir, idx); print > file; next}
  idx>0 && /^## /{idx=0; file=""}
  idx>0{print >> file}
'

feature_count=$(find "$tmpdir" -type f -name 'feature_*.txt' | wc -l | tr -d ' ')
[ "${feature_count:-0}" -gt 0 ] || exit 0

warnings=""
checked=0

append_warning() {
  local title="$1"
  local message="$2"
  if [ -z "$warnings" ]; then
    warnings="- ${title}：${message}"
  else
    warnings="${warnings}
- ${title}：${message}"
  fi
}

for feature_file in "$tmpdir"/feature_*.txt; do
  [ -f "$feature_file" ] || continue
  title="$(head -1 "$feature_file" | sed 's/[[:space:]]*$//')"
  body="$(cat "$feature_file")"

  has_state=0
  has_consume=0
  has_display=0
  has_display_legacy=0
  has_transfer=0

  if echo "$body" | grep -Eq '需求类型[：:][^，。]*(状态流转|STATE)|状态流转类|状态转移表|状态机|终态清单'; then
    has_state=1
  fi
  if echo "$body" | grep -Eq '需求类型[：:][^，。]*(消费写|CONSUME)|消费写类|业务去重|重复(触发|请求|提交|充值|扣款|扣减|核销|抵扣|使用|消费|发放|发奖|转充|预占|占用|返卡)|抵扣顺序|核销|扣减|扣款|抵扣|使用卡|勾选卡|资产分层|发放|发奖|转充|预占|占用|释放|冲正|返卡'; then
    has_consume=1
  fi
  if echo "$body" | grep -Eq '需求类型[：:][^，。]*(展示聚合|DISPLAY)|展示聚合类|展示信息来源表|业务信息来源表|展示信息|业务信息来源|降级矩阵|空状态|部分源失败'; then
    has_display=1
  fi
  if echo "$body" | grep -Eq '字段来源表|字段来源|展示字段'; then
    has_display=1
    has_display_legacy=1
  fi
  if echo "$body" | grep -Eq '需求类型[：:][^，。]*(转移变体|TRANSFER)|转移变体|转赠|收礼|领取|撤回|权属转移'; then
    has_transfer=1
  fi

  if [ "$has_state" -eq 1 ]; then
    checked=$((checked + 1))
    if ! echo "$body" | grep -Eq '状态.*(触发|事件|操作)|(触发|事件|操作).*状态' || \
       ! echo "$body" | grep -Eq '下一状态|终态|是否终态' || \
       ! echo "$body" | grep -Eq '失败去向|失败|补偿|回滚'; then
      append_warning "$title" "疑似状态流转类，建议补齐状态转移表（状态/触发/下一状态/终态/失败去向）及失败非对称路由。"
    fi
  fi

  if [ "$has_consume" -eq 1 ]; then
    checked=$((checked + 1))
    if ! echo "$body" | grep -Eq '业务去重.*同一|同一(笔|次|用户|订单|张卡|卡|业务动作|抵扣|扣款|发放|充值|核销|预占)|什么算同一' || \
       ! echo "$body" | grep -Eq '重复(请求|提交|点击|调用|消息|消费|触发|充值|扣款|扣减|核销|抵扣|使用|发放|发奖|转充|预占|占用|领取|撤回|退回).*(不重复|不产生|只执行|返回|拒绝|跳过|处理中|首次|保持)|不重复(扣款|扣减|发放|充值|核销|占用)|只(扣款|扣减|发放|充值|核销|占用)一次' || \
       ! echo "$body" | grep -Eq '抵扣顺序|扣减顺序|发放规则|发放顺序|发奖规则|转充规则|预占规则|占用规则|释放规则|冲正规则|资产处理|资产分层|回滚退还顺序'; then
      append_warning "$title" "疑似消费写类，建议补齐业务去重语义（什么算同一笔、重复时业务结果）+ 资产处理结构（抵扣/扣减/发放/预占/冲正/回滚等按实际类型选择）；含多类资金时补资产分层四元组。"
    fi
  fi

  if [ "$has_display" -eq 1 ]; then
    checked=$((checked + 1))
    display_warning=""
    if [ "$has_display_legacy" -eq 1 ]; then
      display_warning="检测到字段来源/展示字段等旧口径，请改用展示信息来源表或业务信息来源表。"
    fi
    if ! echo "$body" | grep -Eq '展示信息|业务信息来源' || \
       ! echo "$body" | grep -Eq '空状态|部分源失败|降级'; then
      if [ -n "$display_warning" ]; then
        display_warning="${display_warning} 同时建议补齐展示信息来源表 + 展示降级矩阵（排序/空态/部分源失败）。"
      else
        display_warning="疑似展示聚合类，建议补齐展示信息来源表 + 展示降级矩阵（排序/空态/部分源失败）。"
      fi
    fi
    if [ -n "$display_warning" ]; then
      append_warning "$title" "$display_warning"
    fi
  fi

  if [ "$has_transfer" -eq 1 ]; then
    checked=$((checked + 1))
    if ! echo "$body" | grep -Eq '方向|目标|归属|发起人|收礼人' || \
       ! echo "$body" | grep -Eq '业务去重|重复.*(领取|撤回|退回|不产生|返回|拒绝|跳过)|一致性|补偿|多写'; then
      append_warning "$title" "疑似转移变体，建议补齐方向定目标 + 权属/多写一致性 + 领取/撤回/退回的重复触发结果或补偿说明。"
    fi
  fi

  if echo "$body" | grep -Eq '退|退款|回滚|逆向'; then
    checked=$((checked + 1))
    if ! echo "$body" | grep -Eq 'CN5|逆向路径|退款不经卡中台|退款.*不在卡中台|聚宝盆|退还归属|回滚范围|残余职责|不实现.*退款|不做.*退款'; then
      append_warning "$title" "包含退/退款/回滚/逆向线索，建议补充逆向路径辨别（退款是否经卡中台、退还归属、回滚范围、残余职责）。"
    fi
  fi
done

if [ -n "$warnings" ]; then
  echo -e "需求类型输出结构检查：发现需补结构化输出的候选功能点：\n${warnings}"
elif [ "$checked" -gt 0 ]; then
  echo "需求类型输出结构检查：✅ 已检查 ${checked} 个显性非决策结构线索，未发现缺失。"
else
  echo "需求类型输出结构检查：未识别到需结构化检查的显性非决策类功能点。"
fi

exit 0
