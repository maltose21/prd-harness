#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""合并前的②过程报告准入闸:坏则 exit 2,好则 exit 0。

用法:
  python3 check_process_report.py <PRD目录>        # 如 docs/prd/PRD-2026-026
  python3 check_process_report.py <process目录>    # 直接给 process/ 也认

为什么存在:"不许整篇搬旧过程报告"以前只是 SKILL.md 里的一句话约束,执行时
读一眼正文就能绕过——旧报告的六行旧概览(含"合理对话")和 v1 的两率会被原样
搬进合并报告,读者看到的是失效数字。这个脚本把那句话变成机器判定,随技能目录
分发,任何能跑 python3 的环境都成立(不依赖 hook,不用改配置)。

查八件事:
  1. process-report.md 在不在(非 UTF-8 直接拦);
  2. 第一部分八项客观指标齐全且同序(大小写不计);
  3. 全文没有"合理对话"这类旧口径行残留(挪到后面章节也算);
  4. 两率**主数**与 03-analyze/adoption-summary.json(必须 v2、必须有口径指纹)一致
     ——真值写在备注列不算过;两率写"不可算"的降级情形不要求 summary 文件,
     但第一部分不许另开百分数行偷报采纳率;
  5. summary 自己自洽:率 = 计数/分母(防手改两个数伪造一份"v2 正品账");
  6. 第一部分没被分数占位(评分只能在第二部分);
  7. 全文每处耗时行的主数都是活跃时长,不是日历跨度;
  8. summary 标了体量明显收缩时,第一部分必须说明版本用途或压缩/裁剪原因;
     拒绝已废弃的 max_possible_rate 字段。体量比不是采纳率上限。
"""

import json
import os
import re
import sys
import argparse
from pathlib import Path
from metric_validation import check_metrics, MetricError

EIGHT = ["耗时", "token", "对话次数", "纠错次数", "澄清次数",
         "其他对话次数", "文本终版", "语义采纳率"]
STALE_ROWS = ["合理对话"]
SCORE_WORDS = ["净提效分", "总扣分", "质量分", "满分100", "满分 100"]
SUMMARY_SCHEMA = "prd-process-analyzer/adoption-summary/v2"
# 百分数:容许 "4.6%"、"4.6 %"、全角 "4.6％"——都是人会写的,不该被闸误杀
PCT = re.compile(r"(\d+(?:\.\d+)?)\s*[%％]")
# 时长量纲:耗时行的数值列出现这些才算"报了一个时长",否则(如"见下"/"不可得")不判
DURATION = re.compile(r"\d+(?:\.\d+)?\s*(?:天|小时|小時|分钟|分鐘|h|H|hrs?)")
# U+2028/2029 等 Python 认成换行、markdown 不认的字符:留着能把检查范围骗歪
ODD_BREAKS = re.compile("[\u2028\u2029\u0085\x0b\x0c]")


def _die(msg):
    sys.stderr.write("❌ 过程报告不能直接复用: %s\n" % msg)
    raise SystemExit(2)


def cells(line):
    """markdown 表行 → 单元格列表(已去粗体和空白);非表行返回 []。"""
    if not line.lstrip().startswith("|"):
        return []
    out = [c.strip().strip("*").strip() for c in line.strip().strip("|").split("|")]
    return out if out and not re.fullmatch(r":?-{2,}:?", out[0]) else []


def locate(target):
    """接受 PRD 目录或 process 目录,返回 (报告路径, adoption-summary 路径)。"""
    if not os.path.isdir(target):
        _die("目录不存在: %s —— 核对 PRD 目录路径" % target)
    cand = [target, os.path.join(target, "process")]
    for d in cand:
        report = os.path.join(d, "process-report.md")
        if os.path.isfile(report):
            return report, os.path.join(d, "03-analyze", "adoption-summary.json")
    _die("找不到 process-report.md(找过 %s) —— 先跑 prd-process-analyzer(②)出过程报告,"
         "不要跳过②直接拼合并报告" % " 和 ".join(cand))


def first_section(text):
    """切出第一部分(提效事实)区块:该 ## 标题起,到下一个 ## 止。"""
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.startswith("## ") and "提效事实" in line:
            start = i
            break
    if start is None:
        _die("第一部分不是「提效事实」:报告里没有含『提效事实』的 ## 标题 —— 这是改版前的旧骨架,"
             "按新模板重渲染②,别在旧骨架上改数字")
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## "):
            return "\n".join(lines[start:j])
    return "\n".join(lines[start:])


