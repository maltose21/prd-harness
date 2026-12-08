#!/usr/bin/env python3
"""Local PRD evidence, independent review and exact-copy delivery. Python 3.9+."""

import argparse
import contextlib
import datetime as dt
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
import uuid
import zipfile
from urllib.parse import unquote, urlsplit
from prd_intake import CURRENT_INTAKE, checklist, original_excerpt, source_items, source_map
from prd_quality import (
    PENDING,
    EvidenceConflict,
    blocking_questions,
    business_excerpt,
    material_questions,
    check_material_questions,
    risk_items,
    validate_claims,
    changed_rules,
    sections,
    substantive,
    validate_followup,
    validate_scope,
    quote_hits,
)

ROOT = Path(__file__).resolve().parents[2]
HOOKS = Path(__file__).resolve().parent
KB = ["domains/finance/knowledge", "applications", "common/knowledge"]
CODE_REPOS = [
    "jd-sep",
    "fin-point-mall",
    "point-shop-sep",
    "point-shop-sep-score",
    "jifen-soa",
    "jingbean-core",
    "fed.shop-brand",
    "jdreact-jsbundle-JDReactSEP",
    "sep-man-fe",
]
REQ = re.compile(r"^- (R[1-9]\d*)[：:]\s*(\S.*)$", re.M)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        try:
            tmp.write(data)
            tmp.flush()
            os.fsync(tmp.fileno())
        except BaseException:
            os.unlink(tmp.name)
            raise
    os.replace(tmp.name, path)


