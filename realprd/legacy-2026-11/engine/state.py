"""
共享状态 — RealPRD 图的地基。

核心取向：结果导向，而不是“指令合规审计”。
- writer 节点负责产出阶段性 artifact；仍按 RealPRD 项目硬规则调用 card-* skill。
- gate 节点负责独立判断 artifact 是否足以推进目标；不把“有没有逐条遵守某些过程指令”作为核心门禁。
- gate 只输出结构化结论：是否通过、质量层级、findings、修复建议、是否需要 PM 拍板。

state.json 落在 docs/prd/{prd_id}/state.json,与 meta.yaml 并列。
"""
from __future__ import annotations
import json
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Literal, Optional


# Phase 是业务阶段；graph_real.py 会把每个 phase 展开成 writer/gate 两类节点。
Node = Literal["extract", "design", "draft", "deliver", "done"]

# 下一步动作 —— orchestrator 读它决定：等 PM / 可自动推进 / 卡住了 / 修复重跑。
NextAction = Literal["await_pm", "can_advance", "repair", "blocked"]


@dataclass
class Finding:
    """一条结果导向 finding。

    severity:
      - 严重：不修会导致目标无法合理推进（误解需求、漏关键业务规则、越界、方案不可落地等）。
      - 一般：会影响产研理解或后续实现质量，但不一定阻断下游。
      - 提醒：表达、补充说明、低风险优化。
    """
    id: str
    severity: Literal["严重", "一般", "提醒"]
    title: str
    location: str = ""
    evidence: str = ""
    suggestion: str = ""
    resolved: bool = False


@dataclass
class FrameworkSignal:
    """gate 发现“标尺/拆分框架可能有问题”时记录。

    这类信号不是普通 writer 错误：它说明当前拆分方式、需求类型判断、问题建模本身可能不稳。
    默认不自动让 writer 猜着改，达到严重程度时应交 PM 或归因流程确认。
    """
    id: str
    title: str
    evidence: str = ""
    suggestion: str = ""


@dataclass
class Gate:
    """一道结果门禁的状态。

    passed 不是“过程完全合规”，而是 gate 独立判断：当前产物能否合理推进到下一阶段。
    review_path 可选记录 gate 报告文件；goal_progress 用自然语言说明对目标推进的贡献/风险。
    """
    passed: bool = False
    evidence: str = ""
    level: str = ""                                    # L0 / L1 / L2 / PASS_WITH_WARNINGS
    review_path: str = ""
    goal_progress: str = ""
    findings: list[Finding] = field(default_factory=list)
    framework_signals: list[FrameworkSignal] = field(default_factory=list)


@dataclass
class OpenQuestion:
    """一个阻塞往下走的未决问题。非阻塞事项不进这里。"""
    id: str
    owner: Literal["产品", "业务", "研发"]
    text: str
    blocking: bool = True


@dataclass
class Artifact:
    """一个 phase 的产物：最新文件路径 + 版本号。节点间靠它明确交接。"""
    latest: str
    version: int


@dataclass
class HistoryEntry:
    node: str
    at: str        # ISO 时间戳；当前实现用调用方给的短标记，保持原行为。
    result: str


@dataclass
class PRDState:
    """一个 PRD 的动态状态全景。"""
    prd_id: str
    current_node: Node = "extract"
    next_action: NextAction = "await_pm"
    gates: dict[str, Gate] = field(default_factory=dict)
    open_questions: list[OpenQuestion] = field(default_factory=list)
    artifacts: dict[str, Optional[Artifact]] = field(default_factory=dict)
    history: list[HistoryEntry] = field(default_factory=list)
    # 每个 phase 的 writer/gate 修复轮次。超过上限后不继续烧钱，交人处理。
    attempts: dict[str, int] = field(default_factory=dict)

    MAX_ATTEMPTS = 3

    def blocking_questions(self) -> list[OpenQuestion]:
        return [q for q in self.open_questions if q.blocking]

    def gate_passed(self, name: str) -> bool:
        g = self.gates.get(name)
        return bool(g and g.passed)

    def exhausted(self, node: Node) -> bool:
        return self.attempts.get(node, 0) >= self.MAX_ATTEMPTS

    def can_advance_from(self, node: Node) -> bool:
        """从某 phase 能不能往下走。

        结果导向原则：
        - extract：只看是否仍有阻塞 PM 决策问题。
        - design/draft/deliver：只看对应结果门禁是否认为“足以进入下一阶段”。
        - 达到最大轮次不再自动放行，而是 blocked 交人；避免有问题的 PRD 被静默推进。
        """
        if node == "extract":
            return len(self.blocking_questions()) == 0
        if node == "design":
            return self.gate_passed("design_outcome_gate")
        if node == "draft":
            return self.gate_passed("draft_outcome_gate")
        if node == "deliver":
            return self.gate_passed("deliver_outcome_gate")
        return False

    @staticmethod
    def path_for(prd_dir: Path) -> Path:
        return prd_dir / "state.json"

    def save(self, prd_dir: Path) -> Path:
        p = self.path_for(prd_dir)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(_to_jsonable(self), ensure_ascii=False, indent=2),
                     encoding="utf-8")
        return p

    @classmethod
    def load(cls, prd_dir: Path) -> "PRDState":
        raw = json.loads(cls.path_for(prd_dir).read_text(encoding="utf-8"))
        return _from_jsonable(raw)


def _to_jsonable(s: PRDState) -> dict:
    return asdict(s)


def _finding_from(v: dict) -> Finding:
    return Finding(**v) if not isinstance(v, Finding) else v


def _signal_from(v: dict) -> FrameworkSignal:
    return FrameworkSignal(**v) if not isinstance(v, FrameworkSignal) else v


def _gate_from(v: dict) -> Gate:
    fs = [_finding_from(f) for f in v.get("findings", [])]
    sigs = [_signal_from(s) for s in v.get("framework_signals", [])]
    return Gate(
        passed=v.get("passed", False),
        evidence=v.get("evidence", ""),
        level=v.get("level", ""),
        review_path=v.get("review_path", ""),
        goal_progress=v.get("goal_progress", ""),
        findings=fs,
        framework_signals=sigs,
    )


def _artifact_from(v):
    if v is None:
        return None
    if isinstance(v, Artifact):
        return v
    return Artifact(**v)


def _from_jsonable(raw: dict) -> PRDState:
    return PRDState(
        prd_id=raw["prd_id"],
        current_node=raw.get("current_node", "extract"),
        next_action=raw.get("next_action", "await_pm"),
        gates={k: _gate_from(v) for k, v in raw.get("gates", {}).items()},
        open_questions=[OpenQuestion(**q) for q in raw.get("open_questions", [])],
        artifacts={k: _artifact_from(v) for k, v in raw.get("artifacts", {}).items()},
        history=[HistoryEntry(**h) for h in raw.get("history", [])],
        attempts=dict(raw.get("attempts", {})),
    )
