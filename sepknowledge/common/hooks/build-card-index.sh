#!/usr/bin/env bash
# Build L0 card index: domains/finance/knowledge/_index/cards.json
# 积分商城知识库的规则级/节级 L0 索引（渐进式披露第 0 层，对齐部门《AI Native 落地&实践》§2.3.1
# 与团队 jdknowledge/realprd 的 build-card-index 实践）。
#
# 数据源（全部为既有登记，不新造事实，不改知识语义）：
#   1. domains/finance/knowledge/*.md 的规则表格行（| Rxxx |）、术语行、
#      constitution 卡片（### C*）、learned-rules（### LR-*）、cross-module（### XM-*）
#   2. applications/{exchange,ware-stock,point-pay}/knowledge/*.md 的规则行与章节锚点
# 产物只写 domains/finance/knowledge/_index/（派生索引，不是知识事实本体）。
#
# ⚠️ schema 变更纪律：改本脚本输出结构时，必须同步改 tests/test-card-index-consistency.sh
# （2026-09-29 教训：测试滞后于实现会累积成假失败）。
#
# 用法: bash common/hooks/build-card-index.sh            # 重建索引
#       bash common/hooks/build-card-index.sh --check    # 只校验不写入（SessionStart 快检用）
# 退出码: 0=构建成功/校验一致; 1=扫描失败/索引漂移。
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT_DIR="$REPO_ROOT/domains/finance/knowledge/_index"
OUT_FILE="$OUT_DIR/cards.json"

CHECK_ONLY=0
if [ "${1:-}" = "--check" ]; then
  CHECK_ONLY=1
fi

if [ "$CHECK_ONLY" -eq 0 ]; then
  mkdir -p "$OUT_DIR"
fi

