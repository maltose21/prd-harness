"""Semantic review contract. Input and draft are cross-checked in both directions."""

from datetime import datetime
from decimal import Decimal
import re

from prd_intake import original_excerpt


def sections(text):
    lines = text.splitlines()
    starts = [0] + [i for i, line in enumerate(lines) if i and re.match(r"^#{1,3}\s+\S", line)]
    parts = {}
    for start, end in zip(starts, starts[1:] + [len(lines)]):
        body = "\n".join(lines[start:end])
        if any(line.strip() and not re.match(r"^#{1,6}\s", line) for line in lines[start:end]):
            parts[f"S{len(parts) + 1}"] = (start + 1, end, body)
    return parts


def substantive(quote):
    return any(
        line.strip()
        and not line.lstrip().startswith(("#", "```", "~~~"))
        and re.search(r"[^\W_]", line)
        for line in quote.splitlines()
    )


TABLE_SEPARATOR = re.compile(r"\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)+\|?")


def compress_tables(text):
    """Drop markdown table separator rows (and the header above each), so a reviewer
    quoting table cells verbatim can be located in the draft even when it flattens the
    table by omitting the `|---|---|` separator (and the now-redundant header)."""
    lines = text.splitlines()
    kept = []
    for line in lines:
        if TABLE_SEPARATOR.fullmatch(line.strip()):
            if kept and "|" in kept[-1]:
                kept.pop()
            continue
        kept.append(line)
    return "\n".join(kept)


def quote_hits(text, quote):
    """Whether `quote` appears in `text`, literally or after normalizing indentation and
    markdown table separators. Cell/code text must still match line-for-line in order, so
    the check cannot be satisfied by unrelated prose; only surface whitespace (leading
    indentation, runs of blanks) and the `|---|---|`/header rows of a flattened table are
    forgiven."""
    if quote in text:
        return True
    wanted = [n for n in (_normalize(line) for line in quote.splitlines()) if n]
    if len(wanted) < 2:
        return False
    body = [n for n in (_normalize(line) for line in compress_tables(text).splitlines()) if n]
    for start in range(len(body) - len(wanted) + 1):
        if body[start : start + len(wanted)] == wanted:
            return True
    return False


def _normalize(line):
    # A line that is nothing but comment/table decoration (`*/`, `/*`, `---`) is surface
    # noise, not content. Strip block-comment `*` ornaments and all whitespace from the rest.
    text = line.strip()
    if re.fullmatch(r"[*/\s]*", text):
        return ""
    return re.sub(r"\s+", "", text.lstrip("*"))


# A search receipt shows where the agent looked. Only the selected body text can support a rule.
def business_excerpt(lines, start, end, markdown):
    body = []
    for index in range(start - 1, end):
        line = lines[index].strip()
        if not substantive(line):
            continue
        if markdown:
            after = lines[index + 1].strip() if index + 1 < len(lines) else ""
            if "|" in line and re.fullmatch(r"\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)+\|?", after):
                continue
            if re.fullmatch(r"[-*]?\s*(?:\[[^]]+\]\([^)]+\)\s*[|，、 ]*)+", line):
                continue
        body.append(lines[index])
    return "\n".join(body)


# Identify specific promises for individual review. Other business claims stay in the section audit.
QUANTITY = re.compile(
    r"(?<![\d.])(?:\d+(?:\.\d+)?|[零〇一二两三四五六七八九十百千万]+)\s*(?:个工作日|工作日|自然日|分钟|小时|个月|天|日内|秒|元|万元|分钱|积分|京豆|%|％|次机会|笔)"
)
IMPACT = re.compile(
    r"退款|退回|退分|扣减|扣豆|资格|权益|失效|过期|赔付|补偿|金额|额度|到账|账务|权限|有效期|有效天数|明细|生产版本|上线版本|目标版本|验收|拒绝|冻结|资金|排序顺序"
)
DECISIVE = re.compile(r"一律拒绝|自动(?:扣款|扣减|退款|作废|冻结)|禁止退款|不得退款|无权领取|永久失效")
PENDING = re.compile(
    r"待(?:产品|业务|研发|技术|财务|负责人)?(?:确认|核实|核对|决定|明确|定)|尚未(?:确认|明确|决定|确定)|(?:版本|口径|规则|顺序)(?:不明|未知|冲突)|以(?:研发|产品|业务)(?:核实|确认)为准|有待(?:核实|确认)|尚缺.{0,16}(?:版本|口径|顺序|依据)|缺少.{0,12}(?:部署|线上)版本|由.{0,8}研发.{0,30}核准"
)


ORDER = re.compile(r"升序|降序|从小到大|从大到小")
PRESENTATION = re.compile(r"页面|列表展示|显示顺序|展示顺序|展示排序|呈现|供查看")
EXAMPLE = re.compile(r"示例|例如|举例|用例|样例|测试数据|假设")
RULE = re.compile(r"一律|拒绝|禁止|不得|仅限|最多|至少|超过|不足|上限|下限|超时|有效期|自动|必须|资格")


