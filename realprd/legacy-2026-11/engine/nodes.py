"""
真节点 —— writer/gate 分离的结果导向 RealPRD 图节点。

每个 phase 展开成两步：
1. writer：spawn Claude Code，按 RealPRD 硬规则调用对应 card-* skill 产出 artifact。
2. gate：spawn Codex（若本机有 codex CLI；否则退回 Claude 的独立 gate prompt），只判断产物是否足以推进目标。

门禁不再以“是否严格执行某些过程指令”为核心，而是回答一个问题：
当前产物能不能让 PRD 目标合理进入下一阶段？
"""
from __future__ import annotations
import json
import shutil
import subprocess
from pathlib import Path

from langgraph.types import interrupt

from state import (
    PRDState,
    Gate,
    Artifact,
    OpenQuestion,
    HistoryEntry,
    Finding,
    FrameworkSignal,
)

REPO = Path(__file__).resolve().parent.parent

_ARTIFACT_GLOB = {
    "extract": ("extract", "v*.md"),
    "design": ("design", "feature-list-v*.md"),
    "draft": ("draft", "v*.md"),
    "deliver": ("deliver", "final.md"),
}

PHASES = ["extract", "design", "draft", "deliver"]

GATE_NAMES = {
    "design": "design_outcome_gate",
    "draft": "draft_outcome_gate",
    "deliver": "deliver_outcome_gate",
}

LEGACY_GATE_NAMES = {
    "design": "design_reviewed",
    "draft": "draft_reached_L1",
    "deliver": "deliver_verified",
}

WRITER_SKILLS = {
    "extract": "card-extract-pipeline",
    "design": "card-solution-design",
    "draft": "card-draft-pipeline",
    "deliver": "card-deliver-pipeline",
}

GATE_SKILLS = {
    "design": "card-solution-reviewer",
    "draft": "card-prd-reviewer",
    "deliver": "card-prd-reviewer",
}

ARTIFACT_HINTS = {
    "extract": "docs/prd/PRD-2026-0XX/extract/v1.md",
    "design": "docs/prd/PRD-2026-0XX/design/feature-list-v1.md",
    "draft": "docs/prd/PRD-2026-0XX/draft/v1.md",
    "deliver": "docs/prd/PRD-2026-0XX/deliver/final.md",
}

PHASE_DESC = {
    "extract": "Phase 1 需求提取：从输入材料形成需求池、改动点、问题点，并识别是否还有阻塞 PM 决策",
    "design": "Phase 1.5 产品方案：把已收敛需求池拆成产品级 feature list",
    "draft": "Phase 2 PRD 正文：按 feature list 写产品级 PRD 正文",
    "deliver": "Phase 3 交付版：从 draft 裁剪出可交付 PRD",
}

UPSTREAM = {
    "design": "extract",
    "draft": "design",
    "deliver": "draft",
}


# 读取清单要求：spawn 出的 agent 走 JSON schema 回报，容易只回结论、跳过磁盘产物里的读取清单。
# 这段强制它按 card-* skill 的收尾约定，把"读了哪些文件+每条结论基于哪个文件"落到产物/评审文件里，
# 让事后复盘能把"查了什么 → 得出什么"连起来，而不是靠 transcript 还原猜测。
_READ_MANIFEST_REQUIREMENT = (
    "【读取清单·复盘用】你在独立进程里工作，主流程看不到你读了哪些文件。"
    "务必遵守所调 skill 的「读取清单」收尾约定：在你落盘的产物文件（PRD 正文除外——正文保持业务语言，"
    "清单写进对应的评审/审计文件如 review-log.md / review-v{N}.md / 本阶段评审报告）末尾，"
    "附一份读取清单，列出①实际读过的知识库/模板文件全路径 ②实际查过的代码/事实文件 "
    "③每条重要结论分别基于上面哪个文件。没读到的写\"无\"，不要编造。\n"
)


def _latest_artifact(prd_id: str, phase: str):
    """查某 phase 最新产物文件。返回 (相对仓库根路径, 版本号) 或 None。"""
    sub, pat = _ARTIFACT_GLOB[phase]
    d = REPO / "docs" / "prd" / prd_id / sub
    files = [f for f in d.glob(pat) if not f.name.startswith("_")]
    if not files:
        return None

    def ver(f):
        import re
        m = re.search(r"v(\d+)", f.stem)
        return int(m.group(1)) if m else 1

    latest = max(files, key=ver)
    return (str(latest.relative_to(REPO)), ver(latest))