# kb-status 同步开关：默认仅在「REPO_ROOT 直接是调用脚本的上级仓」时启用——
# 沙箱 cp -R 出的副本（tests 幂等/漂移断言用）自身是完整仓结构，也会含 _meta，
# 故再排除 mktemp 系沙箱根特征（/tmp/ 与 /var/folders/）。显式变量优先。
if [ -z "${BUILD_KB_SYNC:-}" ]; then
  case "$REPO_ROOT" in
    /tmp/*|/private/tmp/*|/var/folders/*) BUILD_KB_SYNC=0 ;;
    *) BUILD_KB_SYNC=1 ;;
  esac
fi
BUILD_KB_SYNC="$BUILD_KB_SYNC" CHECK_ONLY="$CHECK_ONLY" python3 - "$REPO_ROOT" "$OUT_FILE" <<'PY'
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

root = Path(sys.argv[1])
out_file = Path(sys.argv[2])

finance = root / "domains" / "finance" / "knowledge"
apps = root / "applications"

if not finance.is_dir():
    print(f"ERROR: finance knowledge root not found: {finance}", file=sys.stderr)
    raise SystemExit(1)

cards: list[dict] = []
errors: list[str] = []


def add_card(path: Path, line: int, end_line: int, *, card_id: str, ctype: str,
             anchor: str, title: str, tags: list[str], summary: str,
             confidence: str = "", code_anchor: str = "", arch: str = "",
             last_verified: str = "", related: list[str] | None = None,
             domain: str = "finance") -> None:
    rel = path.relative_to(root).as_posix()
    cards.append({
        "id": card_id,
        "domain": domain,
        "type": ctype,
        "path": rel,
        "anchor": anchor,
        "line": line,
        "end_line": end_line,
        "title": title.strip(),
        "tags": [t for t in tags if t],
        "summary": summary.strip(),
        **({"confidence": confidence} if confidence else {}),
        **({"code_anchor": code_anchor} if code_anchor else {}),
        **({"arch": arch} if arch else {}),
        **({"last_verified": last_verified} if last_verified else {}),
        **({"related": related} if related else {}),
    })


def safe_read_lines(path: Path) -> list[str]:
    """读知识文件；非 UTF-8/IO 异常时指名文件报错（C4-S4b：裸 traceback 只报
    python 行号，多文件时无法定位是哪个知识文件坏了）。"""
    try:
        return path.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError as e:
        print(f"ERROR: {path} 不是有效 UTF-8（{e}）——请修复编码后重建", file=sys.stderr)
        raise SystemExit(1)
    except OSError as e:
        print(f"ERROR: {path} 读取失败（{e}）", file=sys.stderr)
        raise SystemExit(1)


def split_table_row(row: str) -> list[str]:
    # "| a | b | c |" -> ["a", "b", "c"]（保留内含 | 的转义写法不管——现有文件无此情况）
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    return cells


# ---------- 0. 预载 _meta/graph.md 的 R 级映射（规则→实现位置），供 related 抽取 ----------
graph_r_map: dict[str, str] = {}  # R001 -> code_anchor
graph_path = root / "_meta" / "graph.md"
if graph_path.is_file():
    for line in graph_path.read_text(encoding="utf-8").splitlines():
        gm = re.match(r"^\|\s*(R\d{3})\s*\|[^|]*\|[^|]*?:\s*([A-Za-z_][\w.]*)\s*\|", line)
        if gm:
            graph_r_map[gm.group(1)] = gm.group(2)

# ---------- 0.5 主干文件登记（C4-S8 防静默漏） ----------
# 下方各段用「if path.name != "xxx": continue」定位主干文件——若文件被改名，
# 段会静默产出 0 卡。此清单在构建结束时核对：登记的主干文件必须全部被扫到，
# 缺失 → BUILD ERRORS + exit 1（旧索引完整保留，不写半成品）。
MAINSTAY_FILES = {
    "business-rules.md", "constitution.md", "glossary.md", "learned-rules.md",
    "cross-module-rules.md", "requirement-judgment-cases.md", "error-codes.md",
    "requirement-analysis-spines.md", "thinking-factors.md",
}
_scanned_files: set[str] = set()


def mark_mainstay(path: Path) -> None:
    _scanned_files.add(path.name)
    if path.name in MAINSTAY_FILES:
        MAINSTAY_FILES.discard(path.name)


# ---------- 1. domains/finance 主体知识 ----------

# 1a. business-rules.md 规则表格行：| R001 | 规则 | 来源 | 置信度 |
BR_RULE = re.compile(r"^\|\s*(R\d{3})\s*\|")
BR_SOURCE_ANCHOR = re.compile(r"\[from:([^\]]+)代码\]\s*(\S+)")
for path in sorted(finance.glob("*.md")):
    mark_mainstay(path)
    if path.name != "business-rules.md":
        continue
    lines = safe_read_lines(path)
    current_section = ""
    for i, line in enumerate(lines, start=1):
        sec = re.match(r"^#{2,3}\s+(.+?)\s*$", line)
        if sec:
            current_section = sec.group(1)
            continue
        m = BR_RULE.match(line)
        if not m:
            continue
        cells = split_table_row(line)
        rid, rule_text = cells[0], cells[1] if len(cells) > 1 else ""
        # 来源列抽代码锚点（如 "[from:fin-point-mall代码] ExchangeOrderDomainService.submitExchange"）
        src = cells[2] if len(cells) > 2 else ""
        am = BR_SOURCE_ANCHOR.search(src)
        code_anchor = am.group(2) if am else ""
        arch = ""
        if "[arch:" in (rule_text + src):
            arch_m = re.search(r"\[arch:([^\]]+)\]", rule_text + src)
            arch = arch_m.group(1) if arch_m else ""
        conf = cells[3] if len(cells) > 3 else ""
        confidence = "code_verified" if "代码验证" in conf else ("learned" if conf else "")
        # related: 从 _meta/graph.md 的 R 级映射抽同族规则（同一 code_anchor 或显式 R 引用）
        related = []
        for or_id, or_anchor in graph_r_map.items():
            if or_id != rid and code_anchor and or_anchor == code_anchor:
                related.append(f"finance-{or_id}")
        add_card(
            path, i, i,
            card_id=f"finance-{rid}",
            ctype="rule",
            anchor=current_section,
            title=re.sub(r"\*\*|\[from:[^\]]+\]|\[arch:[^\]]+\]", "", rule_text).strip(),
            tags=re.findall(r"[一-龥A-Za-z0-9]+", re.sub(r"\[.*?\]", "", rule_text))[:6],
            summary=re.sub(r"\*\*", "", rule_text)[:120],
            confidence=confidence,
            code_anchor=code_anchor,
            arch=arch,
            last_verified="2026-06-09",
            related=related or None,
        )

# 1b. constitution.md 卡片：### C1: 标题
for path in sorted(finance.glob("*.md")):
    mark_mainstay(path)
    if path.name != "constitution.md":
        continue
    lines = safe_read_lines(path)
    starts = [(i, re.match(r"^###\s+(C\d+):?\s*(.+?)\s*$", line))
              for i, line in enumerate(lines, start=1)]
    starts = [(i, m) for i, m in starts if m]
    for idx, (i, m) in enumerate(starts):
        end = starts[idx + 1][0] - 1 if idx + 1 < len(starts) else len(lines)
        body = "\n".join(lines[i - 1:end])
        rule_m = re.search(r"\*\*规则\*\*[：:]\s*(.+)", body)
        why_m = re.search(r"\*\*Why\*\*[：:]\s*(.+)", body)
        src_m = re.search(r"\*\*来源\*\*[：:]\s*(.+)", body)
        code_anchor = ""
        if src_m:
            am = BR_SOURCE_ANCHOR.search(src_m.group(1))
            if am:
                code_anchor = am.group(2)
        # summary 融合规则+Why：B1 红队证实在「重复点击/已到账」这类口语问法上
        # 只有 Why 行含关键词，只抽规则行会 miss
        summary_parts = [rule_m.group(1).strip() if rule_m else m.group(2)]
        if why_m:
            summary_parts.append(why_m.group(1).strip())
        summary_full = "；".join(summary_parts)[:200]
        # tags 补 Why 行业务词（网络重试/重复点击/优惠券已到账等入口词）
        why_tags = re.findall(r"[一-龥A-Za-z0-9]+", why_m.group(1))[:4] if why_m else []
        add_card(
            path, i, end,
            card_id=f"finance-{m.group(1)}",
            ctype="principle",
            anchor="constitution",
            title=m.group(2).strip(),
            tags=re.findall(r"[一-龥A-Za-z0-9]+", m.group(2))[:6] + why_tags,
            summary=summary_full,
            confidence="code_verified",
            code_anchor=code_anchor,
            last_verified="2026-06-09",
        )

# 1c. glossary.md 术语行：| 术语 | 定义 | 别名/易混淆 | 来源 |
for path in sorted(finance.glob("*.md")):
    mark_mainstay(path)
    if path.name != "glossary.md":
        continue
    lines = safe_read_lines(path)
    current_section = ""
    term_seq = 0
    for i, line in enumerate(lines, start=1):
        sec = re.match(r"^#{2,3}\s+(.+?)\s*$", line)
        if sec:
            current_section = sec.group(1)
            continue
        if not line.startswith("|"):
            continue
        cells = split_table_row(line)
        if len(cells) < 2 or not cells[0] or cells[0].startswith("---") or set(cells[0]) <= {"-", " ", ":"}:
            continue
        if cells[0] in ("术语", "旧术语 / 旧口径"):
            continue
        term_seq += 1
        term, definition = cells[0], cells[1] if len(cells) > 1 else ""
        alias = cells[2] if len(cells) > 2 else ""
        src = cells[3] if len(cells) > 3 else ""
        arch = ""
        am = re.search(r"\[arch:([^\]]+)\]", definition + src)
        if am:
            arch = am.group(1)
        code_anchor = ""
        sam = BR_SOURCE_ANCHOR.search(src)
        if sam:
            code_anchor = sam.group(2)
        add_card(
            path, i, i,
            card_id=f"finance-GLS-{term_seq:03d}",
            ctype="term",
            anchor=current_section,
            title=re.sub(r"\*\*", "", term),
            tags=[t.strip() for t in re.split(r"[、;；/，,]", re.sub(r"\*\*", "", term)) if t.strip()][:6]
                + [t.strip() for t in re.split(r"[、;；/，,]", alias) if t.strip()][:4],
            summary=re.sub(r"\[arch:[^\]]+\]", "", definition).replace("**", "")[:120],
            confidence="code_verified" if "[from:" in src or "[from:" in definition else "",
            code_anchor=code_anchor,
            arch=arch,
            last_verified="2026-06-26",
        )

# 1d. learned-rules.md：### LR-xxx 标题
for path in sorted(finance.glob("*.md")):
    mark_mainstay(path)
    if path.name != "learned-rules.md":
        continue
    lines = safe_read_lines(path)
    starts = [(i, re.match(r"^###\s+(LR-\d+):?\s*(.+?)\s*$", line))
              for i, line in enumerate(lines, start=1)]
    starts = [(i, m) for i, m in starts if m]
    for idx, (i, m) in enumerate(starts):
        end = starts[idx + 1][0] - 1 if idx + 1 < len(starts) else len(lines)
        add_card(
            path, i, end,
            card_id=f"finance-{m.group(1)}",
            ctype="learned",
            anchor="learned-rules",
            title=m.group(2).strip(),
            tags=re.findall(r"[一-龥A-Za-z0-9]+", m.group(2))[:6],
            summary=m.group(2).strip(),
            confidence="learned",
        )

# 1e. cross-module-rules.md：### XM-n 标题 + 数据流表行
for path in sorted(finance.glob("*.md")):
    mark_mainstay(path)
    if path.name != "cross-module-rules.md":
        continue
    lines = safe_read_lines(path)
    starts = [(i, re.match(r"^###\s+(XM-\d+):?\s*(.+?)\s*$", line))
              for i, line in enumerate(lines, start=1)]
    starts = [(i, m) for i, m in starts if m]
    for idx, (i, m) in enumerate(starts):
        end = starts[idx + 1][0] - 1 if idx + 1 < len(starts) else len(lines)
        # B1 Q4 实证：XM 正文关键短语（「先占库存后扣积分」等）不进 blob 会 miss
        body = "\n".join(lines[i - 1:end])
        body_clean = re.sub(r"[#*`>|]", " ", body)
        add_card(
            path, i, end,
            card_id=f"finance-{m.group(1)}",
            ctype="cross_module",
            anchor="cross-module-rules",
            title=m.group(2).strip(),
            tags=["跨模块", m.group(2).strip()] + re.findall(r"[一-龥A-Za-z0-9]+", body_clean)[:12],
            summary=body_clean.strip()[:300],
            confidence="code_verified",
        )

# 1f. requirement-judgment-cases.md：### Cn · 标题（案例卡）
for path in sorted(finance.glob("*.md")):
    mark_mainstay(path)
    if path.name != "requirement-judgment-cases.md":
        continue
    lines = safe_read_lines(path)
    starts = [(i, re.match(r"^###\s+(C\d+)\s*[·:：]?\s*(.+?)\s*$", line))
              for i, line in enumerate(lines, start=1)]
    starts = [(i, m) for i, m in starts if m]
    for idx, (i, m) in enumerate(starts):
        end = starts[idx + 1][0] - 1 if idx + 1 < len(starts) else len(lines)
        # B1 Q18/Q19 实证：案例正文里的业务词（假流水/待生效/手动取消/过期自动退）
        # 是 PM 检索主键，只抽标题 miss——summary 抽首段+含引号/业务词的中后部行，
        # tags 从全文抽（中后部关键行往往比头部密集）
        body = "\n".join(lines[i - 1:end])
        body_clean = re.sub(r"[#*`>|]", " ", body)
        # 关键行：含「"」引号短语或「→/不/必须」论断的行（案例的诉求/判定/收口句）
        key_lines = [ln for ln in body_clean.splitlines() if re.search(r'["「]|→|不生成|直接读|落地收口', ln)]
        # 案例卡全文进 summary（案例体最长 ~13 行/几百字，全文进 blob 成本可忽略；
        # 头部/key_lines 截断的两轮修复都漏了中后部业务词——B1 Q18b「待生效」
        # 在第 5 个 key_line，任何头部截断都可能吃掉）
        summary_text = body_clean.strip()[:600]
        all_words = re.findall(r"[一-龥]{2,}", body_clean)
        add_card(
            path, i, end,
            card_id=f"finance-JCASE-{m.group(1)}",
            ctype="case",
            anchor="案例",
            title=m.group(2).strip(),
            tags=["需求判定", m.group(2).strip()[:20]] + all_words[:15] + all_words[-8:],
            summary=summary_text,
            confidence="learned",
        )

# 1f2. error-codes.md 错误码行级卡：| 错误码 | 内部信息 | 用户提示 |
# B1 红队证实：300+ 条错误码只做段级卡时，PM 报码号（P-3003）/报文案（"抢兑人员太多了"）
# 的查询全灭——码号+双文案必须行级入 blob。同时每行反推系统归属（新架构 P-xxx / 老架构数字码）。
EC_RULE = re.compile(r"^\|\s*(P-\d{4,7}|\d{3,8})\s*\|")
for path in sorted(finance.glob("*.md")):
    mark_mainstay(path)
    if path.name != "error-codes.md":
        continue
    lines = safe_read_lines(path)
    current_section = ""
    for i, line in enumerate(lines, start=1):
        sec = re.match(r"^#{2,3}\s+(.+?)\s*$", line)
        if sec:
            current_section = sec.group(1)
            continue
        m = EC_RULE.match(line)
        if not m:
            continue
        cells = split_table_row(line)
        if len(cells) < 2:
            continue
        code, internal = cells[0], cells[1] if len(cells) > 1 else ""
        user_msg = cells[2] if len(cells) > 2 else ""
        if user_msg == "同左":
            user_msg = internal
        arch = "fin-point-mall" if code.startswith("P-") else "jd-sep"
        # id 带行号消歧：错误码本体存在跨段重复定义（如 3012/9997，知识文件已标 ⚠️ 待产研讨论）
        # 重复的两行都索引——PM 查码号能看到冲突，不静默吞掉任何一处
        add_card(
            path, i, i,
            card_id=f"finance-EC-{code}-L{i}",
            ctype="error_code",
            anchor=current_section,
            title=f"{code} {internal}"[:80],
            tags=[code, code.lstrip("P-")] + re.findall(r"[一-龥]+", internal + user_msg)[:4],
            summary=f"{internal}｜用户提示：{user_msg}"[:150],
            confidence="code_verified",
            arch=arch,
            last_verified="2026-06-09",
        )

# 1f3. requirement-analysis-spines.md 失效模式行级卡：| F-xxx | 触发 | 破坏半径 | 怎么查 | 分流 |
# B1 Q25/B4 仿真双证实：失效模式表是 Phase 0 证伪最上游，但节卡只到节名，
# 「批量/定时/退/扣库存」这些触发词在表行里——行级入 blob 才可按触发词检索。
SPINE_RULE = re.compile(r"^\|\s*\*{0,2}(F-[^\s|]+)")
for path in sorted(finance.glob("*.md")):
    mark_mainstay(path)
    if path.name != "requirement-analysis-spines.md":
        continue
    lines = safe_read_lines(path)
    current_section = ""
    for i, line in enumerate(lines, start=1):
        sec = re.match(r"^#{2,3}\s+(.+?)\s*$", line)
        if sec:
            current_section = sec.group(1)
            continue
        m = SPINE_RULE.match(line)
        if not m:
            continue
        cells = split_table_row(line)
        if len(cells) < 3:
            continue
        fname = re.sub(r"\*", "", cells[0]).strip()
        trigger = cells[1] if len(cells) > 1 else ""
        radius = cells[2] if len(cells) > 2 else ""
        howto = cells[3] if len(cells) > 3 else ""
        add_card(
            path, i, i,
            card_id=f"finance-{fname}",
            ctype="case",
            anchor=current_section,
            title=f"{fname}（破坏半径{radius.strip()}）"[:80],
            tags=[fname] + re.findall(r"[一-龥A-Za-z0-9]+", trigger)[:6],
            summary=f"触发：{trigger}；查法：{re.sub(r'[`*]', '', howto)}"[:180],
            confidence="learned",
        )

# 1f4. thinking-factors.md 因子行级卡：| STK1 | 因子项 | 追问形式 | 后果 |
# 因子详解的真正原子是行不是节——「追加库存」这类操作词在 INT1 行的追问列里，
# 节卡只到节名。行级入 blob 让「按操作词查因子」成为可能（B4 仿真证实）。
FACTOR_ROW = re.compile(r"^\|\s*((?:STK|LIM|CN|AMEND|OW|AUTH|INT|E|T|MS|SM|COMP|DISP|M|TR|P|C|S|G|F)\d{1,2})\s*\|")
for path in sorted(finance.glob("*.md")):
    mark_mainstay(path)
    if path.name != "thinking-factors.md":
        continue
    lines = safe_read_lines(path)
    current_section = ""
    for i, line in enumerate(lines, start=1):
        sec = re.match(r"^#{2,3}\s+(.+?)\s*$", line)
        if sec:
            current_section = sec.group(1)
            continue
        m = FACTOR_ROW.match(line)
        if not m:
            continue
        cells = split_table_row(line)
        if len(cells) < 3:
            continue
        fid, item = cells[0], cells[1] if len(cells) > 1 else ""
        probe = cells[2] if len(cells) > 2 else ""
        add_card(
            path, i, i,
            card_id=f"finance-factor-{fid}",
            ctype="rule",
            anchor=current_section,
            title=f"{fid} {item}"[:80],
            tags=[fid] + re.findall(r"[一-龥A-Za-z0-9]+", item + probe)[:6],
            summary=probe[:180],
            confidence="learned",
        )

# 1f5. capability-graph.yaml 能力卡（C1 卡点1：L0 不覆盖 graph，口语「定时自动补库存」
# 11 组词全 miss、indexes 反查表词有限）。34 个 slug+name+category 入索引 type=capability，
# 检索命中后按 node 行范围读节点体（或走 loader 第10步 indexes 路由）。
import yaml  # 延迟 import：仅此处需要，报错友好
cg_path = root / "domains/finance/knowledge/architecture/capability-graph.yaml"
if cg_path.is_file():
    try:
        cg = yaml.safe_load(cg_path.read_text(encoding="utf-8"))
        cg_lines = cg_path.read_text(encoding="utf-8").splitlines()
        # slug 节点体起始行定位（"  stock-append-task:"）
        slug_lines = {}
        for li, ln in enumerate(cg_lines, start=1):
            m = re.match(r"^  ([a-z][a-z0-9-]+):\s*$", ln)
            if m and li > 40:  # 跳过头部 meta（前 40 行是 schema/stats）
                slug_lines[m.group(1)] = li
        slug_order = list(slug_lines)
        for idx, (slug, sline) in enumerate(slug_lines.items()):
            # 节点体范围 = 本 slug 起到下一个 slug（顶级 key 结束）
            if idx + 1 < len(slug_order):
                send = slug_lines[slug_order[idx + 1]] - 1
            else:
                # 最后一项到 indexes: 前的顶级 key（粗略：到下一个非缩进行）
                send = sline
                for li in range(sline, len(cg_lines)):
                    if cg_lines[li] and not cg_lines[li][0].isspace():
                        send = li
                        break
            node = (cg.get("capabilities") or {}).get(slug) or {}
            name = node.get("name") or slug
            arch = node.get("arch") or ""
            arch = arch if isinstance(arch, str) else ",".join(arch)
            # 入口词抽取（C1 卡点1：口语「设置库存任务/齿轮/补库存」只在
            # frontends/api/trigger_detail 文本里，name 不含）——把节点体
            # 关键业务词并入 tags，命中后按行范围读全节点
            node_text = "\n".join(cg_lines[sline - 1:send])
            entry_words = []
            for pat in [r"『([^』]{2,12})』", r"设置(\S{2,10}任务)", r"(?:补|追加|定时)(\S库存\S{0,6})"]:
                for m in re.finditer(pat, node_text):
                    entry_words.append(m.group(1) if m.lastindex else m.group(0))
            entry_words = [w for w in entry_words if 2 <= len(w) <= 12][:6]
            add_card(
                cg_path, sline, send,
                card_id=f"finance-cap-{slug}",
                ctype="section",
                anchor="capabilities",
                title=f"{name}（{slug}）"[:80],
                tags=["能力贯通线", slug, name] + entry_words + re.findall(r"[一-龥]{2,}", name)[:4],
                summary=f"{name}；arch={arch}；贯通线节点体（man配置→shop设置→C端使用→接口→后端）"[:150],
                arch=arch,
            )
    except Exception as e:  # yaml 坏/结构变 → 不阻塞索引构建，告警
        print(f"note: capability-graph cards skipped ({e})", file=sys.stderr)

# 1g-bis. judgment-cards/ 判断卡（一卡一文件，frontmatter 契约见
# domains/finance/templates/judgment-card-template.md，样式对齐团队卡中台 realprd）。
# 卡即内容：line=1..EOF 整卡即范围；code_refs[].symbol 合并进 code_anchor 保
# --anchor 通道；id/title/tags/summary/confidence/related 取自 frontmatter。
# frontmatter 缺必填字段 → BUILD ERRORS（客观结构检查，非质量判断）。
JUDGMENT_DIR = finance / "judgment-cards"
JUDGMENT_REQUIRED = ("schema_version", "id", "type", "title", "domain",
                     "tags", "summary", "confidence", "last_verified")
if JUDGMENT_DIR.is_dir():
    for path in sorted(JUDGMENT_DIR.glob("*.md")):
        if path.name == "README.md":
            continue
        text = path.read_text(encoding="utf-8")
        fm = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
        if not fm:
            errors.append(f"judgment card without frontmatter: {path.name}")
            continue
        # 轻量 YAML 解析（卡模板限定：kv + 单层 list + 每项一行的键值子项，够用；
        # 不引 pyyaml 全解析——frontmatter 契约由模板+测试守卫）
        meta: dict[str, object] = {}
        cur_key = None
        for ln in fm.group(1).splitlines():
            if re.match(r"^\s*#", ln):
                continue
            kv = re.match(r"^([a-z_]+):\s*(.*)$", ln)
            if kv:
                cur_key = kv.group(1)
                val = kv.group(2).strip()
                if val == "":
                    meta[cur_key] = []
                elif val.startswith("[") and val.endswith("]"):
                    meta[cur_key] = [v.strip().strip("'\"") for v in val[1:-1].split(",") if v.strip()]
                else:
                    meta[cur_key] = val.strip("'\"")
            elif re.match(r"^\s*-\s+", ln) and cur_key:
                item = re.sub(r"^\s*-\s+", "", ln).strip().strip("'\"")
                if isinstance(meta[cur_key], list):
                    sub_kv = re.match(r"^([a-z_]+):\s*(.*)$", item)
                    if sub_kv:
                        meta[cur_key].append({sub_kv.group(1): sub_kv.group(2).strip().strip("'\"")})
                    else:
                        meta[cur_key].append(item)
        missing = [k for k in JUDGMENT_REQUIRED if k not in meta or (isinstance(meta.get(k), str) and not meta.get(k))]
        if missing:
            errors.append(f"judgment card {path.name} missing frontmatter fields: {missing}")
            continue
        if meta["type"] != "judgment":
            errors.append(f"judgment card {path.name} has type={meta['type']!r}, expected 'judgment'")
            continue
        if not re.match(r"^finance-JDG-\d{3}$", str(meta["id"])):
            errors.append(f"judgment card {path.name} id {meta['id']!r} does not match ^finance-JDG-\\d{{3}}$")
            continue
        # code_refs: [{symbol, grep_hint}] → 合并 code_anchor（--anchor 通道反查）
        code_anchor = ""
        for cr in meta.get("code_refs", []) or []:
            if isinstance(cr, dict) and cr.get("symbol"):
                code_anchor = (code_anchor + " " if code_anchor else "") + cr["symbol"]
        n_lines = len(text.splitlines())
        add_card(
            path, 1, n_lines,
            card_id=str(meta["id"]),
            ctype="judgment",
            anchor="judgment-cards",
            title=str(meta["title"]),
            tags=[str(t) for t in (meta.get("tags") or []) if t][:8],
            summary=str(meta["summary"])[:120],
            confidence=str(meta["confidence"]),
            code_anchor=code_anchor,
            last_verified=str(meta["last_verified"]),
            related=[str(r) for r in (meta.get("related") or []) if r] or None,
            domain=str(meta.get("domain", "finance")),
        )

# 1g. 其余 finance 文件：节级锚点（## / ### 标题）
SECTION_FILES = [
    "system-overview.md", "product-scope.md", "gap-judgment.md",
    "requirement-analysis-spines.md", "requirement-type-spines.md",
    "error-codes.md", "thinking-factors.md", "factor-index.md",
    "requirements-dimensions-domain.md", "thinking-model-checklist.md",
    "thinking-model-grading.md", "writer-step-checklist.md",
    "prd-process-rules-domain.md",
    "requirement-judgment-cases.md",
]
for name in SECTION_FILES:
    path = finance / name
    if not path.is_file():
        errors.append(f"section file listed but missing: {name}")
        continue
    lines = safe_read_lines(path)
    # 文件级入口卡（B1 Q25 实证：「失效模式」这类文件定位词在 H1/引言，
    # 节卡到不了）：H1 + 首个 ## 前引言区做一张卡
    fin_intro = []
    seen_h1 = False
    for ln in lines:
        if re.match(r"^#\s", ln):
            seen_h1 = True
            fin_intro.append(ln)
            continue
        if re.match(r"^#{2,3}\s", ln):
            break
        if seen_h1 or ln.startswith(">"):
            fin_intro.append(ln)
    fin_intro_text = re.sub(r"[#*`>|]", " ", "\n".join(fin_intro)).strip()
    if fin_intro_text:
        add_card(
            path, 1, min(len(fin_intro), len(lines)),
            card_id=f"finance:{name}",
            ctype="section",
            anchor="文件引言",
            title=path.stem,
            tags=[path.stem] + re.findall(r"[一-龥]{2,}", fin_intro_text)[:8],
            summary=fin_intro_text[:200],
        )
    starts = [(i, re.match(r"^#{2,3}\s+(.+?)\s*$", line)) for i, line in enumerate(lines, start=1)]
    starts = [(i, m) for i, m in starts if m]
    for idx, (i, m) in enumerate(starts):
        end = starts[idx + 1][0] - 1 if idx + 1 < len(starts) else len(lines)
        title = m.group(1).strip()
        # 标题原样保留作 anchor；title/tags 里把 [arch:xxx]/`/便签剥离，arch 信息转 tags 保检索
        clean = re.sub(r"\[arch:([^\]]+)\]", r"\1", title)
        arch_in_title = re.search(r"\[arch:([^\]]+)\]", title)
        clean = clean.replace("**", "").replace("`", "").strip()
        # 因子详解节（thinking-factors*）：从节正文抽因子编号（CN1-11/E6/T6/STK3…）
        # 进 tags——B4 仿真证实节名不含编号时（「消费/核销类因子」节）
        # 按编号查会 miss，因子编号是 loader 第8步的定位主键
        body = "\n".join(lines[i - 1:end])
        factor_ids = sorted(set(re.findall(r"\b((?:STK|LIM|CN|AMEND|OW|AUTH|INT|E|T|MS|SM|COMP|DISP|M|TR|P|C|S|G|F)\d{1,2})\b", body)))[:15] if "thinking-factors" in name else []
        # 🔗关联因子行（C1 卡点3：L2 展开的现成数据源）——"STK4↔T、STK5↔E5"
        # 转成跨卡指针。域因子行卡（finance-factor-*）在域文件建，通用因子无行卡——
        # related 先收集，输出阶段统一过滤只留存在的（防 dangling）。
        rel_factors = []
        for assoc_m in re.finditer(r"🔗关联因子[：:]\s*(.+)", body):
            for fid in re.findall(r"\b((?:STK|LIM|CN|AMEND|OW|AUTH|INT|E|T|MS|SM|COMP|DISP|M|TR|P|C|S|G|F)\d{1,2})", assoc_m.group(1)):
                rel_factors.append(f"finance-factor-{fid}")
        related = sorted(set(rel_factors)) or None
        add_card(
            path, i, end,
            card_id=f"finance:{name}#{title}",
            ctype="section",
            anchor=title,
            title=f"{path.stem} · {clean}"[:80],
            tags=[path.stem, clean[:20]] + factor_ids + ([arch_in_title.group(1)] if arch_in_title else []),
            summary=clean,
            related=related,
        )

# ---------- 1h. common/knowledge 通用方法论文件：节级锚点 ----------
# loader 第8步按需节级加载 common/knowledge/thinking-factors-generic.md 等文件，
# 索引必须覆盖它们，否则节级承诺走不通。common 层是跨域方法论，domain 统一记 common。
common = root / "common" / "knowledge"
COMMON_SECTION_FILES = [
    "thinking-factors-generic.md",
    "requirements-dimensions.md",
    "backend-logic-checklists.md",
    "prd-standard.md",
    "prd-process-rules.md",
    "business-language-guide.md",
    "source-annotation-standard.md",
    "interaction-path-matrix.md",
    "action-entry-path-matrix.md",
    "thinking-patterns-framework.md",
]
if common.is_dir():
    for name in COMMON_SECTION_FILES:
        path = common / name
        if not path.is_file():
            errors.append(f"common section file listed but missing: {name}")
            continue
        lines = safe_read_lines(path)
        # 文件级入口卡（B1 Q21 实证：「纯后端/无页面」这类文件定位词只在引言，
        # 节卡到不了文件级概念）：H1 + 首个 ## 前的引言区 + 文件名做一张卡
        intro = []
        seen_h1 = False
        for ln in lines:
            if re.match(r"^#\s", ln):
                seen_h1 = True
                intro.append(ln)
                continue
            if re.match(r"^#{2,3}\s", ln):
                break
            if seen_h1 or ln.startswith(">"):
                intro.append(ln)
        intro_text = re.sub(r"[#*`>|]", " ", "\n".join(intro)).strip()
        if intro_text:
            intro_end = min(len(intro), len(lines))
            add_card(
                path, 1, intro_end,
                card_id=f"common:{name}",
                ctype="section",
                anchor="文件引言",
                title=path.stem,
                tags=[path.stem] + re.findall(r"[一-龥]{2,}", intro_text)[:8],
                summary=intro_text[:200],
                domain="common",
            )
        starts = [(i, re.match(r"^#{2,3}\s+(.+?)\s*$", line)) for i, line in enumerate(lines, start=1)]
        starts = [(i, m) for i, m in starts if m]
        for idx, (i, m) in enumerate(starts):
            end = starts[idx + 1][0] - 1 if idx + 1 < len(starts) else len(lines)
            title = m.group(1).strip()
            clean = title.replace("**", "").replace("`", "").strip()
            # 因子编号进 tags（同 finance 侧：节名不含编号时按编号查 miss）
            body = "\n".join(lines[i - 1:end])
            factor_ids = sorted(set(re.findall(r"\b((?:E|T|MS|SM|COMP|DISP|M|TR|P|C|S|G|F)\d{1,2})\b", body)))[:15] if "thinking-factors" in name else []
            add_card(
                path, i, end,
                card_id=f"common:{name}#{title}",
                ctype="section",
                anchor=title,
                title=f"{path.stem} · {clean}"[:80],
                tags=[path.stem, clean[:20]] + factor_ids,
                summary=clean,
                domain="common",
            )

# ---------- 2. applications 模块知识 ----------
MODULE_META = {
    "exchange": "兑换",
    "ware-stock": "商品库存",
    "point-pay": "积分支付",
}
for mod_dir in sorted(apps.iterdir()):
    # C4-S7 防静默漏：applications/ 下出现未登记模块目录（如新增 gift-card）时
    # 报警不阻塞——不报警 = 新知识入库后检索全 miss 且无人知道
    if mod_dir.is_dir() and mod_dir.name not in MODULE_META and (mod_dir / "knowledge").is_dir():
        print(f"WARN: applications/{mod_dir.name}/ has knowledge/ but not in MODULE_META — its cards are NOT indexed. Register it in build-card-index.sh MODULE_META.", file=sys.stderr)
    if not mod_dir.is_dir() or mod_dir.name not in MODULE_META:
        continue
    mod = mod_dir.name
    kn = mod_dir / "knowledge"
    if not kn.is_dir():
        continue
    for path in sorted(kn.glob("*.md")):
        lines = safe_read_lines(path)
        current_section = ""
        seq = 0
        # 表头识别（结构性判据，B2 红队建议替代词表黑名单）：
        #   markdown 表 = 表头行 + |---| 分隔行。分隔行的**上一行**必是表头。
        #   先扫一遍建「表头行号集合」，扫描时跳过。
        # 黑名单仍保留作兜底（防缺分隔行的裸表）。
        SEP_ROW = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
        header_lines = set()
        for j, ln in enumerate(lines, start=1):
            if SEP_ROW.match(ln) and j >= 2 and lines[j - 2].startswith("|"):
                header_lines.add(j - 1)
        HEADER_FIRST = {
            "规则", "#", "术语", "旧术语", "步骤", "类别", "失败场景", "子域",
            "维度", "字段", "示例", "数据流", "流向", "传递数据", "触发条件",
            "环节", "工作", "模块", "风险", "来源", "场景", "处理方式", "层级",
            "调用层", "门面层", "账本层", "路径", "发起系统", "系统", "依赖", "被依赖",
        }
        for i, line in enumerate(lines, start=1):
            sec = re.match(r"^#{2,3}\s+(.+?)\s*$", line)
            if sec:
                current_section = sec.group(1)
                continue
            if not line.startswith("|"):
                continue
            # 结构性表头跳过（B2 根因修复：枚举黑名单永远落后于新表头）
            if i in header_lines:
                continue
            cells = split_table_row(line)
            if len(cells) < 2 or not cells[0]:
                continue
            first = cells[0]
            if set(first) <= {"-", " ", ":"} or first.startswith("#"):
                continue
            if first in HEADER_FIRST:
                continue
            rule_text = cells[1] if len(cells) > 1 else ""
            src_col = cells[-1] if len(cells) > 2 else ""
            full_src = " ".join(cells[2:])
            am = BR_SOURCE_ANCHOR.search(full_src)
            seq += 1
            arch = ""
            arch_m = re.search(r"\[arch:([^\]]+)\]", full_src + rule_text)
            if arch_m:
                arch = arch_m.group(1)
            # related: 行内 Rxxx 引用（指向 domains/finance/business-rules.md 权威定义）
            r_refs = sorted(set(re.findall(r"\bR(\d{3})\b", " ".join(cells))))
            related = [f"finance-R{r}" for r in r_refs]
            add_card(
                path, i, i,
                card_id=f"{mod}-{path.stem}-{seq:03d}",
                ctype="rule",
                anchor=current_section,
                title=re.sub(r"\*\*|\[.*?\]|`", "", first)[:80],
                tags=[MODULE_META[mod]] + re.findall(r"[一-龥A-Za-z0-9]+", re.sub(r"\[.*?\]", "", rule_text))[:5],
                summary=re.sub(r"\*\*|\[.*?\]|`", "", rule_text)[:120],
                confidence="code_verified" if "[from:" in full_src else "",
                code_anchor=am.group(2) if am else "",
                arch=arch,
                domain=mod,
                related=related or None,
            )

# ---------- 输出 ----------
ids = [c["id"] for c in cards]
id_set = set(ids)
# related dangling 过滤（发现 #31：🔗行引用的通用文件因子无行卡 → 指针悬空）。
# 只留指向存在卡的 related；被滤掉的记 warning 不阻塞（信息在 L2 层缺失是降级不是错误）。
filtered_count = 0
for c in cards:
    if c.get("related"):
        kept = [r for r in c["related"] if r in id_set]
        filtered_count += len(c["related"]) - len(kept)
        c["related"] = kept or None
if filtered_count:
    print(f"note: {filtered_count} dangling related pointers filtered (target rows not indexed)")
dupes = {i for i in ids if ids.count(i) > 1}
if dupes:
    errors.append(f"duplicate card ids: {sorted(dupes)}")

# C4-S8：主干文件登记核对——任何被改名/删除的主干文件在此报错（不静默漏）
if MAINSTAY_FILES:
    errors.append(f"mainstay knowledge files missing (renamed/deleted?): {sorted(MAINSTAY_FILES)}")

if errors:
    print("BUILD ERRORS:\n" + "\n".join(errors), file=sys.stderr)
    raise SystemExit(1)

out = {
    "schema_version": 1,
    "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "count": len(cards),
    "cards": cards,
}

import os
if os.environ.get("CHECK_ONLY") == "1":
    # --check 模式：不写盘。重建内容与磁盘索引逐卡对比（忽略 generated_at），
    # 漂移 = 知识文件被编辑但索引未重建 → exit 1（SessionStart 提示重建，不自动写）。
    if not out_file.is_file():
        print("index missing: run build-card-index.sh to create", file=sys.stderr)
        raise SystemExit(1)
    try:
        disk = json.loads(out_file.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as e:
        print(f"index unreadable: {e}", file=sys.stderr)
        raise SystemExit(1)
    if disk.get("cards") != cards:
        diff_a = {c["id"] for c in disk.get("cards", [])}
        diff_b = {c["id"] for c in cards}
        added, removed = diff_b - diff_a, diff_a - diff_b
        stale = sum(
            1 for d, c in zip(disk.get("cards", []), cards)
            if d["id"] == c["id"] and d != c
        )
        print(
            f"index drift: +{len(added)} -{len(removed)} changed~{stale}"
            f"{' added:' + ','.join(sorted(added)[:5]) if added else ''}"
            f"{' removed:' + ','.join(sorted(removed)[:5]) if removed else ''}"
            " — rebuild with: bash common/hooks/build-card-index.sh",
            file=sys.stderr,
        )
        raise SystemExit(1)
    print(f"index ok: {out_file} ({len(cards)} cards)")
else:
    # 原子写（C4-S11：write_text 是 truncate+write，并发 build/查询竞态会读到半写
    # JSON。先写 .tmp 再 os.replace 原子改名——并发下读者要么旧要么新，永不半写）
    tmp_out = out_file.with_suffix(".json.tmp")
    tmp_out.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    os.replace(tmp_out, out_file)
    print(f"index built: {out_file} ({len(cards)} cards)")
    # S2 根治：kb-status 的索引行数字随重建自动同步（此前人肉维护，
    # 每次重建必漂移——B3 红队证实 477 卡时代已两次失同步）。
    # 判据：输出索引落在真盘 REPO_ROOT 下（stdin 模式无 __file__，
    # 用 out_file 是否含 /sepknowledge/ 近似判断 + kb-status 行存在才写）。
    try:
        kb = root / "_meta" / "kb-status.md"
        # 真盘判据：bash 层按 mktemp 沙箱特征排除后注入 BUILD_KB_SYNC=1
        real_run = os.environ.get("BUILD_KB_SYNC") == "1"
        if kb.is_file() and real_run:
            text = kb.read_text(encoding="utf-8")
            from collections import Counter
            dm = Counter(c["domain"] for c in cards)
            breakdown = " + ".join(f"{k} {v}" for k, v in sorted(dm.items()))
            new_row = (
                f"| **L0 卡片索引(_index/cards.json)** | {len(cards)} 卡（{breakdown}）"
                f" | {datetime.now().strftime('%Y-%m-%d')} 生成 | 派生物·随知识文件重建"
                f" | ✅ build-card-index.sh 可重建（--check 漂移检测；tests/test-card-index-consistency.sh 守卫；知识文件编辑后需重跑 build） |"
            )
            lines = text.splitlines()
            for idx, ln in enumerate(lines):
                if ln.startswith("| **L0 卡片索引"):
                    lines[idx] = new_row
                    break
            else:
                lines.append(new_row)
            kb.write_text("\n".join(lines) + "\n", encoding="utf-8")
            print(f"kb-status synced: {len(cards)} cards")
    except OSError:
        pass  # kb-status 同步失败不阻塞索引构建
PY