# Only explicit uncertainties about a business outcome need a blocking decision.
UNCERTAIN = re.compile(
    r"[?？]|待.{0,5}(?:核实|确认|决定|明确)|待定|尚未确定|由谁|谁来|是否|能否|多少|如何|何时|哪方|哪一方|哪个|尚不明确"
)
TENTATIVE = re.compile(
    r"举例|尚未决定|还没定|不确定|再确认|未确定|未知|尚不清楚|建议|拟定|暂定|暂按|可能|假设|例如|示例|尚无定论|暂未确定|待定"
)
SUBJECTS = (r"退款|退回款项|退费", r"退分|退还积分", r"扣豆|扣减京豆", r"充值", r"提现", r"转赠")
CONDITIONS = (r"超时|逾时", r"失败|未成功", r"已成功|成功后", r"取消|撤销")
ROLES = r"商家|商户|平台(?:方)?|用户|客户|消费者|发卡方|银行|支付机构|渠道方|运营方|出资方"
FACETS = {
    "承担方": (
        r"承担|兜底|赔付方|责任归属|归责|垫付",
        rf"(?:由)?(?:{ROLES}).{{0,8}}(?:承担|负担|负责赔付|兜底|垫付)|(?:承担方|赔付方|归责方)(?:为|是|：)(?:{ROLES})",
    ),
    "额度": (
        r"金额|上限|下限|额度|限额|门槛",
        r"(?:\d|[一二两三四五六七八九十百千])\s*(?:元|笔|积分|京豆)|不限额|无上限",
    ),
    "资格": (
        r"资格|有权|可领取|可申请|谁能|谁可",
        r"(?:可|允许|限|禁止|仅|无权|有权|不予|不支持).{0,12}(?:领取|使用|享受|申请|参与|会员|用户)|具备资格",
    ),
    "状态": (
        r"资产状态|余额状态|冻结状态|如何.{0,4}(?:冻结|解冻)|是否.{0,4}(?:冻结|解冻)",
        r"冻结|解冻|入账|退回|释放|作废|失效|保留原状态",
    ),
    "时限": (
        r"时限|期限|有效期|多久|何时|多少天",
        r"(?:\d|[一二两三四五六七八九十百千]).{0,4}(?:秒|分钟|小时|天|日|月)|立即|实时|长期有效",
    ),
}
SENTENCES = re.compile(r"[^。；;\n！？?？]+[?？]?")
NEGATIVE_OWNER = re.compile(r"(?:不|无需|免于|不再)(?:负责)?(?:承担|负担|赔付|垫付|兜底)")


def topic_fits(question, text):
    return all(
        not re.search(group, question) or re.search(group, text) for group in SUBJECTS + CONDITIONS
    )


def material_questions(requirements, original):
    result = []
    for rid, requirement in requirements.items():
        # When one requirement is being paraphrased, keep uncertainties in the supplied original.
        inputs = [requirement]
        if len(requirements) == 1:
            inputs.append(original)
        else:
            inputs.extend(re.findall(rf"^\s*(?:[-*]\s*)?{re.escape(rid)}[：:]\s*(.+)$", original, re.M))
        for text in inputs:
            for line in re.split(r"[\n。；;]+", text):
                if not (
                    UNCERTAIN.search(line)
                    or PENDING.search(line)
                    or re.match(r"\s*(?:请|需)?(?:明确|核实|查明|确认)", line)
                ):
                    continue
                for facet, (topic, _) in FACETS.items():
                    if re.search(topic, line):
                        item = dict(rid=rid, text=line.strip(), facet=facet)
                        if item not in result:
                            result.append(item)
    return result


def answers_issue(issue, excerpt, *, reply=False):
    for sentence in SENTENCES.findall(excerpt):
        if (
            not sentence.strip()
            or UNCERTAIN.search(sentence)
            or PENDING.search(sentence)
            or TENTATIVE.search(sentence)
        ):
            continue
        if not reply and not topic_fits(issue["text"], sentence):
            continue
        facet = issue["facet"]
        if facet == "承担方":
            ambiguous = re.search(rf"(?:{ROLES}).{{0,3}}(?:或|还是).{{0,3}}(?:{ROLES})", sentence)
            if (
                not ambiguous
                and not NEGATIVE_OWNER.search(sentence)
                and owner(sentence, direct_reply=reply)
            ):
                return True
            continue
        if (
            facet == "资格"
            and reply
            and re.fullmatch(r"(?:可以|不可以|允许|不允许|有资格|没有资格|不能)", sentence.strip())
        ):
            return True
        if re.search(FACETS[facet][1], sentence):
            if reply or facet == "承担方" or re.search(FACETS[facet][0], sentence):
                return True
    return False


def relevant_question(issue, event):
    return (
        event["kind"] == "ask"
        and event.get("blocking")
        and event["rid"] == issue["rid"]
        and topic_fits(issue["text"], event["quote"])
        and re.search(FACETS[issue["facet"]][0], event["quote"])
    )


def check_material_questions(issues, events):
    for issue in issues:
        rows = [e for e in events if e["rid"] == issue["rid"]]
        if any(relevant_question(issue, e) for e in rows):
            continue
        excerpts = [
            e.get("fact_excerpt", e["quote"]) for e in rows if e.get("use") in ("business", "code")
        ]
        excerpts += [e["input_quote"] for e in rows if e["kind"] == "search" and e.get("input_quote")]
        answers = [
            part
            for excerpt in excerpts
            for part in SENTENCES.findall(excerpt)
            if answers_issue(issue, part)
        ]
        if issue["facet"] == "承担方" and len({frozenset(owner(a)) for a in answers}) > 1:
            raise ValueError(
                f"{issue['rid']} 适用来源给出了不同承担方，请核准目标口径或实际提问并登记阻塞决定"
            )
        if answers:
            continue
        raise ValueError(
            f"{issue['rid']} 缺少能回答「{issue['text']}」的{issue['facet']}依据，请精读对应规则或实际提问并登记为阻塞问题"
        )


def review_material_answers(row, issues, events):
    for issue in issues:
        if issue["rid"] != row["id"]:
            continue
        decided = {
            q["answer"]
            for q in blocking_questions(events)
            if q["answer"]
            and not q["pending"]
            and relevant_question(issue, events[int(q["ask"][1:]) - 1])
        }
        for anchor in row["basis"]:
            if decided and anchor["id"] not in decided:
                continue
            e = events[int(anchor["id"][1:]) - 1]
            quote = anchor["quote"]
            if (
                e.get("use") in ("business", "code")
                and quote_hits(e.get("fact_excerpt", e["quote"]), quote)
                and answers_issue(issue, quote)
            ):
                break
            if (
                e["kind"] == "search"
                and row.get("origin") == "explicit_request"
                and answers_issue(issue, row.get("input_quote", ""))
            ):
                break
            if (
                e["kind"] == "answer"
                and e.get("resolution") == "decided"
                and any(relevant_question(issue, q) and q["ref"] == e["question"] for q in events)
                and answers_issue(issue, quote, reply=True)
            ):
                break
        else:
            raise EvidenceConflict(
                f"{row['id']} 的评审引文没有回答{issue['facet']}，请核对规则或真人决定"
            )