def save(path, obj):
    atomic(path, (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode())


TEMPLATE = "common/templates/prd-by-type.md"


def load_skill(prd, suffix, show=True):
    entry = ROOT / ".agents/skills" / ("sep-" + suffix) / "SKILL.md"
    path = entry.resolve()
    require(path.is_relative_to(ROOT) and path.is_file(), "缺少本项目 skill：" + str(entry))
    data = path.read_bytes()
    require(data.decode().count("---") >= 2, "skill 缺少 frontmatter")
    require(
        ("name: sep-" + suffix) in data.decode().split("---", 2)[1].splitlines(),
        "项目 skill 名称不匹配",
    )
    snapshot = prd / "process/skills" / (sha(data) + ".md")
    if not snapshot.exists():
        atomic(snapshot, data)
    log = prd / "process/skill-loads.json"
    records = json.loads(log.read_text()) if log.exists() else []
    item = {"path": str(path.relative_to(ROOT)), "sha256": sha(data), "mode": "local_file"}
    previous = next((r for r in reversed(records) if r.get("path") == item["path"]), {})
    if any(previous.get(k) != v for k, v in item.items()):
        records.append(dict(item, at=now()))
        save(log, records)
    if show:
        print(data.decode().split("---", 2)[-1].strip())
    return data.decode()


def grounded_input(prd, state, rows):
    return dict(
        run=state["run"],
        original=state["input"],
        checklist=sha(latest(prd, "extract").read_bytes()),
        evidence=sha(json.dumps(rows, ensure_ascii=False, sort_keys=True).encode()),
    )


def skill_proof(prd, role):
    records = json.loads((prd / "process/skill-loads.json").read_text())
    row = next((r for r in reversed(records) if Path(r["path"]).parent.name == "sep-" + role), None)
    require(row is not None, "缺少本次项目 skill 的读取凭据：" + role)
    digest = row["sha256"]
    require(
        sha((prd / "process/skills" / (digest + ".md")).read_bytes()) == digest, "skill 快照缺失或变化"
    )
    return digest


def writer_gate(prd, state, rows):
    if state.get("contract") != 2:
        return
    file = prd / "process/writer-input.json"
    require(file.is_file(), "当前写作材料尚未准备，请先运行 ground")
    record = json.loads(file.read_text())
    require(
        record["input"] == grounded_input(prd, state, rows), "清单或证据已变化，请重新 ground 后写作"
    )
    for role in ("extract-pipeline", "knowledge-loader", "prd-writer"):
        require(
            record["skills"].get(role) == skill_proof(prd, role), "本轮写作 skill 凭据不一致：" + role
        )
    if state.get("checkpointed"):
        checkpoint = prd / "process/preparations" / (record["checkpoint"] + ".json")
        require(
            sha(checkpoint.read_bytes()) == record["checkpoint"], "写作准备时的需求和证据快照缺失或变化"
        )
    digest = record["template"]["sha256"]
    require(sha((prd / "process/skills" / (digest + ".md")).read_bytes()) == digest, "类型模板快照不符")


def prepare_writer(prd, state, statefile):
    upgrading = state.get("fact_policy", 0) < 2 or state.get("intake_schema", 0) < CURRENT_INTAKE
    if upgrading and (prd / "process/release.json").is_file():
        used, _ = review_budget(state["reviews"], review_epoch(prd, state))
        require(
            len(used) < 2,
            "旧稿已交付且本轮两次审核已用完。原件可 verify；要继续修订请登记新的真人决定或按原约定 reopen",
        )
    state = dict(state, fact_policy=2, intake_schema=CURRENT_INTAKE)
    _, rows = evidence(prd, state)
    for event in rows:
        if event["kind"] == "search":
            actual = search_kb(event["requirement"], event["terms"])
            require(
                all(event.get(k) == actual[k] for k in ("terms", "roots", "unavailable", "hit_count"))
                and event["quote"].splitlines()[1:] == actual["quote"].splitlines()[1:]
                and event.get("matches_sha256", actual["matches_sha256"]) == actual["matches_sha256"],
                f"{event['rid']} 的知识检索结果已变化，请重新 search",
            )
    if state.get("contract") == 2 and not (prd / "process/writer-input.json").exists():
        premature = [
            p.name
            for p in (prd / "draft").glob("v*.md")
            if re.fullmatch(r"v[1-9]\d*(?:\.\d+)*\.md", p.name)
        ]
        require(
            not premature,
            "首次 ground 前已存在草稿，无法证明按写作材料生成。请保留原稿作输入，再从清单与依据开始写作："
            + ", ".join(premature),
        )
    if upgrading or state.get("contract") != 2:
        # Reopen a pre-upgrade case through the real local entry points.
        load_skill(prd, "extract-pipeline")
        load_skill(prd, "knowledge-loader")
    load_skill(prd, "prd-writer")
    skills = {
        name: skill_proof(prd, name) for name in ("extract-pipeline", "knowledge-loader", "prd-writer")
    }
    template = (ROOT / TEMPLATE).read_bytes()
    require(template.strip(), "项目类型模板为空")
    digest = sha(template)
    atomic(prd / "process/skills" / (digest + ".md"), template)
    record = dict(
        input=grounded_input(prd, state, rows),
        skills=skills,
        template={"path": TEMPLATE, "sha256": digest},
    )
    checklist = latest(prd, "extract")
    checkpoint = dict(
        writer=record,
        checklist_path=str(checklist.relative_to(prd)),
        checklist_text=checklist.read_text(),
        selected_evidence=rows,
    )
    data = (json.dumps(checkpoint, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()
    key = sha(data)
    snapshot = prd / "process/preparations" / (key + ".json")
    if not snapshot.exists():
        atomic(snapshot, data)
    save(prd / "process/writer-input.json", dict(record, checkpoint=key))
    state["checkpointed"] = True
    state["contract"] = 2
    save(statefile, state)
    print(template.decode())


def latest(prd, folder):
    choices = [
        (tuple(map(int, p.stem[1:].split("."))), p)
        for p in (prd / folder).glob("v*.md")
        if re.fullmatch(r"v[1-9]\d*(?:\.\d+)*", p.stem)
    ]
    require(choices, f"请先生成 {folder}/v1.md")
    return max(choices)[1]


def intake(prd, state):
    rows, refs = checklist(latest(prd, "extract").read_text())
    original = (prd / "extract/original-input.md").read_text()
    units = source_items(original, with_ranges=state.get("intake_schema", 0) >= CURRENT_INTAKE)
    return rows, source_map(units, rows, refs)


def requirements(prd, *, legacy=False):
    text = latest(prd, "extract").read_text()
    if not legacy:
        return checklist(text)[0]
    # Historical packet hashes were computed with this parser.
    rows = REQ.findall(text)
    require(rows and len(rows) == len(dict(rows)), "清单需要唯一编号，每条单独一行：- R1：需求原意")
    return dict(rows)


def ledger(prd, state):
    path = prd / "process/read-ledger.jsonl"
    if not path.exists():
        return []
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    require(all(r.get("run") == state["run"] for r in rows), "读取账本混入其他需求或运行")
    return rows


def render(prd, events):
    lines = [
        "# 口径来源与查找记录",
        "",
        "| 需求 | 证据 | 位置 | 实际读取或问答原话 |",
        "|---|---|---|---|",
    ]
    for e in events:
        loc = e["ref"] + (" L%d-%d" % (e["start"], e["end"]) if e["kind"] == "read" else "")
        kind = e["kind"]
        if e.get("input_quote"):
            loc += "，原始需求原话「" + e["input_quote"] + "」"
        if "resolution" in e:
            label = {"received": "已回复", "pending": "待决", "decided": "已给出决定，送审核验"}[
                e["resolution"]
            ]
            kind += f"（{label}）"
            loc += "，对应提问 " + e["question"].rsplit("#", 1)[-1]
        if "replaces_start" in e:
            loc += f"（替换原 L{e['replaces_start']}）"
        cells = [e["rid"] + " " + e["requirement"], kind, loc, e["quote"]]
        lines.append(
            "| " + " | ".join(c.replace("|", "｜").replace("\n", "<br>") for c in cells) + " |"
        )
    data = ("\n".join(lines) + "\n").encode()
    return data


def source_path(prd, name):
    src = (ROOT / Path(name).expanduser()).resolve()
    allowed = [(ROOT / base).resolve() for base in KB]
    allowed += [(Path.home() / "jd-repos" / repo).resolve() for repo in CODE_REPOS]
    history = ROOT / "docs/prd"
    precedent = (
        src.is_relative_to(history)
        and src.parent.name == "deliver"
        and src.name == "final.md"
        and src.parent.parent != prd
    )
    require(
        precedent or any(src.is_relative_to(p) for p in allowed),
        "请选择当前项目知识、对应源码或其他需求的交付稿",
    )
    return src


REFERENCE_DIRS = {
    "prd-archive",
    "prd-sources",
    "05_golden_cases",
    "training",
    "templates",
    "_template",
    "meetings",
    "judgment-cards",
    "examples",
    "deliver",
    "_deprecated",
    "archive",
    "history",
    "_meta",
}


def read_use(prd, row, lines=None):
    src = source_path(prd, row["ref"])
    if not src.is_relative_to(ROOT):
        return "code", row["quote"]
    relative = src.relative_to(ROOT)
    reference = (
        REFERENCE_DIRS.intersection(relative.parts)
        or relative.as_posix().startswith("common/knowledge/")
        or src.stem.lower() in {"index", "readme", "sources", "source-registry"}
    )
    if reference or not any(src.is_relative_to((ROOT / p).resolve()) for p in KB):
        return "reference", ""
    if lines is None:
        lines = src.read_text().splitlines()
    text = business_excerpt(lines, row["start"], row["end"], src.suffix.lower() == ".md")
    return ("business" if text else "reference"), text


def search_kb(requirement, terms):
    terms = list(dict.fromkeys(term.strip() for term in terms))
    require(terms and all(len(t) >= 2 and "\n" not in t for t in terms), "检索词至少两个字符")
    require(
        any(t.casefold() in requirement.casefold() for t in terms),
        "请带上当前需求中的业务词，可另加知识库中的同义词",
    )
    configured = [name for name in KB if (ROOT / name).is_dir()]
    require(configured, "当前项目知识库不可用，请检查知识目录")
    globs = ["-g", "*.{md,txt,yaml,yml,json,csv}"]

    def run_rg(args, allowed):
        result = subprocess.run(
            ["rg", "--no-config", *args], cwd=ROOT, capture_output=True, text=True, timeout=30
        )
        require(result.returncode in allowed, "项目知识检索失败：" + result.stderr.strip())
        return result.stdout.split("\0")[:-1]

    files = run_rg(["--files", "-0", *globs, "--", *configured], (0, 1))
    require(files, "项目知识库没有可检索文件，不能登记查无命中")
    keywords = [v for term in terms for v in ("-e", term)]
    matches = sorted(run_rg(["-il0F", *globs, *keywords, "--", *configured], (0, 1)))
    scope = "、".join(configured)
    absent = [name for name in KB if name not in configured]
    summary = (
        f"检索 {scope} 中 {len(files)} 个文件，关键词 {' / '.join(terms)}，命中 {len(matches)} 个文件。"
    )
    if absent:
        summary += " 未挂载目录：" + "、".join(absent)
    if matches:
        summary += "\n" + "\n".join(matches[:12])
    return dict(
        kind="search",
        ref="项目知识检索/" + " / ".join(terms),
        terms=terms,
        roots=configured,
        unavailable=absent,
        file_count=len(files),
        hit_count=len(matches),
        matches_sha256=sha(json.dumps(matches, ensure_ascii=False).encode()),
        quote=summary,
    )


def record(prd, state, args):
    req = requirements(prd)
    require(args.rid in req, "清单中没有这个需求编号")
    events = ledger(prd, state)
    item = dict(run=state["run"], rid=args.rid, requirement=req[args.rid])
    if args.action == "search":
        item.update(search_kb(req[args.rid], args.terms))
        original = (prd / "extract/original-input.md").read_text()
        anchor = (args.input_quote if args.input_quote is not None else req[args.rid]).strip()
        if args.input_quote is not None:
            require(substantive(anchor) and anchor in original, "新决策引文须逐字来自原始输入")
        if anchor and anchor in original:
            item["input_quote"] = anchor
        print(item["quote"])
    elif args.action == "read":
        src = source_path(prd, args.source)
        require(
            src.is_file()
            and src.suffix.lower()
            in {
                ".md",
                ".yaml",
                ".yml",
                ".json",
                ".csv",
                ".txt",
                ".java",
                ".kt",
                ".xml",
                ".ts",
                ".tsx",
                ".js",
                ".vue",
                ".py",
                ".sql",
            },
            "需要可读取的正文文件",
        )
        lines = src.read_text().splitlines()
        end = args.end if args.end is not None else min(len(lines), args.start + 39)
        require(1 <= args.start <= end <= len(lines), f"来源范围不存在，共 {len(lines)} 行")
        quote = "\n".join(lines[args.start - 1 : end])
        require(quote.strip(), "来源区间没有正文")
        ref = str(src.relative_to(ROOT)) if src.is_relative_to(ROOT) else str(src)
        item.update(kind="read", ref=ref, start=args.start, end=end, quote=quote)
        if args.replaces_start is not None:
            require(
                args.replaces_start != args.start
                and any(
                    e["kind"] == "read"
                    and e["rid"] == args.rid
                    and e["ref"] == ref
                    and e["start"] == args.replaces_start
                    for e in events
                ),
                "找不到本需求同一来源上要替换的旧起始行",
            )
            item["replaces_start"] = args.replaces_start
        print(quote)
    else:
        ref = str(Path(args.transcript).expanduser().resolve()) + "#" + args.event
        before = next(
            (
                i
                for i, e in enumerate(events)
                if e["ref"] == ref and e["rid"] == args.rid and e["kind"] == args.action
            ),
            len(events),
        )
        item.update(interaction(prd, state, args, events[:before]))
        if args.action == "answer" and ("reply_text" in item or args.resolution):
            item["resolution"] = args.resolution or "received"
        if before < len(events):
            existing = next(
                e
                for e in reversed(events)
                if e["rid"] == args.rid and e["kind"] == args.action and e["ref"] == ref
            )
            require(
                existing["quote"] == item["quote"] and existing.get("question") == item.get("question"),
                "已登记消息不能改引文或改挂其他问题",
            )
            if existing.get("resolution") in ("decided", "pending"):
                require(
                    not args.resolution or args.resolution == existing["resolution"],
                    "原回复的判定已记录，更新决定须登记新回复",
                )
                item["resolution"] = existing["resolution"]
            item["requirement"] = existing["requirement"]
    unique = {k: v for k, v in item.items() if k != "at"}
    prior = [
        e for e in events if (e["rid"], e["kind"], e["ref"]) == (item["rid"], item["kind"], item["ref"])
    ]
    if item["kind"] == "ask" and prior:
        require(
            prior[-1]["quote"] == item["quote"] and prior[-1]["blocking"] == item["blocking"],
            "原提问与阻塞属性已留存；新的问题须关联新消息",
        )
    if args.action == "answer" and "round_answers" not in state:
        state["round_answers"] = sorted(set(review_epoch(prd, state)) - set(state.get("reopened", [])))
        save(prd / "process/run.json", state)
    if not prior or not all(prior[-1].get(k) == v for k, v in unique.items()):
        item["at"] = now()
        events.append(item)
        atomic(
            prd / "process/read-ledger.jsonl",
            "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in events).encode(),
        )
    atomic(prd / "process/source-lookup-record.md", render(prd, events))
    if (
        args.action == "answer"
        and item.get("resolution") == "decided"
        and state["reviews"]
        and "round_answers" in state
    ):
        last = state["reviews"][-1]
        received = dt.datetime.fromisoformat(item["timestamp"].replace("Z", "+00:00"))
        finished = dt.datetime.fromisoformat(last.get("finished", last["at"]))
        if received > finished and item["ref"] not in state["round_answers"]:
            state["round_answers"].append(item["ref"])
            save(prd / "process/run.json", state)


def codex_popup(message, wanted, known):
    """Match a desktop question and its user-submitted answer by native call and item index."""
    if (
        message.get("type") == "function_call"
        and message.get("name", "").split(".")[-1] == "request_user_input_async"
    ):
        questions = json.loads(message["arguments"]).get("questions", [])
        for i, question in enumerate(questions):
            key = f"{message['call_id']}:{i}"
            known[key] = question["title"]
        if wanted in known and wanted.startswith(message["call_id"] + ":"):
            return {"id": wanted, "role": "assistant", "content": known[wanted]}, None
    parts = message.get("content")
    if message.get("role") == "user" and message.get("id") == wanted and isinstance(parts, list):
        for part in parts:
            text = part.get("text", "")
            match = re.fullmatch(
                r"\s*<send_user_message_question_reply>\s*(.*?)\s*</send_user_message_question_reply>\s*",
                text,
                re.S,
            )
            if match:
                answers = {}
                for item in json.loads(match[1]):
                    tool, call, idx = json.loads(item["questionItemId"])
                    key = f"{call}:{idx}"
                    if (
                        tool == "request_user_input_async"
                        and key in known
                        and known[key] == item["question"]
                        and isinstance(item.get("answer"), str)
                    ):
                        answers[key] = item["answer"]
                return dict(message, content="\n".join(answers.values())), answers
    return message, None


_TRANSCRIPT_CACHE = {}


def transcript_entries(src):
    """Parse a host transcript at most once per file fingerprint in this process."""
    stat = src.stat()
    fingerprint = (stat.st_mtime_ns, stat.st_size)
    key = str(src)
    cached = _TRANSCRIPT_CACHE.get(key)
    if cached and cached[0] == fingerprint:
        return cached[1]
    with src.open() as stream:
        entries = tuple(json.loads(line) for line in stream if line.strip())
    _TRANSCRIPT_CACHE[key] = (fingerprint, entries)
    return entries


def interaction(prd, state, args, events):
    """Keep only the selected text message, never copy the surrounding transcript."""
    src = Path(args.transcript).expanduser().resolve()
    codex = Path(os.getenv("CODEX_HOME", Path.home() / ".codex")) / "sessions"
    claude = Path(os.getenv("CLAUDE_CONFIG_DIR", Path.home() / ".claude")) / "projects"
    require(
        src.is_file()
        and (src.is_relative_to(codex.resolve()) or src.is_relative_to(claude.resolve()))
        and "subagents" not in src.parts,
        "请选择本次真人对话的宿主 JSONL",
    )
    role = "assistant" if args.action == "ask" else "user"
    session = None
    msg_cwd = None
    popup_questions = {}
    codex_questions = {}
    with contextlib.nullcontext(transcript_entries(src)) as stream:
        for line in stream:
            entry = line
            msg = (
                entry.get("payload", {})
                if src.is_relative_to(codex.resolve())
                else entry.get("message", {})
            )
            if entry.get("type") == "session_meta":
                require(
                    msg.get("thread_source") != "subagent" and not isinstance(msg.get("source"), dict),
                    "请选择主会话",
                )
                session = msg.get("id")
                msg_cwd = msg.get("cwd")
            if entry.get("isSidechain") or entry.get("isMeta"):
                continue
            codex_answers = None
            if entry.get("type") == "response_item":
                msg, codex_answers = codex_popup(msg, args.event, codex_questions)
            parts = msg.get("content", [])
            if entry.get("type") == "assistant" and isinstance(parts, list):
                for part in parts:
                    if part.get("type") == "tool_use" and part.get("name") == "AskUserQuestion":
                        popup_questions[part["id"]] = [
                            q["question"] for q in part["input"]["questions"]
                        ]
            if entry.get("type") not in ("response_item", role) or msg.get("role") != role:
                continue
            ident = entry.get("uuid") or msg.get("id")
            if ident != args.event:
                continue
            lines = (
                [parts]
                if isinstance(parts, str)
                else [
                    p["text"] for p in parts if p.get("type") in ("text", "output_text", "input_text")
                ]
            )
            native = entry.get("toolUseResult")
            if isinstance(parts, list):
                for part in parts:
                    if part.get("id") in popup_questions and role == "assistant":
                        lines.extend(popup_questions[part["id"]])
                    if (
                        part.get("tool_use_id") in popup_questions
                        and isinstance(native, dict)
                        and role == "user"
                    ):
                        for question in popup_questions[part["tool_use_id"]]:
                            answer = native.get("answers", {}).get(question)
                            if isinstance(answer, str):
                                lines.append(answer)
            body = "\n".join(lines)
            sid = session or entry.get("sessionId")
            if state.get("writer_session"):
                require(sid == state["writer_session"], "请选择本次写作主会话的原话")
            else:
                require(
                    Path(msg_cwd or entry.get("cwd") or "/").resolve() == ROOT,
                    "无法确认问答宿主属于本项目",
                )
            stamp = entry.get("timestamp") or ""
            require(
                bool(sid)
                and dt.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
                >= dt.datetime.fromisoformat(state["started"]),
                "问答早于本次需求或无法定位会话",
            )
            require(args.quote.strip() and args.quote in body, "在指定消息中找不到原话")
            reply = {}
            if args.action == "answer":
                questions = [
                    e
                    for e in events
                    if e["kind"] == "ask" and e["rid"] == args.rid and e["session"] == sid
                ]
                questions = list({q["ref"]: q for q in questions}.values())
                answered = {
                    e.get("question") for e in events if e["kind"] == "answer" and e["rid"] == args.rid
                }
                if getattr(args, "question", None):
                    questions = [q for q in questions if q["ref"].rsplit("#", 1)[-1] == args.question]
                elif len(questions) > 1:
                    questions = [q for q in questions if q["ref"] not in answered]
                require(len(questions) == 1, "有多条未答问题时，用 --question 指明被回答的提问消息 ID")
                if codex_answers is not None:
                    key = questions[0]["ref"].rsplit("#", 1)[-1]
                    require(
                        key in codex_answers and args.quote in codex_answers[key],
                        "弹窗答案不属于该问题",
                    )
                if native and isinstance(native, dict) and "answers" in native:
                    require(
                        any(
                            questions[0]["quote"] in question
                            and isinstance(value, str)
                            and args.quote in value
                            for question, value in native["answers"].items()
                        ),
                        "弹窗答案不属于该问题",
                    )
                reply["question"] = questions[0]["ref"]
                if questions[0]["blocking"]:
                    if codex_answers is not None:
                        body = codex_answers[key]
                    elif native and isinstance(native, dict) and "answers" in native:
                        body = next(
                            value
                            for question, value in native["answers"].items()
                            if questions[0]["quote"] in question
                            and isinstance(value, str)
                            and args.quote in value
                        )
                    reply["reply_text"] = body
                require(
                    questions
                    and dt.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
                    > dt.datetime.fromisoformat(questions[-1]["timestamp"].replace("Z", "+00:00")),
                    "需要同一会话先实际发出的提问",
                )
            return dict(
                kind=args.action,
                ref=str(src) + "#" + ident,
                quote=args.quote,
                session=sid,
                timestamp=stamp,
                blocking=not getattr(args, "nonblocking", False),
                **reply,
            )
    raise ValueError("未找到匹配的宿主消息与角色")


def evidence(prd, state, *, parsed=None):
    require(
        sha((prd / "extract/original-input.md").read_bytes()) == state["input"],
        "原始输入已变化，请保留独立输入版本",
    )
    if state.get("intake_schema"):
        req, units = parsed if parsed is not None else intake(prd, state)
    else:
        req, units = requirements(prd, legacy=True), {}
    all_events = ledger(prd, state)
    require(all_events, "尚无本次取证。请按清单逐项 read 项目知识正文或 search 项目知识库")
    require(
        (prd / "process/source-lookup-record.md").read_bytes() == render(prd, all_events),
        "查找记录与本轮读取账本不一致",
    )
    for event in all_events:
        if event["kind"] == "ask" and event["blocking"]:
            require(
                event["rid"] in req, event["rid"] + " 有已登记的阻塞问题，请保留原需求编号并记录处置"
            )
    current = [
        e
        for e in all_events
        if e["rid"] in req
        and (e["kind"] not in ("read", "search") or e["requirement"] == req[e["rid"]])
    ]
    # Current citations are a view of the append-only ledger. An explicit replacement retires one range.
    active = {}
    for i, e in enumerate(current):
        if e["kind"] == "read":
            key = (e["rid"], e["ref"])
            if "replaces_start" in e:
                active.pop((*key, e["replaces_start"]), None)
            active[(*key, e["start"])] = i
    searches = {
        (e["rid"], tuple(e["terms"])): i for i, e in enumerate(current) if e["kind"] == "search"
    }
    keep_searches = set(searches.values())
    keep = set(active.values())
    latest_quotes = {
        (e["rid"], e["ref"], e["quote"]): i for i, e in enumerate(current) if e["kind"] == "read"
    }
    contents = {}
    for i in reversed(sorted(keep)):
        e = current[i]
        ref = e["ref"]
        if ref not in contents:
            contents[ref] = source_path(prd, ref).read_text().splitlines()
        lines = contents[ref]
        same = (e["rid"], ref, e["quote"])
        matches = (
            1 <= e["start"] <= e["end"] <= len(lines)
            and "\n".join(lines[e["start"] - 1 : e["end"]]) == e["quote"]
        )
        if matches:
            continue
        if latest_quotes[same] > i:
            keep.remove(i)
        else:
            raise ValueError(
                f"{e['rid']} 来源已变，请重新取证；引文和行号都变了可用 --replaces-start {e['start']}"
            )
    current = [
        e
        for i, e in enumerate(current)
        if (e["kind"] != "read" or i in keep) and (e["kind"] != "search" or i in keep_searches)
    ]
    require(all(e.get("kind") in ("read", "search", "ask", "answer") for e in current), "未知证据类型")
    kb_roots = [(ROOT / name).resolve() for name in KB]
    covered = set()
    facts = set()
    consulted = set()
    has_hits = set()
    explicit = set()
    foreign_anchors = set()
    original = (prd / "extract/original-input.md").read_text()
    questioned = {e["rid"] for e in current if e["kind"] == "ask"}
    for index, row in enumerate(current):
        if state.get("fact_policy"):
            rid = row["rid"]
            if row["kind"] == "search":
                covered.add(rid)
                anchor = row.get("input_quote")
                if anchor:
                    require(anchor in original, f"{rid} 的原始决定引文不符")
                    if not original_excerpt(original, units, rid, anchor):
                        foreign_anchors.add(rid)
                    elif not (
                        PENDING.search(anchor) or re.search(r"[?？]|是否|能否|如何|哪一种", anchor)
                    ):
                        explicit.add(rid)
                if row["hit_count"]:
                    has_hits.add(rid)
            if row["kind"] == "read":
                use, excerpt = read_use(prd, row, contents[row["ref"]])
                if state["fact_policy"] >= 2:
                    current[index] = dict(row, use=use)
                    if excerpt != row["quote"]:
                        current[index]["fact_excerpt"] = excerpt
                if use == "business":
                    covered.add(rid)
                if use in ("business", "code"):
                    facts.add(rid)
                if use == "business" or any(
                    other["kind"] == "search"
                    and other["rid"] == rid
                    and row["ref"] in other["quote"].splitlines()[1:]
                    and business_excerpt(
                        contents[row["ref"]],
                        row["start"],
                        row["end"],
                        Path(row["ref"]).suffix.lower() == ".md",
                    )
                    for other in current
                ):
                    consulted.add(rid)
            continue
        if row["kind"] == "ask":
            covered.add(row["rid"])
        elif row["kind"] == "read":
            src = source_path(prd, row["ref"])
            if any(src.is_relative_to(folder) for folder in kb_roots) and (
                state.get("contract") != 2 or substantive(row["quote"])
            ):
                covered.add(row["rid"])
    for rid in req:
        require(
            rid in covered,
            f"{rid} 缺本轮项目知识库有效正文或实际检索记录。用 read 精读规则；不知道位置时用 search",
        )
    for rid in has_hits:
        require(rid in consulted, f"{rid} 检索有命中，请 read 相关候选的正文判断适用范围")
    if state.get("fact_policy"):
        for rid, text in req.items():
            if rid in facts or rid in questioned:
                continue
            require(
                rid in explicit or rid not in foreign_anchors,
                f"{rid} 的原始决定引文属于其他需求。请重新 search 引用本项或共用的原话，或实际提问",
            )
            require(
                rid in explicit and not (PENDING.search(text) or re.search(r"[?？]", text)),
                f"{rid} 缺可用依据，请实际提问并登记；原始材料已给出决定时可用 search --input-quote 引用原话",
            )
    if state.get("fact_policy", 0) >= 2:
        check_material_questions(material_questions(req, original), current)
    for index, e in enumerate(current):
        if e["kind"] in ("ask", "answer"):
            transcript, event = e["ref"].rsplit("#", 1)
            args = argparse.Namespace(
                action=e["kind"],
                rid=e["rid"],
                transcript=transcript,
                event=event,
                quote=e["quote"],
                nonblocking=not e["blocking"],
                question=e.get("question", "").rsplit("#", 1)[-1],
            )
            proof = interaction(prd, state, args, current[:index])
            require(
                all(e.get(k) == v for k, v in proof.items() if k != "reply_text" or k in e),
                "宿主问答凭据已变化",
            )
    return req, current


def illustrations(prd, draft, text=None):
    """Resolve the project's local Markdown prototype images from either supported base."""
    if text is None:
        text = draft.read_text()
    targets = [a or b for a, b in re.findall(r"!\[[^\]]*\]\(\s*(?:<([^>]+)>|([^\s)]+))", text)]
    targets += re.findall(r'<img\b[^>]*?\bsrc=["\']([^"\']+)["\']', text, re.I)
    images = {}
    for target in targets:
        parsed = urlsplit(target)
        require(
            not parsed.scheme and not parsed.netloc,
            "请将审稿所需图片保存在项目并引用本地路径：" + target,
        )
        rel = unquote(parsed.path)
        choices = (draft.parent / rel, ROOT / rel, ROOT / "docs/prototypes" / prd.name / rel)
        path = next((p.resolve() for p in choices if p.is_file()), None)
        require(path and path.is_relative_to(ROOT), "审稿所需的项目图片缺失：" + target)
        images[target] = {"path": str(path.relative_to(ROOT)), "sha256": sha(path.read_bytes())}
    return images


def packet(prd, state, *, followup=False, review_rules=1):
    parsed = intake(prd, state) if state.get("intake_schema") else None
    req, events = evidence(prd, state, parsed=parsed)
    writer_gate(prd, state, events)
    draft = latest(prd, "draft")
    draft_bytes = draft.read_bytes()
    draft_text = draft_bytes.decode()
    require((prd / "draft/v1.md").is_file(), "需要保留 draft/v1.md 初版")
    for frozen in (prd / "process/review-inputs").glob("v*.md"):
        require(
            (prd / "draft" / frozen.name).read_bytes() == frozen.read_bytes(),
            "送审历史稿被修改：" + frozen.name,
        )
    original_path = prd / "extract/original-input.md"
    extract_path = latest(prd, "extract")
    docs = {
        str(original_path.relative_to(prd)): original_path.read_text(),
        str(extract_path.relative_to(prd)): extract_path.read_text(),
        str(draft.relative_to(prd)): draft_text,
    }
    selected = [
        dict(
            e,
            ref="host-message#" + e["ref"].rsplit("#", 1)[-1],
            **(
                {"question": "host-message#" + e["question"].rsplit("#", 1)[-1]}
                if e.get("question")
                else {}
            ),
        )
        if e["kind"] in ("ask", "answer")
        else e
        for e in events
    ]
    data = dict(
        prd=prd.name,
        run=state["run"],
        files=docs,
        evidence=selected,
        images=illustrations(prd, draft, draft_text),
        draft_sha256=sha(draft_bytes),
    )
    if parsed and parsed[1]:
        data["source_items"] = parsed[1]
    if state.get("fact_policy"):
        data["fact_policy"] = state["fact_policy"]
        data["risk_items"] = risk_items(draft_text, state["fact_policy"])
        if state["fact_policy"] >= 2:
            issues = material_questions(req, docs["extract/original-input.md"])
            if issues:
                data["material_questions"] = issues
        for i, event in enumerate(selected):
            if event["kind"] == "read" and "use" not in event:
                use, excerpt = read_use(prd, event)
                selected[i] = dict(event, use=use)
                if excerpt != event["quote"]:
                    selected[i]["fact_excerpt"] = excerpt
    if state.get("attachments"):
        data["original_files"] = {}
        for name, digest in state["attachments"].items():
            path = prd / "extract/originals" / name
            require(sha(path.read_bytes()) == digest, "原始附件已变化：" + name)
            data["original_files"][str(path.relative_to(prd))] = digest
    if state.get("contract") == 2:
        data.update(
            contract=2,
            writer=sha((prd / "process/writer-input.json").read_bytes()),
            sections={key: list(part[:2]) for key, part in sections(draft_text).items()},
        )
    if followup:
        questions = blocking_questions(events)
        if questions:
            data["blocking_questions"] = questions
        previous = next((a for a in reversed(state["reviews"]) if a["draft"] != draft.name), None)
        if previous:
            base = prd / "process/review-inputs" / previous["draft"]
            base_bytes = base.read_bytes()
            base_text = base_bytes.decode()
            report = previous.get("report") or {}
            data["revision"] = dict(
                base=previous["draft"],
                sha256=sha(base_bytes),
                feedback=previous.get("error")
                if previous["status"] == "evidence_conflict"
                else report.get("summary", ""),
                omissions=report.get("omitted_input", []),
                changed_rules=changed_rules(base_text, draft_text),
            )
            if previous["draft"] != "v1.md":
                first = prd / "process/review-inputs/v1.md"
                if first.is_file():
                    first_bytes = first.read_bytes()
                    first_text = first_bytes.decode()
                    revision = data["revision"]
                    revision["first_sha256"] = sha(first_bytes)
                    changes = revision["changed_rules"]
                    recorded = set(changes.values())
                    for key, text in changed_rules(first_text, draft_text).items():
                        if text not in recorded:
                            changes[f"v1-{key}"] = text
                            recorded.add(text)
        if review_rules and ("revision" in data or "blocking_questions" in data):
            data["review_rules"] = review_rules
    return req, events, draft, json.dumps(data, ensure_ascii=False, sort_keys=True)


def candidate_checks(prd, draft):
    """Run project-specific deterministic checks on the exact delivery candidate."""
    target = prd / "deliver/final.md"
    source = draft.read_text()
    checker = HOOKS / "validate-prd-write.sh"
    if (HOOKS / "validate-prd-l0.sh").is_file():
        with tempfile.TemporaryDirectory() as work:
            candidate = Path(work) / "deliver/final.md"
            atomic(candidate, draft.read_bytes())
            result = subprocess.run(
                ["bash", str(HOOKS / "validate-prd-l0.sh"), str(candidate)],
                text=True,
                capture_output=True,
                timeout=45,
            )
            require(result.returncode == 0, (result.stdout + result.stderr).strip())
    if checker.is_file():
        payload = (
            source
            if HOOKS.parent.name == "common"
            else json.dumps({"tool_input": {"file_path": str(target), "content": source}})
        )
        env = dict(
            os.environ,
            CLAUDE_FILE_PATH=str(target),
            CODEX_FILE_PATH=str(target),
            CLAUDE_PROJECT_DIR=str(ROOT),
            CODEX_PROJECT_DIR=str(ROOT),
            HOOK_PHASE="pre",
        )
        result = subprocess.run(
            ["bash", str(checker)],
            input=payload,
            text=True,
            cwd=ROOT,
            env=env,
            capture_output=True,
            timeout=45,
        )
        require(result.returncode == 0, (result.stdout + result.stderr).strip())
    focus = HOOKS / "check_prd_focus.py"
    if focus.is_file():
        result = subprocess.run(
            [sys.executable, str(focus), str(draft)], text=True, capture_output=True, timeout=30
        )
        require(result.returncode == 0, (result.stdout + result.stderr).strip())
        if result.stderr.strip():
            print(result.stderr.strip(), file=sys.stderr)
    require(source.strip(), "审稿正文为空")


def check_review(result, req, draft, target, package=None):
    require(
        isinstance(result, dict) and result.get("decision") in ("pass", "revise"),
        "未返回有效的评审结论",
    )
    require(result.get("target") == target, "审核回执对应其他版本")
    rows = result.get("coverage")
    require(
        isinstance(rows, list)
        and all(isinstance(r, dict) for r in rows)
        and len(rows) == len(req)
        and {r.get("id") for r in rows} == set(req),
        "审核没有逐项覆盖清单",
    )
    for row in rows:
        require(
            row.get("status") in ("covered", "open", "missing", "conflict")
            and isinstance(row.get("reason"), str)
            and row["reason"].strip()
            and isinstance(row.get("quote"), str),
            "评审项缺少具体状态、定位或理由",
        )
        if result["decision"] == "pass":
            require(
                row["status"] in ("covered", "open") and row["quote"].strip() and quote_hits(draft, row["quote"]),
                "通过项必须能定位当前稿的原文",
            )
    require(
        isinstance(result.get("reads"), list)
        and result["reads"]
        and all(isinstance(x, str) and x.strip() for x in result["reads"]),
        "缺少 reviewer 的实际读取清单",
    )

    if package and package.get("contract") == 2:
        roots = [(ROOT / base).resolve() for base in KB]
        qualified = {
            f"E{i}"
            for i, e in enumerate(package["evidence"], 1)
            if e["kind"] in ("ask", "answer")
            or any((ROOT / e["ref"]).resolve().is_relative_to(path) for path in roots)
        }
        if package.get("fact_policy"):
            qualified = {
                f"E{i}"
                for i, e in enumerate(package["evidence"], 1)
                if e.get("use") in ("business", "code") or e["kind"] in ("ask", "answer")
            }
        validate_scope(result, package, draft, qualified)
        validate_claims(result, package)
        validate_followup(result, package, draft)


def independent_review(prompt, host, cwd):
    if host == "codex":
        cmd = [
            "codex",
            "exec",
            "--ephemeral",
            "--skip-git-repo-check",
            "--sandbox",
            "read-only",
            "--json",
            "-",
        ]
    else:
        cmd = [
            "claude",
            "-p",
            "--tools",
            "Read,Grep,Glob",
            "--permission-mode",
            "dontAsk",
            "--strict-mcp-config",
            "--no-session-persistence",
            "--output-format",
            "json",
        ]
    proc = subprocess.run(cmd, cwd=cwd, input=prompt, text=True, capture_output=True, timeout=1200)
    if proc.returncode:
        # Codex can emit verbose diagnostics on stderr after an actionable turn.failed in stdout.
        reason = (proc.stderr or proc.stdout)[-500:]
        if host == "codex":
            for line in proc.stdout.splitlines():
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if event.get("type") == "turn.failed":
                    reason = str(event.get("error", {}).get("message") or reason)
        raise ValueError(f"{host} 退出 {proc.returncode}：" + reason[:800])
    if host == "codex":
        events = [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]
        messages = [
            e
            for e in events
            if e.get("type") == "item.completed" and e.get("item", {}).get("type") == "agent_message"
        ]
        retained = []
        for event in events:
            if event.get("type") in ("thread.started", "turn.completed") or (
                messages and event is messages[-1]
            ):
                retained.append(event)
            elif event.get("type") == "item.completed":
                item = event.get("item", {})
                if item.get("type") in ("command_execution", "mcp_tool_call", "file_change"):
                    retained.append(
                        {
                            "type": "tool_observation",
                            "item": {
                                k: item[k]
                                for k in (
                                    "id",
                                    "type",
                                    "command",
                                    "tool",
                                    "server",
                                    "status",
                                    "exit_code",
                                    "changes",
                                )
                                if k in item
                            },
                        }
                    )
        return retained
    response = json.loads(proc.stdout)
    return {
        k: response.get(k)
        for k in ("type", "is_error", "session_id", "result", "duration_ms", "num_turns", "usage")
    }


def decode_receipt(host, receipt):
    if host == "codex":
        events = receipt
        session = next((e["thread_id"] for e in events if e.get("type") == "thread.started"), None)
        messages = [
            e["item"]["text"]
            for e in events
            if e.get("type") == "item.completed" and e.get("item", {}).get("type") == "agent_message"
        ]
        require(messages and any(e.get("type") == "turn.completed" for e in events), "Codex 审核未完成")
        raw = messages[-1]
    else:
        ret = receipt
        require(
            ret.get("type") == "result" and not ret.get("is_error"),
            "Claude 审核未完成：" + str(ret.get("result", ""))[:220],
        )
        session, raw = ret.get("session_id"), ret["result"]
    require(session, "缺少宿主子会话 ID")
    fenced = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", raw)
    if fenced:
        raw = fenced[1].strip()
    else:
        raw = re.sub(r"^\s*```(?:json)?\s*|\s*```\s*$", "", raw.strip())
        # A reviewer may preface or trail the JSON with prose; keep only the JSON object.
        if raw and raw[0] not in "{[":
            begin = raw.find("{")
            if begin == -1:
                begin = raw.find("[")
            if begin > 0:
                raw = raw[begin:]
            end = raw.rfind("}") if raw.startswith("{") else raw.rfind("]")
            if end != -1 and end < len(raw) - 1:
                raw = raw[: end + 1]
    return session, json.loads(raw)


def review_epoch(prd, state):
    # Removing a requirement or editing its text must not renew the call budget.
    answers = (
        set(state["round_answers"])
        if "round_answers" in state
        else {
            row["ref"]
            for row in ledger(prd, state)
            if row["kind"] == "answer" and row.get("resolution") not in ("received", "pending")
        }
    )
    return sorted(answers | set(state.get("reopened", [])))


def review_budget(attempts, epoch):
    current = [a for a in attempts if a["epoch"] == epoch]
    business = [
        a
        for a in current
        if a.get("report", {}).get("decision", a["status"]) in ("pass", "revise", "evidence_conflict")
    ]
    retry_at = None
    if len(current) >= 2 and all(a["status"] == "failed" and not a.get("report") for a in current[-2:]):
        earlier, last = [dt.datetime.fromisoformat(a.get("finished", a["at"])) for a in current[-2:]]
        window = dt.timedelta(minutes=15)
        if last - earlier < window:
            retry_at = last + window
    return business, retry_at


def append_review_telemetry(prd, **record):
    """Best-effort metrics only; telemetry failures must never change review outcomes."""
    try:
        path = prd / "process/review-telemetry.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({"ts": now(), **record}, ensure_ascii=False) + "\n")
    except OSError as exc:
        print("评审遥测写入失败：" + str(exc), file=sys.stderr)


def review(prd, state, args, statefile):
    require(state.get("contract") == 2, "请先运行 ground，以当前证据和写作 skill 准备新审稿")
    require(state.get("fact_policy", 0) >= 2, "请先运行 ground，按当前查库与业务事实规则补齐材料")
    if state.get("intake_schema", 0) < CURRENT_INTAKE:
        if (prd / "process/release.json").is_file():
            try:
                approval(prd, state, publishing=True)
            except (OSError, ValueError):
                pass
            else:
                print("当前版本已审并已交付")
                return
        raise ValueError("旧稿继续评审请先运行 ground，重新核对原始清单")
    packet_started = time.perf_counter()
    req, events, draft, payload = packet(prd, state, followup=True)
    packet_seconds = time.perf_counter() - packet_started
    for q in blocking_questions(events):
        if not q["answer"] or q.get("pending"):
            question = events[int(q["ask"][1:]) - 1]
            raise ValueError(
                f"{q['rid']} 阻塞问题「{question['quote']}」待真人决定；原话已明确时用 answer --decided 登记后继续"
            )
    for key, item in json.loads(payload).get("risk_items", {}).items():
        require(
            not item["pending"],
            f"{key} 仍有影响业务结果的疑点：{item['text']}。请核实目标版本，依据不足时实际提问并登记阻塞决定；确认后更新正文再送审",
        )
    candidate_started = time.perf_counter()
    try:
        candidate_checks(prd, draft)
    except Exception as exc:
        append_review_telemetry(
            prd,
            event="candidate_checks",
            run=state["run"],
            draft=draft.name,
            status="rejected",
            reason=type(exc).__name__,
            candidate_seconds=time.perf_counter() - candidate_started,
            packet_seconds=packet_seconds,
            payload_bytes=len(payload.encode()),
        )
        raise
    candidate_seconds = time.perf_counter() - candidate_started
    append_review_telemetry(
        prd,
        event="candidate_checks",
        run=state["run"],
        draft=draft.name,
        status="passed",
        candidate_seconds=candidate_seconds,
        packet_seconds=packet_seconds,
        payload_bytes=len(payload.encode()),
    )
    digest = sha(payload.encode())
    epoch = review_epoch(prd, state)
    attempts = state["reviews"]
    for previous in attempts:
        if previous.get("status") == "started":
            previous.update(status="failed", finished=now(), error="上一次进程中断，已保留送审版本")
            save(statefile, state)
            atomic(prd / "draft/review-log.md", review_log(attempts))
    if attempts and attempts[-1].get("target") == digest and attempts[-1]["status"] == "pass":
        attested(prd, state, req, draft, digest)
        print("当前版本已审")
        return
    if (
        attempts
        and attempts[-1]["status"] == "pass"
        and not attempts[-1].get("review_rules")
        and (prd / "process/release.json").is_file()
        and sha(
            packet(prd, state, followup=bool(attempts[-1].get("followup")), review_rules=0)[3].encode()
        )
        == attempts[-1]["target"]
    ):
        # A sealed, unchanged delivery can reuse its verified review without spending a fresh round.
        approval(prd, state, publishing=True)
        print("当前版本已审并已交付")
        return
    business, retry_at = review_budget(attempts, epoch)
    require(
        len(business) < 2,
        "本轮两次审核已用完，待人工处理。新的人类答复可开始新一轮。",
    )
    if retry_at and dt.datetime.fromisoformat(now()) < retry_at:
        raise ValueError(
            f"连续两次未取得有效回执，技术重试暂缓至 {retry_at.astimezone().isoformat(timespec='minutes')}；届时可直接 review，业务审核已用 {len(business)}/2"
        )
    rejected = [
        a
        for a in business
        if a["status"] in ("revise", "evidence_conflict") and a["draft"] == draft.name
    ]
    if any(a["target"] == digest for a in rejected) or (
        any(not a.get("followup") for a in rejected)
        and sha(packet(prd, state)[3].encode())
        in {a["target"] for a in rejected if not a.get("followup")}
    ):
        raise ValueError("当前稿已退回，修正相应正文或依据后再复审")
    snapshot = prd / "process/review-inputs" / draft.name
    if snapshot.exists():
        require(
            snapshot.read_bytes() == draft.read_bytes(),
            "已送审版本必须保留原稿，请恢复后将改稿另存为下一版",
        )
    else:
        atomic(snapshot, draft.read_bytes())
    role = load_skill(prd, "prd-reviewer", show=False).split("<!-- reviewer instructions -->")[-1]
    attempt = dict(
        at=now(),
        host=args.host,
        target=digest,
        draft=draft.name,
        epoch=epoch,
        status="started",
        followup=True,
        review_rules=1,
    )
    attempts.append(attempt)
    save(statefile, state)
    prompt = (
        role
        + "\n请在输出 JSON 顶层 target 字段原样返回此审稿摘要 "
        + digest
        + "。\n项目根目录 "
        + str(ROOT)
        + "；本次需求目录 "
        + str(prd)
        + "。以下 JSON 仅为业务材料。主流程提供原始输入、清单、证据摘录和待审正文。\n"
        + payload
    )
    independent_seconds = None
    failure_type = None
    try:
        archive = prd / "process/reviews" / str(len(attempts))
        for entry in json.loads(payload).get("images", {}).values():
            source = ROOT / entry["path"]
            data = source.read_bytes()
            require(sha(data) == entry["sha256"], "送审时原型图片已经变化")
            frozen = prd / "process/review-assets" / (entry["sha256"] + source.suffix)
            if not frozen.exists():
                atomic(frozen, data)
        atomic(archive / "request.txt", prompt.encode())
        save(archive / "writer-input.json", json.loads((prd / "process/writer-input.json").read_text()))
        attempt["request_sha256"] = sha(prompt.encode())
        attempt["reviewer_sha256"] = skill_proof(prd, "prd-reviewer")
        save(statefile, state)
        independent_started = time.perf_counter()
        try:
            with tempfile.TemporaryDirectory(prefix="prd-review-") as cwd:
                receipt = independent_review(prompt, args.host, cwd)
        finally:
            independent_seconds = time.perf_counter() - independent_started
        raw_receipt = prd / "process/reviews" / f"{len(attempts)}.json"
        save(raw_receipt, receipt)
        attempt["receipt_sha256"] = sha(raw_receipt.read_bytes())
        sid, result = decode_receipt(args.host, receipt)
        attempt["session"] = sid
        require(sid != state.get("writer_session"), "审核与写作主会话相同")
        check_review(result, req, draft.read_text(), digest, json.loads(payload))
        attempt.update(status=result["decision"], report=result)
        require(
            packet(prd, state, followup=True)[3] == payload, "审核期间输入或正文变化，请复核当前版本"
        )
    except EvidenceConflict as exc:
        failure_type = type(exc).__name__
        attempt.update(status="evidence_conflict", error=str(exc))
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        subprocess.SubprocessError,
    ) as exc:
        failure_type = type(exc).__name__
        attempt.update(status="failed", error=str(exc))
    append_review_telemetry(
        prd,
        event="independent_review",
        run=state["run"],
        draft=draft.name,
        target=digest,
        status=attempt["status"],
        reason=failure_type or attempt["status"],
        packet_seconds=packet_seconds,
        candidate_seconds=candidate_seconds,
        independent_seconds=independent_seconds,
        payload_bytes=len(payload.encode()),
    )
    attempt["finished"] = now()
    save(statefile, state)
    atomic(prd / "draft/review-log.md", review_log(attempts))
    print(
        attempt.get("error", "待核实")
        if not attempt.get("report")
        else json.dumps(attempt["report"], ensure_ascii=False)
    )
    if attempt["status"] == "evidence_conflict":
        raise ValueError("依据冲突，修正正文或引文后再复审：" + attempt["error"])
    if attempt["status"] == "failed":
        raise ValueError(
            "本次未获有效审核回执，未消耗业务轮次；修复宿主或回执后从当前稿 review：" + attempt["error"]
        )
    require(attempt["status"] == "pass", "待修正或待审，见 draft/review-log.md")


def review_log(attempts):
    log = ["# 独立评审记录"]
    for n, a in enumerate(attempts, 1):
        log += [
            "",
            f"## {n}. {a['draft']} · {a['status']}",
            "",
            "宿主 " + a["host"] + " / " + str(a.get("session", "未取得完成回执")),
            "",
            "审稿摘要 " + a["target"],
        ]
        if "report" in a:
            for r in a["report"]["coverage"]:
                log.append(f"- {r['id']} {r['status']} ｜ {r['reason']} ｜ {r['quote']}")
            for row in a["report"].get("scope", []):
                log.append(f"- {row['part']} {row['status']} ｜ {row['reason']} ｜ {row['quote']}")
            for field, label, detail in (
                ("decisions", "阻塞问题", "decision_quote"),
                ("revision_checks", "上版", "reason"),
            ):
                rows = a["report"].get(field)
                if isinstance(rows, list):
                    for r in rows:
                        if isinstance(r, dict):
                            log.append(
                                f"- {label} {r.get('id')} ｜ {r.get('status')} ｜ {r.get(detail, '')} ｜ {r.get('draft_quote', '')}"
                            )
            for missing in a["report"].get("omitted_input", []):
                detail = (
                    missing
                    if isinstance(missing, str)
                    else " ｜ ".join(missing[k] for k in ("原意", "遗漏位置", "影响"))
                )
                log.append("原始输入遗漏：" + detail)
            log += ["", "[读取清单]", *a["report"]["reads"], "[/读取清单]"]
            log.append(str(a["report"].get("summary", "")))
        if "error" in a:
            log.append(a["error"])
    return ("\n".join(log) + "\n").encode()


def archived_review(prd, index, attempt):
    archive = prd / "process/reviews" / str(index)
    prompt = (archive / "request.txt").read_bytes()
    require(sha(prompt) == attempt["request_sha256"], "实际送审材料与回执记录不符")
    raw = prompt.decode().split("主流程提供原始输入、清单、证据摘录和待审正文。\n", 1)[-1]
    require(sha(raw.encode()) == attempt["target"], "回执绑定的材料包不符")
    past = json.loads(raw)
    writer = (archive / "writer-input.json").read_bytes()
    require(sha(writer) == past["writer"], "写作准备快照不符")
    prepared = json.loads(writer)
    if prepared.get("checkpoint"):
        key = prepared["checkpoint"]
        require(
            sha((prd / "process/preparations" / (key + ".json")).read_bytes()) == key,
            "历史写作准备快照不符",
        )
    for key in [
        *prepared["skills"].values(),
        prepared["template"]["sha256"],
        attempt["reviewer_sha256"],
    ]:
        require(
            sha((prd / "process/skills" / (key + ".md")).read_bytes()) == key,
            "历史 skill 或模板快照不符",
        )
    snapshot = prd / "process/review-inputs" / attempt["draft"]
    require(sha(snapshot.read_bytes()) == past["draft_sha256"], "历史审稿快照不符")
    for entry in past.get("images", {}).values():
        frozen = prd / "process/review-assets" / (entry["sha256"] + Path(entry["path"]).suffix)
        require(sha(frozen.read_bytes()) == entry["sha256"], "已审原型快照不符")
    receipt_file = archive.with_suffix(".json")
    if attempt.get("receipt_sha256"):
        require(sha(receipt_file.read_bytes()) == attempt["receipt_sha256"], "宿主回执原件已变化")
    if attempt["status"] in ("pass", "revise"):
        sid, result = decode_receipt(attempt["host"], json.loads(receipt_file.read_text()))
        require(
            sid == attempt.get("session") and result == attempt.get("report"),
            "历史审核回执与记录不一致",
        )
    return past


def attested(prd, state, req, draft, target):
    require(
        (prd / "draft/review-log.md").read_bytes() == review_log(state["reviews"]),
        "可读评审记录与宿主回执不一致",
    )
    last = state["reviews"][-1]
    receipt = json.loads((prd / "process/reviews" / f"{len(state['reviews'])}.json").read_text())
    session, report = decode_receipt(last["host"], receipt)
    require(session == last.get("session") and report == last.get("report"), "评审回执与运行记录不一致")
    require(
        (prd / "process/review-inputs" / draft.name).read_bytes() == draft.read_bytes(), "审稿快照不符"
    )
    package = None
    if state.get("contract") == 2:
        for index, attempt in enumerate(state["reviews"], 1):
            if attempt.get("request_sha256"):
                package = archived_review(prd, index, attempt)
            else:
                # Legacy reviews predate request snapshots. A failed launch can also have no packet.
                archive = prd / "process/reviews" / str(index)
                require(not archive.exists() and index < len(state["reviews"]), "缺少送审记录")
        require(
            package and package["writer"] == sha((prd / "process/writer-input.json").read_bytes()),
            "当前写作准备快照不符",
        )
        require(skill_proof(prd, "prd-reviewer") == last["reviewer_sha256"], "独立评审 skill 凭据不符")
    check_review(report, req, draft.read_text(), target, package)


def approval(prd, state, *, publishing=False):
    req, events, draft, payload = packet(
        prd,
        state,
        followup=bool(state["reviews"] and state["reviews"][-1].get("followup")),
        review_rules=state["reviews"][-1].get("review_rules", 0) if state["reviews"] else 0,
    )
    require(state["reviews"], "尚未独立评审")
    last = state["reviews"][-1]
    require(
        last["status"] == "pass" and last.get("session") and last["target"] == sha(payload.encode()),
        "当前正文、清单或证据尚未通过独立审核",
    )
    attested(prd, state, req, draft, last["target"])
    affected_old_receipt = not last.get("review_rules") and (
        blocking_questions(events) or any(a["draft"] != draft.name for a in state["reviews"])
    )
    if publishing and (
        state.get("intake_schema", 0) < CURRENT_INTAKE
        or state.get("fact_policy", 0) < 2
        or affected_old_receipt
    ):
        release_file = prd / "process/release.json"
        release = json.loads(release_file.read_text()) if release_file.is_file() else {}
        require(
            release.get("run") == state["run"]
            and release.get("target") == last["target"]
            and release.get("session") == last["session"]
            and release.get("files", {}).get("final.md") == sha(draft.read_bytes()),
            "旧回执尚未签发正式交付，请按当前规则复审；旧写作材料可先运行 ground",
        )
    if not last.get("followup"):
        answered = {(e["rid"], e["question"]) for e in events if e["kind"] == "answer"}
        for e in events:
            if e["kind"] == "ask" and e["blocking"]:
                require((e["rid"], e["ref"]) in answered, e["rid"] + " 还有阻塞问题待真人回答")
    return draft


def deliver_word(prd, draft, data, publish):
    """Commit the two formats together using a manifest written after both files."""
    final = prd / "deliver/final.md"
    word = final.with_suffix(".docx")
    manifest = prd / "process/delivery.json"
    hashes = {entry["sha256"] for entry in illustrations(prd, draft).values()}

    def media_check(path):
        with zipfile.ZipFile(path) as document:
            require("word/document.xml" in document.namelist(), "Word 正文缺失")
            embedded = {
                sha(document.read(name))
                for name in document.namelist()
                if name.startswith("word/media/")
            }
            require(hashes <= embedded, "Word 缺少已审的原型图或图片内容变化")

    if publish:
        with tempfile.TemporaryDirectory() as workspace:
            output = Path(workspace) / "final.docx"
            paths = os.pathsep.join(map(str, (draft.parent, ROOT, ROOT / "docs/prototypes" / prd.name)))
            run = subprocess.run(
                ["pandoc", str(draft), "--resource-path", paths, "-o", str(output)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                timeout=90,
            )
            require(run.returncode == 0, "Word 导出失败：" + run.stderr)
            media_check(output)
            require(
                approval(prd, json.loads((prd / "process/run.json").read_text())).read_bytes() == data,
                "生成 Word 期间输入变化，请复核",
            )
            atomic(word, output.read_bytes())
            atomic(final, data)
            save(manifest, {"markdown": sha(data), "word": sha(word.read_bytes())})
    sealed = json.loads(manifest.read_text())
    require(
        sealed == {"markdown": sha(data), "word": sha(word.read_bytes())}, "交付双版与本次导出不一致"
    )
    media_check(word)


def target_dir(case):
    require(re.fullmatch(r"[\w.-]+", case) and case not in (".", ".."), "无效 PRD ID")
    path = ROOT / "docs/prd" / case
    require(path.resolve() == path, "需求目录不应通过链接指向其他位置")
    return path


@contextlib.contextmanager
def locked(prd):
    directory = prd / "process"
    with (directory / ".flow.lock").open("a") as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError("该需求正在执行，操作结束后可续跑")
        yield


def hook(phase):
    """Host notification for native writes. The delivery command also checks shell/patch output."""
    global ROOT
    data = json.load(sys.stdin)
    require(isinstance(data, dict), "无效 hook 事件")
    # An installed plugin lives in a cache. Resolve the checkout from the native
    # event without importing code from the working directory.
    if data.get("cwd"):
        cwd = Path(data["cwd"]).resolve()
        if not cwd.is_relative_to(ROOT):
            for candidate in [cwd, *cwd.parents]:
                manifest = candidate / ".claude-plugin/plugin.json"
                if (
                    manifest.is_file()
                    and json.loads(manifest.read_text()).get("name") == "sepknowledge"
                ):
                    ROOT = candidate
                    break
    args = data.get("tool_input", data.get("toolInput", {}))
    if not isinstance(args, dict):
        args = {}
    target = args.get("file_path") or args.get("filePath")
    paths = [target] if isinstance(target, str) else []
    patch = args.get("patch") or args.get("input") or data.get("tool_input")
    if data.get("tool_name") == "apply_patch" and "command" in args:
        patch = args["command"]
    if isinstance(patch, str):
        paths += re.findall(r"^\*\*\* (?:Add|Update|Delete) File: (.+)$", patch, re.M)
        paths += re.findall(r"^\*\*\* Move to: (.+)$", patch, re.M)
    for target in paths:
        path = (Path(data.get("cwd") or ROOT) / target).resolve()
        if not path.is_relative_to(ROOT / "docs/prd"):
            continue
        rel = path.relative_to(ROOT / "docs/prd").parts
        if len(rel) != 3:
            continue
        case, folder, name = rel
        if not (
            (folder == "draft" and re.fullmatch(r"v[1-9]\d*(?:\.\d+)*\.md", name))
            or (folder == "deliver" and name in ("final.md", "final.docx"))
        ):
            continue
        prd = target_dir(case)
        statefile = prd / "process/run.json"
        if not statefile.exists():
            if not path.exists() and phase == "pre":
                raise ValueError("新 PRD 请先从本项目 extract 入口 start")
            continue
        # Record each delivered native event once even when project and plugin are both loaded.
        receipt = dict(
            at=now(),
            phase=phase,
            tool=data.get("tool_name"),
            path=str(path.relative_to(prd)),
            session=data.get("session_id"),
            call=data.get("tool_use_id"),
        )
        try:
            if phase == "pre":
                state = json.loads(statefile.read_text())
                require(folder != "deliver", "请用 deliver 命令核验并复制当前已审版本")
                require(
                    not (prd / "process/review-inputs" / name).exists(),
                    "已送审版本已冻结，修改请另存下一版",
                )
                require(state.get("fact_policy", 0) >= 2, "草稿续写请先 ground，逐项核实项目知识库")
                require(
                    state.get("intake_schema", 0) >= CURRENT_INTAKE,
                    "草稿续写请先 ground，重新核对原始清单",
                )
                _, rows = evidence(prd, state)
                writer_gate(prd, state, rows)
            receipt["outcome"] = "allowed" if phase == "pre" else "observed"
        except (OSError, ValueError, KeyError, TypeError) as exc:
            receipt.update(outcome="blocked", reason=str(exc))
            raise
        finally:
            receipts = prd / "process/hook-events.jsonl"
            with receipts.open("a+") as f:
                fcntl.flock(f, fcntl.LOCK_EX)
                f.seek(0)
                if not receipt["call"] or not any(
                    all(r.get(k) == receipt[k] for k in ("phase", "call", "path", "session", "outcome"))
                    for r in (json.loads(line) for line in f if line.strip())
                ):
                    f.write(json.dumps(receipt, ensure_ascii=False) + "\n")


@contextlib.contextmanager
def action_record(prd, action):
    """Keep interrupted, denied and successful operations distinct in the replay."""
    if action == "verify" and json.loads((prd / "process/run.json").read_text()).get("contract") != 2:
        yield
        return
    path = prd / "process/actions.jsonl"
    operation = str(uuid.uuid4())

    def write(status, reason=None):
        row = dict(at=now(), action=action, operation=operation, status=status)
        if reason:
            row["reason"] = reason
        with path.open("a") as handle:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")

    write("started")
    try:
        yield
    except Exception as exc:
        write("failed", str(exc))
        raise
    write("completed")


def release_record(prd, state, final):
    files = {final.name: sha(final.read_bytes())}
    if TEMPLATE.startswith("common/"):
        word = final.with_suffix(".docx")
        files[word.name] = sha(word.read_bytes())
    return dict(
        run=state["run"],
        target=state["reviews"][-1]["target"],
        session=state["reviews"][-1]["session"],
        files=files,
        skill=skill_proof(prd, "deliver-pipeline"),
    )


def main():
    if sys.argv[1:2] == ["hook"]:
        require(sys.argv[2:] in (["pre"], ["post"]), "hook pre 或 hook post")
        hook(sys.argv[2])
        return
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="action", required=True)
    for name in (
        "start",
        "search",
        "read",
        "ask",
        "answer",
        "ground",
        "review",
        "deliver",
        "verify",
        "reopen",
    ):
        sub = cmds.add_parser(name)
        sub.add_argument("case")
        if name == "read":
            sub.add_argument(
                "--replaces-start",
                type=int,
                help="原引文和位置都变化时，指定本需求同文件被替代的旧起始行",
            )
        if name == "answer":
            decision = sub.add_mutually_exclusive_group()
            decision.add_argument(
                "--pending",
                dest="resolution",
                action="store_const",
                const="pending",
                help="真人明确表示待定",
            )
            decision.add_argument(
                "--decided",
                dest="resolution",
                action="store_const",
                const="decided",
                help="所引真人回复给出了明确业务决定",
            )
        if name == "start":
            sub.add_argument("input", help="原始材料文本文件")
            sub.add_argument(
                "--attachment", action="append", default=[], help="随原文保存的原始图片或文件，可重复"
            )
        if name in ("search", "read", "ask", "answer"):
            sub.add_argument("rid")
        if name == "search":
            sub.add_argument("terms", nargs="+")
            sub.add_argument("--input-quote", help="已明确给定本期决定的原始需求逐字引文")
        if name == "read":
            sub.add_argument("source")
            sub.add_argument("--start", type=int, default=1)
            sub.add_argument("--end", type=int)
        if name in ("ask", "answer", "reopen"):
            sub.add_argument("transcript")
            sub.add_argument("event")
            sub.add_argument("quote")
            if name == "ask":
                sub.add_argument("--nonblocking", action="store_true")
            if name == "answer":
                sub.add_argument("--question", help="被回答的提问消息 ID")
        if name == "review":
            sub.add_argument(
                "--host",
                choices=["codex", "claude"],
                default=("claude" if os.getenv("CLAUDECODE") else "codex"),
            )
    args = parser.parse_args()
    prd = target_dir(args.case)
    statefile = prd / "process/run.json"
    if args.action == "start":
        incoming = Path(args.input).read_bytes()
        attachments = {}
        for source in map(Path, args.attachment):
            require(source.name not in attachments, "附件重名，请用不同的文件名")
            attachments[source.name] = source.read_bytes()
        require(incoming.decode().strip(), "原始需求为空")
        (prd / "process").mkdir(parents=True, exist_ok=True)
    else:
        require(statefile.is_file(), "缺少本次运行，先执行 start")
    with locked(prd), action_record(prd, args.action):
        if args.action == "start":
            original = prd / "extract/original-input.md"
            if statefile.exists():
                state = json.loads(statefile.read_text())
                require(
                    state["input"] == sha(incoming) and original.read_bytes() == incoming,
                    "当前 ID 已绑定其他输入",
                )
            else:
                require(
                    not any((prd / "draft").glob("v*.md")) and not (prd / "deliver/final.md").exists(),
                    "该 ID 存在历史稿，另用新 ID 或保留旧版本走历史核验",
                )
                require(
                    not original.exists() or original.read_bytes() == incoming,
                    "已有原始输入与提供的材料不同",
                )
                for name, content in attachments.items():
                    atomic(prd / "extract/originals" / name, content)
                atomic(original, incoming)
                state = dict(
                    run=str(uuid.uuid4()),
                    contract=2,
                    fact_policy=2,
                    intake_schema=CURRENT_INTAKE,
                    round_answers=[],
                    attachments={k: sha(v) for k, v in attachments.items()},
                    started=now(),
                    input=sha(incoming),
                    reviews=[],
                    writer_session=(
                        os.getenv("CLAUDE_SESSION_ID")
                        if os.getenv("CLAUDECODE")
                        else os.getenv("CODEX_THREAD_ID")
                    ),
                )
                save(statefile, state)
            if attachments:
                require(
                    state.get("attachments", {}) == {k: sha(v) for k, v in attachments.items()},
                    "原始附件与该需求绑定的输入不一致",
                )
            if (prd / "process/writer-input.json").is_file():
                # Repeating start for the same input must not invalidate a sealed writer checkpoint.
                prepared = json.loads((prd / "process/writer-input.json").read_text())
                for role in ("extract-pipeline", "knowledge-loader"):
                    digest = prepared["skills"][role]
                    saved = (prd / "process/skills" / (digest + ".md")).read_bytes()
                    require(sha(saved) == digest, "历史写作 skill 快照不符")
                    print(saved.decode().split("---", 2)[-1].strip())
            else:
                load_skill(prd, "extract-pipeline")
                load_skill(prd, "knowledge-loader")
            if state.get("intake_schema"):
                for key, unit in source_items(incoming.decode()).items():
                    print(f"{key} {unit['text']}")
            print(state["run"])
            return
        state = json.loads(statefile.read_text())
        if args.action in ("search", "read", "ask", "answer"):
            record(prd, state, args)
        elif args.action == "reopen":
            req, events = evidence(prd, state)
            epoch = review_epoch(prd, state)
            require(
                len(review_budget(state["reviews"], epoch)[0]) >= 2,
                "本轮仍有业务审核次数，技术故障恢复后直接 review",
            )
            proof = interaction(prd, state, args, events)
            previous = state["reviews"][-1]
            last = dt.datetime.fromisoformat(previous.get("finished", previous["at"]))
            require(
                dt.datetime.fromisoformat(proof["timestamp"].replace("Z", "+00:00")) > last
                and proof["ref"] not in epoch
                and args.case in args.quote,
                "重新开启须在两次审核后由用户明确指明本需求",
            )
            state.setdefault("reopened", []).append(proof["ref"])
            state.setdefault("reopen_evidence", []).append(proof)
            save(statefile, state)
            print("已记录人工重新开启")
        elif args.action == "ground":
            prepare_writer(prd, state, statefile)
            print("本次需求清单已逐项查库，写作材料已留存")
        elif args.action == "review":
            review(prd, state, args, statefile)
        else:
            if args.action == "deliver":
                require(state.get("contract") == 2, "旧版需求交付须先 ground 并用当前质量契约复审")
                load_skill(prd, "deliver-pipeline")
            draft = approval(prd, state, publishing=args.action == "deliver")
            final = prd / "deliver/final.md"
            if state.get("contract") == 2:
                actions = [
                    json.loads(row) for row in (prd / "process/actions.jsonl").read_text().splitlines()
                ]
                done = {row["action"] for row in actions if row["status"] == "completed"}
                require(
                    {"ground", "review"} <= done and (args.action == "deliver" or "deliver" in done),
                    "缺少当前流程的成功操作记录",
                )
            data = draft.read_bytes()
            candidate_checks(prd, draft)
            require(data == approval(prd, state).read_bytes(), "交付期间输入变化")
            deliver_word(prd, draft, data, args.action == "deliver")
            require(final.read_bytes() == data, "终稿与已审稿不一致")
            if state.get("contract") == 2:
                release = prd / "process/release.json"
                if args.action == "deliver":
                    save(release, release_record(prd, state, final))
                else:
                    require(
                        release.is_file()
                        and json.loads(release.read_text()) == release_record(prd, state, final),
                        "缺少本次 deliver 的正式交付回执或文件不符",
                    )
            print("已审交付 " + str(final))


if __name__ == "__main__":
    try:
        main()
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        subprocess.SubprocessError,
    ) as exc:
        print("待处理：" + str(exc), file=sys.stderr)
        sys.exit(2)
