#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
prd-process-analyzer / adoption_rate.py

采纳率脚本,两模式:

  对比模式(初版 → 逐单元账):
    python3 adoption_rate.py --initial <初版> --final <终版> --out-dir <dir>
    初版切句/条级内容单元(有文字的标题/表行整块保留;HTML 注释块整块),
    纯分隔线/表格对齐行/围栏/纯来源标注不进分母。归一标点和空白后,在终版文本里找
    逐字包含 → adoption-units.json(v2):{id,snippet,verbatim,final_location|null}。
    初版不存在 → exit 2 报路径,绝不静默出 0;初版零单元 → exit 2(不许除零)。

  汇总模式(逐单元账 + 模型层语义判定 → 两率):
    python3 adoption_rate.py --aggregate adoption-units.json adoption-judgements.json
    compare保存初终稿原始字节SHA和相对账本路径;aggregate重新核验来源及机器逐字判定。
    judgements 顶层 units_sha256 绑定当前账本,对每个非逐字单元写
    {"id","semantic":"kept|changed|dropped","note":...};
    changed 必须额外写 difference(实质含义变动),仅合并/重述应判 kept;
    非逐字单元缺判定、旧分母或 changed 缺差异 → exit 2。
    文本采纳率 = 逐字保留 / 总单元;语义采纳率 = (逐字+语义保留) / 总。
    出 adoption-summary.json + .md(两率+逐单元表)。