DIGITS = dict(zip("零〇一二两三四五六七八九", (0, 0, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9)))
MAGNITUDES = {"十": 10, "百": 100, "千": 1000, "万": 10000, "亿": 100000000}
MEASURE = re.compile(
    r"(?<![\d.])(?P<number>[-−负]?(?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|[零〇一二两三四五六七八九十百千万亿]+(?:点[零〇一二三四五六七八九]+)?))"
    r"\s*(?P<unit>个工作日|工作日|自然日|分钟|小时|个月|天|日内|秒|万元|元|分钱|积分|京豆|%|％|次机会|笔)"
)
BOUNDS = {
    "≤": r"不得超过|不能超过|不得大于|不大于|未超过|不(?:得)?高于|不超过|至多|最多|上限|最高|封顶|小于等于|≤|<=",
    "≥": r"不得低于|不能低于|不得少于|不得小于|不小于|不低于|不少于|至少|下限|最低|大于等于|≥|>=",
    "<": r"小于|低于|少于|不足|未满|<",
    ">": r"大于|高于|多于|超过|超出|>",
    "=": r"固定为|等于|恰好|正好|=",
}
BOUND = re.compile(r"(" + "|".join(f"(?:{v})" for v in BOUNDS.values()) + r")(?:为|是|至|[:：])?\s*$")
SUFFIX_BOUND = re.compile(r"^\s*(以内|以下|以上|起|封顶)")
RULE_SCOPE = {
    "对象": SUBJECTS,
    "粒度": (r"单笔|每笔|单次|每次", r"累计|累积|合计", r"每天|每日|当日|单日", r"每月|月度|单月"),
    "触发条件": CONDITIONS,
    "人群": (r"非会员|普通用户", r"(?<!非)会员"),
}
ACTOR = re.compile(
    rf"((?:{ROLES})(?:(?:和|及|与|、)(?:{ROLES}))*)\s*(?:方)?\s*(?:应|须|将|来|共同|分别|全额)?(?:承担|负担|兜底|垫付|负责赔付)"
)
ELIGIBILITY = re.compile(
    r"(?:有权|有资格|可|能|允许|禁止|不得|不支持|无权)(?:以)?(?:领取|申领|申请|参与|享受)"
)
OUTCOMES = (
    r"拒绝|不予受理|不受理|禁止退款|不得退款",
    r"允许退款|可退款|予以受理",
    r"冻结|解冻|作废|失效",
    r"自动扣款|自动扣费",
    r"自动退款|自动退回",
    r"永久失效",
)
NEGATION = re.compile(r"(?:不得|不能|不会|无需|禁止|不再|不予|不应|不允许|不)\s*$")


def canonical_amount(match):
    value, unit = match["number"].replace("−", "-").replace("负", "-"), match["unit"]
    sign = -1 if value.startswith("-") else 1
    digits = value.lstrip("-").replace(",", "")
    if not digits[0].isdigit():
        whole, _, fraction = digits.partition("点")
        if all(ch in DIGITS for ch in whole):
            digits = "".join(str(DIGITS[ch]) for ch in whole)
        else:
            # Colloquial endings such as 一百二 are ambiguous; keep their spelling.
            if re.search(r"[百千万亿][一二两三四五六七八九]$", whole):
                return value, unit
            total = section = group = digit = 0
            for ch in whole:
                if ch in DIGITS:
                    digit = DIGITS[ch]
                elif MAGNITUDES[ch] < 10000:
                    group += (digit or 1) * MAGNITUDES[ch]
                    digit = 0
                elif ch == "万":
                    section += (group + digit) * MAGNITUDES[ch]
                    group = digit = 0
                else:
                    total += (section + group + digit) * MAGNITUDES[ch]
                    section = group = digit = 0
            digits = str(total + section + group + digit)
        if fraction:
            digits += "." + "".join(str(DIGITS[ch]) for ch in fraction)
    number = sign * Decimal(digits)
    if unit == "万元":
        return number * 10000, "元"
    return number, {"％": "%", "个工作日": "工作日"}.get(unit, unit)


def comparison(before, after):
    match = BOUND.search(before.rstrip())
    if match:
        return next(key for key, expr in BOUNDS.items() if re.fullmatch(expr, match[1]))
    tail = SUFFIX_BOUND.match(after)
    if tail:
        return "≥" if tail[1] in ("以上", "起") else "≤"
    # In “上限为…”, a Markdown table or a space can separate the label from the number.
    label = re.search(r"(上限|下限)\s*[|｜]\s*$", before)
    return {"上限": "≤", "下限": "≥"}[label[1]] if label else None


def scope_values(text, groups):
    return {i for i, pattern in enumerate(groups) if re.search(pattern, text)}


def same_business_scope(claim, source):
    return all(
        scope_values(claim, groups) == scope_values(source, groups) for groups in RULE_SCOPE.values()
    )


def owner(text, *, direct_reply=False):
    parties = [p for m in ACTOR.finditer(text) for p in re.findall(ROLES, m[1])]
    parties.extend(re.findall(rf"(?:承担方|赔付方|归责方)(?:为|是|：)({ROLES})", text))
    if direct_reply:
        short = re.fullmatch(rf"\s*(?:由)?({ROLES})[。！ ]*", text)
        if short:
            parties.append(short[1])
    return {{"商户": "商家", "平台方": "平台", "消费者": "用户"}.get(p, p) for p in parties}


def outcomes(text):
    values = set()
    for i, pattern in enumerate(OUTCOMES):
        for m in re.finditer(pattern, text):
            effect = m[0] if i == 2 else i  # Freezing and releasing have opposite effects.
            values.add((effect, bool(NEGATION.search(text[: m.start()]))))
    for m in ELIGIBILITY.finditer(text):
        negative = re.match(r"禁止|不得|不支持|无权", m[0]) or NEGATION.search(text[: m.start()])
        values.add(("资格", bool(negative)))
        if re.search(r"仅限|只有|仅(?:对|允许)?[^，。；]{0,8}$", text[: m.start()]):
            values.add(("仅限", True))
    return values