def row_labels(section):
    """取第一部分表格每行的首列文字。"""
    return [c[0] for c in (cells(l) for l in section.splitlines()) if c]


def check_eight_rows(section, full_text):
    labels = row_labels(section)
    lowered = [lb.lower() for lb in labels]
    pos, missing = -1, []
    for word in EIGHT:
        key = word.lower()      # 报告写 "Token 消耗" 也算命中,别为大小写误杀
        hit = next((i for i in range(pos + 1, len(lowered)) if key in lowered[i]), None)
        if hit is None:
            missing.append(word)
        else:
            pos = hit
    if missing:
        _die("第一部分八项指标缺失或次序不对,缺/错序: %s;现有行: %s —— 必须按 耗时/token 消耗/"
             "对话次数/纠错次数/澄清次数/其他对话次数/文本终版对初版采纳率/语义采纳率 八行同序,"
             "数据不可得也占行" % ("、".join(missing), " · ".join(labels) or "(没有表格行)"))
    # 旧口径行扫**全文**:把八行放第一节、整篇旧概览挪到第二节,是"搬旧报告"的主攻面
    stale = sorted({w for w in STALE_ROWS if w in full_text})
    if stale:
        _die("报告里还留着旧口径行: %s —— 旧版把『合理对话』并排放进概览,新口径只认 "
             "总数=纠错+澄清+其他;挪到别的章节也算,删掉该行并重算" % "、".join(stale))
    scored = [w for w in SCORE_WORDS if w in section]
    if scored:
        _die("第一部分出现分数字样: %s —— 评分只能放第二部分『提效参考』,第一部分只讲客观事实"
             % "、".join(scored))


def check_time_cost(full_text):
    """每一处耗时行的主数都必须是活跃时长:只报日历跨度等于把隔夜等待算成工时。

    026 真样本:日历跨度 90.9 小时 vs 活跃时长 2.3 小时,差 40 倍。把跨度写进
    "耗时"的数值列,读者读到的是"这篇 PRD 花了 4 天",与事实相反。
    判定只看**标签列+数值列**("活跃"写在备注列里不算数),且只在数值列真报了时长
    (有数字+天/小时/分钟)时才判;写"不可得""见下"的不判。扫全文而不是只扫第一部分
    ——否则把旧概览挪到后面的章节就能逃掉。
    """
    for line in full_text.splitlines():
        c = cells(line)
        if len(c) < 2 or "耗时" not in c[0]:
            continue
        label_value = c[0] + " " + c[1]
        if not DURATION.search(c[1]) or "活跃" in label_value:
            continue
        _die("耗时行主数不是活跃时长: %s —— 用 scan_transcript.py --json 的 time_cost.active_hours"
             "(相邻间隔≤30分钟连成工作块后累加)作主数,日历跨度只能进括注;写在备注列不算。"
             "026 真样本跨度 90.9h vs 活跃 2.3h,差 40 倍;只报跨度就是把 2 小时的活说成 4 天"
             % line.strip())


def pct_forms(value):
    return {"%.0f%%" % (100 * value), "%.1f%%" % (100 * value), "%.2f%%" % (100 * value)}


def _main_pct(cell_text):
    """取数值列里的**第一个**百分数(主数)。真值藏在备注列不算过关。"""
    m = PCT.search(cell_text)
    return "%s%%" % m.group(1) if m else None