分母口径=初版视角(任务书拍板):初版每条内容单元,终版还剩几条。
文本=逐字保留(标点/全半角/空白归一);语义=改写但意思在。
"""

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

from artifact_io import assert_unchanged, capture_inputs, write_outputs

VALID_SEMANTIC = ("kept", "changed", "dropped")
UNITS_SCHEMA = "prd-process-analyzer/adoption-units/v2"
# 分母口径指纹:切法或排除规则**一改就改这里**。
# 为什么要有:同一对文件换口径,数字会大幅变动(026 真样本 v1→v2:372/17/4.6% → 308/0/0.0%;
# 032 曾因切法改进 439→394 单元、13.9%→15.2%),而 schema 粒度太粗认不出这种变动。
# 两份产物的 rule_version 不同 → 两组数字不可横向比,也不能说"质量下降了"。
RULE_VERSION = "units-2026-11-12"
SOURCE_BINDING_SCHEMA = "prd-process-analyzer/adoption-sources/v1"
EXCLUSION_PROFILE_SCHEMA = "prd-process-analyzer/adoption-exclusions/v1"
# 归一后短于这个长度的单元,只认**整行相等**,不认子串包含。
# 为什么:"P0"/"是"/"V2" 这类 1-2 字单元几乎必然在终版某处出现,子串命中等于白送采纳率;
# 标题改层级也会假命中(归一后 "##背景" 是 "###背景" 的子串)。短单元改判后不是丢掉,
# 而是进语义判定——模型说留着就算语义保留,只是不再冒充"逐字"。
MIN_SUBSTRING_CHARS = 8
# 纯标注的已知前缀(026 真样本 36 条纯方括号单元 100% 是 from:)。
# 收窄成白名单的原因:原来"整行被方括号包住就剔"会把 [必须支持导出PDF,否则商家没法对账]
# 这种真需求剔出分母——偷分母 = 采纳率虚高(红队 2026-10-23 坐实)。
# 两类才剔:①溯源标注 ②单个已知底稿标记词。拿不准的一律**计入**分母——
# 宁可把率算低,也不要靠剔分母把采纳率抬上去。
_ANNOT_PREFIX = r"from|source|src|ref|来源|出处|引自|取证"
_MARKER_WORDS = r"待确认|待补|待定|待核|待填|TBD|占位|placeholder"


class AdoptionError(Exception):
    pass


def _die(msg):
    raise AdoptionError(msg)


def capture_read_set(paths, read_set=None):
    """Keep the earliest read version when sources overlap or are read repeatedly."""
    read_set = {} if read_set is None else read_set
    try:
        for path, state in capture_inputs(paths).items():
            read_set.setdefault(path, state)
    except (OSError, ValueError) as exc:
        _die("来源状态无法读取: %s" % exc)
    return read_set


def load_json(path, with_digest=False):
    if not os.path.isfile(path):
        _die("文件不存在: %s" % path)
    try:
        raw = Path(path).read_bytes()
        data = json.loads(raw.decode("utf-8"))
        return (data, hashlib.sha256(raw).hexdigest()) if with_digest else data
    except json.JSONDecodeError as exc:
        _die("JSON 解析失败 (%s): %s" % (path, exc))
    except RecursionError:
        _die("JSON 嵌套过深,标准库解不动(%s)——检查是不是喂错了文件" % path)
    except UnicodeDecodeError:
        _die("文件不是 UTF-8 编码(%s)——先转码再喂,脚本只认 UTF-8" % path)
    except OSError as exc:
        _die("文件无法读取(%s): %s" % (path, exc))


def read_source(path, role="文件"):
    if not os.path.isfile(path):
        _die("%s不存在: %s —— 绝不静默出 0,先核路径" % (role, path))
    try:
        raw = Path(path).read_bytes()
        text = raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
        return raw, text
    except UnicodeDecodeError:
        _die("%s不是 UTF-8 编码(%s)——先转码再喂,脚本只认 UTF-8" % (role, path))
    except OSError as exc:
        _die("%s无法读取(%s): %s" % (role, path, exc))


def source_binding(initial_path, final_path, initial_raw, final_raw, units_path):
    """相对路径以账本所在目录为基准,整棵证据目录可搬迁,绝不改用运行cwd猜来源。"""
    base = os.path.dirname(os.path.abspath(units_path))
    result = {"schema": SOURCE_BINDING_SCHEMA, "path_base": "units_file_parent"}
    for role, path, raw in (("initial", initial_path, initial_raw), ("final", final_path, final_raw)):
        absolute = os.path.abspath(path)
        try:
            bound_path = os.path.relpath(absolute, base)
        except ValueError:  # Windows 不同盘符不能生成相对路径。
            bound_path = absolute
        result[role] = {"path": bound_path, "sha256": hashlib.sha256(raw).hexdigest()}
    return result


def verify_sources(units_data, units_path, read_set=None):
    binding = units_data.get("source_binding")
    if (not isinstance(binding, dict) or binding.get("schema") != SOURCE_BINDING_SCHEMA
            or binding.get("path_base") != "units_file_parent"):
        _die("adoption-units.json 缺少初终稿 source_binding,旧账不能当作当前已验证证据;"
             "请用 --initial/--final 重跑对比并复核语义判定")
    paths, texts = [], []
    for role, label in (("initial", "初版"), ("final", "终版")):
        entry = binding.get(role)
        if (not isinstance(entry, dict) or not isinstance(entry.get("path"), str)
                or not entry["path"].strip() or not isinstance(entry.get("sha256"), str)
                or not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"])):
            _die("adoption-units.json %s source_binding无效,请重跑对比" % label)
        path = Path(entry["path"])
        if not path.is_absolute():
            path = Path(units_path).absolute().parent / path
        read_set = capture_read_set((path,), read_set)
        raw, text = read_source(path, role=label + "绑定文件")
        if hashlib.sha256(raw).hexdigest() != entry["sha256"]:
            _die("%s文件已变更,source_binding SHA256不匹配: %s;不能沿用旧采纳率,"
                 "请重跑对比并复核语义判定" % (label, path))
        paths.append(path)
        texts.append(text)
    return paths, texts


# 全半角归一表:全角标点 → 半角,空白折叠
_FULLWIDTH_MAP = {
    "，": ",", "。": ".", "；": ";", "：": ":", "？": "?", "！": "!",
    "（": "(", "）": ")", "【": "[", "】": "]", "「": '"', "」": '"',
    "『": '"', "』": '"', "“": '"', "”": '"', "‘": "'", "’": "'",
    "、": ",", "《": "<", "》": ">", "—": "-", "–": "-", "～": "~",
    "＞": ">", "＜": "<", "＝": "=", "＋": "+", "－": "-",
    "％": "%", "＊": "*", "／": "/", "＼": "\\", "＆": "&", "＠": "@",
    "＃": "#", "＄": "$", "＿": "_", "｛": "{", "｝": "}", "｜": "|",
}


def normalize(text):
    """归一:全半角标点统一 + 去空白。让逐字匹配不被标点/全半角/空白差异骗过。"""
    for k, v in _FULLWIDTH_MAP.items():
        text = text.replace(k, v)
    return re.sub(r"\s+", "", text)


def split_units_with_locations(text):
    """初版切内容单元:HTML 注释块整块,标题/表行整块,正文按句/条切。

    粒度(任务书拍板):句/条级。注释块(<!-- 到 -->,@reasoning 等中间产物)
    合成一个单元——半角 ! ? 在注释里很常见,按标点切会碎成"<!"/"-->"垃圾单元;
    标题行(#开头)和表行(|开头)各自整块;其余按句号/分号/换行切,空单元丢弃。
    """
    units = []
    buf = []          # 注释块缓冲:未闭合的 <!-- 行都攒进来
    start_line = None
    for line_number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if buf:
            buf.append(stripped)
            if "-->" in stripped:
                units.append({'text': "\n".join(buf), 'lines': [start_line, line_number]})
                buf = []
            continue
        if not stripped:
            continue
        if stripped.startswith("<!--"):
            if "-->" in stripped:      # 单行自闭合注释
                units.append({'text': stripped, 'lines': [line_number, line_number]})
            else:
                buf.append(stripped)   # 多行注释块开头
                start_line = line_number
            continue
        if stripped.startswith("#") or stripped.startswith("|"):
            units.append({'text': stripped, 'lines': [line_number, line_number]})
        else:
            for part in re.split(r"(?<=[。；;!?！？])", stripped):
                if part.strip():
                    units.append({'text': part.strip(), 'lines': [line_number, line_number]})
    if buf:                            # 文件末尾未闭合的注释:也当一个单元
        units.append({'text': "\n".join(buf), 'lines': [start_line, len(text.splitlines())]})
    return units


def split_units(text):
    return [unit['text'] for unit in split_units_with_locations(text)]


def is_non_content(unit):
    """排除无业务内容的单元:纯排版(分隔线/对齐行/围栏/空标题)和纯留痕标记。

    只剔两类方括号单元:①溯源标注 [from:…]/[source:…]/【来源:…】
    ②单个底稿标记词 [待确认]/[TBD]——都是按设计不进交付版的留痕,计入分母会压低两率。
    其余一律计入:带文字的标题、表行、含标注的正文句,以及 [必须支持导出PDF] 这种
    方括号里是正经需求的——只按括号形状剔会偷掉分母、把采纳率抬高。
    """
    text = unit.strip()
    annot = r"(?:[\[【]\s*(?:(?:%s)\s*[:：]?[^\]】\n]*|(?:%s))\s*[\]】]\s*)+" % (
        _ANNOT_PREFIX, _MARKER_WORDS)
    return bool(re.fullmatch(r"(?:-\s*){3,}|(?:\*\s*){3,}|(?:_\s*){3,}", text)
                or re.fullmatch(r"\|(?:\s*:?-+:?\s*\|)+", text)
                or re.fullmatch(r"(?:`{3,}|~{3,})[\w+.-]*", text)
                or re.fullmatch(r"#{1,6}", text)
                or re.fullmatch(annot, text, re.I))


def _profile_decisions(profile, inventory, initial_digest):
    if profile is None:
        return {}, 'selected_units'
    if not isinstance(profile, dict) or profile.get('schema') != EXCLUSION_PROFILE_SCHEMA:
        _die('排除profile的schema应为' + EXCLUSION_PROFILE_SCHEMA)
    if profile.get('initial_sha256') != initial_digest:
        _die('排除profile的initial_sha256与初版原始字节不符，先重新复核单位')
    decisions = profile.get('unit_decisions')
    if not isinstance(decisions, list):
        _die('排除profile缺unit_decisions列表')
    scope = profile.get('review_scope', 'selected_units')
    if scope not in ('selected_units', 'all_content_units'):
        _die('排除profile.review_scope应为selected_units或all_content_units')
    by_raw = {}
    for row in decisions:
        if not isinstance(row, dict) or type(row.get('raw_unit')) is not int:
            _die('profile每项须有整数raw_unit，指向原始切分的1基序号')
        number = row['raw_unit']
        if not 1 <= number <= len(inventory) or number in by_raw:
            _die('profile raw_unit越界或重复: %s' % number)
        original = inventory[number - 1]
        if original['builtin_excluded']:
            _die('profile raw_unit=%d已由内建纯排版/标注规则排除，无需重复决定' % number)
        if row.get('text') != original['text']:
            _die('profile raw_unit=%d的完整text不匹配，不能按旧ID套用' % number)
        if row.get('decision') not in ('keep', 'exclude'):
            _die('profile decision应为keep或exclude')
        if not isinstance(row.get('reason'), str) or not row['reason'].strip():
            _die('profile每项须有非空reason，保留可审核依据')
        if row['decision'] == 'exclude':
            disposition = row.get('business_rule_disposition')
            if disposition not in ('no_business_rule', 'preserved_in_kept_units'):
                _die('profile排除项须声明business_rule_disposition，不能因来源/待核字样直接删业务规则')
            preserved = row.get('preserved_in_raw_units', [])
            if not isinstance(preserved, list) or any(type(n) is not int for n in preserved):
                _die('profile preserved_in_raw_units须为整数列表')
            if disposition == 'no_business_rule' and preserved:
                _die('profile声明无业务内容却又声明保留落点，需先复核')
            if disposition == 'preserved_in_kept_units' and not preserved:
                _die('profile含业务内容的排除项必须指明仍纳入的保留单位')
        by_raw[number] = row
    for number, row in by_raw.items():
        for kept in row.get('preserved_in_raw_units', []):
            if (not 1 <= kept <= len(inventory) or kept == number
                    or inventory[kept - 1]['builtin_excluded']
                    or by_raw.get(kept, {}).get('decision') == 'exclude'):
                _die('profile业务保留落点必须是真实、未被排除的另一内容单位')
    if scope == 'all_content_units':
        missing = [row['raw_unit'] for row in inventory
                   if not row['builtin_excluded'] and row['raw_unit'] not in by_raw]
        if missing:
            _die('profile声明全量复核却缺单位决定: %s' % missing)
    return by_raw, scope


def select_units(initial_text, initial_digest, profile=None):
    """Inventory and review are explicit; scaffold hints never delete content."""
    inventory = []
    table_context = False
    heading_context = False
    for number, unit in enumerate(split_units_with_locations(initial_text), 1):
        text = unit['text']
        hints = []
        if text.startswith('#'):
            heading_context = bool(re.search(r'claim\s*ledger|(?:来源|取证|证据)(?:台账|清单)|生成期(?:说明|备注)', text, re.I))
            table_context = False
            if heading_context:
                hints.append('scaffold_heading_candidate')
        elif text.startswith('|'):
            table_context = table_context or bool(re.search(r'claim(?:_id|\s*ledger)?', text, re.I)
                                                  and re.search(r'证据|来源|evidence|source|\bid\b', text, re.I))
            if heading_context or table_context:
                hints.append('scaffold_table_candidate_may_contain_business')
        else:
            table_context = False
            if re.fullmatch(r'(?:详见|参见)\s*C\d+[。.]?', text, re.I):
                hints.append('standalone_cross_reference_candidate')
            if re.match(r'^(?:引用依据|生成期备注|生成期待核|内部待核)\s*[:：]', text):
                hints.append('internal_provenance_candidate_may_contain_business')
        builtin = is_non_content(text)
        inventory.append(dict(unit, raw_unit=number, builtin_excluded=builtin,
                              scaffold_candidate=bool(hints) and not builtin, candidate_reasons=hints))
    decisions, review_scope = _profile_decisions(profile, inventory, initial_digest)
    selected = []
    for row in inventory:
        decision = decisions.get(row['raw_unit'])
        excluded = row['builtin_excluded'] or bool(decision and decision['decision'] == 'exclude')
        row.update(included=not excluded,
                   excluded_by='built_in' if row['builtin_excluded'] else 'profile' if excluded else None,
                   reason='纯排版或纯留痕标注' if row['builtin_excluded'] else decision['reason'] if decision else '默认保留；未按语义自动删除',
                   profile_decision=decision['decision'] if decision else None)
        if not excluded:
            row['unit_id'] = 'U%03d' % (len(selected) + 1)
            selected.append(row['text'])
        else:
            row['unit_id'] = None
        if decision and decision.get('preserved_in_raw_units'):
            row['preserved_in_raw_units'] = decision['preserved_in_raw_units']
        if decision and decision.get('business_rule_disposition'):
            row['business_rule_disposition'] = decision['business_rule_disposition']
    candidates = [row['raw_unit'] for row in inventory if row['scaffold_candidate']]
    reviewed = sorted(decisions)
    unreviewed = sorted(set(candidates) - set(reviewed))
    full_review = profile is not None and review_scope == 'all_content_units'
    review = {'status': 'requires_review' if unreviewed else 'reviewed_candidates' if candidates else 'no_candidates_detected',
              'candidate_raw_units': candidates, 'reviewed_raw_units': reviewed, 'unreviewed_raw_units': unreviewed,
              'profile_applied': profile is not None, 'review_scope': review_scope,
              'business_denominator_reviewed': full_review,
              'denominator_kind': 'reviewed_content_units' if full_review else 'raw_content_units',
              'limits': 'profile声明覆盖及引用一致性，不证明业务语义；候选提示不自动排除混合业务/来源行或阻塞项'}
    return selected, inventory, review


def comparison_context(initial_role=None, final_role=None, layer='unknown', review=None):
    if layer not in ('same', 'cross', 'unknown'):
        _die('comparison-layer应为same、cross或unknown')
    for label in (initial_role, final_role):
        if label is not None and (not isinstance(label, str) or not label.strip()):
            _die('版本角色须为非空原生名称或null')
    suspected = bool((review or {}).get('candidate_raw_units'))
    return {'initial_role': initial_role, 'final_role': final_role, 'layer_relation': layer,
            'cross_layer': True if layer == 'cross' else False if layer == 'same' else None,
            'status': 'declared' if layer != 'unknown' else 'suspected' if suspected else 'unknown',
            'limits': '层级来自显式声明；脚手架线索或体量比不能证明跨层'}


def load_profile(profile_path, initial_digest, units_path, read_set, binding=None):
    if profile_path is None:
        return None, None, None
    path = Path(profile_path).absolute()
    capture_read_set((path,), read_set)
    profile, digest = load_json(path, with_digest=True)
    if binding is not None and digest != binding.get('sha256'):
        _die('排除profile已变更，SHA256不匹配；请重跑compare和语义复核')
    if not isinstance(profile, dict) or profile.get('initial_sha256') != initial_digest:
        _die('排除profile的initial_sha256与初版原始字节不符，先重新复核单位')
    # The detailed validation happens against the exact raw inventory below.
    base = Path(units_path).absolute().parent
    try:
        relative = os.path.relpath(path, base)
    except ValueError:
        relative = str(path)
    return profile, {'schema': EXCLUSION_PROFILE_SCHEMA, 'path': relative, 'sha256': digest}, path


def measure_scale(initial_units, final_text, initial_text):
    """记录版本体量,不推算采纳率上限或自动认定跨层裁剪。

    一个终版表行可以承接多个初版单元,所以终版单元数/初版单元数不是两率上限。
    比例低于 50% 仅提示复核版本用途和压缩/删除原因,不改变采纳率分母。
    """
    final_units = [u for u in split_units(final_text) if not is_non_content(u)]
    n_init, n_final = len(initial_units), len(final_units)
    ratio = 1.0 * n_final / n_init if n_init else None
    return {
        "initial_units": n_init,
        "final_units": n_final,
        "initial_bytes": len(initial_text.encode("utf-8")),
        "final_bytes": len(final_text.encode("utf-8")),
        "unit_count_ratio": ratio,
        "large_contraction": bool(ratio is not None and ratio < 0.5),
    }


def comparison_records(units, final_text):
    final_norm = normalize(final_text)
    final_lines_norm = [normalize(line) for line in final_text.splitlines()]
    records = []
    for i, unit in enumerate(units, 1):
        unit_norm = normalize(unit)
        location = None
        if unit_norm and len(unit_norm) < MIN_SUBSTRING_CHARS:
            # 短单元只认整行相等:子串匹配对 1-2 字单元等于白送(见 MIN_SUBSTRING_CHARS)
            for line_no, line_norm in enumerate(final_lines_norm, 1):
                if line_norm == unit_norm:
                    location = "终版第%d行" % line_no
                    break
        elif unit_norm and unit_norm in final_norm:
            # 定位:命中哪一行(找不到整行包含就给"全文")
            for line_no, line_norm in enumerate(final_lines_norm, 1):
                if unit_norm in line_norm:
                    location = "终版第%d行" % line_no
                    break
            location = location or "终版全文"
        records.append({
            "id": "U%03d" % i,
            "snippet": unit if len(unit) <= 66 else unit[:63] + "…",
            "verbatim": location is not None,
            "final_location": location,
        })
    return records


def compare(initial_path, final_path, out_dir, exclusion_profile=None, initial_role=None,
            final_role=None, comparison_layer='unknown'):
    read_set = capture_read_set((initial_path, final_path, exclusion_profile))
    initial_raw, initial = read_source(initial_path, role="初版文件")
    final_raw, final_text = read_source(final_path, role="终版文件")
    out_path = os.path.join(out_dir, "adoption-units.json")
    initial_digest = hashlib.sha256(initial_raw).hexdigest()
    profile, profile_binding, profile_path = load_profile(exclusion_profile, initial_digest, out_path, read_set)
    units, inventory, review = select_units(initial, initial_digest, profile)
    if not units:
        _die("初版切出 0 个内容单元: %s —— 没有分母,不许除零,先核文件内容" % initial_path)
    scale = measure_scale(units, final_text, initial)
    records = comparison_records(units, final_text)
    data = {"schema": UNITS_SCHEMA, "rule_version": RULE_VERSION,
            "initial": os.fspath(initial_path), "final": os.fspath(final_path),
            "source_binding": source_binding(initial_path, final_path, initial_raw, final_raw, out_path),
            "unit_count": len(records), "excluded_non_content_count": len(inventory) - len(units),
            "excluded_builtin_count": sum(row['builtin_excluded'] for row in inventory),
            "excluded_profile_count": sum(row['excluded_by'] == 'profile' for row in inventory),
            "raw_unit_count": len(inventory), "raw_unit_inventory": inventory,
            "denominator_review": review, "profile_binding": profile_binding,
            "comparison_context": comparison_context(initial_role, final_role, comparison_layer, review),
            "comparison_scale": scale, "units": records}
    try:
        write_outputs([(Path(out_path), json.dumps(data, ensure_ascii=False, indent=2) + "\n")],
                      inputs=[initial_path, final_path] + ([profile_path] if profile_path else []), expected_inputs=read_set)
    except (OSError, ValueError) as exc:
        _die("输出目录写不进去(%s): %s —— 核对 --out-dir 路径和权限" % (out_dir, exc))
    verbatim_count = sum(1 for r in records if r["verbatim"])
    print("✅ 对比完成: 初版切 %d 个内容单元,逐字保留 %d 个 (%.1f%%) → %s"
          % (len(records), verbatim_count,
             100.0 * verbatim_count / len(records), out_path))
    if scale["large_contraction"]:
        print("⚠️ 终版/初版单元体量比 %.1f%%:终版 %d 个内容单元 vs 初版 %d 个"
              "(%d 字节 vs %d 字节)。"
              % (100 * scale["unit_count_ratio"], scale["final_units"],
                 scale["initial_units"], scale["final_bytes"], scale["initial_bytes"]))
        print("   体量比不是采纳率上限:一个终版单元可以合并保留多个初版单元。")
        print("   复核版本用途与内容映射,区分合并压缩、设计性裁剪、错误删除和返工;"
              "不能仅凭体量或低率认定任何一种。分母保持不变。")
    print("   下一步:模型层对每个 verbatim=false 的单元写 adoption-judgements.json"
          "(id/semantic/note),顶层 units_sha256 绑定当前账本,再跑 --aggregate")
    print("   units_sha256: " + hashlib.sha256(Path(out_path).read_bytes()).hexdigest())
    if review['status'] == 'requires_review':
        print('   分母待复核：%d个脚手架候选尚无keep/exclude决定；当前只计算原始内容单位留存，不是业务采纳率真值。'
              % len(review['unreviewed_raw_units']))
    return out_path


def _validate_units(units_data, path):
    """aggregate 输入闸:adoption-units.json 是本脚本对比模式的产物,但可能被手改/异版工具产出。
    坏则 exit 2 说人话,不让 KeyError/AttributeError 裸 traceback(红队 2026-10-22 坐实 7 变体全崩)。"""
    if not isinstance(units_data, dict):
        _die("adoption-units.json 顶层必须是对象,收到 %s —— 先跑对比模式或核对手改内容"
             % type(units_data).__name__)
    units = units_data.get("units")
    if not isinstance(units, list) or not units:
        _die("adoption-units.json 缺 units 列表(先跑对比模式)")
    for i, u in enumerate(units):
        where = "units[%d]" % i
        if not isinstance(u, dict):
            _die("adoption-units.json %s 必须是对象,收到 %s" % (where, type(u).__name__))
        uid = u.get("id")
        if not isinstance(uid, str) or not uid.strip():
            _die("adoption-units.json %s 缺 id(非空字符串)" % where)
        if not isinstance(u.get("verbatim"), bool):
            _die("adoption-units.json %s(%s) 的 verbatim 必须是布尔(true/false)"
                 % (where, uid))
        snip = u.get("snippet")
        if not isinstance(snip, str) or not snip.strip():
            _die("adoption-units.json %s(%s) 缺 snippet(非空字符串)" % (where, uid))
    seen = set()
    for u in units:
        if u["id"] in seen:
            _die("adoption-units.json 里 id 重复: %s" % u["id"])
        seen.add(u["id"])
    return units


def _validate_judgements(judge_data, path):
    """judgements 顶层闸:模型层手写文件,顶层/条目类型都可能写错。
    裸列表此前已拦,这里补齐其余变体(null/数字/字符串/条目非对象/id 非字符串)。"""
    if not isinstance(judge_data, dict):
        got = "裸列表" if isinstance(judge_data, list) else type(judge_data).__name__
        _die("judgements 文件顶层必须是对象 {\"judgements\": [...]},收到 %s" % got)
    judgements = judge_data.get("judgements")
    if not isinstance(judgements, list):
        _die("judgements 必须是列表")
    return judgements


def aggregate(units_path, judgements_path, out_json=None, out_md=None, write=True):
    """Recompute from bound evidence; write=False is a read-only facts API."""
    if type(write) is not bool:
        _die('aggregate.write必须是布尔值，不能按字符串猜是否允许写入')
    read_set = capture_read_set((units_path, judgements_path))
    units_data, units_digest = load_json(units_path, with_digest=True)
    units = _validate_units(units_data, units_path)
    judge_data, judgements_digest = load_json(judgements_path, with_digest=True)
    judgements = _validate_judgements(judge_data, judgements_path)
    if units_data.get("schema") != UNITS_SCHEMA:
        _die("adoption-units.json 是旧口径(排版/纯标注单元曾计入分母),请用 --initial/--final 重跑对比,再复核语义判定")
    # 自洽校验:unit_count 是头部声明,units 是实际明细。两者不等说明文件被手改过
    # 或被别的工具拼过——分母从头部读、分子从明细数的报告会凭空出一个率(红队坐实:
    # 头写 308、实际 2 条,就能伪造出 50% 的"v2 正品账")。
    declared = units_data.get("unit_count")
    if not isinstance(declared, int) or isinstance(declared, bool) or declared < 1:
        _die("adoption-units.json 的 unit_count 必须是正整数,请重跑对比模式")
    if declared != len(units):
        _die("adoption-units.json 自相矛盾:头部 unit_count=%d,实际 units 只有 %d 条 —— "
             "文件被手改或拼接过,重跑 --initial/--final 对比,别拿它算率"
             % (declared, len(units)))
    got_rule = units_data.get("rule_version")
    if got_rule != RULE_VERSION:
        sys.stderr.write(
            "⚠️ 口径指纹不是当前版本(文件 %r,当前 %r):这份账的切法/排除规则和现在不一样,"
            "算出的两率**不能**和当前口径的数字横向比。要横向比就重跑对比+复核语义。\n"
            % (got_rule or "未记录", RULE_VERSION))
    by_id = {}
    for j in judgements:
        if not isinstance(j, dict):
            _die("judgements 里条目必须是对象,收到 %s" % type(j).__name__)
        if not isinstance(j.get("id"), str) or not j["id"].strip():
            _die("judgements 里有缺 id 的条目(id 必须是非空字符串)")
        if j["id"] in by_id:
            _die("judgements 里 id 重复: %s" % j["id"])
        if j.get("semantic") not in VALID_SEMANTIC:
            _die("judgements %s semantic 非法: %r (合法: kept|changed|dropped)"
                 % (j["id"], j.get("semantic")))
        note = j.get("note")
        if not isinstance(note, str) or not note.strip():
            _die("judgements %s 缺 note(终版对应位置一句,必须是字符串)" % j["id"])
        if j["semantic"] == "changed":
            difference = j.get("difference")
            if not isinstance(difference, str) or not difference.strip():
                _die("judgements %s 判 changed 必须补 difference: 初版到终版哪条实质含义变了;仅压缩/合并/换说法应判 kept,不要直接排除采纳" % j["id"])
        by_id[j["id"]] = j
    # 防静默吞:judgements 里出现 units 没有的 id(打错字/过期账)要点名,别静默忽略
    unit_ids = {u["id"] for u in units}
    unknown = sorted(set(by_id) - unit_ids)
    if unknown:
        _die("judgements 里有 units 里不存在的 id(%d 个): %s —— 核对 adoption-units.json"
             % (len(unknown), ", ".join(unknown[:10])))
    for u in units:
        if u['verbatim'] and u['id'] in by_id and by_id[u['id']]['semantic'] != 'kept':
            _die("%s 逐字保留与语义判定冲突——复核初终版与逐字匹配,不能静默忽略判定" % u['id'])
    # 语义判定只对非逐字单元是必需的;逐字单元给了也接受(不冲突即可)
    missing = [u["id"] for u in units
               if not u["verbatim"] and u["id"] not in by_id]
    if missing:
        _die("非逐字单元缺语义判定(%d 个): %s —— 每个都要写 kept/changed/dropped"
             % (len(missing), ", ".join(missing[:10])))
    source_paths, source_texts = verify_sources(units_data, units_path, read_set)
    profile_path = None
    inventory = None
    profile_binding = None
    review = {'status': 'legacy_not_reinterpreted', 'business_denominator_reviewed': False,
              'denominator_kind': 'raw_content_units', 'profile_applied': False,
              'limits': '旧口径只按其原单位账计算；不以当前排除规则重解释，需业务分母时重跑compare'}
    context = comparison_context()
    # 当前切分口径可复算机器部分,避免仅手改verbatim或分母仍顶着原来源摘要。
    if got_rule == RULE_VERSION:
        initial_text, final_text = source_texts
        initial_digest = units_data['source_binding']['initial']['sha256']
        bound_profile = units_data.get('profile_binding')
        profile = None
        if bound_profile is not None:
            if (not isinstance(bound_profile, dict) or bound_profile.get('schema') != EXCLUSION_PROFILE_SCHEMA
                    or not isinstance(bound_profile.get('path'), str) or not bound_profile['path'].strip()
                    or not isinstance(bound_profile.get('sha256'), str)
                    or not re.fullmatch(r'[0-9a-f]{64}', bound_profile['sha256'])):
                _die('adoption-units.json profile_binding无效，不能猜排除口径')
            profile_file = Path(bound_profile['path'])
            if not profile_file.is_absolute():
                profile_file = Path(units_path).absolute().parent / profile_file
            profile, profile_binding, profile_path = load_profile(profile_file, initial_digest, units_path,
                                                                 read_set, binding=bound_profile)
        selected, inventory, review = select_units(initial_text, initial_digest, profile)
        expected = comparison_records(selected, final_text)
        signature = lambda records: [(u["id"], u["snippet"], u["verbatim"], u.get("final_location"))
                                     for u in records]
        if signature(units) != signature(expected):
            _die("adoption-units.json 单元/逐字判定与当前初终稿不一致,请重跑对比;不能手改分母或verbatim")
        for key, recomputed in (('raw_unit_inventory', inventory), ('denominator_review', review)):
            if key in units_data and units_data[key] != recomputed:
                _die('adoption-units.json %s与当前来源/profile不符，不能手改审核结论' % key)
        computed_counts = {'raw_unit_count': len(inventory),
                           'excluded_non_content_count': len(inventory) - len(selected),
                           'excluded_builtin_count': sum(row['builtin_excluded'] for row in inventory),
                           'excluded_profile_count': sum(row['excluded_by'] == 'profile' for row in inventory)}
        for key, value in computed_counts.items():
            if key in units_data and (type(units_data[key]) is not int or units_data[key] != value):
                _die('adoption-units.json %s与实际原始/纳入单位数不符' % key)
        raw_context = units_data.get('comparison_context')
        if raw_context is not None:
            if not isinstance(raw_context, dict):
                _die('comparison_context必须为对象')
            context = comparison_context(raw_context.get('initial_role'), raw_context.get('final_role'),
                                         raw_context.get('layer_relation', 'unknown'), review)
            if raw_context != context:
                _die('comparison_context自相矛盾，跨层只能据显式声明而非阈值猜测')
        else:
            context = comparison_context(review=review)
    elif units_data.get('profile_binding') is not None:
        _die('旧rule_version不能按新版排除profile重解释；先重跑compare')
    # 同一组U001等ID可能在重跑后指向别的规则,语义判定必须绑定当前账本字节。
    judge_digest = judge_data.get("units_sha256")
    if judgements and judge_digest != units_digest:
        _die("adoption-judgements.json 缺少或不匹配 units_sha256,不能复用其他版本判定;"
             "请复核当前账本并绑定 SHA256: " + units_digest)
    total = len(units)
    verbatim = sum(1 for u in units if u["verbatim"])
    semantic_kept = 0
    rows = []
    for u in units:
        j = by_id.get(u["id"])
        if u["verbatim"]:
            status = "逐字保留"
        elif j is None:
            _die("非逐字单元缺判定: %s" % u["id"])  # 上面已拦,兜底
        elif j["semantic"] == "kept":
            status = "语义保留"
            semantic_kept += 1
        elif j["semantic"] == "changed":
            status = "改写"
        else:
            status = "删掉"
        rows.append({
            "id": u["id"], "snippet": u["snippet"], "status": status,
            "final_location": u.get("final_location"),
            "note": (j or {}).get("note", ""),
            "difference": (j or {}).get("difference", ""),
        })
    text_rate = 1.0 * verbatim / total
    semantic_rate = 1.0 * (verbatim + semantic_kept) / total
    summary = {
        "schema": "prd-process-analyzer/adoption-summary/v2",
        "rule_version": units_data.get("rule_version", "未记录(旧产物)"),
        "source_verification": "sha256_verified",
        "source_binding": units_data["source_binding"],
        "units_sha256": units_digest,
        "judgements_sha256": judgements_digest,
        "excluded_non_content_count": len(inventory) - total if inventory is not None else units_data.get("excluded_non_content_count", 0),
        "excluded_builtin_count": sum(row['builtin_excluded'] for row in inventory) if inventory is not None else None,
        "excluded_profile_count": sum(row['excluded_by'] == 'profile' for row in inventory) if inventory is not None else None,
        "raw_unit_count": len(inventory) if inventory is not None else None,
        "raw_unit_inventory": inventory, "denominator_review": review,
        "denominator_kind": review['denominator_kind'],
        "business_denominator_reviewed": review['business_denominator_reviewed'],
        "profile_binding": profile_binding, "comparison_context": context,
        "cross_layer": context['cross_layer'],
        "rate_calculation": "count_fraction_no_intermediate_rounding/v1",
        "initial": str(source_paths[0].resolve()),
        "final": str(source_paths[1].resolve()),
        "units_path": str(Path(units_path).absolute()),
        # 旧试验字段 max_possible_rate 不再传播,避免把体量误称采纳率上限。
        "comparison_scale": (units_data.get("comparison_scale")
                             if isinstance(units_data.get("comparison_scale"), dict)
                             and "unit_count_ratio" in units_data["comparison_scale"] else None),
        "文本采纳率": text_rate,
        "语义采纳率": semantic_rate,
        "总单元": total,
        "逐字保留": verbatim,
        "语义保留": semantic_kept,
        "改写": sum(1 for r in rows if r["status"] == "改写"),
        "删掉": sum(1 for r in rows if r["status"] == "删掉"),
        "units": rows,
    }
    if not write:
        try:
            assert_unchanged(read_set)
        except (OSError, ValueError) as exc:
            _die('只读复算期间输入发生变化: %s' % exc)
        return summary
    in_dir = os.path.dirname(os.path.abspath(units_path))
    out_json = out_json or os.path.join(in_dir, "adoption-summary.json")
    out_md = out_md or os.path.join(in_dir, "adoption-summary.md")
    try:
        write_outputs([(Path(out_json), json.dumps(summary, ensure_ascii=False, indent=2) + "\n"),
                       (Path(out_md), render_md(summary))],
                      inputs=[units_path, judgements_path] + source_paths + ([profile_path] if profile_path else []), expected_inputs=read_set)
    except (OSError, ValueError) as exc:
        _die("结果写不进去(%s / %s): %s —— 核对输出路径和权限" % (out_json, out_md, exc))
    print("✅ 采纳率汇总: 文本采纳率 %.1f%% (%d/%d) · 语义采纳率 %.1f%% (%d/%d) → %s"
          % (100 * text_rate, verbatim, total,
             100 * semantic_rate, verbatim + semantic_kept, total, out_md))
    return summary


def _clip(text, limit=50):
    """呈现层截断:按**字节**压到 limit 以内。

    模板铁律(≤200 字节/行)按字节算,1 汉字 3 字节;按字符截会让"位置 50 字 + 说明 50 字"
    的行冲到 323 字节(红队 2026-10-23 实测),表在 md 里直接碎。
    """
    text = str(text)
    if len(text.encode("utf-8")) <= limit:
        return text
    out, used = [], 0
    for ch in text:
        b = len(ch.encode("utf-8"))
        if used + b > limit - 3:       # 3 字节留给省略号
            break
        out.append(ch)
        used += b
    return "".join(out) + "…"


def _cell(text, limit=50):
    """表格单元格:先按字节截断再转义竖线——模型写的 note 常引用底稿表行,裸 | 会把表碎掉。"""
    return _clip(text, limit).replace("|", "\\|")


def render_md(s):
    L = ["# 初版内容采纳率", ""]
    L.append("| 你关心的问题 | 数字 | 怎么读 |")
    L.append("|---|---:|---|")
    # Derive display directly from counts. A rounded intermediate rate (e.g.
    # round(5/73,4)) must not turn the correct one-decimal 6.8%% into 6.9%%.
    text_rate = s['逐字保留'] / s['总单元']
    semantic_rate = (s['逐字保留'] + s['语义保留']) / s['总单元']
    L.append("| 文本采纳率 | **%.1f%%** | 初版逐字存留/纳入内容单元 %d;已排除%d条,见原始单位清单 |"
             % (100 * text_rate, s["总单元"],
                s.get("excluded_non_content_count", 0)))
    L.append("| 语义采纳率 | **%.1f%%** | 同一分母;逐字+换说法但原义仍在;"
             "实质改变不计入 |" % (100 * semantic_rate))
    L.append("")
    review = s.get('denominator_review') or {}
    context = s.get('comparison_context') or {}
    if review.get('business_denominator_reviewed'):
        L.append('> 分母有逐内容单位的keep/exclude复核声明；脚本仅核覆盖、原文及版本，业务语义仍须复核。')
    else:
        L.append('> 当前是原始内容单位留存率，业务分母未完成逐项复核；不能当作业务采纳率真值或业务质量分。')
    if review.get('status') == 'requires_review':
        unreviewed = review.get('unreviewed_raw_units', [])
        L.append('> 发现%s个未复核脚手架候选，示例编号%s；完整清单见JSON。' % (len(unreviewed), unreviewed[:12]))
    if context.get('cross_layer') is True:
        L.append('> 已声明跨层比较（%s → %s）：仅供初稿内容留存参考，不代表返工或质量高低。' %
                 (_clip(context.get('initial_role') or '初版', 40), _clip(context.get('final_role') or '终版', 40)))
    elif context.get('status') == 'suspected':
        L.append('> 脚手架线索提示可能存在版本用途差异，尚未确认跨层；体量比不决定层级。')
    if s.get('excluded_profile_count'):
        L.append('> 排除明细：内建纯排版/标注%s项，项目profile明确复核排除%s项；原文、源行和理由见raw_unit_inventory。' %
                 (s.get('excluded_builtin_count'), s['excluded_profile_count']))
    L.append('')
    L.append("总单元 %d = 逐字保留 %d + 语义保留 %d + 实质改变 %d + 删掉 %d"
             % (s["总单元"], s["逐字保留"], s["语义保留"], s["改写"], s["删掉"]))
    L.append("")
    scale = s.get("comparison_scale")
    if isinstance(scale, dict) and scale.get("unit_count_ratio") is not None:
        L.append("终版/初版单元体量比 **%.1f%%**:终版 %d 单元 / 初版 %d 单元。"
                 % (100 * scale["final_units"] / scale["initial_units"], scale["final_units"], scale["initial_units"]))
        L.append("文件体量:终版 %d 字节 / 初版 %d 字节。"
                 % (scale["final_bytes"], scale["initial_bytes"]))
        L.append("> 体量比不是采纳率上限:一个终版单元可承接多个初版单元;体量也不能判断版本是否同层。")
        if scale.get("large_contraction"):
            L.append("> 体量明显收缩:请复核版本用途,逐条区分合并压缩、设计性裁剪、错误删除与返工。")
        L.append("")
    if s.get("source_verification") == "sha256_verified":
        L.append("> 初终稿字节摘要已核验;语义结论仍需人工/模型复核。")
    else:
        L.append("> 来源摘要未核验:此呈现不能证明当前初终稿采纳率。")
    L.append("> 两率怎么比:文本率是机器逐字比对,语义率含模型逐单元判定(复核可改,不是实测读数)。")
    L.append("> 分母口径 %s——只能和同口径的数字横向比;口径一换,同一对文件的率也会变。"
             % s.get("rule_version", "未记录(旧产物)"))
    L.append("")
    L.append("| 单元 | 状态 | 终版位置 | 一句话 |")
    L.append("|---|---|---|---|")
    for r in s["units"]:
        loc = _cell(r.get("final_location") or "-", 40)
        detail = (r.get("note") or "-") if r["status"] != "逐字保留" else "逐字保留"
        if r.get("difference"):
            detail = "实质变化: " + r["difference"] + "; " + detail
        L.append("| %s | %s | %s | %s |" % (r["id"], r["status"], loc, _cell(detail, 110)))
    L.append("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="初版→终版采纳率(两率+逐单元账,坏则 exit 2)")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--initial", help="对比模式:初版文件路径")
    mode.add_argument("--aggregate", nargs=2, metavar=("UNITS", "JUDGEMENTS"),
                      help="汇总模式:adoption-units.json adoption-judgements.json")
    ap.add_argument("--final", help="对比模式:终版文件路径")
    ap.add_argument("--out-dir", help="对比模式:adoption-units.json 输出目录")
    ap.add_argument('--exclusion-profile', help='显式逐单位排除/保留profile，绑定初版SHA及完整原文；不按脚手架关键词自动删除')
    ap.add_argument('--initial-role', help='初版在目标项目中的原生角色名称')
    ap.add_argument('--final-role', help='终版在目标项目中的原生角色名称')
    ap.add_argument('--comparison-layer', choices=['same', 'cross', 'unknown'], default='unknown',
                    help='显式声明比较层级；默认unknown，不据体量或标记自动推断')
    ap.add_argument("--out-json", help="汇总模式:结果 JSON 路径(默认 units 同目录)")
    ap.add_argument("--out-md", help="汇总模式:人读 md(默认 units 同目录)")
    args = ap.parse_args(argv)

    try:
        if args.initial:
            if not args.final or not args.out_dir:
                _die("对比模式需要 --initial + --final + --out-dir 三个参数")
            compare(args.initial, args.final, args.out_dir, exclusion_profile=args.exclusion_profile,
                    initial_role=args.initial_role, final_role=args.final_role, comparison_layer=args.comparison_layer)
        else:
            if args.exclusion_profile or args.initial_role or args.final_role or args.comparison_layer != 'unknown':
                _die('排除profile和比较层级在compare时固定；aggregate不能临时换分母/口径')
            aggregate(args.aggregate[0], args.aggregate[1],
                      out_json=args.out_json, out_md=args.out_md)
    except AdoptionError as e:
        sys.stderr.write("❌ 采纳率失败: %s\n" % e)
        return 2
    return 0


if __name__ == "__main__":
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