def clipped_sentences(source, quote):
    # Keep the containing sentence so a clipped citation cannot remove “不得” from “不得超过”.
    at = source.find(quote)
    while at >= 0:
        end = at + len(quote)
        for part in re.finditer(r"[^。；;\n]+", source):
            if at < part.end() and end > part.start():
                yield part[0], max(0, at - part.start()), min(len(part[0]), end - part.start())
        at = source.find(quote, at + len(quote))


def quantity_context(line, match):
    # Different limits in one sentence must each match the clause that supplies their value.
    left = max(line.rfind("，", 0, match.start()), line.rfind(",", 0, match.start())) + 1
    stop = re.search("[，,]", line[match.end() :])
    right = match.end() + stop.start() if stop else len(line)
    clause = line[left:right]
    prefix = line[:left].rstrip("，, ")
    if prefix and not MEASURE.search(prefix):
        clause = prefix + "，" + clause
    bound = comparison(line[left : match.start()], line[match.end() : right])
    return bound, clause


class EvidenceConflict(ValueError):
    """The model approved a claim that the supplied evidence does not support."""


def validate_rule_meaning(key, text, source, quote, *, question="", acceptance=False):
    sentences = [
        s
        for s in clipped_sentences(source, quote)
        if not (UNCERTAIN.search(s[0]) or PENDING.search(s[0]) or TENTATIVE.search(s[0]))
    ]
    for term in MEASURE.finditer(text):
        value = canonical_amount(term)
        bound, clause = quantity_context(text, term)
        found_value = False
        for sentence, start, end in sentences:
            for cited in MEASURE.finditer(sentence):
                if (
                    not (start <= cited.start() and cited.end() <= end)
                    or canonical_amount(cited) != value
                ):
                    continue
                found_value = True
                other_bound, other_clause = quantity_context(sentence, cited)
                if question:
                    if not other_bound:
                        other_bound = comparison(question.rstrip("是多少为几元？?。 "), "")
                    other_clause = question + " " + other_clause
                # A test that repeats a previously successful request observes the one existing entry.
                retained = (
                    acceptance
                    and value == (1, "笔")
                    and other_bound == "≤"
                    and not bound
                    and re.search(r"已成功|原有|已有|首次", text)
                    and re.search(r"仍只有|仍仅有|仍为", text)
                )
                scope_ok = same_business_scope(clause, other_clause)
                if retained:
                    scope_ok = all(
                        scope_values(other_clause, g) <= scope_values(clause, g)
                        for g in RULE_SCOPE.values()
                    )
                if (
                    (bound == other_bound or retained)
                    and scope_ok
                    and outcomes(clause) == outcomes(other_clause)
                    and owner(clause) == owner(other_clause)
                ):
                    break
            else:
                continue
            break
        else:
            if not found_value:
                raise EvidenceConflict(f"{key} 规则的数值或单位缺少对应原文")
            raise EvidenceConflict(
                f"{key} 与引文的上下限、适用对象、条件或业务结果不一致，请修正正文或补充准确依据"
            )
    if not MEASURE.search(text) and (owner(text) or outcomes(text)):
        if not any(
            same_business_scope(text, question + sentence)
            and owner(text) == owner(sentence, direct_reply=bool(question))
            and outcomes(text) == outcomes(sentence)
            for sentence, _, _ in sentences
        ):
            raise EvidenceConflict(f"{key} 的适用对象、触发条件、承担方或处理结果与引文不符")


def risk_items(text, policy=2):
    items = {}
    heading = ""
    for number, line in enumerate(text.splitlines(), 1):
        if re.match(r"^#{1,6}\s", line):
            heading = line
            # A title can itself assert a rule.
        for idx, part in enumerate(re.split(r"(?<=[。；！？;!?])", line), 1):
            part = part.strip()
            if not part:
                continue
            context = heading + " " + line
            pending = bool(
                PENDING.search(part) and (IMPACT.search(context) or DECISIVE.search(context))
            )
            order = ORDER.search(part) and IMPACT.search(context) and not PRESENTATION.search(part)
            fixture = EXAMPLE.search(context) and not RULE.search(part)
            quantity = (
                (MEASURE if policy >= 2 else QUANTITY).search(part)
                and IMPACT.search(context)
                and not fixture
            )
            asset_change = re.search(
                r"(?:冻结|解冻|作废|失效).{0,5}(?:余额|账户|款项|资产|资金)|(?:余额|账户|款项|资产|资金).{0,5}(?:冻结|解冻|作废|失效)",
                part,
            )
            accountability = (
                policy >= 2
                and (owner(part) or ELIGIBILITY.search(part) or asset_change)
                and not fixture
            )
            if pending or DECISIVE.search(part) or order or quantity or accountability:
                item = dict(text=part, pending=pending)
                if policy >= 2 and re.search(r"验收|测试用例", heading):
                    item["acceptance"] = True
                items[f"L{number}.{idx}"] = item
    return items