def check_rates(section, summary_path):
    """两率主数必须和 v2 的 summary 对得上;写『不可算』的降级情形放过。"""
    rate_rows = {}
    other_pct = []
    for line in section.splitlines():
        c = cells(line)
        if len(c) < 2:
            continue
        if "语义采纳率" in c[0]:
            rate_rows["语义采纳率"] = (line, c[1])
        elif "文本终版" in c[0] or ("文本" in c[0] and "采纳率" in c[0]):
            rate_rows["文本采纳率"] = (line, c[1])
        elif PCT.search(c[1]):
            other_pct.append(line.strip())
    if len(rate_rows) < 2:
        _die("第一部分找不到两率各自独立的行(文本终版对初版采纳率 / 语义采纳率) —— 两率不合并、"
             "不可算也占行")
    blob = " ".join(v[1] for v in rate_rows.values())
    if "不可算" in blob and not PCT.search(blob):
        if other_pct:
            _die("两率写『不可算』,第一部分却另有百分数行: %s —— 换个行名绕开两率口径等于偷偷"
                 "报一个没有 v2 账的采纳率;要么按 v2 重算两率,要么删掉这些旁路行"
                 % " / ".join(other_pct[:3]))
        return "两率标『不可算』(无独立初版降级),不要求 adoption-summary"
    if not os.path.isfile(summary_path):
        _die("报告里写了具体采纳率,但找不到 %s —— 两率必须有可复算的 v2 账,"
             "或按降级写『不可算』并说明原因" % summary_path)
    try:
        with open(summary_path, encoding="utf-8") as f:
            s = json.load(f)
    except (OSError, ValueError, UnicodeDecodeError) as e:
        _die("%s 读不出来(%s) —— 重跑 adoption_rate.py 的对比+汇总" % (summary_path, e))
    if s.get("schema") != SUMMARY_SCHEMA:
        _die("adoption-summary.json 是旧口径(schema=%s),v1 的分母把排版/纯标注算成内容 —— "
             "重跑 adoption_rate.py 的 --initial/--final 对比,逐条复核 changed 后再汇总,"
             "不要拿旧两率填报告" % s.get("schema"))
    if not str(s.get("rule_version") or "").strip() or "未记录" in str(s.get("rule_version")):
        _die("adoption-summary.json 没记口径指纹 rule_version —— 它标的是分母切法/排除规则的版本,"
             "缺了就不知道这两个率能不能和别的 PRD 横向比;重跑对比+汇总生成带指纹的账")
    _check_summary_self(s, summary_path)
    _check_cross_layer_disclosed(s, section, rate_rows)
    bad = []
    for key in ("文本采纳率", "语义采纳率"):
        if key not in s:
            _die("adoption-summary.json 缺 %s —— 重跑汇总模式" % key)
        got = _main_pct(rate_rows[key][1])
        if got is None:
            _die("%s 那行的数值列没有百分数: %s —— 要么填率,要么写『不可算』"
                 % (key, rate_rows[key][0].strip()))
        # Display once from counts, rather than double-rounding a stored rate.
        numerator = s.get('逐字保留') if key == '文本采纳率' else (s.get('逐字保留', 0) + s.get('语义保留', 0))
        exact_rate = numerator / s['总单元'] if type(numerator) is int and type(s.get('总单元')) is int and s['总单元'] > 0 else s[key]
        if got not in pct_forms(exact_rate):
            bad.append("%s 报告主数 %s,v2 账是 %.1f%%" % (key, got, 100 * s[key]))
    if bad:
        _die("报告里的两率主数与 adoption-summary.json 对不上(%s) —— 这正是『搬旧数字』的典型,"
             "按 v2 账重填;把真值写在备注列里不算" % "; ".join(bad))
    return "两率主数与 v2 账一致: 文本 %.1f%% · 语义 %.1f%%(口径 %s)" % (
        100 * s["文本采纳率"], 100 * s["语义采纳率"], s["rule_version"])


def _check_cross_layer_disclosed(s, section, rate_rows):
    """体量明显收缩时要求披露版本用途,但不把体量比当采纳率上限。"""
    scale = s.get("comparison_scale")
    if not isinstance(scale, dict):
        return
    if "max_possible_rate" in scale:
        _die("comparison_scale 沿用了错误的采纳率上限字段 max_possible_rate —— "
             "一个终版单元可承接多个初版单元;重跑对比+汇总生成 unit_count_ratio 体量提示")
    if not scale.get("large_contraction"):
        return
    # 只查两率备注与第一节的说明文本,避免指标主数碰巧等于体量比就蒙混过关。
    notes = [c[2] for c in (cells(l) for l in section.splitlines())
             if len(c) >= 3 and ("采纳率" in c[0])]
    notes.extend(l for l in section.splitlines() if not l.lstrip().startswith("|"))
    blob = " ".join(notes)
    if not any(w in blob for w in ("体量", "跨层", "裁剪", "压缩", "版本用途")):
        _die("终版 %s 单元/初版 %s 单元,体量明显收缩,第一部分却没说明版本用途或压缩/裁剪原因 "
             "—— 根据对话与逐单元映射复核,不能凭体量或低率判定返工;分母保持不变"
             % (scale.get("final_units"), scale.get("initial_units")))


