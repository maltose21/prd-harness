#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
prd-process-analyzer / dialogue_check.py

对话分桶校验器:吃模型层在阶段2写好的 dialogue-buckets.json(按互动回合逐条分桶),
做三件确定性的事:
  1. 校验:字段缺/空、回合号重复、桶名非法 → exit 2 报哪条坏。
  2. 对账:--scan-json 给定时,rounds+excluded 必须正好覆盖 round_topics 全部轮次,
     缺/多都 exit 2 并列出——防止模型层漏判回合或多编回合。
  3. 出 dialogue-summary.json + .md:三桶+总数表(对话总次数/纠偏次数/合理对话/澄清次数/
     其他对话次数),总数=三桶之和(按构造成立),md 可直接贴报告。

分桶口径(模型层读前后立场判,脚本校验声明一致性):
  - correction(纠偏)  = AI 做错了、你更正它;
  - clarification(澄清) = AI 未采用错误前提,合理询问真实缺口 + 你答;
  - other(其他)      = 放行/拍板/补材料/讨论;本可避免的问题也归其他,并在互动路径节点点名。
  首条需求不算(进 excluded)。一回合只归一桶,冲突时纠偏>澄清>其他。

用法:
  python3 dialogue_check.py <dialogue-buckets.json> [--scan-json <scan --json 输出>] \
      [--require-classification] [--out-json ...] [--out-md ...]