def validate_claims(report, packet):
    if report["decision"] != "pass" or not packet.get("fact_policy"):
        return
    items = packet["risk_items"]
    checks = report.get("claims", [])
    if (
        not isinstance(checks, list)
        or any(not isinstance(x, dict) for x in checks)
        or len(checks) != len(items)
        or {x.get("id") for x in checks} != set(items)
    ):
        raise ValueError("claims 须逐条说明高影响规则的依据，不能用整段方案代替")
    sources = packet["evidence"]
    for check in checks:
        key, rid = check["id"], check.get("rid")
        item = items[key]
        if item["pending"]:
            raise ValueError(f"{key} 影响业务的疑点仍待确认，请实际提问并更新正文")
        if rid not in {r["id"] for r in report["coverage"]}:
            raise ValueError(f"{key} 缺少对应需求编号")
        for issue in packet.get("material_questions", []):
            if issue["rid"] != rid or issue["facet"] != "承担方" or not owner(item["text"]):
                continue
            for decision in packet.get("blocking_questions", []):
                if not decision["answer"] or decision.get("pending"):
                    continue
                ask = sources[int(decision["ask"][1:]) - 1]
                if relevant_question(issue, ask) and topic_fits(issue["text"], item["text"]):
                    answer = sources[int(decision["answer"][1:]) - 1]
                    parties = owner(answer["quote"], direct_reply=True)
                    if parties and parties != owner(item["text"]):
                        raise EvidenceConflict(f"{key} 正文承担方与本问题已经确认的真人决定不符")
        ref, quote = check.get("source"), check.get("source_quote")
        question = ""
        if ref == "original":
            original = packet["files"]["extract/original-input.md"]
            source = original_excerpt(original, packet.get("source_items"), rid, quote)
            if isinstance(quote, str) and quote.strip() and quote_hits(original, quote) and not source:
                raise EvidenceConflict(f"{key} 给 {rid} 引用了仅属于其他需求的原始决定")
        else:
            match = re.fullmatch(r"E([1-9]\d*)", str(ref))
            event = sources[int(match[1]) - 1] if match and int(match[1]) <= len(sources) else {}
            allowed = event.get("use") in ("business", "code") or (
                event.get("kind") == "answer" and event.get("resolution") == "decided"
            )
            if allowed and event.get("kind") == "answer":
                question = next(
                    (
                        q["quote"]
                        for q in sources
                        if q["kind"] == "ask" and q["rid"] == rid and q["ref"] == event["question"]
                    ),
                    "",
                )
            source = (
                event.get("fact_excerpt", event.get("quote", ""))
                if allowed and event.get("rid") == rid
                else ""
            )
        if not isinstance(quote, str) or not substantive(quote) or not quote_hits(source, quote):
            raise ValueError(f"{key} 须引用本项可核实的规则原话")

        # Preserve values and the unit as one token, so e.g. 130天 cannot justify 30天.
        def normalize(value):
            return re.sub(r"\s+", "", value).replace("％", "%")

        permit = direct_eligibility(quote, question) if packet.get("review_rules") else None
        if permit is not None:
            required = decision_facts(quote, question)
            stated = decision_facts(item["text"])
            if not required or not all(stated.get(k) == v for k, v in required.items()):
                raise EvidenceConflict(f"{key} 适用资格与本问题的真人答复不符")
            # Additional promises still need their own substantive source.
            if (
                MEASURE.search(item["text"])
                or owner(item["text"])
                or outcomes(item["text"]) - {("资格", not permit)}
            ):
                raise EvidenceConflict(f"{key} 简短资格答复不能支持附带的其他规则")
        elif packet["fact_policy"] >= 2:
            validate_rule_meaning(
                key,
                item["text"],
                source,
                quote,
                question=question,
                acceptance=item.get("acceptance", False),
            )
        supported = {normalize(m[0]) for m in QUANTITY.finditer(quote)}
        if packet["fact_policy"] == 1 and any(
            normalize(m[0]) not in supported for m in QUANTITY.finditer(item["text"])
        ):
            raise ValueError(f"{key} 规则中的数量或期限缺少相同数值与单位的原文")
        effects = (
            (r"一律拒绝|禁止退款|不得退款", r"拒绝|禁止|不予|不(?:可|得|支持|允许|受理)|无法"),
            (r"自动扣款", r"(?:自动|系统).{0,8}(?:扣款|扣费)"),
            (r"自动退款", r"(?:自动|系统).{0,8}(?:退款|退回)"),
            (r"永久失效", r"永久|终身"),
        )
        for asserted, required in effects:
            if re.search(asserted, item["text"]) and not re.search(required, quote):
                raise ValueError(f"{key} 业务结果缺少相应依据")
        for order in ("升序", "降序"):
            if (
                order in item["text"]
                and order not in quote
                and not (("从小到大" if order == "升序" else "从大到小") in quote)
                and not re.search(
                    r"\border\s+by\s+[\w.]+\s+" + ("asc" if order == "升序" else "desc") + r"\b",
                    quote,
                    re.I,
                )
            ):
                raise ValueError(f"{key} 顺序与引文不符")


def check_source_items(report, packet, draft):
    units = packet.get("source_items", {})
    if not units or report["decision"] != "pass":
        return
    original = packet["files"]["extract/original-input.md"]
    covered = set()

    lines = original.splitlines()

    def identifies(key, quote):
        if not isinstance(quote, str) or not substantive(quote) or not quote_hits(original, quote):
            return False
        body = units[key]["text"]
        # The complete physical line distinguishes rows even when their cells share wording.
        if quote.strip() == lines[int(key[1:]) - 1].strip() or quote == body:
            return True
        return quote_hits(body, quote) and not any(
            quote_hits(other["text"], quote) and body != other["text"] for other in units.values()
        )

    for key, unit in units.items():
        if any(
            row["id"] in unit["ids"]
            and substantive(row["quote"])
            and identifies(key, row.get("input_quote"))
            for row in report["coverage"]
        ):
            covered.add(key)
    checks = report.get("source_checks", [])
    if not isinstance(checks, list):
        raise ValueError("source_checks 应为逐项引文数组")
    for row in checks:
        if (
            not isinstance(row, dict)
            or not isinstance(row.get("source"), str)
            or row["source"] not in units
        ):
            raise ValueError("原始清单评审引用了未知行号")
        key = row["source"]
        quote = row.get("draft_quote")
        if (
            row.get("rid") not in units[key]["ids"]
            or not identifies(key, row.get("input_quote"))
            or not isinstance(quote, str)
            or not substantive(quote)
            or not quote_hits(draft, quote)
        ):
            raise EvidenceConflict(f"原始清单 {key} 的编号、原文或当前稿落点不符")
        covered.add(key)
    missing = [key for key in units if key not in covered]
    if missing:
        raise ValueError("原始清单缺少逐项核对：" + "、".join(missing) + "。请核对该项原话及当前稿落点")