def _check_summary_self(s, path):
    """summary 自己得算得对:率 = 计数/分母。

    为什么:闸原来只比"报告 vs summary",于是手改 summary 里的两个数就能让闸主动盖章
    "两率与 v2 账一致: 文本 92.0%"(红队 2026-10-23 坐实)。率和计数是同一份数据的两种
    写法,互相能验。缺计数字段的旧产物不在这儿兜(schema/指纹两道已拦)。
    """
    total = s.get("总单元")
    if not isinstance(total, int) or total <= 0:
        return
    pairs = [("文本采纳率", s.get("逐字保留")),
             ("语义采纳率", (s.get("逐字保留") or 0) + (s.get("语义保留") or 0))]
    for key, count in pairs:
        if not isinstance(count, int) or not isinstance(s.get(key), (int, float)):
            continue
        if abs(round(1.0 * count / total, 4) - s[key]) > 1e-4:
            _die("adoption-summary.json 自相矛盾:%s 写的是 %.4f,但 %d/%d 应为 %.4f(%s)"
                 " —— 文件被手改过或拼接过,重跑 adoption_rate.py --aggregate"
                 % (key, s[key], count, total, 1.0 * count / total, path))


USAGE = """用法: python3 check_process_report.py <PRD目录|process目录>

例: python3 check_process_report.py docs/prd/PRD-2026-026
它检查②的 process-report.md 能不能直接搬进合并报告:exit 0 才许搬,exit 2 会打印原因。
脚本只认命令行传进来的路径,不读环境变量、不猜工作目录——放在哪台电脑、哪个目录都一样跑。
"""


def check_report(target, report_path=None, strict_evidence=True, scan_path=None, dialogue_path=None):
    if report_path is None:
        report, summary_path = locate(str(target))
    else:
        report = str(report_path)
        summary_path = os.path.join(os.path.dirname(report), '03-analyze', 'adoption-summary.json')
    try:
        with open(report, encoding="utf-8") as f:
            text = f.read()
    except UnicodeDecodeError:
        _die("%s 不是 UTF-8 编码 —— 先转码再跑,脚本只认 UTF-8(模板渲染出来的就是 UTF-8,"
             "编码不对说明文件被别的工具改写过)" % report)
    # U+2028 这类"Python 当换行、markdown 不当换行"的字符会让区块切分和渲染看到两份不同的文档
    text = ODD_BREAKS.sub(" ", text)
    section = first_section(text)
    check_eight_rows(section, text)
    check_time_cost(text)
    note = check_rates(section, summary_path)
    metrics = check_metrics(section, Path(report).parent, cells, scan_path, dialogue_path, required=strict_evidence)
    return {'report': report, 'rates': note, 'metrics': metrics}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--strict-evidence', action='store_true', help='默认：核对八项来源及冻结源摘要')
    mode.add_argument('--layout-only', action='store_true', help='兼容检查旧骨架/两率，不代表可严格复用或发布')
    parser.add_argument('--scan-json')
    parser.add_argument('--dialogue-json')
    args = parser.parse_args(argv)
    try:
        result = check_report(args.target, strict_evidence=not args.layout_only,
                              scan_path=args.scan_json, dialogue_path=args.dialogue_json)
    except (OSError, ValueError) as exc:
        _die(str(exc))
    report, note = result['report'], result['rates']
    print(("✅ 过程报告可复用: %s" if not args.layout_only else "✅ 旧布局检查通过（不代表严格可复用）: %s") % report)
    print("   八项指标齐全同序,无旧口径行,第一部分无分数,耗时主数是活跃时长;%s" % note)
    print('   指标来源状态: ' + result['metrics']['status'])
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