def _json_schema_arg(schema: dict) -> list[str]:
    return ["--output-format", "json", "--json-schema", json.dumps(schema, ensure_ascii=False)]


def _parse_claude_json(stdout: str) -> dict:
    envelope = json.loads(stdout)
    if isinstance(envelope.get("structured_output"), dict):
        return envelope["structured_output"]
    result = envelope.get("result", envelope)
    return json.loads(result) if isinstance(result, str) else result


def _parse_any_json(stdout: str) -> dict:
    """解析 agent 输出的 JSON；兼容 claude 信封、纯 JSON、以及前后带文本的 JSON。"""
    try:
        return _parse_claude_json(stdout)
    except Exception:
        pass
    text = stdout.strip()
    try:
        return json.loads(text)
    except Exception:
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            return json.loads(text[start:end + 1])
        raise


def _spawn_claude(prompt: str, schema: dict, timeout: int) -> dict:
    cmd = [
        "claude", "-p", prompt,
        *_json_schema_arg(schema),
        "--allowedTools", "Skill", "Read", "Write", "Edit", "Grep", "Glob", "TodoWrite",
    ]
    proc = subprocess.run(cmd, cwd=str(REPO), capture_output=True, text=True, timeout=timeout,
                          stdin=subprocess.DEVNULL)
    if proc.returncode != 0:
        detail = (proc.stderr.strip() or proc.stdout.strip())[:1200]
        raise RuntimeError(f"claude agent 非0退出({proc.returncode}): {detail}")
    return _parse_claude_json(proc.stdout)


def _spawn_codex_or_fallback(prompt: str, schema: dict, timeout: int) -> tuple[dict, str]:
    """优先用 codex 做 gate；没有 codex CLI 时用 Claude 独立 gate prompt 兜底。"""
    if shutil.which("codex"):
        schema_text = json.dumps(schema, ensure_ascii=False)
        full_prompt = (
            f"{prompt}\n\n"
            f"只输出一个 JSON 对象，不要 Markdown，不要解释。JSON 必须满足这个 schema：\n{schema_text}"
        )
        # codex CLI 参数在不同版本可能变化；这里用最保守的 exec 形式。失败则 fallback，避免引擎不可用。
        cmd = ["codex", "exec", full_prompt]
        proc = subprocess.run(cmd, cwd=str(REPO), capture_output=True, text=True, timeout=timeout)
        if proc.returncode == 0 and proc.stdout.strip():
            try:
                return _parse_any_json(proc.stdout), "codex"
            except Exception:
                pass
    return _spawn_claude(prompt, schema, timeout), "claude-gate-fallback"


WRITER_REPORT_SCHEMA = {
    "type": "object",
    "properties": {
        "artifact_path": {"type": "string"},
        "version": {"type": "integer"},
        "summary": {"type": "string"},
        "open_questions": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "owner": {"type": "string", "enum": ["产品", "业务", "研发"]},
                    "text": {"type": "string"},
                    "blocking": {"type": "boolean"},
                },
                "required": ["id", "owner", "text"],
            },
        },
        "ready_for_gate": {"type": "boolean"},
    },
    "required": ["artifact_path", "version", "summary", "open_questions", "ready_for_gate"],
}


def _gate_report_schema() -> dict:
    return {
        "type": "object",
        "properties": {
            "pass": {"type": "boolean"},
            "level": {"type": "string"},
            "review_path": {"type": "string"},
            "goal_progress": {"type": "string"},
            "evidence": {"type": "string"},
            "findings": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "string"},
                        "severity": {"type": "string", "enum": ["严重", "一般", "提醒"]},
                        "title": {"type": "string"},
                        "location": {"type": "string"},
                        "evidence": {"type": "string"},
                        "suggestion": {"type": "string"},
                    },
                    "required": ["id", "severity", "title"],
                },
            },
            "open_questions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "string"},
                        "owner": {"type": "string", "enum": ["产品", "业务", "研发"]},
                        "text": {"type": "string"},
                        "blocking": {"type": "boolean"},
                    },
                    "required": ["id", "owner", "text"],
                },
            },
            "framework_signals": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "string"},
                        "title": {"type": "string"},
                        "evidence": {"type": "string"},
                        "suggestion": {"type": "string"},
                    },
                    "required": ["id", "title"],
                },
            },
        },
        "required": ["pass", "level", "goal_progress", "evidence", "findings", "open_questions", "framework_signals"],
    }