def validate_scope(report, packet, draft, qualified):
    def check(condition, message):
        if not condition:
            raise ValueError(message)

    passing = report["decision"] == "pass"
    original = packet["files"]["extract/original-input.md"]
    evidence = packet["evidence"]
    for row in report["coverage"]:
        input_quote = row.get("input_quote")
        original_basis = original_excerpt(original, packet.get("source_items"), row["id"], input_quote)
        anchors = row.get("basis")
        check(isinstance(anchors, list), "每个需求须给出本轮凭据 ID 和实际引文")
        valid = False
        for anchor in anchors:
            check(isinstance(anchor, dict) and isinstance(anchor.get("id"), str), "无效凭据 ID")
            match = re.fullmatch(r"E([1-9]\d*)", anchor["id"])
            check(match and int(match[1]) <= len(evidence), "审核引用不存在的凭据")
            event = evidence[int(match[1]) - 1]
            quote = anchor.get("quote")
            check(
                event["rid"] == row["id"]
                and isinstance(quote, str)
                and quote.strip()
                and quote_hits(event["quote"], quote),
                "审核引文与该需求实际证据不符",
            )
            if packet.get("fact_policy") and event["kind"] == "read":
                if not quote_hits(event.get("fact_excerpt", event["quote"]), quote) or not substantive(quote):
                    continue
            if (
                packet.get("fact_policy")
                and event["kind"] == "search"
                and row.get("origin") == "explicit_request"
                and row.get("input_quote")
                and original_basis
                and quote_hits(event.get("input_quote", ""), row["input_quote"])
            ):
                # Original wording may authorize a new policy after a real lookup.
                valid = True
            valid |= anchor["id"] in qualified and (
                row["status"] == "open"
                or (
                    event["kind"] in ("read", "answer")
                    and event.get("resolution") not in ("received", "pending")
                )
            )
        if passing:
            review_material_answers(row, packet.get("material_questions", []), evidence)
            check(valid, "通过项必须引用本需求项目知识或真实问答，未答问题只能保留为开放项")
            quote = row.get("input_quote")
            inputs = [original_basis] + [
                e["quote"] for e in evidence if e["kind"] == "answer" and e["rid"] == row["id"]
            ]
            check(
                isinstance(quote, str) and quote.strip() and any(quote_hits(text, quote) for text in inputs),
                "通过项必须引用原始需求或本需求真人补充",
            )
            if not (packet.get("fact_policy") and row.get("origin") == "explicit_request") and not any(
                e["kind"] in ("answer", "read") for e in evidence if e["rid"] == row["id"]
            ):
                check(row["status"] == "open", "不能把仅有提问的事项当作已确认")
    parts = sections(draft)
    audit = report.get("scope")
    check(
        parts
        and isinstance(audit, list)
        and all(isinstance(row, dict) for row in audit)
        and len(audit) == len(parts)
        and {r.get("part") for r in audit} == set(parts),
        "须逐段反查整份正文的范围、事实和重复",
    )
    ids = {r["id"] for r in report["coverage"]}
    for row in audit:
        check(
            row.get("status") in ("grounded", "proposal", "open", "issue")
            and isinstance(row.get("reason"), str)
            and row["reason"].strip(),
            "正文区段缺少判定或理由",
        )
        check(
            isinstance(row.get("ids"), list) and all(i in ids for i in row["ids"]), "区段引用未知需求"
        )
        quote = row.get("quote")
        check(
            isinstance(quote, str) and quote.strip() and quote_hits(parts[row["part"]][2], quote),
            "区段引用未命中当前正文",
        )
        if passing:
            check(row["ids"] and row["status"] != "issue", "有无归属、扩范围、无依据或实质重复的正文")
    missed = report.get("omitted_input")
    check(
        isinstance(missed, list)
        and all(
            (isinstance(x, str) and x.strip())
            or (
                isinstance(x, dict)
                and set(x) == {"原意", "遗漏位置", "影响"}
                and all(isinstance(v, str) and v.strip() for v in x.values())
            )
            for x in missed
        ),
        "须单独核验原始输入中遗漏的约束",
    )
    check(not passing or not missed, "原始输入仍有遗漏")
    check_source_items(report, packet, draft)


def blocking_questions(events):
    """Keep the latest human reply to each independently identified blocking question."""
    questions = {}
    for i, event in enumerate(events, 1):
        if event["kind"] == "ask" and event["blocking"]:
            key = (event["rid"], event["ref"])
            questions.setdefault(key, {"ask": f"E{i}", "rid": event["rid"], "answer": None})
        if event["kind"] == "answer":
            key = (event["rid"], event["question"])
            if key not in questions:
                continue
            question = questions[key]
            # A late import of an older message cannot replace a newer human decision.
            if not question["answer"] or datetime.fromisoformat(
                event["timestamp"].replace("Z", "+00:00")
            ) >= datetime.fromisoformat(question["timestamp"].replace("Z", "+00:00")):
                question.update(
                    answer=f"E{i}",
                    timestamp=event["timestamp"],
                    pending=event.get("resolution") != "decided",
                )
    return list(questions.values())


def changed_rules(previous, current):
    """Only the removed or rewritten business lines need an extra check on revision."""
    remaining = {line.strip() for line in current.splitlines()}
    changes = {}
    for i, line in enumerate(previous.splitlines(), 1):
        text = line.strip()
        if text not in remaining and substantive(text):
            changes[f"L{i}"] = text
    return changes


# Compare the decision to its PRD landing and other claims in the same requirement.
# Keys keep separate e.g. single-order and daily limits, and lower and upper bounds.
PAST_OR_PROPOSED = re.compile(
    r"^\s*(?:旧版|历史(?:口径|规则)|原先|此前|上版|曾经|原(?:来|为)|暂按|拟定|建议|假设|并非|不是)"
)
DECISION_BREAK = re.compile(r"[。\n；;]|[，,](?=(?:最终|本期|现行|确认|改为|而是|原先|此前|暂按|不是))")


def decision_clauses(text):
    for raw in DECISION_BREAK.split(text):
        # Keep the subject and the new value of an explicit replacement.
        clause = re.sub(
            r"(?:从|原为|原定为|由)([^，。；,]{0,40}?)(?:改为|调整为|调至|变更为)",
            lambda m: "" if MEASURE.search(m[1]) else m[0],
            raw,
        )
        if clause.strip() and not (
            PAST_OR_PROPOSED.search(clause)
            or PENDING.search(clause)
            or TENTATIVE.search(clause)
            or re.search(r"[?？]", clause)
        ):
            yield clause


def direct_eligibility(text, question):
    if not re.search(r"资格|领取|申领|申请|参与|享受", question) or re.search(
        r"禁止|不允许|不得|无权", question
    ):
        return None
    reply = text.strip(" 。！")
    if reply in ("可以", "允许", "有资格"):
        return True
    if reply in ("不能", "不可以", "不允许", "没有资格"):
        return False
    return None


