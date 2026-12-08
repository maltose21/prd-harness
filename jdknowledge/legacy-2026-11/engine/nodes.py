"""
jdknowledge LangGraph 节点。

每个 writer spawn Claude Code 调用对应 jdbean-* Skill 产出阶段 artifact；
gate 先跑确定性校验，再按配置使用 claude-self 或 codex 做独立语义评审。
书8默认 gate 策略：GATE_POLICY|phase->engine|review=claude-self，其余阶段 deterministic。
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import uuid
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

from langgraph.types import interrupt

try:
    from .state import Artifact, Finding, Gate, HistoryEntry, OpenQuestion, PRDState
except ImportError:  # 支持 `python engine/test_flow.py` 直接运行。
    from state import Artifact, Finding, Gate, HistoryEntry, OpenQuestion, PRDState


REPO = Path(__file__).resolve().parent.parent
GATE_ENGINE_ENV = "JDK_GATE_ENGINE"
GATE_POLICY_ENV = "JDK_GATE_POLICY"
GATE_TIMEOUT_ENV = "JDK_GATE_TIMEOUT_SECONDS"
DEFAULT_GATE_ENGINE = "claude-self"
SUPPORTED_GATE_ENGINES = {"claude-self", "codex", "deterministic"}
DETERMINISTIC_ENGINE = "deterministic"
SEMANTIC_GATE_TIMEOUT_SECONDS = 600
GATE_RESULT_FILENAME = "gate-result.json"
GATE_RESULT_SCHEMA_VERSION = 1
SERIOUS_SEVERITY = "严重"
SOURCE_COVERAGE_MIN_RATIO = 0.45

PHASES = [
    "input_intake",
    "routing",
    "outline",
    "draft",
    "review",
    "compress",
    "feedback",
]

DEFAULT_GATE_POLICY = {
    "input_intake": DETERMINISTIC_ENGINE,
    "routing": DETERMINISTIC_ENGINE,
    "outline": DETERMINISTIC_ENGINE,
    "draft": DETERMINISTIC_ENGINE,
    "review": DEFAULT_GATE_ENGINE,
    "compress": DETERMINISTIC_ENGINE,
    "feedback": DETERMINISTIC_ENGINE,
}

SAFE_SPAWN_PATH = os.pathsep.join(
    str(path)
    for path in (
        Path.home() / ".local" / "bin",
        Path.home() / "bin",
        Path("/opt/homebrew/bin"),
        Path("/usr/local/bin"),
        Path("/Applications/ChatGPT.app/Contents/Resources"),
        Path("/usr/bin"),
        Path("/bin"),
        Path("/usr/sbin"),
        Path("/sbin"),
    )
)

ALLOWED_TECH_TOKENS = set(PHASES) | {
    "source_backed",
    "needs_confirmation",
    "routing_state",
    "blocked_repos",
    "open_questions",
    "source_facts",
    "system_facts",
}

PHASE_DESC = {
    "input_intake": "输入澄清：结构化需求输入，不写 PRD 正文",
    "routing": "能力路由：识别需求类型、业务域、主辅模块和最小知识包",
    "outline": "大纲规划：生成 PRD 骨架和待证事实清单",
    "draft": "正文起草：按 filling mode 生成详细 PRD",
    "review": "独立评审：攻击漏项、幻觉和业务边界错误",
    "compress": "终版交付：压缩为 PM 可评审终版",
    "feedback": "反馈回写：沉淀评审结论和知识缺口",
}

ARTIFACT_HINTS = {
    "input_intake": "docs/prd/PRD-2026-0XX/input_intake/v1.md",
    "routing": "docs/prd/PRD-2026-0XX/routing/v1.md",
    "outline": "docs/prd/PRD-2026-0XX/outline/v1.md",
    "draft": "docs/prd/PRD-2026-0XX/draft/v1.md",
    "review": "docs/prd/PRD-2026-0XX/review/v1.md",
    "compress": "docs/prd/PRD-2026-0XX/deliver/final.md",
    "feedback": "docs/prd/PRD-2026-0XX/feedback/v1.md",
}

WRITER_SKILLS = {
    "input_intake": "jdbean-extract-pipeline",
    "routing": "jdbean-knowledge-loader",
    "outline": "jdbean-prd-writer",
    "draft": "jdbean-draft-pipeline",
    "review": "jdbean-prd-reviewer",
    "compress": "jdbean-deliver-pipeline",
    "feedback": "jdbean-rule-learning",
}

COMMAND_GUIDES = {
    "input_intake": "commands/intake.md + commands/extract.md",
    "routing": "commands/ask.md + commands/extract.md",
    "outline": "commands/design.md + commands/draft.md",
    "draft": "commands/draft.md",
    "review": "commands/ground-check.md + commands/draft.md",
    "compress": "commands/deliver.md",
    "feedback": "commands/learn.md + commands/harvest.md",
}

UPSTREAM_PHASES = {
    "routing": ["input_intake", "extract"],
    "outline": ["routing", "design", "extract", "input_intake"],
    "draft": ["outline", "design", "extract", "routing", "input_intake"],
    "review": ["draft", "outline", "extract"],
    "compress": ["review", "draft"],
    "feedback": ["compress", "review", "draft"],
}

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
                        "resolved": {"type": "boolean"},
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
        },
        "required": ["pass", "level", "findings", "open_questions"],
    }


def _spawn_claude(prompt: str, schema: dict, timeout: int) -> dict:
    claude_session_id = str(uuid.uuid4())
    claude_bin = _resolve_executable("claude")
    command = [
        claude_bin,
        "-p",
        prompt,
        *_json_schema_arg(schema),
        "--allowedTools",
        "Skill Read Write Edit Grep Glob",
        "--disallowedTools",
        "Bash",
        "--session-id",
        claude_session_id,
    ]
    environment = _safe_spawn_environment()
    environment["SKILL_OBSERVER_KEEP_SENT"] = "1"
    environment["SKILL_OBSERVER_FEEDBACK_PROMPT_ENABLED"] = "false"
    process = subprocess.run(
        command,
        cwd=str(REPO),
        env=environment,
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )
    if process.returncode != 0:
        raise RuntimeError(f"claude agent 非0退出({process.returncode}): {process.stderr.strip()[:800]}")
    report = _parse_claude_json(process.stdout)
    report.setdefault("_session_id", claude_session_id)
    return report


def _spawn_codex_or_fallback(
    prompt: str,
    schema: dict,
    timeout: int,
    requested: str | None = None,
    phase: str | None = None,
) -> tuple[dict, str]:
    requested = requested or _requested_gate_engine(phase=phase)
    actual, reason = _select_gate_engine(requested, phase=phase)
    if actual == "codex":
        return _spawn_codex_gate(prompt, schema, timeout), "codex"

    report = _spawn_claude_gate(prompt, schema, timeout)
    if reason:
        report.setdefault("_engine_note", reason)
    return report, "claude-self"


def _requested_gate_engine(state: PRDState | None = None, phase: str | None = None) -> str:
    configured = _phase_gate_engine_from_env(phase)
    if configured is None:
        configured = os.environ.get(GATE_ENGINE_ENV)
    if configured is None and state and state.next_action == "retry_gate" and state.gate_engine_requested:
        configured = state.gate_engine_requested
    default_engine = DEFAULT_GATE_POLICY.get(phase or "", DEFAULT_GATE_ENGINE)
    return (configured or default_engine).strip() or default_engine


def _select_gate_engine(requested: str, phase: str | None = None) -> tuple[str, str]:
    fallback = DEFAULT_GATE_POLICY.get(phase or "", DEFAULT_GATE_ENGINE)
    if requested not in SUPPORTED_GATE_ENGINES:
        return fallback, f"非法 gate 引擎 {requested}，已退回 {fallback}"
    if requested == "codex" and not _resolve_executable("codex", required=False):
        return "claude-self", "请求 codex，但本机未安装 codex CLI，已退回 claude-self"
    return requested, ""


def _phase_gate_engine_from_env(phase: str | None) -> str | None:
    if not phase:
        return None
    phase_specific = os.environ.get(f"JDK_GATE_ENGINE_{phase.upper()}")
    if phase_specific is not None:
        return phase_specific.strip()
    return _gate_policy_from_env().get(phase)


def _gate_policy_from_env() -> dict[str, str]:
    raw = os.environ.get(GATE_POLICY_ENV, "").strip()
    if not raw:
        return {}
    if raw.startswith("{"):
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            return {}
        if not isinstance(payload, dict):
            return {}
        return {str(phase).strip(): str(engine).strip() for phase, engine in payload.items() if str(phase).strip() in PHASES}

    policy: dict[str, str] = {}
    for item in re.split(r"[,;]", raw):
        if "=" not in item:
            continue
        phase, engine = item.split("=", 1)
        phase = phase.strip()
        if phase in PHASES:
            policy[phase] = engine.strip()
    return policy


def _safe_spawn_environment() -> dict[str, str]:
    environment = os.environ.copy()
    environment["PATH"] = SAFE_SPAWN_PATH
    return environment


@lru_cache(maxsize=None)
def _resolve_executable(command: str, required: bool = True) -> str | None:
    executable = shutil.which(command, path=SAFE_SPAWN_PATH)
    if executable or not required:
        return executable
    raise RuntimeError(f"{command} CLI 未安装或不在安全 PATH 中")


def _spawn_claude_gate(prompt: str, schema: dict, timeout: int) -> dict:
    claude_session_id = str(uuid.uuid4())
    claude_bin = _resolve_executable("claude")
    command = [
        claude_bin,
        "-p",
        prompt,
        *_json_schema_arg(schema),
        "--allowedTools",
        "Read Grep Glob",
        "--disallowedTools",
        "Write Edit Bash Skill",
        "--session-id",
        claude_session_id,
    ]
    environment = _safe_spawn_environment()
    process = subprocess.run(
        command,
        cwd=str(REPO),
        env=environment,
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )
    if process.returncode != 0:
        raise RuntimeError(f"claude-self gate 非0退出({process.returncode}): {process.stderr.strip()[:800]}")
    report = _parse_claude_json(process.stdout)
    report.setdefault("_session_id", claude_session_id)
    return report


def _spawn_codex_gate(prompt: str, schema: dict, timeout: int) -> dict:
    codex_bin = _resolve_executable("codex", required=False)
    if not codex_bin:
        raise RuntimeError("codex CLI 未安装")
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".json", delete=False) as schema_file:
        json.dump(schema, schema_file, ensure_ascii=False)
        schema_path = schema_file.name
    try:
        command = [
            codex_bin,
            "exec",
            "--cd",
            str(REPO),
            "--sandbox",
            "read-only",
            "--output-schema",
            schema_path,
            "-",
        ]
        environment = _safe_spawn_environment()
        process = subprocess.run(
            command,
            cwd=str(REPO),
            env=environment,
            input=prompt,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    finally:
        Path(schema_path).unlink(missing_ok=True)
    if process.returncode != 0:
        raise RuntimeError(f"codex gate 非0退出({process.returncode}): {process.stderr.strip()[:800]}")
    return _parse_any_json(process.stdout)


def _json_schema_arg(schema: dict) -> list[str]:
    return ["--output-format", "json", "--json-schema", json.dumps(schema, ensure_ascii=False)]


def _parse_claude_json(stdout: str) -> dict:
    envelope = json.loads(stdout)
    session_id = envelope.get("session_id")
    if isinstance(envelope.get("structured_output"), dict):
        result = dict(envelope["structured_output"])
    else:
        raw_result = envelope.get("result", envelope)
        result = json.loads(raw_result) if isinstance(raw_result, str) else raw_result
    if not isinstance(result, dict):
        raise ValueError("claude structured output 不是 JSON object")
    if session_id:
        result.setdefault("_session_id", session_id)
    return result


def _parse_any_json(stdout: str) -> dict:
    try:
        return _parse_claude_json(stdout)
    except Exception:
        pass
    text = stdout.strip()
    try:
        result = json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start < 0 or end <= start:
            raise
        result = json.loads(text[start : end + 1])
    if not isinstance(result, dict):
        raise ValueError("gate structured output 不是 JSON object")
    return result


def _artifact_dir(prd_id: str, phase: str) -> Path:
    directory = "deliver" if phase == "compress" else phase
    return REPO / "docs" / "prd" / prd_id / directory


def _latest_artifact(prd_id: str, phase: str) -> tuple[str, int] | None:
    artifact_dir = _artifact_dir(prd_id, phase)
    patterns = ["final*.md", "v*.md"] if phase == "compress" else ["v*.md"]
    files = [
        path
        for pattern in patterns
        for path in artifact_dir.glob(pattern)
        if path.is_file() and not path.name.startswith("_")
    ]
    if not files:
        return None

    def version(path: Path) -> int:
        if path.stem == "final":
            return 1
        match = re.search(r"(?:v|final-v)(\d+)", path.stem)
        return int(match.group(1)) if match else 1

    latest = max(files, key=version)
    return str(latest.relative_to(REPO)), version(latest)


def _next_artifact_path(prd_id: str, phase: str) -> str:
    latest = _latest_artifact(prd_id, phase)
    version = 1 if latest is None else latest[1] + 1
    if phase == "compress":
        filename = "final.md" if version == 1 else f"final-v{version}.md"
        return str((_artifact_dir(prd_id, phase) / filename).relative_to(REPO))
    return f"docs/prd/{prd_id}/{phase}/v{version}.md"


def _artifact_exists(path: str) -> bool:
    return bool(path) and _resolve_artifact_path(path).is_file()


def _resolve_artifact_path(path: str) -> Path:
    candidate = Path(path)
    return candidate if candidate.is_absolute() else REPO / candidate


def _current_artifact(state: PRDState, phase: str) -> tuple[str, Path] | None:
    artifact = state.artifacts.get(phase)
    if artifact:
        return artifact.path, _resolve_artifact_path(artifact.path)
    latest = _latest_artifact(state.prd_id, phase)
    if latest:
        return latest[0], _resolve_artifact_path(latest[0])
    return None


def _read_current_artifact(state: PRDState, phase: str) -> tuple[str, str, list[Finding]]:
    current = _current_artifact(state, phase)
    if not current:
        return "", "", [
            Finding(
                id="RULE-ARTIFACT-MISSING",
                severity=SERIOUS_SEVERITY,
                title="产物不存在",
                suggestion=f"先产出 {ARTIFACT_HINTS[phase]} 再进入 gate。",
            )
        ]
    display_path, artifact_path = current
    if not artifact_path.is_file():
        return display_path, "", [
            Finding(
                id="RULE-ARTIFACT-MISSING",
                severity=SERIOUS_SEVERITY,
                title="产物路径不存在",
                location=display_path,
                suggestion="修正 writer 回报路径或重新落盘产物。",
            )
        ]
    return display_path, artifact_path.read_text(encoding="utf-8"), []


def _answers_path(state: PRDState, phase: str) -> Path:
    return REPO / "docs" / "prd" / state.prd_id / phase / "answers.md"


def _answers_exist(state: PRDState, phase: str) -> bool:
    return _answers_path(state, phase).is_file() or (REPO / "docs" / "prd" / state.prd_id / "answers.md").is_file()


def _semantic_gate_timeout_seconds() -> int:
    raw = os.environ.get(GATE_TIMEOUT_ENV, "").strip()
    if not raw:
        return SEMANTIC_GATE_TIMEOUT_SECONDS
    try:
        timeout = int(raw)
    except ValueError:
        return SEMANTIC_GATE_TIMEOUT_SECONDS
    return timeout if timeout > 0 else SEMANTIC_GATE_TIMEOUT_SECONDS


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _display_path(path: Path) -> str:
    try:
        return str(path.relative_to(REPO))
    except ValueError:
        return str(path)


def _file_signature(path: Path) -> dict:
    if not path.is_file():
        return {"path": _display_path(path), "exists": False}
    data = path.read_bytes()
    return {
        "path": _display_path(path),
        "exists": True,
        "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }


def _answers_signature(state: PRDState, phase: str) -> list[dict]:
    paths = [
        _answers_path(state, phase),
        REPO / "docs" / "prd" / state.prd_id / "answers.md",
    ]
    return [_file_signature(path) for path in paths if path.is_file()]


def _gate_result_path(state: PRDState, phase: str) -> Path:
    current = _current_artifact(state, phase)
    if current:
        _, artifact_path = current
        prd_dir = REPO / "docs" / "prd" / state.prd_id
        try:
            artifact_path.relative_to(prd_dir)
            return _artifact_dir(state.prd_id, phase) / GATE_RESULT_FILENAME
        except ValueError:
            return artifact_path.parent / GATE_RESULT_FILENAME
    return _artifact_dir(state.prd_id, phase) / GATE_RESULT_FILENAME


def _gate_cache_context(state: PRDState, phase: str, requested_engine: str, selected_engine: str, prompt: str) -> dict:
    current = _current_artifact(state, phase)
    display_path, artifact_path = current if current else ("", REPO / "__missing_artifact__")
    artifact_signature = _file_signature(artifact_path)
    artifact_signature["path"] = display_path or artifact_signature["path"]
    return {
        "schema_version": GATE_RESULT_SCHEMA_VERSION,
        "prd_id": state.prd_id,
        "phase": phase,
        "requested_engine": requested_engine,
        "selected_engine": selected_engine,
        "artifact": artifact_signature,
        "answers": _answers_signature(state, phase),
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
    }


def _read_gate_result(path: Path) -> dict | None:
    if not path.is_file():
        return None
    try:
        result = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None
    return result if isinstance(result, dict) else None


def _write_gate_result(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    temp_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    temp_path.replace(path)


def _cache_metadata(report: dict, cache_path: Path, payload: dict, cache_hit: bool) -> dict:
    enriched = dict(report)
    enriched.setdefault("_gate_cache_hit", cache_hit)
    enriched.setdefault("_gate_cache_path", _display_path(cache_path))
    enriched.setdefault("_gate_cache_status", payload.get("status", ""))
    enriched.setdefault("_gate_duration_seconds", payload.get("duration_seconds", 0.0))
    enriched.setdefault("_gate_started_at", payload.get("started_at", ""))
    enriched.setdefault("_gate_finished_at", payload.get("finished_at", ""))
    return enriched


def _completed_gate_cache(cache_path: Path, context: dict) -> tuple[dict, str] | None:
    payload = _read_gate_result(cache_path)
    if not payload or payload.get("status") != "completed":
        return None
    if payload.get("context") != context:
        return None
    report = payload.get("report")
    if not isinstance(report, dict):
        return None
    engine_name = payload.get("actual_engine") or context["selected_engine"]
    return _cache_metadata(report, cache_path, payload, cache_hit=True), engine_name


def _semantic_gate_with_cache(
    state: PRDState,
    phase: str,
    prompt: str,
    schema: dict,
    requested_engine: str,
    selected_engine: str,
) -> tuple[dict, str]:
    cache_path = _gate_result_path(state, phase)
    context = _gate_cache_context(state, phase, requested_engine, selected_engine, prompt)
    cached = _completed_gate_cache(cache_path, context)
    if cached:
        return cached

    timeout = _semantic_gate_timeout_seconds()
    started_epoch = time.time()
    running_payload = {
        "schema_version": GATE_RESULT_SCHEMA_VERSION,
        "status": "running",
        "context": context,
        "requested_engine": requested_engine,
        "selected_engine": selected_engine,
        "actual_engine": selected_engine,
        "started_at": _utc_now(),
        "started_epoch": started_epoch,
        "timeout_seconds": timeout,
    }
    _write_gate_result(cache_path, running_payload)

    try:
        report, engine_name = _spawn_codex_or_fallback(
            prompt,
            schema,
            timeout=timeout,
            requested=selected_engine,
            phase=phase,
        )
    except subprocess.TimeoutExpired as exc:
        finished_epoch = time.time()
        error_payload = {
            **running_payload,
            "status": "timeout",
            "finished_at": _utc_now(),
            "finished_epoch": finished_epoch,
            "duration_seconds": round(finished_epoch - started_epoch, 3),
            "error": f"{selected_engine} gate 超过 {timeout}s 未完成",
        }
        _write_gate_result(cache_path, error_payload)
        raise RuntimeError(f"{selected_engine} gate 超时 {timeout}s；详见 {_display_path(cache_path)}") from exc
    except Exception as exc:
        finished_epoch = time.time()
        error_payload = {
            **running_payload,
            "status": "error",
            "finished_at": _utc_now(),
            "finished_epoch": finished_epoch,
            "duration_seconds": round(finished_epoch - started_epoch, 3),
            "error": str(exc),
        }
        _write_gate_result(cache_path, error_payload)
        raise

    finished_epoch = time.time()
    completed_payload = {
        **running_payload,
        "status": "completed",
        "actual_engine": engine_name,
        "finished_at": _utc_now(),
        "finished_epoch": finished_epoch,
        "duration_seconds": round(finished_epoch - started_epoch, 3),
        "report": report,
    }
    _write_gate_result(cache_path, completed_payload)
    return _cache_metadata(report, cache_path, completed_payload, cache_hit=False), engine_name


def gate_cache_snapshot(prd_id: str, phase: str) -> dict | None:
    path = _artifact_dir(prd_id, phase) / GATE_RESULT_FILENAME
    payload = _read_gate_result(path)
    if payload:
        payload.setdefault("cache_path", _display_path(path))
    return payload


_TECH_LEAK_PATTERNS = [
    ("类名泄漏", re.compile(r"\b[A-Z][A-Za-z0-9]*(?:Service|Controller|DAO|Mapper|Manager|Strategy|Repository|Client|Impl|Job|Task|Worker)\b")),
    ("方法名泄漏", re.compile(r"\b[A-Za-z_][A-Za-z0-9_]*\.[A-Za-z_][A-Za-z0-9_]*\s*\(")),
    ("接口路径泄漏", re.compile(r"\b(?:GET|POST|PUT|DELETE|PATCH)\s+/|/api/[A-Za-z0-9_./{}-]+")),
    ("状态码泄漏", re.compile(r"HTTP\s*[1-5][0-9]{2}|状态码\s*[1-5][0-9]{2}")),
    ("表名泄漏", re.compile(r"\b[a-z][a-z0-9]+(?:_[a-z0-9]+){1,}\b")),
]
_ASSET_RE = re.compile(r"(?<![A-Za-z0-9_-])(?:asset-shop|asset)(?![A-Za-z0-9_-])", re.IGNORECASE)
_BUSINESS_ASSERTION_RE = re.compile(
    r"规则|口径|条件|金额|时间|状态|权限|发放|扣减|强扣|回滚|退款|退货|对账|任务|缓存|黑名单|查询|展示|取消|失败|重试|补偿|生效|影响"
)
_EVIDENCE_MARKER_RE = re.compile(r"\[源码事实\]|\[需确认\]|BLOCKED|来源|源自|system_facts|capability-map|product-prd-framework|docs/training|\[from:|\[ref:")


def _deterministic_gate_findings(state: PRDState, phase: str) -> list[Finding]:
    display_path, text, findings = _read_current_artifact(state, phase)
    if findings:
        return findings
    findings.extend(_technical_leak_findings(display_path, text))
    findings.extend(_asset_blocked_findings(display_path, text))
    if phase not in {"review", "feedback"}:
        findings.extend(_source_coverage_findings(display_path, text))
    return findings


def _technical_leak_findings(display_path: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    in_fenced_block = False
    for line_number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fenced_block = not in_fenced_block
            continue
        if in_fenced_block or stripped.startswith("#"):
            continue
        for title, pattern in _TECH_LEAK_PATTERNS:
            match = pattern.search(line)
            if not match:
                continue
            if match.group(0) in ALLOWED_TECH_TOKENS:
                continue
            if _match_in_source_anchor(line, match.start()):
                continue
            findings.append(
                Finding(
                    id=f"RULE-TECH-{line_number}",
                    severity=SERIOUS_SEVERITY,
                    title=f"技术泄漏：{title}",
                    location=f"{display_path}:L{line_number}",
                    evidence=line.strip()[:180],
                    suggestion="把正文改成 PM 业务语言；类名、方法名、接口、状态码、表名只允许出现在来源/锚点列。",
                )
            )
            break
    return findings


def _asset_blocked_findings(display_path: str, text: str) -> list[Finding]:
    for line_number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        if not _ASSET_RE.search(line):
            continue
        if "BLOCKED" in line:
            continue
        if any(word in line for word in ("未触及", "不触达", "不涉及", "与本需求无关")):
            continue
        return [
            Finding(
                id=f"RULE-ASSET-BLOCKED-{line_number}",
                severity=SERIOUS_SEVERITY,
                title="asset/asset-shop 未按 BLOCKED 标注",
                location=f"{display_path}:L{line_number}",
                evidence=line.strip()[:180],
                suggestion="涉及 asset 或 asset-shop 一律写 BLOCKED，并说明源码未到，不能包装成已确认能力。",
            )
        ]
    return []


def _source_coverage_findings(display_path: str, text: str) -> list[Finding]:
    if _has_consolidated_sources(text):
        return []
    assertion_lines = [line for line in text.splitlines() if _looks_like_business_assertion(line)]
    if len(assertion_lines) < 3:
        return []
    marked = [line for line in assertion_lines if _EVIDENCE_MARKER_RE.search(line)]
    ratio = len(marked) / len(assertion_lines)
    if ratio >= SOURCE_COVERAGE_MIN_RATIO:
        return []
    return [
        Finding(
            id="RULE-SOURCE-COVERAGE",
            severity=SERIOUS_SEVERITY,
            title="引用率不达标",
            location=display_path,
            evidence=f"关键业务断言 {len(assertion_lines)} 行，带来源/{'[需确认]'}/BLOCKED 标记 {len(marked)} 行，覆盖率 {ratio:.0%}。",
            suggestion="给关键规则、字段、口径、状态、金额、时间、权限补 [源码事实]/[需确认]/BLOCKED 和来源。",
        )
    ]


def _has_consolidated_sources(text: str) -> bool:
    marker_count = len(_EVIDENCE_MARKER_RE.findall(text))
    has_source_section = any(word in text for word in ("溯源", "来源标签", "证据锚点", "关键结论来源"))
    return has_source_section and marker_count >= 8


def _looks_like_business_assertion(line: str) -> bool:
    stripped = line.strip()
    if len(stripped) < 8 or stripped.startswith("#"):
        return False
    return bool(_BUSINESS_ASSERTION_RE.search(stripped))


def _match_in_source_anchor(line: str, match_start: int) -> bool:
    prefix = line[:match_start]
    if prefix.count("`") % 2 == 1:
        return True
    if line.lstrip().startswith("|") and re.search(r"来源|核实位置|用途|能力|仓|边 ID|状态|evidence|source|path", line, re.IGNORECASE):
        return True
    anchor_words = (
        r"来源|溯源|锚点|source|system_facts|applications/|capability-map|"
        r"product-prd-framework|docs/training|原始需求|对比基线|能力地图|主仓|支撑仓|下游关系|"
        r"capability|routing_state|confidence|source_backed|needs_confirmation|edge-pending|p2-"
    )
    return bool(re.search(anchor_words, prefix, re.IGNORECASE))


def _has_unresolved_serious(findings: list[Finding]) -> bool:
    return any(finding.severity == SERIOUS_SEVERITY and not finding.resolved for finding in findings)


def _repair_hint(state: PRDState, phase: str) -> str:
    gate = state.gates.get(f"{phase}_gate")
    if not gate:
        return ""
    findings = gate.get("findings", []) if isinstance(gate, dict) else gate.findings
    unresolved = [_finding_from_any(finding) for finding in findings if not _finding_from_any(finding).resolved]
    if not unresolved:
        return ""
    lines = ["上轮 gate 只要求定向修复以下未解决 findings，别整篇重写："]
    for finding in unresolved:
        lines.append(
            f"- [{finding.severity}] {finding.id} {finding.title} @ {finding.location or '见产物'}：{finding.suggestion or '按证据规则修正'}"
        )
    return "\n".join(lines) + "\n"


def _finding_from_any(raw: Finding | dict) -> Finding:
    return raw if isinstance(raw, Finding) else Finding(**raw)


def _upstream_material(state: PRDState, phase: str) -> str:
    prd_id = state.prd_id
    answers_note = (
        f"若 docs/prd/{prd_id}/{phase}/answers.md 或 docs/prd/{prd_id}/answers.md 存在，"
        "必须先读取并吸收这些 PM/研发答复；已回答的问题不得继续作为 blocking open_questions。"
    )
    if phase == "input_intake":
        return (
            f"原始需求优先读取 docs/prd/{prd_id}/input_intake/_input.md；若不存在，依次查 "
            f"docs/prd/{prd_id}/extract/_input.md、docs/prd/{prd_id}/_input.md。\n{answers_note}"
        )

    lines = [answers_note]
    for upstream in UPSTREAM_PHASES.get(phase, []):
        artifact = state.artifacts.get(upstream)
        latest = (artifact.path, artifact.version) if artifact else _latest_artifact(prd_id, upstream)
        if latest:
            lines.append(f"- {upstream}: {latest[0]}")
    if lines:
        return "上游已知产物：\n" + "\n".join(lines)
    return f"未在 state 中发现上游产物；请从 docs/prd/{prd_id}/ 下按阶段目录查找最新 vN.md，并缺什么写 [需确认]。"


def _writer_prompt(state: PRDState, phase: str) -> str:
    skill = WRITER_SKILLS[phase]
    artifact_path = _next_artifact_path(state.prd_id, phase)
    command_guide = COMMAND_GUIDES[phase]
    return (
        f"你是 jdknowledge 的 {phase}_writer。\n"
        f"PRD_ID: {state.prd_id}\n"
        f"阶段职责: {PHASE_DESC[phase]}\n"
        f"必须使用 Skill 工具调用 {skill}，即 Skill(skill=\"{skill}\")；禁止只 Read skill md 假装执行。\n"
        f"本阶段对齐命令入口: {command_guide}。\n"
        f"产物必须写入: {artifact_path}。若该路径已存在，写下一个 vN.md，不覆盖旧产物。\n"
        f"{_upstream_material(state, phase)}\n\n"
        f"{_repair_hint(state, phase)}"
        "jdknowledge 铁律：\n"
        "1. 只读 product-prd-framework/、capability-map/、applications/；不得改知识库正文。\n"
        "2. 禁止读取 legacy/ 旧业务规则生成新结论；旧目录只作归档。\n"
        "3. 先按 commands/draft.md 与 commands/ask.md 的域包路由选择 finance/jobs/budget/mall/board/sep/shoppingbeans 最小上下文。\n"
        "4. 影响范围、系统职责、上下游关系必须查 capability-map/capability-index.yaml；命中 asset 或 asset-shop 永远写 BLOCKED 和缺源码原因。\n"
        "5. PM 版正文必须全业务语言；不要写类名、接口名、状态码、表名。\n"
        "6. 关键业务规则必须标 [源码事实] 或 [需确认]，并在正文或溯源区指向域包、能力地图或 applications/<仓>/system_facts/。\n"
        "7. 只能使用 Skill/Read/Write/Edit/Grep/Glob；禁止使用 Bash。\n"
        "8. writer 节点只负责调 skill 产出和回报；不要在节点外新增自评审 loop，draft skill 内部已有 Writer-Reviewer loop。\n\n"
        "完成后只按 JSON schema 回报 artifact_path、version、summary、open_questions、ready_for_gate。"
    )


def _gate_prompt(state: PRDState, phase: str) -> str:
    artifact_path, artifact_text, artifact_findings = _read_current_artifact(state, phase)
    if artifact_findings:
        artifact_block = "产物读取失败，确定性校验会拦截。"
    else:
        excerpt = artifact_text[:12000]
        suffix = "\n...（产物过长，已截断；必要时用 Read 只读查看原文件）" if len(artifact_text) > len(excerpt) else ""
        artifact_block = f"产物路径: {artifact_path}\n产物正文摘录:\n{excerpt}{suffix}"
    return (
        f"你是 jdknowledge 的 {phase}_gate。\n"
        f"PRD_ID: {state.prd_id}\n"
        f"阶段职责: {PHASE_DESC[phase]}\n"
        "你的上下文必须独立于 writer，只判断当前产物是否足以推进，不重写产物、不调用 writer。\n"
        f"若本阶段刚从 interrupt 续跑，先只读 docs/prd/{state.prd_id}/{phase}/answers.md 或 docs/prd/{state.prd_id}/answers.md（如存在），把 PM 答案用于判断，不回头重跑 writer。\n"
        "确定性问题已由规则校验器先拦；你只做语义评审：目标是否闭合、业务边界是否足以继续、缺口是否必须问 PM。\n"
        "评审依据只读：product-prd-framework/07_reviewers/、product-prd-framework/evidence_and_confidence_rules.md、capability-map/capability-index.yaml。\n"
        "严重 finding 表示不能推进；一般表示需改后再评；提醒表示可推进但建议记录。\n"
        "若提出 open_questions，只保留真正阻塞产品决策的问题。\n\n"
        f"{artifact_block}\n\n"
        "只按 JSON schema 回报 pass、level、findings、goal_progress、open_questions；不要 Markdown。"
    )


def _question_from(raw: dict) -> OpenQuestion:
    return OpenQuestion(
        id=raw["id"],
        owner=raw["owner"],
        text=raw["text"],
        blocking=raw.get("blocking", True),
    )


def _question_payload(question: OpenQuestion | dict) -> dict:
    if isinstance(question, dict):
        return {
            "id": question["id"],
            "owner": question["owner"],
            "text": question["text"],
        }
    return {"id": question.id, "owner": question.owner, "text": question.text}


def writer_node(state: PRDState, phase: str) -> PRDState:
    if state.next_action == "blocked":
        return state
    state.current_node = phase
    try:
        report = _spawn_claude(_writer_prompt(state, phase), WRITER_REPORT_SCHEMA, timeout=4800 if phase == "draft" else 2400)
    except subprocess.TimeoutExpired:
        latest = _latest_artifact(state.prd_id, phase)
        if latest:
            state.artifacts[phase] = Artifact(path=latest[0], version=latest[1])
            state.history.append(
                HistoryEntry(node=f"{phase}_writer", at="T", result=f"超时但产物已落盘：{latest[0]}，继续交 gate 判断")
            )
            state.next_action = "can_advance"
            return state
        state.history.append(HistoryEntry(node=f"{phase}_writer", at="T", result="失败：超时且无产物落盘"))
        state.next_action = "blocked"
        return state
    except Exception as exc:
        state.history.append(HistoryEntry(node=f"{phase}_writer", at="T", result=f"失败：{exc}"))
        state.next_action = "blocked"
        return state

    artifact_path = report["artifact_path"]
    version = int(report["version"])
    if report.get("_session_id") and not _artifact_exists(artifact_path):
        latest = _latest_artifact(state.prd_id, phase)
        if latest:
            artifact_path, version = latest
        else:
            state.history.append(
                HistoryEntry(node=f"{phase}_writer", at="T", result=f"失败：agent 回报产物不存在：{artifact_path}")
            )
            state.next_action = "blocked"
            return state

    state.artifacts[phase] = Artifact(
        path=artifact_path,
        version=version,
    )
    state.open_questions = [_question_from(question) for question in report.get("open_questions", [])]
    session_note = f"；session {report['_session_id']}" if report.get("_session_id") else ""
    state.history.append(
        HistoryEntry(
            node=f"{phase}_writer",
            at="T",
            result=f"产出 v{version}：{report.get('summary', '')[:120]}{session_note}",
        )
    )
    state.next_action = "can_advance" if report.get("ready_for_gate", True) or state.blocking_questions() else "blocked"
    return state


def gate_node(state: PRDState, phase: str) -> PRDState:
    if state.next_action == "blocked":
        return state
    if state.blocking_questions():
        if _answers_exist(state, phase):
            state.history.append(
                HistoryEntry(node=f"{phase}_gate", at="T", result=f"已读取 {phase}/answers.md，清除待答问题并继续 gate")
            )
            state.open_questions = []
        else:
            return _interrupt_for_questions(state, phase)

    gate_name = f"{phase}_gate"
    requested_engine = _requested_gate_engine(state, phase=phase)
    selected_engine, engine_note = _select_gate_engine(requested_engine, phase=phase)
    state.gate_engine_requested = requested_engine

    deterministic_findings = _deterministic_gate_findings(state, phase)
    if deterministic_findings:
        state.gate_engine = DETERMINISTIC_ENGINE
        state.attempts[phase] = state.attempts.get(phase, 0) + 1
        state.gates[gate_name] = Gate(
            passed=False,
            level="L0",
            findings=deterministic_findings,
            evidence="确定性校验器拦截：技术泄漏 / 引用率 / asset BLOCKED / 产物存在性。",
            goal_progress="规则硬伤未清，不能进入语义评审。",
            engine=DETERMINISTIC_ENGINE,
            requested_engine=requested_engine,
        )
        return _route_gate_result(state, phase, gate_name, DETERMINISTIC_ENGINE, False, deterministic_findings)

    if selected_engine == DETERMINISTIC_ENGINE:
        state.gate_engine = DETERMINISTIC_ENGINE
        state.attempts[phase] = state.attempts.get(phase, 0) + 1
        state.gates[gate_name] = Gate(
            passed=True,
            level="L0",
            findings=[],
            evidence="确定性校验器已验证：产物存在、无技术泄漏、asset/asset-shop BLOCKED 标注与来源覆盖达标。",
            goal_progress=f"{phase} 阶段按 gate policy 仅运行确定性硬规则，外部语义 gate 未调用。",
            engine=DETERMINISTIC_ENGINE,
            requested_engine=requested_engine,
        )
        state.history.append(
            HistoryEntry(node=gate_name, at="T", result=f"deterministic gate 通过；{phase} 阶段未调用外部语义 gate")
        )
        return _route_gate_result(state, phase, gate_name, DETERMINISTIC_ENGINE, True, [])

    try:
        prompt = _gate_prompt(state, phase)
        report, engine_name = _semantic_gate_with_cache(
            state,
            phase,
            prompt,
            _gate_report_schema(),
            requested_engine,
            selected_engine,
        )
    except Exception as exc:
        state.gate_engine = selected_engine
        state.attempts[phase] = state.attempts.get(phase, 0) + 1
        state.gates[gate_name] = Gate(
            passed=False,
            level="GATE_ERROR",
            evidence="评审器异常，不等同于产物判不过。",
            goal_progress="语义评审未完成；应重试 gate，达上限再交人。",
            engine=selected_engine,
            requested_engine=requested_engine,
            error=str(exc),
        )
        if state.exhausted(phase):
            state.next_action = "blocked"
            state.history.append(
                HistoryEntry(node=gate_name, at="T", result=f"{selected_engine} 评审器异常且已达 {state.attempts[phase]} 轮上限；停止自动推进：{exc}")
            )
        else:
            state.next_action = "retry_gate"
            state.history.append(
                HistoryEntry(node=gate_name, at="T", result=f"{selected_engine} 评审器异常，先重试 gate 不回 writer：{exc}")
            )
        return state

    findings = [
        Finding(
            id=finding["id"],
            severity=finding["severity"],
            title=finding["title"],
            location=finding.get("location", ""),
            evidence=finding.get("evidence", ""),
            suggestion=finding.get("suggestion", ""),
            resolved=finding.get("resolved", False),
        )
        for finding in report.get("findings", [])
    ]
    blocking_questions = [
        _question_from(question)
        for question in report.get("open_questions", [])
        if question.get("blocking", True)
    ]
    has_serious = _has_unresolved_serious(findings)
    effective_pass = bool(report["pass"]) and not has_serious
    state.gate_engine = engine_name
    state.gates[gate_name] = Gate(
        passed=effective_pass,
        level=report.get("level", ""),
        findings=findings,
        open_questions=blocking_questions,
        evidence=report.get("evidence", ""),
        review_path=report.get("review_path", ""),
        goal_progress=report.get("goal_progress", ""),
        engine=engine_name,
        requested_engine=requested_engine,
        cache_path=report.get("_gate_cache_path", ""),
        cache_status=report.get("_gate_cache_status", ""),
        duration_seconds=float(report.get("_gate_duration_seconds", 0.0) or 0.0),
        started_at=report.get("_gate_started_at", ""),
        finished_at=report.get("_gate_finished_at", ""),
    )
    if report.get("_gate_cache_hit"):
        state.attempts[phase] = max(state.attempts.get(phase, 0), 1)
        state.history.append(
            HistoryEntry(node=gate_name, at="T", result=f"复用语义 gate 缓存：{report.get('_gate_cache_path', '')}")
        )
    else:
        state.attempts[phase] = state.attempts.get(phase, 0) + 1

    if blocking_questions:
        state.open_questions = blocking_questions
        state.history.append(
            HistoryEntry(node=gate_name, at="T", result=f"{engine_name} 提出 {len(blocking_questions)} 个阻塞问题，暂停等 PM")
        )
        return _interrupt_for_questions(state, phase)

    state.open_questions = []
    if engine_note:
        state.history.append(HistoryEntry(node=gate_name, at="T", result=engine_note))
    return _route_gate_result(state, phase, gate_name, engine_name, bool(report["pass"]), findings)


def _route_gate_result(
    state: PRDState,
    phase: str,
    gate_name: str,
    engine_name: str,
    reported_pass: bool,
    findings: list[Finding],
) -> PRDState:
    severe_count = sum(1 for finding in findings if finding.severity == SERIOUS_SEVERITY)
    unresolved_serious = sum(1 for finding in findings if finding.severity == SERIOUS_SEVERITY and not finding.resolved)
    if unresolved_serious:
        if state.exhausted(phase):
            state.next_action = "blocked"
            state.history.append(
                HistoryEntry(node=gate_name, at="T", result=f"{engine_name} 未解决严重 {unresolved_serious}/{severe_count} 且已达 {state.attempts[phase]} 轮上限；停止自动推进")
            )
        else:
            state.next_action = "repair"
            state.history.append(
                HistoryEntry(node=gate_name, at="T", result=f"{engine_name} 未解决严重 {unresolved_serious}/{severe_count}；即使 pass={reported_pass} 也回 {phase}_writer 定向修复")
            )
        return state
    if reported_pass:
        state.next_action = "can_advance"
        state.history.append(
            HistoryEntry(node=gate_name, at="T", result=f"{engine_name} 通过；严重 {severe_count} 且无未解决严重；可推进")
        )
    elif state.exhausted(phase):
        state.next_action = "blocked"
        state.history.append(
            HistoryEntry(node=gate_name, at="T", result=f"{engine_name} 未通过且已达 {state.attempts[phase]} 轮上限；停止自动推进")
        )
    else:
        state.next_action = "repair"
        state.history.append(
            HistoryEntry(node=gate_name, at="T", result=f"{engine_name} 未通过但无未解决严重；回 {phase}_writer 定向修复")
        )
    return state


def _interrupt_for_questions(state: PRDState, phase: str) -> PRDState:
    interrupt(
        {
            "reason": f"{phase} 阶段存在阻塞 PM 决策的问题，需回答后再推进",
            "questions": [_question_payload(question) for question in state.blocking_questions()],
            "answer_file": str(_answers_path(state, phase).relative_to(REPO)),
            "how_to_resume": f"补齐答案后运行: python engine/run.py {state.prd_id} --resume",
        }
    )
    state.open_questions = []
    state.next_action = "retry_gate"
    state.history.append(HistoryEntry(node=f"{phase}_gate", at="T", result="PM 已处理阻塞问题；从 gate 断点继续，不重跑上游 writer"))
    return state


def input_intake_writer(state: PRDState) -> PRDState:
    return writer_node(state, "input_intake")


def input_intake_gate(state: PRDState) -> PRDState:
    return gate_node(state, "input_intake")


def routing_writer(state: PRDState) -> PRDState:
    return writer_node(state, "routing")


def routing_gate(state: PRDState) -> PRDState:
    return gate_node(state, "routing")


def outline_writer(state: PRDState) -> PRDState:
    return writer_node(state, "outline")


def outline_gate(state: PRDState) -> PRDState:
    return gate_node(state, "outline")


def draft_writer(state: PRDState) -> PRDState:
    return writer_node(state, "draft")


def draft_gate(state: PRDState) -> PRDState:
    return gate_node(state, "draft")


def review_writer(state: PRDState) -> PRDState:
    return writer_node(state, "review")


def review_gate(state: PRDState) -> PRDState:
    return gate_node(state, "review")


def compress_writer(state: PRDState) -> PRDState:
    return writer_node(state, "compress")


def compress_gate(state: PRDState) -> PRDState:
    return gate_node(state, "compress")


def feedback_writer(state: PRDState) -> PRDState:
    return writer_node(state, "feedback")


def feedback_gate(state: PRDState) -> PRDState:
    state = gate_node(state, "feedback")
    if state.can_advance_from("feedback"):
        state.current_node = "done"
    return state