def _repair_hint(state: PRDState, phase: str) -> str:
    gate = state.gates.get(GATE_NAMES.get(phase, ""))
    if not gate or gate.passed:
        return ""
    lines = []
    for f in gate.findings:
        if not f.resolved:
            lines.append(f"- [{f.severity}] {f.id} {f.title} @ {f.location or '见产物'}：{f.suggestion or '按 evidence 修正'}")
    for s in gate.framework_signals:
        lines.append(f"- [框架信号] {s.id} {s.title}：{s.suggestion or '先澄清标尺，不要硬猜'}")
    if not lines:
        return ""
    return (
        "\n【定向修复要求】上一轮 gate 未通过。本轮只围绕以下结果缺口修复，"
        "不要整篇重写，不要为了形式合规改无关内容：\n"
        + "\n".join(lines)
        + "\n"
    )

def _writer_prompt(state: PRDState, phase: str) -> str:
    prd_id = state.prd_id
    skill = WRITER_SKILLS[phase]
    if phase == "extract":
        if state.artifacts.get("extract") is not None:
            material = f"这是迭代/修复轮：读取 docs/prd/{prd_id}/extract/answers.md 和已有最新 extract 产物，吸收 PM 回答后更新。"
        else:
            material = f"原始材料见 docs/prd/{prd_id}/extract/_input.md。"
    else:
        up = UPSTREAM[phase]
        art = state.artifacts.get(up)
        material = f"上游 {up} 产物：{art.latest if art else f'docs/prd/{prd_id}/ 下最新 {up} 产物'}。"
        # 若本阶段曾因阻塞问题 interrupt 过、PM 已答，repair 轮须读 answers.md 吸收决策。
        answers = REPO / "docs" / "prd" / prd_id / "extract" / "answers.md"
        if answers.exists():
            material += f" 另：如 docs/prd/{prd_id}/extract/answers.md 含针对本阶段的 PM 决策，必须读取并吸收（含对上游的追加决策，如功能点增删）。"
    return (
        f"你是 RealPRD 的 {phase}_writer。请使用 Skill 工具调用 {skill} "
        f"(即 Skill(skill=\"{skill}\"))，对 PRD {prd_id} 执行：{PHASE_DESC[phase]}。\n"
        f"{material}\n"
        "目标导向：产物要帮助 PRD 合理推进到下一阶段；不要为了堆砌过程说明牺牲结果质量。"
        f"{_repair_hint(state, phase)}"
        f"{_READ_MANIFEST_REQUIREMENT}"
        "完成后按 JSON schema 回报 artifact_path、version、summary、open_questions、ready_for_gate。"
    )


def _gate_prompt(state: PRDState, phase: str) -> str:
    prd_id = state.prd_id
    artifact = state.artifacts.get(phase)
    gate_skill = GATE_SKILLS[phase]
    upstream_lines = []
    for p in PHASES:
        art = state.artifacts.get(p)
        if art:
            upstream_lines.append(f"- {p}: {art.latest}")
    output_dir = f"docs/prd/{prd_id}/{phase}/"
    upstream_text = "\n".join(upstream_lines)
    return (
        f"你是 RealPRD 的 {phase}_gate，独立评审当前阶段产物。\n"
        f"请优先使用 Skill 工具调用 {gate_skill} (Skill(skill=\"{gate_skill}\"))；如果该 skill 只覆盖部分场景，也要以其原则进行结果导向判断。\n"
        f"PRD_ID: {prd_id}\n"
        f"当前产物: {artifact.latest if artifact else ARTIFACT_HINTS[phase]}\n"
        f"已知阶段产物:\n{upstream_text}\n\n"
        "核心评价问题：当前产物是否已经足以让 PRD 目标合理推进到下一阶段？\n"
        "不要把‘是否严格执行某些过程指令/是否留下 skill 调用痕迹’作为核心门禁；除非它直接导致结果不可验证、需求遗漏、方案越界或 PRD 不可用。\n"
        "必须重点检查结果风险：需求是否被误解、关键业务规则是否遗漏、边界/异常/重复触发/失败场景是否会影响落地、是否越过卡中台职责、是否存在无事实支撑导致研发无法判断的内容。\n"
        "如果发现拆分框架或需求类型本身可疑，写入 framework_signals；这类信号不要强行让 writer 猜，必要时作为人工确认输入。\n"
        f"如有评审报告，请写到 {output_dir}review-outcome-{state.attempts.get(phase, 0) + 1}.md，并在 review_path 返回。\n"
        f"{_READ_MANIFEST_REQUIREMENT}"
        "只输出 JSON。pass=true 表示可推进；pass=false 表示需 writer 定向修复或 PM 决策。"
    )