def decision_facts(text, question=""):
    facts = {}
    for clause in decision_clauses(text):

        def put(kind, value, context):
            scope = tuple(
                frozenset(scope_values(context, g) or scope_values(question, g))
                for g in RULE_SCOPE.values()
            )
            facts.setdefault((kind, scope), set()).add(value)

        for match in MEASURE.finditer(clause):
            amount, unit = canonical_amount(match)
            bound, context = quantity_context(clause, match)
            if bound is None and question:
                bound = comparison(question.rstrip("是多少为几元天？?。 "), "")
            family = "上界" if bound in ("<", "≤") else "下界" if bound in (">", "≥") else "数值"
            put((unit, family), (amount, bound), context)
        for party in owner(clause, direct_reply=bool(question)):
            put("承担方", party, clause)
        for effect, negative in outcomes(clause):
            if effect == "资格":
                put("资格", not negative, clause)
            elif effect in ("冻结", "解冻", "作废", "失效"):
                put("资产状态", (effect, negative), clause)
        permit = direct_eligibility(clause, question)
        if permit is not None:
            put("资格", permit, clause)
    return facts


def validate_decision_landing(check, question, answer, report, package, draft):
    cited = check["decision_quote"]
    full = answer.get("reply_text") or answer["quote"]
    # Read whole clauses, so quoting “100元” from “暂按100元” cannot turn it into a decision.
    confirmed = {}
    for part, _, _ in clipped_sentences(full, cited):
        for clause in DECISION_BREAK.split(part):
            if not clause.strip() or not (cited in clause or clause in cited):
                continue
            facts = decision_facts(clause, question["quote"])
            numbers = {canonical_amount(m) for m in MEASURE.finditer(cited)}
            for k, v in facts.items():
                kind, _ = k
                if (
                    numbers
                    and isinstance(kind, tuple)
                    and not all((amount, kind[0]) in numbers for amount, _ in v)
                ):
                    continue
                confirmed.setdefault(k, set()).update(v)
    selected = decision_facts(cited, question["quote"])
    ask = question["quote"]
    if (selected or MEASURE.search(cited)) and not confirmed:
        raise EvidenceConflict(f"{check['id']} 所引回复仍是暂定、旧值或未决内容，请核对真人完整决定")
    if not confirmed:
        return
    # When plain chat contains several decisions, do not attach another subject's reply to this one.
    applicable = {
        key: values
        for key, values in confirmed.items()
        if all(
            not scope_values(ask, group) or scope_values(ask, group) <= scope
            for group, scope in zip(RULE_SCOPE.values(), key[1])
        )
    }
    if not applicable:
        raise EvidenceConflict(f"{check['id']} 真人回复与被回答问题的适用范围不符")
    all_reply = decision_facts(full, ask)
    if any(all_reply.get(k, v) != v for k, v in applicable.items()):
        raise EvidenceConflict(f"{check['id']} 完整回复对同一事项给出不同值，请核实最终决定")
    landing = check["draft_quote"]
    if not any(
        all(decision_facts(line).get(k) == v for k, v in applicable.items())
        for line, _, _ in clipped_sentences(draft, landing)
    ):
        raise EvidenceConflict(f"{check['id']} 正文落点没有落实已确认的真人决定")
    for claim in report.get("claims", []):
        if claim["rid"] != question["rid"]:
            continue
        item = package["risk_items"][claim["id"]]
        if item.get("acceptance"):
            continue
        stated = decision_facts(item["text"])
        if any(k in stated and stated[k] != v for k, v in applicable.items()):
            raise EvidenceConflict(f"{claim['id']} 正文与该事项最新真人决定冲突，请修正旧口径")


# Check stable details when a reviewer says a rewritten rule has been retained.
REVISION_TERMS = {
    "扣减": r"扣减|扣除|扣分|扣豆",
    "发放": r"发放|发分|发豆",
    "失败": r"失败|未成功",
    "成功": r"(?<!未)成功",
    "重试": r"重试|再次尝试",
    "补偿": r"补偿",
    "退款": r"退款|退费",
    "退分": r"退分|退还积分",
    "原单": r"原单|原订单|原交易",
    "幂等": r"幂等|防重|防止重复",
}


def revision_details(text):
    details = {name for name, pattern in REVISION_TERMS.items() if re.search(pattern, text)}
    for name, expr in REVISION_TERMS.items():
        for m in re.finditer(expr, text):
            negative = re.search(
                r"(?:不得|禁止|不予|无需|不再|不会|不)(?:计为|记为|视为|标记为)?$", text[: m.start()]
            )
            details.add(("否定" if negative else "出现", name))
    details.update(m[1] for m in re.finditer(r"[\x60“]([^\x60”\n]+)[\x60”]", text))
    details.update(
        m[0] for m in re.finditer(r"\b[A-Za-z][A-Za-z0-9_]*[A-Z_][A-Za-z0-9_]*\b", text, re.ASCII)
    )
    details.update(canonical_amount(m) for m in MEASURE.finditer(text))
    return details


def revision_landings(row, draft):
    texts = [row.get("draft_quote")] if "draft_quotes" not in row else row["draft_quotes"]
    if (
        not isinstance(texts, list)
        or not texts
        or not all(isinstance(t, str) and substantive(t) and quote_hits(draft, t) for t in texts)
    ):
        return []
    return texts


ENUM = re.compile(
    r"(?:包括|包含|可选值|支持|展示|分别为|为|是|[:：|])\s*"
    r"([\w-]{1,16}(?:[、／/][\w-]{1,16})+)(?=[。；;，,\s|]|$)"
)


def listed_values(text):
    return {value for match in ENUM.finditer(text) for value in re.split("[、／/]", match[1])}