"""

import argparse
import json
from pathlib import Path
import os
import sys

VALID_BUCKETS = ("correction", "clarification", "other")
BUCKET_LABELS = {          # 概览三桶+总数表用全名
    "correction": "纠偏次数",
    "clarification": "澄清次数",
    "other": "其他对话次数",
}
BUCKET_SHORT = {            # 逐回合明细表用裸词(单回合说"次数"不通)
    "correction": "纠偏",
    "clarification": "澄清",
    "other": "其他",
}
EFFECT_LABELS = {'corrects_ai': '纠正AI判断/前提', 'answers_gap': '回答未决问题',
                 'adds_context': '补充独立信息', 'changes_requirement': '改变原决定',
                 'selects_option': '选择待选方案', 'progresses': '推进流程'}


class DialogueCheckError(Exception):
    pass


def _die(msg):
    raise DialogueCheckError(msg)


def load_json(path):
    if not os.path.isfile(path):
        _die("文件不存在: %s" % path)
    try:
        with open(path, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError as e:
                _die("JSON 解析失败 (%s): %s" % (path, e))
            except RecursionError:
                _die("JSON 嵌套过深,标准库解不动(%s)——检查是不是喂错了文件" % path)
    except UnicodeDecodeError:
        _die("文件不是 UTF-8 编码(%s)——先转码再喂,脚本只认 UTF-8" % path)


def _require_text(container, key, where):
    """字段必须是非空非纯空白字符串(数字/列表等非字符串类型也拒)。"""
    value = container.get(key)
    if not isinstance(value, str) or not value.strip():
        _die("%s 缺字段 '%s'(要非空字符串)" % (where, key))


def validate_classification(row, where, required=False):
    review = row.get('classification')
    if review is None:
        if required:
            _die(where + ' 缺classification；先对照AI原立场与用户作用，不能只给桶名')
        return False
    if not isinstance(review, dict):
        _die(where + ' classification必须是对象')
    _require_text(review, 'reason', where + '.classification')
    prior = review.get('prior_ai')
    if not isinstance(prior, dict) or prior.get('stance') not in ('settled', 'open_question', 'none', 'unavailable'):
        _die(where + ' classification.prior_ai须声明相关AI立场')
    if prior['stance'] in ('settled', 'open_question'):
        for key in ('text', 'evidence'):
            _require_text(prior, key, where + '.classification.prior_ai')
    elif prior.get('text') is not None or prior.get('evidence') is not None:
        _die(where + ' 无相关/不可见AI立场的text、evidence应为null')
    effect = review.get('user_effect')
    if effect not in ('corrects_ai', 'answers_gap', 'adds_context', 'changes_requirement', 'selects_option', 'progresses', 'unresolved'):
        _die(where + ' classification.user_effect非法')
    if prior['stance'] == 'unavailable' or effect == 'unresolved':
        _die(where + ' 分桶证据不足；先补相关前文或标待复核，不能生成确定汇总')
    if 'issue_id' in review:
        _require_text(review, 'issue_id', where + '.classification')
    if effect == 'corrects_ai':
        if prior['stance'] not in ('settled', 'open_question'):
            _die(where + ' 纠偏须给出被纠正的AI原立场/错误前提及定位')
        expected_bucket = 'correction'
    elif effect == 'answers_gap':
        if prior['stance'] != 'open_question' or type(review.get('question_needed')) is not bool:
            _die(where + ' 澄清/可避免追问须给真实未决问题及question_needed布尔值')
        expected_bucket = 'clarification' if review['question_needed'] else 'other'
    else:
        if effect == 'changes_requirement':
            _require_text(review, 'previous_user_decision_evidence', where + '.classification')
        expected_bucket = 'other'
    if row['bucket'] != expected_bucket:
        _die('%s 声明用户作用为%s却标成%s，应为%s；纠正AI错误优先于问答形式，根因另判'
             % (where, effect, row['bucket'], expected_bucket))
    return True


def validate(data, require_classification=False):
    """校验 dialogue-buckets.json 的形:字段齐全、回合号唯一、桶名合法。"""
    if not isinstance(data, dict):
        _die("顶层必须是对象")
    if not isinstance(data.get("prd_id"), str) or not data["prd_id"].strip():
        _die("缺 prd_id")
    rounds = data.get("rounds")
    if not isinstance(rounds, list):
        _die("rounds 必须是列表(可为空——全程无互动是合法的)")
    excluded = data.get("excluded", [])
    if not isinstance(excluded, list):
        _die("excluded 必须是列表")
    seen_rounds = set()
    for i, r in enumerate(rounds):
        where = "rounds[%d]" % i
        if not isinstance(r, dict):
            _die("%s 必须是对象" % where)
        for k in ("round", "bucket", "summary", "evidence"):
            if k == "round":
                if not isinstance(r.get(k), int) or isinstance(r.get(k), bool):
                    _die("%s round 必须是整数,收到 %r" % (where, r.get(k)))
                if r[k] < 1:
                    _die("%s round 必须 ≥1(回合从1起数),收到 %r" % (where, r[k]))
            elif k == "bucket":
                if r.get(k) not in VALID_BUCKETS:
                    _die("%s bucket 非法: %r (合法: %s)"
                         % (where, r.get(k), "|".join(VALID_BUCKETS)))
            else:
                _require_text(r, k, where)
        if r["round"] in seen_rounds:
            _die("%s 回合号重复: %s" % (where, r["round"]))
        seen_rounds.add(r["round"])
        validate_classification(r, where, required=require_classification)
    for i, e in enumerate(excluded):
        where = "excluded[%d]" % i
        if not isinstance(e, dict):
            _die("%s 必须是对象" % where)
        if not isinstance(e.get("round"), int) or isinstance(e.get("round"), bool):
            _die("%s round 必须是整数,收到 %r" % (where, e.get("round")))
        if e["round"] < 1:
            _die("%s round 必须 ≥1(回合从1起数),收到 %r" % (where, e["round"]))
        _require_text(e, "reason", where)
        if e["round"] in seen_rounds:
            # seen 里既有 rounds 的也有前面 excluded 的,分开报准确位置
            in_rounds = any(r["round"] == e["round"] for r in rounds)
            if in_rounds:
                _die("%s 回合号 %s 同时出现在 rounds 和 excluded" % (where, e["round"]))
            _die("excluded 内部回合号重复: %s" % e["round"])
        seen_rounds.add(e["round"])
    return rounds, excluded


def collect_scan_rounds(scan):
    """从 scan_transcript.py --json 的输出里取 round_topics 全部轮次号。"""
    if not isinstance(scan, dict):
        _die("scan-json 顶层必须是对象")
    summary = scan.get("summary") if isinstance(scan.get("summary"), dict) else scan
    rt = summary.get("round_topics")
    if not isinstance(rt, dict) or not isinstance(rt.get("rounds"), list):
        _die("scan-json 里没有 round_topics.rounds——确认传的是 scan_transcript.py --json 的输出")
    return {r["round"] for r in rt["rounds"]
            if isinstance(r, dict) and isinstance(r.get("round"), int)}


def reconcile(rounds, excluded, scan_rounds):
    """rounds+excluded 必须正好覆盖 scan 的全部轮次。"""
    covered = {r["round"] for r in rounds} | {e["round"] for e in excluded}
    missing = sorted(scan_rounds - covered)
    extra = sorted(covered - scan_rounds)
    if missing or extra:
        parts = []
        if missing:
            parts.append("缺轮次: %s" % missing)
        if extra:
            parts.append("多轮次: %s" % extra)
        _die("与 scan round_topics 对账不齐——%s (scan 共 %d 轮: %s)"
             % (";".join(parts), len(scan_rounds), sorted(scan_rounds)))


def summarize(rounds):
    counts = {b: 0 for b in VALID_BUCKETS}
    for r in rounds:
        counts[r["bucket"]] += 1
    return {
        "对话总次数": len(rounds),
        "纠偏次数": counts["correction"],
        "合理对话": counts["correction"] + counts["clarification"],
        "澄清次数": counts["clarification"],
        "其他对话次数": counts["other"],
    }


def _clip(text, limit=60):
    """呈现层截断:reason/summary 等模型层自由文本压到约60字内,防输出行超200字节(模板铁律)。"""
    text = str(text).replace('\n', ' ').replace('\r', ' ')
    return text if len(text) <= limit else text[:limit - 1] + "…"


def _cell(text, limit=40):
    return _clip(text, limit).replace('\\', '\\\\').replace('|', '\\|')


def render_md(summary, data, rounds, excluded):
    L = ["# 对话分桶 · %s" % data["prd_id"], ""]
    L.append("| 你关心的问题 | 数字 | 怎么读 |")
    L.append("|---|---:|---|")
    L.append("| 对话总次数 | **%d** | 一次对话=一个互动回合,以实质真人消息为界;总=纠偏+澄清+其他 |"
             % summary["对话总次数"])
    L.append("| 纠偏次数 | **%d** | 你主动纠正 AI 的错(AI 做错、你更正) |" % summary["纠偏次数"])
    L.append("| 合理对话 | **%d** | 纠偏+澄清——真正推动生成质量的互动 |" % summary["合理对话"])
    L.append("| 澄清次数 | **%d** | AI合理问真实缺口、你答；纠正错误判断/问句前提优先计纠偏 |" % summary["澄清次数"])
    L.append("| 其他对话次数 | **%d** | 放行/拍板/补材料/讨论;本可避免的问题也在此,见互动路径点名 |"
             % summary["其他对话次数"])
    L.append("")
    if any(not r.get('classification') for r in rounds):
        L.extend(['> 旧标注未提供完整前后立场依据；本表仅复算原标注，不能视为纠偏/澄清语义已复核。', ''])
    else:
        L.extend(['> 已核对所填依据与桶名的声明一致性；仍须对原话复核，不代表脚本判定了业务语义。', ''])
    if excluded:
        for e in excluded:
            L.append("> 不计入:第%d回合(%s)" % (e["round"], _clip(e["reason"], 40)))
        L.append("")
    if rounds:
        L.append("| 回合 | 桶 | 一句话 |")
        L.append("|---:|---|---|")
        for r in rounds:
            L.append("| %d | %s | %s |" % (r["round"], BUCKET_SHORT[r["bucket"]], _cell(r["summary"])))
        L.append("")
    if any(r.get('classification') for r in rounds):
        L.extend(['## 分桶依据', '', '| 回合 | 原AI立场 | 用户作用与判定理由 |', '|---:|---|---|'])
        for r in rounds:
            review = r.get('classification')
            if review:
                prior = review['prior_ai']
                L.append('| %d | %s | %s |' % (r['round'], _cell(prior.get('text') or '无相关已定立场', 60),
                         _cell(EFFECT_LABELS[review['user_effect']] + '：' + review['reason'], 90)))
        L.append('')
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="对话分桶校验器(三桶+守恒+对账,坏则 exit 2)")
    ap.add_argument("buckets", help="模型层写好的 dialogue-buckets.json")
    ap.add_argument("--scan-json", help="scan_transcript.py --json 的输出(给定时做轮次对账)")
    ap.add_argument("--require-classification", action='store_true', help='新报告要求逐回合前后立场与分类依据；旧账省略时仅复算原标签')
    ap.add_argument("--out-json", help="结果 JSON 路径(默认输入同目录 dialogue-summary.json)")
    ap.add_argument("--out-md", help="人读 md(默认输入同目录 dialogue-summary.md)")
    args = ap.parse_args(argv)

    try:
        from artifact_io import capture_inputs
        expected = capture_inputs([args.buckets, args.scan_json])
        data = load_json(args.buckets)
        rounds, excluded = validate(data, require_classification=args.require_classification)
        if args.scan_json:
            scan = load_json(args.scan_json)
            reconcile(rounds, excluded, collect_scan_rounds(scan))
        summary = summarize(rounds)
    except (DialogueCheckError, OSError, ValueError) as e:
        sys.stderr.write("❌ 对话分桶校验失败: %s\n" % e)
        return 2

    out = {
        "schema": "prd-process-analyzer/dialogue-summary/v1",
        "prd_id": data["prd_id"],
        "counts": summary,
        "rounds": rounds,
        "excluded": excluded,
        "input_bindings": [dict(role=role, path=str(Path(path).resolve()),
                                sha256=expected[Path(path).absolute()][-1])
                           for role, path in [('buckets', args.buckets), ('scan', args.scan_json)] if path],
        "classification_check": {
            "status": 'declared_evidence_consistent' if all(r.get('classification') for r in rounds) else 'legacy_annotations_only',
            "reviewed_rounds": sum(bool(r.get('classification')) for r in rounds),
            "unreviewed_rounds": [r['round'] for r in rounds if not r.get('classification')],
            "limits": '检查声明一致性，不证明原话定位、业务语义或归因正确'},
    }
    in_dir = os.path.dirname(os.path.abspath(args.buckets))
    out_json = args.out_json or os.path.join(in_dir, "dialogue-summary.json")
    out_md = args.out_md or os.path.join(in_dir, "dialogue-summary.md")
    try:
        from artifact_io import write_outputs
        for target in (out_json, out_md):
            if not os.path.isdir(os.path.dirname(os.path.abspath(target))):
                raise ValueError('输出父目录不存在: ' + str(target))
        write_outputs([(out_json, json.dumps(out, ensure_ascii=False, indent=2)),
                       (out_md, render_md(summary, data, rounds, excluded))],
                      inputs=[args.buckets, args.scan_json], expected_inputs=expected)
    except (OSError, ValueError) as e:
        sys.stderr.write("❌ 对话分桶校验失败: 结果写不进去(%s / %s): %s —— 核对输出路径和权限\n"
                         % (out_json, out_md, e))
        return 2
    print("✅ 对话分桶结构/声明校验通过: 总%d = 纠偏%d + 澄清%d + 其他%d (排除%d回合)"
          % (summary["对话总次数"], summary["纠偏次数"], summary["澄清次数"],
             summary["其他对话次数"], len(excluded)))
    if out['classification_check']['unreviewed_rounds']:
        print('提示：旧标注未提供前后立场依据，仅复算原标签；新报告请补classification并加--require-classification。')
    return 0


if __name__ == "__main__":
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