def writer_node(state: PRDState, phase: str) -> PRDState:
    try:
        rep = _spawn_claude(_writer_prompt(state, phase), WRITER_REPORT_SCHEMA, timeout=4800 if phase != "extract" else 2400)
    except subprocess.TimeoutExpired:
        latest = _latest_artifact(state.prd_id, phase)
        if latest:
            state.artifacts[phase] = Artifact(latest=latest[0], version=latest[1])
            state.history.append(HistoryEntry(node=f"{phase}_writer", at="T", result=f"超时但产物已落盘：{latest[0]}，继续交 gate 判断"))
            state.next_action = "can_advance"
            return state
        state.history.append(HistoryEntry(node=f"{phase}_writer", at="T", result="失败：超时且无产物落盘"))
        state.next_action = "blocked"
        return state
    except Exception as e:
        state.history.append(HistoryEntry(node=f"{phase}_writer", at="T", result=f"失败：{e}"))
        state.next_action = "blocked"
        return state

    state.artifacts[phase] = Artifact(latest=rep["artifact_path"], version=rep["version"])
    questions = []
    for q in rep.get("open_questions", []):
        if q.get("blocking", True):
            questions.append(OpenQuestion(id=q["id"], owner=q["owner"], text=q["text"], blocking=True))
    if phase == "extract":
        state.open_questions = questions
    elif questions:
        state.open_questions = questions
    state.history.append(HistoryEntry(
        node=f"{phase}_writer", at="T",
        result=f"产出 v{rep['version']}：{rep.get('summary', '')[:120]}"
    ))
    # 有阻塞问题时，交给 gate_node 走 interrupt 暂停等 PM——不能落 blocked
    # (否则 gate_node 首行见 blocked 直接 return，绕过 interrupt 分支)。
    # 只有"无阻塞问题但 writer 自认未就绪"才是真 blocked。
    if questions:
        state.next_action = "can_advance"
    else:
        state.next_action = "can_advance" if rep.get("ready_for_gate", True) else "blocked"
    return state


