#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
prd-process-analyzer / process_score.py

吃一份过程侧判定 (process-judgements.json),做三件确定性的事:
  1. 校验:每个扣分项必须带非空依据(行号/文件/原话),否则拒绝——与 prd-changepoint-scorer 的 score.py 同构的"依据闸"。
  2. 算分:每项扣几分不是 AI 填的,按 类型×次数 查权重表推出,单类封顶(cap)——过程缺陷不该淹没产物对错,也不该无限累计。
     同类 kind 第 N 次出现扣 per×N(递增计价)——按 judgements 列表顺序编号,判定文件必须按时间先后排条目(旧在前新在后),
     否则递增序号挂错事件。递增对全部七类扣分统一生效,不只方向错。
  3. 渲染:出人可读的依据表(每行标注同类第 N 次)+ 机器 JSON。

定位:过程分不独立成总分——从 0 起计扣分,合并报告里从改造点分里减。
(基准第二节第2点:"该问的问了是加分项,不该问的问了是减分项"——本脚本把这半句落成数字;加分项记录不折分。)

用法:
  python3 process_score.py <process-judgements.json> [--weights process-weights.json] [--out-json ...] [--out-md ...]
"""
import argparse
import json
import hashlib
from pathlib import Path
import math
import os
import sys

VALID_KINDS = {
    "should_not_ask",       # 不该问:输入/知识库/代码足够仍问
    "missed_ask",           # 该问没问
    "wrong_decision",       # AI 判断错:方向/口径/定性反了
    "ai_expression_corrected",  # AI 表述错被 PM 纠(内容对、表达绕/歧义)
    "verbose_after_correction", # 啰嗦:PM 纠过之后才裁
    "structure_wrong",      # 交付结构不符模板
    "env_failure",          # 环境故障(非 AI 可控,轻扣)
    # 记录型(不扣分,只留痕):
    "must_ask_credit",       # 必问加分(记录,不折分)
}


class ScoreError(Exception):
    pass


def _die(msg):
    raise ScoreError(msg)


def load_json(path):
    if not os.path.isfile(path):
        _die("文件不存在: %s" % path)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        _die("JSON 解析失败 (%s): %s" % (path, e))
    except (OSError, UnicodeError, RecursionError) as e:
        _die("读取 JSON 失败 (%s): %s" % (path, e))


def resolve_weights(data, cli_weights_path, script_dir):
    if not isinstance(data, dict):
        _die("判定文件顶层必须是对象")
    if cli_weights_path:
        w = load_json(cli_weights_path)
        src = cli_weights_path
    elif isinstance(data.get("weights"), dict) and data["weights"].get("deductions"):
        w = data["weights"]
        src = "process-judgements.json:weights"
    else:
        default = os.path.join(script_dir, "process-weights.json")
        w = load_json(default)
        src = default
    d = w.get("deductions") if isinstance(w, dict) else None
    if not isinstance(d, dict) or not d:
        _die("权重表缺少 deductions")
    for k, v in d.items():
        if not isinstance(v, dict) or not isinstance(v.get("per"), (int, float)) \
           or not isinstance(v.get("cap"), (int, float)):
            _die("权重表 deductions.%s 需要 per/cap 数字" % k)
        if any(isinstance(v[n], bool) or not math.isfinite(v[n]) or v[n] < 0
               for n in ('per', 'cap')):
            _die("权重表 deductions.%s 的 per/cap 必须是有限非负数字" % k)
    return w, src


def _collect_cp_ids(judgements_path):
    """从 judgements 同目录认③changepoints.json(两级都找),收集全部改造点 id(含嵌套 rule)。

    2026-09-24 50 次随机验证坐实:032 的 P1 mapped_to=CP1-R1 指向嵌套 rule id,
    而顶层只有 CP1~CP6——映射目标是否真实存在此前无人核。此函数给 validate 提供
    已知 id 集;找不到文件返回空集,有 mapped_to 时由 validate 拒绝免扣。
    """
    ids, fixed_later_ids = set(), set()
    base = os.path.dirname(os.path.abspath(judgements_path))
    for cand in (os.path.join(base, 'changepoints.json'),
                 os.path.join(base, 'changepoint-score', 'changepoints.json')):
        if os.path.isfile(cand):
            data = load_json(cand)
            items = data if isinstance(data, list) else data.get('changepoints') if isinstance(data, dict) else None
            if not isinstance(items, list):
                _die("%s 缺 changepoints 列表——不能验证 mapped_to" % cand)
            if isinstance(items, list):
                for it in items:
                    if not isinstance(it, dict):
                        continue
                    if it.get('id'):
                        ids.add(str(it['id']))
                        if it.get('evolution') in ('fixed_later', 'incomplete_later'):
                            fixed_later_ids.add(str(it['id']))
                    for rule in it.get('rules', []) or []:
                        if isinstance(rule, dict) and rule.get('id'):
                            rid = str(rule['id'])
                            ids.add(rid)
                            if rule.get('evolution') in ('fixed_later', 'incomplete_later'):
                                fixed_later_ids.add(rid)
            break
    return ids, fixed_later_ids


def validate(data, weights, cp_ids=None, fixed_later_ids=None):
    if not isinstance(data, dict):
        _die("顶层必须是对象")
    if not data.get("prd_id"):
        _die("缺 prd_id")
    items = data.get("judgements")
    if not isinstance(items, list):
        _die("judgements 必须是列表(可为空——过程干净就是 0 扣分)")
    kinds = weights["deductions"]
    seen_ids = set()
    # mapped_to 防静默失败:指向的改造点必须真实存在(2026-09-24 50次随机验证坐实
    # 032 P1 mapped_to=CP1-R1 指嵌套 rule 时,若 changepoints.json 没该 id,
    # 本该扣的分会被"只记录不扣"无声吞掉)。指向空 → 拒绝打分,让人修指向或去掉映射。
    # 2026-09-28 加第二闸:映射目标必须 evolution=fixed_later——②不扣的前提是③收
    # 救援费,而救援费只挂在 fixed_later 上;map 到 once_right/pm_added 的改造点
    # ③侧不收任何钱,该笔过程扣分会两本账静默双零(验证 workflow 坐实)。
    known_cp_ids = set(cp_ids or ())
    known_fixed_later = set(fixed_later_ids or ())
    for i, it in enumerate(items):
        where = "判定[%d]" % i
        if not isinstance(it, dict):
            _die("%s 必须是对象" % where)
        for k in ("id", "kind", "evidence"):
            if not isinstance(it.get(k), str) or not it[k].strip():
                _die("%s 缺字段 '%s'(要非空字符串)" % (where, k))
        if it["kind"] not in VALID_KINDS:
            _die("%s kind 非法: %r (合法: %s)" % (where, it["kind"], sorted(VALID_KINDS)))
        if it["kind"] in kinds and not str(it.get("evidence", "")).strip():
            _die("%s kind=%s 是扣分项却无 evidence——拒绝打分" % (where, it["kind"]))
        if it["id"] in seen_ids:
            _die("%s id 重复: %s" % (where, it["id"]))
        seen_ids.add(it["id"])
        mapped_to = it.get("mapped_to", "")
        if not isinstance(mapped_to, str):
            _die("%s mapped_to 必须是字符串" % where)
        mapped_to = mapped_to.strip()
        if mapped_to and not known_cp_ids:
            _die("%s mapped_to 无可验证的改造点——单技能复盘请去掉 mapped_to 照常扣分;"
                 "合并复盘需提供 changepoints.json 和 fixed_later 证据" % where)
        if mapped_to and mapped_to not in known_cp_ids:
            _die("%s(%s) mapped_to 指向不存在的改造点: %s——修指向(含嵌套 rule id)或去掉 mapped_to 照常扣分"
                 % (where, it["id"], mapped_to))
        if mapped_to and mapped_to not in known_fixed_later:
            _die("%s(%s) mapped_to=%s 的目标改造点 evolution 不是 fixed_later"
                 "——③侧不收救援费(once_right 赚份额/pm_added 计 0),该笔过程扣分会两本账静默双零。"
                 "改指到 fixed_later 的改造点,或去掉 mapped_to 让②照常扣分"
                 % (where, it["id"], mapped_to))


def score(data, weights):
    kinds = weights["deductions"]
    rows, credits = [], []
    total = 0.0
    per_kind = {}
    kind_seq = {}  # 同类 kind 出现序号(按 judgements 列表顺序),用于递增计价
    mapped_items = []  # 已映射改造点的判定(只记录不扣,根因折进③产物账救援费)
    for it in data["judgements"]:
        kind = it["kind"]
        if kind == "must_ask_credit":
            credits.append({"id": it["id"], "evidence": it["evidence"]})
            continue
        w = kinds.get(kind)
        if w is None:
            _die("kind=%s 无权重定义(既不在 deductions 也不是记录型)" % kind)
        mapped_to = str(it.get("mapped_to", "")).strip()
        if mapped_to:
            # 方向错/该问没问已映射到改造点(其演进=fixed_later,救援费在③收)
            # → 只记录不扣,防同一根因两本账重复计价
            mapped_items.append({"id": it["id"], "kind": kind,
                                 "mapped_to": mapped_to,
                                 "evidence": str(it.get("evidence", "")).strip()})
            continue
        # 递增计价:同类第 N 次出现扣 per×N(判定文件必须按时间先后排,此序号才挂得对事件)
        n = kind_seq.get(kind, 0) + 1
        kind_seq[kind] = n
        inc = float(w["per"]) * n
        agg = per_kind.setdefault(kind, {"count": 0, "raw": 0.0, "items": []})
        agg["count"] += 1
        agg["raw"] += inc
        it = dict(it)
        it["_nth"] = n
        it["_inc"] = inc
        agg["items"].append(it)
    for kind, agg in per_kind.items():
        cap = float(kinds[kind]["cap"])
        applied = min(agg["raw"], cap)
        agg["applied"] = applied
        agg["capped"] = agg["raw"] > cap
        total += applied
        for it in agg["items"]:
            rows.append({
                "id": it["id"], "kind": kind,
                "label": kinds[kind].get("label", kind),
                "evidence": str(it.get("evidence", "")).strip(),
                "per": float(kinds[kind]["per"]),
                "nth": it["_nth"],
                "this_deduction": it["_inc"],
                "applied_total": applied,
                "capped": agg["raw"] > cap,
            })
    return {
        "schema": "prd-process-analyzer/process-scored/v2",
        "prd_id": data["prd_id"],
        "pricing": "incremental",
        "total_deduction": round(total, 2),
        "per_kind": {k: {"count": v["count"], "raw": v["raw"],
                          "applied": v["applied"], "capped": v.get("capped", False)}
                     for k, v in per_kind.items()},
        "rows": rows,
        "must_ask_credits": credits,
        "mapped_items": mapped_items,
    }


def render_md(scored, weights_src):
    L = []
    L.append("# 过程扣分 · %s" % scored["prd_id"])
    L.append("")
    L.append("> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`%s`(可调)。每项扣分挂依据,无依据拒绝。" % weights_src)
    L.append("> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。")
    L.append("")
    L.append("## 总扣分: %g" % scored["total_deduction"])
    L.append("")
    if scored["per_kind"]:
        L.append("| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |")
        L.append("|---|---|---|---|---|")
        for k, v in scored["per_kind"].items():
            cap_note = "(触及封顶)" if v["capped"] else ""
            L.append("| %s | %d | %g | %g%s | |" % (k, v["count"], v["raw"], v["applied"], cap_note))
        L.append("")
    for r in scored["rows"]:
        cap_note = " ⚠该类已封顶" if r["capped"] else ""
        L.append("- **%s**(%s,第%d次,本次-%g,该类实扣%g%s):%s" % (
            r["id"], r["label"], r["nth"], r["this_deduction"], r["applied_total"], cap_note, r["evidence"]))
        L.append("")
    if scored["must_ask_credits"]:
        L.append("## 必问加分(记录,不折分)")
        L.append("")
        for c in scored["must_ask_credits"]:
            L.append("- **%s**:%s" % (c["id"], c["evidence"]))
        L.append("")
    if scored.get("mapped_items"):
        L.append("## 已映射改造点(只记录不扣,根因折入③产物账救援费)")
        L.append("")
        for m in scored["mapped_items"]:
            L.append("- **%s**(%s → 已映射 %s,折入产物账):%s" % (
                m["id"], m["kind"], m["mapped_to"], m["evidence"]))
        L.append("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="PRD 过程侧扣分(依据驱动,单类封顶,不独立成总分)")
    ap.add_argument("judgements", help="过程侧判定 JSON")
    ap.add_argument("--weights", help="权重表 JSON(默认脚本同级 process-weights.json)")
    ap.add_argument('--require-evidence', action='store_true', help='新报告要求原始引用/断言支持复核，旧分析文本不能代替事实')
    ap.add_argument("--out-json", help="结果 JSON 输出路径(默认输入同目录 process-scored.json)")
    ap.add_argument("--out-md", help="人读报告(默认输入同目录 process-score.md)")
    args = ap.parse_args(argv)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        from artifact_io import capture_inputs
        in_dir = os.path.dirname(os.path.abspath(args.judgements))
        expected = capture_inputs([args.judgements, args.weights or os.path.join(script_dir, 'process-weights.json'),
                                   os.path.join(in_dir, 'changepoints.json'),
                                   os.path.join(in_dir, 'changepoint-score', 'changepoints.json')])
        data = load_json(args.judgements)
        source_entries = data.get('sources') if isinstance(data, dict) else None
        source_paths = [Path(in_dir) / source['path'] for source in (source_entries if isinstance(source_entries, list) else [])
                        if isinstance(source, dict) and isinstance(source.get('path'), str)]
        expected.update(capture_inputs(path for path in source_paths if path.absolute() not in expected))
        from evidence_guard import validate_evidence
        evidence_check = validate_evidence(data, in_dir, required=args.require_evidence)
        weights, wsrc = resolve_weights(data, args.weights, script_dir)
        items = data.get('judgements', [])
        has_mapping = isinstance(items, list) and any(
            isinstance(it, dict) and it.get('mapped_to') for it in items)
        cp_ids, fixed_later_ids = _collect_cp_ids(args.judgements) if has_mapping else (set(), set())
        validate(data, weights, cp_ids=cp_ids, fixed_later_ids=fixed_later_ids)
        scored = score(data, weights)
        scored.update(input_sha256=expected[Path(args.judgements).absolute()][-1],
                      resolved_weights=weights,
                      weights_sha256=hashlib.sha256(json.dumps(weights, ensure_ascii=False, sort_keys=True,
                                                               separators=(',', ':'), allow_nan=False).encode('utf-8')).hexdigest(),
                      evidence_check=evidence_check)
    except (ScoreError, OSError, ValueError) as e:
        sys.stderr.write("❌ 拒绝打分: %s\n" % e)
        return 2
    md = render_md(scored, wsrc)
    in_dir = os.path.dirname(os.path.abspath(args.judgements))
    out_json = args.out_json or os.path.join(in_dir, "process-scored.json")
    out_md = args.out_md or os.path.join(in_dir, "process-score.md")
    try:
        from artifact_io import write_outputs
        protected = [args.judgements] + source_paths
        if os.path.isfile(wsrc):
            protected.append(wsrc)
        if has_mapping:
            protected.extend(os.path.join(in_dir, rel) for rel in
                             ('changepoints.json', 'changepoint-score/changepoints.json'))
        write_outputs([(out_json, json.dumps(scored, ensure_ascii=False, indent=2)),
                       (out_md, md)], inputs=protected, expected_inputs=expected)
    except (OSError, ValueError) as e:
        sys.stderr.write("❌ 结果写入失败: %s\n" % e)
        return 2
    print("✅ 过程扣分完成: 共扣 %g (%d 项判定, %d 条必问加分记录, %d 条已映射改造点不扣)" % (
        scored["total_deduction"], len(scored["rows"]), len(scored["must_ask_credits"]),
        len(scored.get("mapped_items", []))))
    for k, v in scored["per_kind"].items():
        print("   %s ×%d → -%g%s" % (k, v["count"], v["applied"], "(封顶)" if v["capped"] else ""))
    return 0


if __name__ == "__main__":
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
