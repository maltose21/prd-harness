"""
jdknowledge LangGraph 共享状态。

图按 PRD 生成协议的 7 个业务阶段推进：
input_intake → routing → outline → draft → review → compress → feedback。
每个阶段由 writer 产出可交接 artifact，再由 gate 独立判断能否推进。
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Literal, Optional


Phase = Literal[
    "input_intake",
    "routing",
    "outline",
    "draft",
    "review",
    "compress",
    "feedback",
]
Node = Literal[
    "input_intake",
    "routing",
    "outline",
    "draft",
    "review",
    "compress",
    "feedback",
    "done",
]
NextAction = Literal["await_pm", "can_advance", "repair", "retry_gate", "blocked"]
Severity = Literal["严重", "一般", "提醒"]


@dataclass
class Finding:
    """门禁发现的一条问题。"""

    id: str
    severity: Severity
    title: str
    location: str = ""
    evidence: str = ""
    suggestion: str = ""
    resolved: bool = False


@dataclass
class Gate:
    """一道结果门禁的结构化结论。"""

    passed: bool = False
    level: str = ""
    findings: list[Finding] = field(default_factory=list)
    open_questions: list[OpenQuestion] = field(default_factory=list)
    evidence: str = ""
    review_path: str = ""
    goal_progress: str = ""
    engine: str = ""
    requested_engine: str = ""
    error: str = ""
    cache_path: str = ""
    cache_status: str = ""
    duration_seconds: float = 0.0
    started_at: str = ""
    finished_at: str = ""


@dataclass
class OpenQuestion:
    """阻塞继续推进的问题。"""

    id: str
    owner: Literal["产品", "业务", "研发"]
    text: str
    blocking: bool = True


@dataclass
class Artifact:
    """阶段产物路径和版本。"""

    path: str
    version: int


@dataclass
class HistoryEntry:
    """图执行轨迹。"""

    node: str
    at: str
    result: str


@dataclass
class PRDState:
    """一个 PRD 在 LangGraph 中流转的共享状态。"""

    prd_id: str
    current_node: Node = "input_intake"
    next_action: NextAction = "await_pm"
    gates: dict[str, Gate] = field(default_factory=dict)
    open_questions: list[OpenQuestion] = field(default_factory=list)
    artifacts: dict[str, Optional[Artifact]] = field(default_factory=dict)
    history: list[HistoryEntry] = field(default_factory=list)
    attempts: dict[str, int] = field(default_factory=dict)
    gate_engine: str = ""
    gate_engine_requested: str = ""

    MAX_ATTEMPTS = 3

    def blocking_questions(self) -> list[OpenQuestion]:
        return [question for question in self.open_questions if _is_blocking_question(question)]

    def gate_passed(self, phase: str) -> bool:
        gate = self.gates.get(f"{phase}_gate")
        if isinstance(gate, dict):
            return bool(gate.get("passed", False))
        return bool(gate and gate.passed)

    def exhausted(self, phase: str) -> bool:
        return self.attempts.get(phase, 0) >= self.MAX_ATTEMPTS

    def can_advance_from(self, phase: str) -> bool:
        if self.blocking_questions():
            return False
        if phase == "done":
            return True
        return self.gate_passed(phase)

    @staticmethod
    def path_for(prd_dir: Path) -> Path:
        return prd_dir / "state.json"

    def save(self, prd_dir: Path) -> Path:
        path = self.path_for(prd_dir)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(_to_jsonable(self), ensure_ascii=False, indent=2), encoding="utf-8")
        return path

    @classmethod
    def load(cls, prd_dir: Path) -> "PRDState":
        raw = json.loads(cls.path_for(prd_dir).read_text(encoding="utf-8"))
        return _from_jsonable(raw)


def _to_jsonable(state: PRDState) -> dict:
    return asdict(state)


def _finding_from(value: Finding | dict) -> Finding:
    return value if isinstance(value, Finding) else Finding(**value)


def _gate_from(value: Gate | dict) -> Gate:
    if isinstance(value, Gate):
        return value
    return Gate(
        passed=value.get("passed", False),
        level=value.get("level", ""),
        findings=[_finding_from(finding) for finding in value.get("findings", [])],
        open_questions=[_question_from(question) for question in value.get("open_questions", [])],
        evidence=value.get("evidence", ""),
        review_path=value.get("review_path", ""),
        goal_progress=value.get("goal_progress", ""),
        engine=value.get("engine", ""),
        requested_engine=value.get("requested_engine", ""),
        error=value.get("error", ""),
        cache_path=value.get("cache_path", ""),
        cache_status=value.get("cache_status", ""),
        duration_seconds=value.get("duration_seconds", 0.0),
        started_at=value.get("started_at", ""),
        finished_at=value.get("finished_at", ""),
    )


def _question_from(value: OpenQuestion | dict) -> OpenQuestion:
    return value if isinstance(value, OpenQuestion) else OpenQuestion(**value)


def _is_blocking_question(value: OpenQuestion | dict) -> bool:
    return value.get("blocking", True) if isinstance(value, dict) else value.blocking


def _artifact_from(value: Artifact | dict | None) -> Optional[Artifact]:
    if value is None or isinstance(value, Artifact):
        return value
    if "path" not in value and "latest" in value:
        value = {"path": value["latest"], "version": value.get("version", 1)}
    return Artifact(**value)


def _history_from(value: HistoryEntry | dict) -> HistoryEntry:
    return value if isinstance(value, HistoryEntry) else HistoryEntry(**value)


def _from_jsonable(raw: dict) -> PRDState:
    return PRDState(
        prd_id=raw["prd_id"],
        current_node=raw.get("current_node", "input_intake"),
        next_action=raw.get("next_action", "await_pm"),
        gates={name: _gate_from(gate) for name, gate in raw.get("gates", {}).items()},
        open_questions=[_question_from(question) for question in raw.get("open_questions", [])],
        artifacts={name: _artifact_from(artifact) for name, artifact in raw.get("artifacts", {}).items()},
        history=[_history_from(entry) for entry in raw.get("history", [])],
        attempts=dict(raw.get("attempts", {})),
        gate_engine=raw.get("gate_engine", ""),
        gate_engine_requested=raw.get("gate_engine_requested", ""),
    )