def check_preserved(key, previous, landings):
    current = "\n".join(landings)
    if previous.strip() in current:
        return
    missing = revision_details(previous) - revision_details(current)
    missing.update(
        value
        for value in listed_values(previous)
        if value not in current
        and not (revision_details(value) and revision_details(value) <= revision_details(current))
    )
    if missing:
        raise EvidenceConflict(
            f"{key} 修订落点缺少旧规则中的业务细节：{', '.join(sorted(map(str, missing)))}"
        )
    # For values that survived as text, also check whether their limit or business result changed.
    for sentence in SENTENCES.findall(previous):
        if MEASURE.search(sentence) or owner(sentence) or outcomes(sentence):
            validate_rule_meaning(key, sentence, current, current)


def require_correction(key, previous, quote, landings, question=""):
    old, new = revision_details(previous), revision_details(quote)
    choices = listed_values(previous)
    old.update(choices)
    new.update(value for value in choices if value in quote)
    current = "\n".join(landings)
    retained = revision_details(current) | {value for value in choices if value in current}
    # A decision can explicitly retire a branch. Other branches from the same old line must survive.
    if re.search(r"取消|不再|移除|废止|排除|不包含", quote):
        if old & new and old - new <= retained:
            return
    subject = quote + " " + question
    compatible = topic_fits(previous, subject)
    if (
        landings
        and new
        and compatible
        and new <= retained
        and (old & new or MEASURE.search(previous) and MEASURE.search(quote))
    ):
        confirmed = decision_facts(quote, question)
        previous_facts = decision_facts(previous)
        current_facts = decision_facts(current)
        # Replacing a confirmed threshold only retires the value for that same subject and bound.
        superseded = {
            (amount, kind[0])
            for (kind, scope), values in previous_facts.items()
            if isinstance(kind, tuple) and (kind, scope) in confirmed
            for amount, _ in values
        }
        if old - superseded - retained:
            raise EvidenceConflict(f"{key} 修订还移除了本次决定未变更的旧规则细节")
        if confirmed and any(current_facts.get(k) != v for k, v in confirmed.items()):
            raise EvidenceConflict(f"{key} 修订引用与当前正文落点不符")
        if not question:
            check_preserved(key, quote, landings)
        return
    raise EvidenceConflict(f"{key} 已有依据的规则缺少对应修订落点或明确取消决定")


def validate_followup(result, package, draft):
    if result["decision"] != "pass":
        return

    def index_rows(field, keys):
        rows = result.get(field, [])
        if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
            raise ValueError(f"{field} 缺少逐项核对记录")
        indexed = {row.get("id"): row for row in rows}
        if len(indexed) != len(rows) or set(indexed) != set(keys):
            raise ValueError(f"{field} 须逐项核对当前材料中的编号")
        return indexed

    questions = package.get("blocking_questions", [])
    decisions = index_rows("decisions", [q["ask"] for q in questions]) if questions else {}
    evidence = package["evidence"]
    coverage = {row["id"]: row for row in result["coverage"]}
    for question in questions:
        row = decisions[question["ask"]]
        if not question["answer"] or question.get("pending") or row.get("answer") != question["answer"]:
            raise ValueError(f"{question['rid']} 阻塞问题仍待真人决策")
        answer = evidence[int(question["answer"][1:]) - 1]
        confirmed = row.get("decision_quote")
        landing = row.get("draft_quote")
        if not (
            coverage[question["rid"]]["status"] == "covered"
            and row.get("status") == "decided"
            and isinstance(confirmed, str)
            and confirmed.strip()
            and quote_hits(answer["quote"], confirmed)
            and isinstance(landing, str)
            and substantive(landing)
            and quote_hits(draft, landing)
        ):
            raise ValueError(f"{question['rid']} 阻塞问题缺少已确认的真人决定及正文落点")

        if package.get("review_rules"):
            ask = evidence[int(question["ask"][1:]) - 1]
            validate_decision_landing(row, ask, answer, result, package, draft)

    changes = package.get("revision", {}).get("changed_rules", {})
    checks = index_rows("revision_checks", changes) if "revision" in package else {}
    original = package["files"]["extract/original-input.md"]
    for key, row in checks.items():
        text = row.get("draft_quote")
        landings = revision_landings(row, draft) if package.get("review_rules") else []
        reason = row.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"{key} 缺少修订判定理由")
        if package.get("review_rules") and row.get("status") == "preserved" and landings:
            check_preserved(key, changes[key], landings)
            continue
        if (
            not package.get("review_rules")
            and row.get("status") == "preserved"
            and isinstance(text, str)
            and substantive(text)
            and quote_hits(draft, text)
        ):
            continue
        if row.get("status") == "corrected":
            ref, quote = row.get("source"), row.get("source_quote")
            sources = {"original": original}
            sources.update(
                {
                    f"E{i}": e["quote"]
                    for i, e in enumerate(evidence, 1)
                    if e["kind"] in ("read", "answer")
                    and (
                        not package.get("fact_policy")
                        or e["kind"] == "answer"
                        or e.get("use") in ("business", "code")
                    )
                    and e.get("resolution") not in ("received", "pending")
                }
            )
            if isinstance(quote, str) and quote.strip() and ref in sources and quote_hits(sources[ref], quote):
                if package.get("review_rules"):
                    previous = changes[key].strip(" |-。")
                    # An already attested rule needs a specific replacement or an explicit withdrawal.
                    if previous and any(previous in source for source in sources.values()):
                        if quote_hits(quote, previous) and not re.search(r"取消|不再|更正|改为|替换|移除", quote):
                            if not landings:
                                raise EvidenceConflict(f"{key} 引文重申了旧规则，缺少实际修订落点")
                            check_preserved(key, previous, landings)
                        else:
                            question = ""
                            if ref != "original":
                                event = evidence[int(ref[1:]) - 1]
                                if previous in original and event.get("resolution") != "decided":
                                    raise EvidenceConflict(
                                        f"{key} 原始需求已有明确规则，变更须引用原始决定或真人修订"
                                    )
                                question = next(
                                    (
                                        e["quote"]
                                        for e in evidence
                                        if e.get("ref") == event.get("question")
                                        and e.get("kind") == "ask"
                                        and e["rid"] == event["rid"]
                                    ),
                                    "",
                                )
                            require_correction(key, previous, quote, landings, question)
                continue
        raise ValueError(f"{key} 的既有规则没有保留落点或有依据的修正")
