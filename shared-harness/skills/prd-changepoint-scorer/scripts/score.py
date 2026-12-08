#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versioned PRD changepoint accounting with forward requirement coverage.

Default policy: normalized-v2 (fixed budget per big item, child rules share that
budget; same-cause repair is charged once). Explicit --policy legacy-v1 replays
old arithmetic and is not comparable to v2. All coefficients are heuristics,
not measured labor savings. A correct final claim is separate from its evolution.

New complete evaluation:
  score.py changepoints.json --require-coverage --require-evidence
Legacy replay:
  score.py old.json --policy legacy-v1

Coverage checks declared original-requirement mappings; evidence_guard verifies
source hashes, exact quotes and support-review bindings, not semantic truth.
Missing/unknown evolution makes the contribution net unavailable, never zero.
"""
import argparse
import json
import os
import sys
import hashlib
import math
from pathlib import Path

from requirement_coverage import review_coverage, CoverageError
from scoring_policy import POLICIES, configuration, normalized_score

VALID_STATUS = {"correct", "wrong", "missed", "redundant", "needs_human"}
VALID_VERDICT = {"ai_initial", "human_reviewed"}
VALID_CONF = {"high", "medium", "low"}
VALID_LEVEL_BIG = "big"
VALID_LEVEL_RULE = {"rule", "minor"}
VALID_ATTR = {"ai", "input_gap"}
VALID_MODE = {"with_baseline", "final_only"}
# 初版→终版演进(总纲第四节 step2),判定必填(计产物侧净分用):
# once_right=初版就对 / fixed_later=初版有错后来改对(付救援费) / pm_added=PM 后置补充(初版时输入没提,不算AI错)
VALID_EVOLUTION = {"once_right", "fixed_later", "incomplete_later", "pm_added", "unknown"}
DEDUCTING = {"wrong", "missed", "redundant"}  # 会产生扣分的状态
# evolution 与 status 的矛盾组合——判了演进又判终版错/漏,两账打架,产物侧净分不可算
# (fixed_later=后来改对意味着终版对,却判 wrong/missed → 拒绝;redundant 不矛盾:
#  做对了但 PM 终版删了,演进只影响救援费侧,与终版缺陷 D 分开计)
EVOLUTION_STATUS_CONFLICT = {
    ("wrong", "once_right"), ("missed", "once_right"),
    ("wrong", "fixed_later"), ("missed", "fixed_later"),
    ("wrong", "pm_added"), ("missed", "pm_added"),
    ("wrong", "incomplete_later"), ("missed", "incomplete_later"),
}

STATUS_CN = {
    "correct": "对", "wrong": "错", "missed": "漏",
    "redundant": "多余", "needs_human": "需人工核",
}
EVOLUTION_CN = {
    "once_right": "初版完整正确", "fixed_later": "错误后改正",
    "incomplete_later": "方向正确后补完整", "pm_added": "PM后补", "unknown": "演进待核",
}
LEVEL_CN = {"big": "大", "rule": "细", "minor": "细(小失误)"}
VERDICT_CN = {"ai_initial": "AI初判", "human_reviewed": "已人核"}


class ScoreError(Exception):
    """校验/结构错误。抛出即拒绝打分,不静默放行。"""


def _die(msg):
    raise ScoreError(msg)


def load_json(path):
    if not os.path.isfile(path):
        _die("文件不存在: %s" % path)
    with open(path, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            _die("JSON 解析失败 (%s): %s" % (path, e))


def resolve_weights(data, cli_weights_path, script_dir):
    """权重优先级: --weights > changepoints.json 内 weights 键 > 脚本同级 weights.json。"""
    if cli_weights_path:
        w = load_json(cli_weights_path)
        src = cli_weights_path
    elif isinstance(data.get("weights"), dict) and data["weights"].get("deductions"):
        w = data["weights"]
        src = "changepoints.json:weights"
    else:
        default = os.path.join(script_dir, "weights.json")
        w = load_json(default)
        src = default
    d = w.get("deductions")
    if not isinstance(d, dict):
        _die("权重表缺少 deductions")
    for lvl in ("big", "rule", "minor"):
        if lvl not in d:
            _die("权重表缺少层级 '%s'" % lvl)
        if not isinstance(d[lvl], dict):
            _die("权重表层级%s必须是对象" % lvl)
        for st in ("wrong", "missed", "redundant"):
            if (isinstance(d[lvl].get(st), bool) or not isinstance(d[lvl].get(st), (int, float))
                    or not math.isfinite(d[lvl][st]) or d[lvl][st] < 0):
                _die("权重表 %s.%s 不是数字" % (lvl, st))
    full = w.get("full_score", 100)
    if isinstance(full, bool) or not isinstance(full, (int, float)) or not math.isfinite(full) or full <= 0:
        _die("full_score 非法")
    # evolution_deductions:产物侧净分的救援费(big/rule 各一档)。缺省 10/5(权重表没有也能跑)。
    ev = w.get("evolution_deductions")
    if ev is None:
        ev = {}
    if not isinstance(ev, dict):
        _die("权重表 evolution_deductions 必须是对象")
    for lvl in ("big", "rule"):
        if lvl in ev and (isinstance(ev[lvl], bool) or not isinstance(ev[lvl], (int, float))
                          or not math.isfinite(ev[lvl]) or ev[lvl] < 0):
            _die("权重表 evolution_deductions.%s 不是数字" % lvl)
    try:
        configuration(w)
    except (TypeError, ValueError) as exc:
        _die(str(exc))
    return w, float(full), src


def _check_common(item, where):
    for k in ("id", "title", "status", "verdict", "confidence"):
        if k not in item or item[k] in (None, ""):
            _die("%s 缺字段 '%s'" % (where, k))
    for key in ('id', 'title', 'status', 'verdict', 'confidence'):
        if not isinstance(item[key], str) or not item[key].strip():
            _die('%s %s必须是非空字符串' % (where, key))
    if item["status"] not in VALID_STATUS:
        _die("%s status 非法: %r (合法: %s)" % (where, item["status"], sorted(VALID_STATUS)))
    if item["verdict"] not in VALID_VERDICT:
        _die("%s verdict 非法: %r (合法: %s)" % (where, item["verdict"], sorted(VALID_VERDICT)))
    if item["confidence"] not in VALID_CONF:
        _die("%s confidence 非法: %r" % (where, item["confidence"]))
    ev_state = item.get("evolution")
    if ev_state is not None and (not isinstance(ev_state, str) or ev_state not in VALID_EVOLUTION):
        _die("%s evolution 非法: %r (合法: once_right=一次做对 / fixed_later=后来改对 / pm_added=PM后补, 或省略)" % (where, ev_state))
    if "repair_group" in item and (not isinstance(item["repair_group"], str) or not item["repair_group"].strip()):
        _die(where + " repair_group必须是非空因果组ID")
    status = item["status"]
    # 硬闸:扣分项必须有非空依据。这是"禁止黑箱分"的机器强制。
    if status in DEDUCTING:
        ev = str(item.get("evidence", "")).strip()
        if not ev:
            _die("%s 状态=%s 却无 evidence 依据——'算不出依据的分不许给',拒绝打分。"
                 % (where, STATUS_CN[status]))
    # missed 必须归因:AI该做没做 vs 输入没提
    if status == "missed":
        attr = item.get("attribution")
        if attr not in VALID_ATTR:
            _die("%s 状态=漏 必须标 attribution (ai=AI该做没做 / input_gap=原始输入没提): 现为 %r"
                 % (where, attr))
    # evolution 与 status 矛盾——"一次做对/PM后补"却终版判错/漏,两账打架,拒绝
    if (status, ev_state) in EVOLUTION_STATUS_CONFLICT:
        _die("%s evolution=%r 与 status=%r 矛盾(一次做对/PM后补的项终版不该错/漏),先对齐再交。"
             % (where, ev_state, status))


def validate(data):
    if not isinstance(data, dict):
        _die("顶层必须是对象")
    mode = data.get("mode")
    if not isinstance(mode, str) or mode not in VALID_MODE:
        _die("mode 非法: %r (合法: with_baseline / final_only)" % mode)
    cps = data.get("changepoints")
    if not isinstance(cps, list) or not cps:
        _die("changepoints 必须是非空列表——一篇 PRD 至少能提出改造点,提不出应停下报实情,而非交空清单。")

    seen_big = set()
    seen_all = set()
    for i, cp in enumerate(cps):
        if not isinstance(cp, dict):
            _die("changepoints[%d]必须是对象" % i)
        where = "大改造点[%d] %r" % (i, cp.get("title", "?"))
        if cp.get("level") != VALID_LEVEL_BIG:
            _die("%s level 必须是 'big'" % where)
        _check_common(cp, where)
        if cp["id"] in seen_big:
            _die("大改造点 id 重复: %s" % cp["id"])
        seen_big.add(cp["id"])
        if cp["id"] in seen_all:
            _die("改造点/规则ID全局重复: " + cp["id"])
        seen_all.add(cp["id"])
        status = cp["status"]

        # 降级:final_only 无初版 → 删除(多余)判不了
        if mode == "final_only" and status == "redundant":
            _die("%s 无独立初版(final_only)时无法判定'多余'(初版有终版删)。降级只评终版改造点,请改判或标 needs_human。" % where)

        rules = cp.get("rules", [])
        if not isinstance(rules, list):
            _die("%s rules 必须是列表" % where)
        if any(not isinstance(rule, dict) for rule in rules):
            _die("%s rules中的每条规则必须是对象" % where)

        # 结构闸:漏/多余的大改造点下不该再挂细规则(整块都不在,没有细节可判)
        if status in ("missed", "redundant") and rules:
            _die("%s 状态=%s(整块缺失/多余)下不应再挂细规则——细节已含在这一次判定里,避免重复计分。要么把它标 wrong/correct 再展开细规则,要么保持无细规则。"
                 % (where, STATUS_CN[status]))
        # 结构闸:needs_human 的大改造点未定,其下不能有已判扣分的细规则
        if status == "needs_human":
            for j, r in enumerate(rules):
                if r.get("status") in DEDUCTING:
                    _die("%s 大改造点判定未定(needs_human),其下细规则[%d]却已判'%s'并扣分——先定大改造点。"
                         % (where, j, STATUS_CN.get(r.get("status"), r.get("status"))))

        seen_rule = set()
        for j, r in enumerate(rules):
            if not isinstance(r, dict):
                _die("细规则必须是对象")
            rwhere = "%s → 细规则[%d] %r" % (where, j, r.get("title", "?"))
            if r.get("level") not in VALID_LEVEL_RULE:
                _die("%s level 必须是 'rule' 或 'minor'" % rwhere)
            _check_common(r, rwhere)
            if r["id"] in seen_rule:
                _die("%s id 在同一大改造点下重复: %s" % (rwhere, r["id"]))
            seen_rule.add(r["id"])
            if r["id"] in seen_all:
                _die("改造点/规则ID全局重复: " + r["id"])
            seen_all.add(r["id"])
            if mode == "final_only" and r["status"] == "redundant":
                _die("%s final_only 无法判'多余'" % rwhere)
    return mode


def deduction_for(item, weights):
    """扣分完全由 (层级, 状态) 查表推出,AI 不经手数字。返回 (扣分, 归属)。"""
    level = item["level"]
    status = item["status"]
    if status in ("correct", "needs_human"):
        return 0.0, None
    if status == "missed" and item.get("attribution") == "input_gap":
        return 0.0, "input_gap"      # 原始输入没提 → 不扣 AI
    pts = float(weights["deductions"][level][status])
    return pts, "ai"


def independent_gross(data, weights, full_score, rows):
    """产物侧净分 net_efficiency(主分基座,合并层减②过程噪声得"净提效分")。

    记账制(2026-09-28 PM 拍板,"做对加分做错减分,正=提效负=倒贴"):
      赚 A = Σ once_right big × 份额(100/big_total,占坑计 0 分母不减)
      赔 = 救援费 R(fixed_later big 10/rule 5)+ 终版缺陷 D(wrong/missed/redundant 按
           deductions 权重;missed+input_gap 不扣)——PM 2026-09-28 拍板终版缺陷进主分:
           "你删掉的内容/终版仍错的就是真实付出的额外精力"
      pm_added/needs_human/input_gap/其余一切 rule 计 0 —— rule 只付救援费不赚份额
      结果四舍五入取整(份额除不尽时按整数口径,如 3/7×100−20→23、5/7×100−10→61)
    演进没判全(correct 的 big 缺 evolution)→ 返回 (None, detail, 警告):
    缺一项判不准整份净分,不静默当 0(那是低估 AI);终版产物分不受影响照常出。
    needs_human/missed 等占坑项不强制演进(计 0,演进标不标不影响净分)。
    """
    big_total = len(data["changepoints"])
    ev_w = weights.get("evolution_deductions") or {}
    rescue_big = float(ev_w.get("big", 10))
    rescue_rule = float(ev_w.get("rule", 5))
    share = full_score / big_total
    missing_evo = []
    earn = 0.0        # 赚:一次做对的 big 赚份额
    rescue = 0.0      # 赔1:救援费(被 PM 纠回来的)
    defect = 0.0      # 赔2:终版缺陷(wrong/missed/redundant)
    for cp in data["changepoints"]:
        evo = cp.get("evolution")
        status = cp["status"]
        if status == "correct" and evo not in ("once_right", "fixed_later", "pm_added"):
            # 赚/赔坑没判演进 → 净分算不了,记下继续扫(警告要列全)
            missing_evo.append(cp["id"])
            continue
        if status == "correct":
            if evo == "once_right":
                earn += share
            elif evo == "fixed_later":
                rescue += rescue_big
        else:
            # wrong/missed/redundant 的 big:终版缺陷按权重表计赔(占坑不赚)
            pts, bucket = deduction_for(cp, weights)
            if bucket == "ai":
                defect += pts
        # pm_added/needs_human/missed(input_gap):占坑计 0
        for r in cp.get("rules", []):
            # 细规则:fixed_later 付救援费;终版缺陷(wrong/missed/redundant)照计。
            # 两者可叠加(如 032 CP1-R5 形态:fixed_later 但被判 redundant,
            # 救援费 5 与终版缺陷 5 分开计)——用独立 if,不用 elif
            if r.get("evolution") == "fixed_later":
                rescue += rescue_rule
            if r["status"] in DEDUCTING:
                pts, bucket = deduction_for(r, weights)
                if bucket == "ai":
                    defect += pts
    if missing_evo:
        return None, {"earn": None, "rescue": None, "defect": None, "net": None}, [
            "产物侧净分不可算:大改造点 %s 演进未判(status=correct 必须标 evolution,"
            "once_right/fixed_later/pm_added)——补齐后重跑。终版产物分不受影响。"
            % ", ".join(missing_evo)]
    net = earn - rescue - defect
    detail = {"earn": round(earn, 2), "rescue": round(rescue, 2),
              "defect": round(defect, 2)}
    # 真四舍五入(floor(x+0.5)),非 Python 银行家舍入——份额=100/B 落在 .5 时(如 100/8=12.5)
    # 取 13 不取 12,与 prd-eval/SKILL.md 铁律2 公式口径一致(取整规则定义在那)
    detail["net"] = int(net + 0.5) if net >= 0 else -int(-net + 0.5)
    return detail["net"], detail, []


def score(data, weights, full_score, mode, policy=None, require_coverage=False):
    policy = policy or data.get("scoring_policy") or weights.get("scoring_policy", "normalized-v2")
    if policy not in POLICIES:
        _die("不支持的scoring_policy: " + str(policy))
    if policy == "legacy-v1" and any(item.get("evolution") == "incomplete_later"
             for cp in data["changepoints"] for item in [cp] + cp.get("rules", [])):
        _die("legacy-v1不支持incomplete_later；请明确采用normalized-v2，不能悄悄当fixed_later")
    try:
        coverage, coverage_warnings = review_coverage(data, required=require_coverage)
    except CoverageError as exc:
        _die(str(exc))
    rows = []            # 依据表扁平行
    input_gap_items = [] # 输入不足桶(不扣AI)
    needs_human_items = []
    total_ded = 0.0
    all_reviewed = True
    warnings = list(coverage_warnings)

    def add_row(item, parent_title):
        nonlocal total_ded, all_reviewed
        pts, bucket = deduction_for(item, weights)
        if item["verdict"] != "human_reviewed":
            all_reviewed = False
        row = {
            "parent": parent_title,
            "id": item["id"],
            "title": item["title"],
            "level": item["level"],
            "status": item["status"],
            "evolution": item.get("evolution"),
            "attribution": item.get("attribution"),
            "evidence": str(item.get("evidence", "")).strip(),
            "confidence": item["confidence"],
            "verdict": item["verdict"],
            "deduction": pts,
            "charged_to": bucket,
        }
        rows.append(row)
        if item["status"] == "needs_human":
            needs_human_items.append(row)
        if bucket == "input_gap":
            input_gap_items.append(row)
        if bucket == "ai":
            total_ded += pts
        return row

    for cp in data["changepoints"]:
        add_row(cp, None)
        big_wrong = cp["status"] == "wrong"
        rule_wrong = False
        for r in cp.get("rules", []):
            add_row(r, cp["title"])
            if r["status"] in DEDUCTING:
                rule_wrong = True
        # 软提醒:大改造点判错 + 其下细规则也判错,提示核对是否重复计同一缺陷
        if big_wrong and rule_wrong:
            warnings.append(
                "大改造点 %r 判'错'(-已计)且其下有细规则也判'错':请人核这是不是同一缺陷被两层重复扣分。"
                % cp["title"])

    final = max(0.0, full_score - total_ded)
    if policy == 'normalized-v2':
        try:
            ind_net, ind_detail, ind_warn = normalized_score(data, weights, full_score)
        except (ValueError, TypeError) as exc:
            _die(str(exc))
        component_by_id = {component['id']: component for component in ind_detail['components']}
        total_ded = ind_detail['defect']
        final = max(0.0, full_score - total_ded)
        for row in rows:
            component = component_by_id[row['id']]
            row['deduction'] = component['defect']
            row.update({key: component[key] for key in ('budget', 'earn', 'rescue_nominal', 'rescue_charged', 'repair_group')})
    else:
        ind_net, ind_detail, ind_warn = independent_gross(data, weights, full_score, rows)
    warnings.extend(ind_warn)
    return {
        "schema": "prd-changepoint-scorer/scored/v2",
        "scoring_policy": policy,
        "coverage_receipt": coverage,
        "resolved_weights": weights,
        "weights_sha256": hashlib.sha256(json.dumps(weights, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest(),
        "scoring_limits": "版本化启发式账本，不是工时/费用/准确率测量；不同policy不横比",
        "final_score_scope": "仅已判缺陷的扣分参考，不证明待核项正确或需求完整",
        "prd_id": data.get("prd_id"),
        "mode": mode,
        "full_score": full_score,
        "total_deduction_ai": round(total_ded, 2),
        "score": round(final, 2),
        "independent_gross": ind_net,
        "net_detail": ind_detail,
        "all_human_reviewed": all_reviewed,
        "counts": {
            "big_total": len(data["changepoints"]),
            "rows_total": len(rows),
            "needs_human": len(needs_human_items),
            "input_gap": len(input_gap_items),
        },
        "rows": rows,
        "input_gap_items": input_gap_items,
        "needs_human_items": needs_human_items,
        "warnings": warnings,
    }


def render_md(scored, weights_src):
    m = scored["mode"]
    mode_note = ("**降级:无独立初版,仅评终版改造点本身**(不评初版→终版演进)"
                 if m == "final_only" else "有独立初版,评改造点 + 初版→终版演进")
    L = []
    L.append("# 改造点质量分 · %s" % (scored.get("prd_id") or "(未标 PRD)"))
    L.append("")
    L.append("> **判定和扣分均可人工修改后重算**:改 changepoints.json 里对应项(状态/依据/attribution/verdict),重跑 score.py 即可。分不是黑箱——每一分都在下方依据表里有对应行。")
    L.append("> 权重来源:`%s`(可调,改完重算)。评分口径:**只看改造点对/错/漏/多余,不含任何文本采纳率**。" % weights_src)
    L.append("")
    L.append("评分政策：`%s`；%s。不同政策和权重的历史分不横比。" % (scored["scoring_policy"], scored["scoring_limits"]))
    L.append("原需求覆盖：%s（%s）；零漏不自动证明完整。" % (scored["coverage_receipt"]["status"], scored["coverage_receipt"]["scope"]))
    L.append("")
    L.append("## 总分")
    L.append("")
    review_flag = "✅ 全部已人核" if scored["all_human_reviewed"] else "⏳ 含 AI 初判项,**最终分以人复核后为准**"
    L.append("| 项 | 值 |")
    L.append("|---|---|")
    if scored.get("independent_gross") is not None:
        d = scored.get("net_detail") or {}
        L.append("| **产物侧净分** | **%g**(做对赚 %g − 救援费 %g − 终版缺陷 %g;"
                 "主分基座,合并层减②过程噪声得净提效分) |"
                 % (scored["independent_gross"], d.get("earn", 0), d.get("rescue", 0), d.get("defect", 0)))
    else:
        L.append("| 产物侧净分 | 不可算(大改造点演进未判全,见警告) |")
    score_label = "已判缺陷扣后上限（仍有待核）" if scored["counts"]["needs_human"] else "已判改造点参考分"
    L.append("| **%s** | **%g / %g**；不证明需求全集无遗漏 |" % (score_label, scored["score"], scored["full_score"]))
    L.append("| AI 被扣总分 | %g |" % scored["total_deduction_ai"])
    L.append("| 评估模式 | %s |" % mode_note)
    L.append("| 大改造点数 | %d |" % scored["counts"]["big_total"])
    L.append("| 需人工核 | %d 条 |" % scored["counts"]["needs_human"])
    L.append("| 输入不足(不扣AI) | %d 条 |" % scored["counts"]["input_gap"])
    L.append("| 复核状态 | %s |" % review_flag)
    L.append("")

    if scored['scoring_policy'] == 'normalized-v2':
        L.extend(['## 固定预算明细', '',
                  '每大改造点分到固定预算；有细规则时父判断和全部细规则分别共享一半。拆更多规则不会增加该大项总预算。',
                  '方向正确后补完整、错误后改正分别计价；同一原因的父/子修正费不叠加。缺演进时下表仅为已知部分，净分仍不可算。', '',
                  '| 判断单元 | 预算 | 做对收益 | 修正费原始/实扣 | 终版缺陷 | 因果组 |',
                  '|---|---:|---:|---:|---:|---|'])
        for row in scored['rows']:
            L.append('| %s | %.3f | %.3f | %.3f / %.3f | %.3f | %s |' % (
                row['id'], row['budget'], row['earn'], row['rescue_nominal'], row['rescue_charged'],
                row['deduction'], row['repair_group']))
        L.extend(['', '同因费先在每大项内取“父费”与“该组细规则费合计”的较大者，再对跨大项同因组取最大一次；全部成员保留供合并层审查重复计价。', ''])

    L.append("## 依据表(逐条,可改后重算)")
    L.append("")
    L.append("| 改造点 | 大/细 | 状态 | 演进 | 扣分 | 依据 | 置信 | 复核 |")
    L.append("|---|---|---|---|---|---|---|---|")
    for r in scored["rows"]:
        title = r["title"] if r["parent"] is None else "&nbsp;&nbsp;└ " + r["title"]
        ded = "-%g" % r["deduction"] if r["deduction"] else "0"
        if r["charged_to"] == "input_gap":
            ded = "0(输入不足)"
        status_txt = STATUS_CN.get(r["status"], r["status"])
        if r["status"] == "missed" and r["attribution"] == "ai":
            status_txt = "漏(AI该做)"
        evo = EVOLUTION_CN.get(r.get("evolution"), "—")
        ev = (r["evidence"] or "—").replace("\n", " ").replace("|", "／")
        if len(ev) > 160:
            ev = ev[:157] + "…"
        L.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
            title, LEVEL_CN.get(r["level"], r["level"]), status_txt, evo, ded, ev,
            r["confidence"], VERDICT_CN.get(r["verdict"], r["verdict"])))
    L.append("")

    if scored["needs_human_items"]:
        L.append("## 需人工核(AI 判不了,未计入扣分)")
        L.append("")
        for r in scored["needs_human_items"]:
            L.append("- **%s**(%s):%s" % (r["title"], LEVEL_CN.get(r["level"], r["level"]),
                                          r["evidence"] or "(未给理由)"))
        L.append("")

    if scored["input_gap_items"]:
        L.append("## 输入不足(原始需求没提,漏了不扣 AI → 接归因)")
        L.append("")
        for r in scored["input_gap_items"]:
            L.append("- **%s**:%s" % (r["title"], r["evidence"] or "—"))
        L.append("")

    if scored["warnings"]:
        L.append("## ⚠ 需人核对(可能重复计分等)")
        L.append("")
        for w in scored["warnings"]:
            L.append("- %s" % w)
        L.append("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="PRD 改造点加权评分(依据驱动,非黑箱,禁采纳率)")
    ap.add_argument("changepoints", help="AI 产出的改造点判定 JSON")
    ap.add_argument("--policy", choices=POLICIES, help="默认normalized-v2；旧分复算显式选legacy-v1，禁止跨政策混比")
    ap.add_argument("--require-coverage", action="store_true", help="要求原始需求正推覆盖账；新评估发布前必须")
    ap.add_argument("--require-evidence", action="store_true", help="要求真实来源、引用及支持复核版本绑定")
    ap.add_argument("--weights", help="权重表 JSON(默认脚本同级 weights.json 或输入内 weights 键)")
    ap.add_argument("--out-json", help="打分结果 JSON 输出路径(默认输入同目录 scored.json)")
    ap.add_argument("--out-md", help="人读报告 md 输出路径(默认输入同目录 changepoint-score.md)")
    args = ap.parse_args(argv)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        from artifact_io import capture_inputs
        expected = capture_inputs([args.changepoints, args.weights or os.path.join(script_dir, 'weights.json')])
        data = load_json(args.changepoints)
        mode = validate(data)
        source_paths = []
        for source in data.get('sources', []):
            if isinstance(source, dict) and isinstance(source.get('path'), str):
                source_paths.append(Path(args.changepoints).absolute().parent / source['path'])
        expected.update(capture_inputs(source_paths))
        weights, full, wsrc = resolve_weights(data, args.weights, script_dir)
        scored = score(data, weights, full, mode, policy=args.policy, require_coverage=args.require_coverage)
        try:
            from evidence_guard import validate_evidence
        except ImportError:
            if args.require_evidence:
                _die('缺少随包evidence_guard.py，不能宣称证据通过')
            scored['evidence_check'] = {'status': 'unavailable', 'limits': 'Evidence module missing; not verified'}
        else:
            scored['evidence_check'] = validate_evidence(data, Path(args.changepoints).resolve().parent,
                                                        required=args.require_evidence)
        if args.require_evidence and args.require_coverage:
            from requirement_coverage import check_evidence_roles
            check_evidence_roles(data, Path(args.changepoints).resolve().parent)
        scored['input_sha256'] = hashlib.sha256(Path(args.changepoints).read_bytes()).hexdigest()
    except (ScoreError, OSError, ValueError, TypeError, RecursionError) as e:
        sys.stderr.write("❌ 拒绝打分: %s\n" % e)
        return 2

    md = render_md(scored, wsrc)
    in_dir = os.path.dirname(os.path.abspath(args.changepoints))
    out_json = args.out_json or os.path.join(in_dir, "scored.json")
    out_md = args.out_md or os.path.join(in_dir, "changepoint-score.md")
    try:
        from artifact_io import write_outputs
        protected = [args.changepoints]
        if os.path.isfile(wsrc):
            protected.append(wsrc)
        for source in data.get('sources', []):
            if isinstance(source, dict) and isinstance(source.get('path'), str):
                protected.append(Path(args.changepoints).absolute().parent / source['path'])
        write_outputs([(out_json, json.dumps(scored, ensure_ascii=False, indent=2) + '\n'),
                       (out_md, md)], inputs=protected, expected_inputs=expected)
    except (OSError, ValueError) as exc:
        sys.stderr.write('❌ 评分结果未写入: %s\n' % exc)
        return 2

    print("✅ 打分完成: %g/%g  (AI扣%g, 需人核%d, 输入不足%d, 大改造点%d)" % (
        scored["score"], scored["full_score"], scored["total_deduction_ai"],
        scored["counts"]["needs_human"], scored["counts"]["input_gap"],
        scored["counts"]["big_total"]))
    if scored.get("independent_gross") is not None:
        print("   产物侧净分: %g(做对赚 %g − 救援费 %g − 终版缺陷 %g;合并层减过程噪声得净提效分)" % (
            scored["independent_gross"], scored["net_detail"]["earn"],
            scored["net_detail"]["rescue"], scored["net_detail"]["defect"]))
    if not scored["all_human_reviewed"]:
        print("   ⏳ 含 AI 初判项,最终分以人复核后为准。")
    if scored["warnings"]:
        print("   ⚠ %d 条需人核对(见报告末尾)。" % len(scored["warnings"]))
    print("   JSON: %s" % out_json)
    print("   报告: %s" % out_md)
    return 0


if __name__ == "__main__":
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