def gate_node(state: PRDState, phase: str) -> PRDState:
    if state.next_action == "blocked":
        return state
    if state.open_questions and phase == "extract":
        return _interrupt_for_questions(state, phase)
    if state.open_questions and phase != "extract":
        return _interrupt_for_questions(state, phase)

    gate_name = GATE_NAMES[phase]
    try:
        rep, engine = _spawn_codex_or_fallback(_gate_prompt(state, phase), _gate_report_schema(), timeout=2400)
    except Exception as e:
        state.history.append(HistoryEntry(node=f"{phase}_gate", at="T", result=f"失败：{e}"))
        state.next_action = "blocked"
        return state

    findings = [
        Finding(
            id=f["id"], severity=f["severity"], title=f["title"],
            location=f.get("location", ""), evidence=f.get("evidence", ""),
            suggestion=f.get("suggestion", ""),
        )
        for f in rep.get("findings", [])
    ]
    signals = [
        FrameworkSignal(
            id=s["id"], title=s["title"], evidence=s.get("evidence", ""), suggestion=s.get("suggestion", ""),
        )
        for s in rep.get("framework_signals", [])
    ]
    state.gates[gate_name] = Gate(
        passed=rep["pass"],
        level=rep.get("level", ""),
        evidence=rep.get("evidence", ""),
        review_path=rep.get("review_path", ""),
        goal_progress=rep.get("goal_progress", ""),
        findings=findings,
        framework_signals=signals,
    )
    # 兼容旧 status/checkpoint 查询。
    if phase in LEGACY_GATE_NAMES:
        state.gates[LEGACY_GATE_NAMES[phase]] = state.gates[gate_name]

    blocking_questions = [
        OpenQuestion(id=q["id"], owner=q["owner"], text=q["text"], blocking=q.get("blocking", True))
        for q in rep.get("open_questions", []) if q.get("blocking", True)
    ]
    if blocking_questions:
        # gate 提 PM 阻塞问题 → interrupt 等 PM，这是需求澄清、不是 gate 挑刺重修，
        # 不消耗 attempts 熔断配额（否则 PM 多轮拍板会耗尽配额把好产物误杀 blocked）。
        state.open_questions = blocking_questions
        state.history.append(HistoryEntry(node=f"{phase}_gate", at="T", result=f"{engine} 提出 {len(blocking_questions)} 个阻塞问题，暂停等 PM"))
        return _interrupt_for_questions(state, phase)

    # 只有 gate 真判过/判不过（进入放行或定向重修）才累加 attempts —— 熔断只防"gate 反复挑刺修不完"。
    state.attempts[phase] = state.attempts.get(phase, 0) + 1
    severe = sum(1 for f in findings if f.severity == "严重")
    if rep["pass"]:
        state.next_action = "can_advance"
        state.history.append(HistoryEntry(node=f"{phase}_gate", at="T", result=f"{engine} 通过 {rep.get('level', '')}；严重 {severe}；可推进"))
    elif state.exhausted(phase):
        state.next_action = "blocked"
        state.history.append(HistoryEntry(node=f"{phase}_gate", at="T", result=f"{engine} 未通过且已达 {state.attempts[phase]} 轮上限；停止自动推进，需人工介入"))
    else:
        state.next_action = "repair"
        state.history.append(HistoryEntry(node=f"{phase}_gate", at="T", result=f"{engine} 未通过；严重 {severe}；回 {phase}_writer 定向修复"))
    return state


def _interrupt_for_questions(state: PRDState, phase: str) -> PRDState:
    # interrupt() 首次调用暂停并抛出；--resume 时从本节点头部重跑，interrupt() 返回 resume 传入的值。
    # 用返回值区分：有返回值 = PM 已答，清空 open_questions 让流程回 writer 定向修复吸收答案，
    # 否则会死循环(resume 回来又见 open_questions 非空 → 再 interrupt)。
    resumed = interrupt({
        "reason": f"{phase} 阶段存在阻塞 PM 决策的问题，需回答后再推进",
        "questions": [{"id": q.id, "owner": q.owner, "text": q.text} for q in state.blocking_questions()],
        "how_to_resume": f"把回答写入 docs/prd/{state.prd_id}/extract/answers.md 或对应阶段说明文件后，运行: python3 engine/run.py {state.prd_id} --resume",
    })
    # 走到这里 = resume 恢复。PM 答案已写入 answers.md，清空阻塞问题，让节点/路由推进。
    state.open_questions = []
    if phase == "extract":
        # extract：清零即可推进 design（extract_gate 的结果门禁就是阻塞问题清零）。
        state.next_action = "can_advance"
    else:
        # design/draft/deliver：回本阶段 writer 带 PM 答案定向重跑，不直接过 gate。
        state.next_action = "repair"
    return state


# LangGraph 节点包装函数。
def extract_writer(state: PRDState) -> PRDState:
    return writer_node(state, "extract")


def extract_gate(state: PRDState) -> PRDState:
    # extract 的结果门禁就是阻塞问题清零；如果清零则进入 design，不额外审“流程合规”。
    if state.next_action == "blocked":
        return state
    if state.can_advance_from("extract"):
        state.next_action = "can_advance"
        state.history.append(HistoryEntry(node="extract_gate", at="T", result="阻塞问题清零，可进入 design"))
        return state
    return _interrupt_for_questions(state, "extract")


def design_writer(state: PRDState) -> PRDState:
    return writer_node(state, "design")


def design_gate(state: PRDState) -> PRDState:
    return gate_node(state, "design")


def draft_writer(state: PRDState) -> PRDState:
    return writer_node(state, "draft")


def draft_gate(state: PRDState) -> PRDState:
    return gate_node(state, "draft")


def deliver_writer(state: PRDState) -> PRDState:
    return writer_node(state, "deliver")


def deliver_gate(state: PRDState) -> PRDState:
    state = gate_node(state, "deliver")
    if state.can_advance_from("deliver"):
        state.current_node = "done"
    return state
