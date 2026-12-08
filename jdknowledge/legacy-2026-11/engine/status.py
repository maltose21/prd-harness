"""
jdknowledge LangGraph 台账查看。

用法：python engine/status.py <PRD_ID>
"""

from __future__ import annotations

import argparse
import sqlite3
import sys
import time
import warnings
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

warnings.filterwarnings("ignore")

from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer
from langgraph.checkpoint.sqlite import SqliteSaver

from graph_real import build_graph
from nodes import PHASES, PHASE_DESC, gate_cache_snapshot


REPO = Path(__file__).resolve().parent.parent
CKPT_DB = REPO / "engine" / "engine-checkpoints.sqlite"
SERDE_MODULES = [
    ("state", "Artifact"),
    ("state", "Finding"),
    ("state", "Gate"),
    ("state", "HistoryEntry"),
    ("state", "OpenQuestion"),
    ("engine.state", "Artifact"),
    ("engine.state", "Finding"),
    ("engine.state", "Gate"),
    ("engine.state", "HistoryEntry"),
    ("engine.state", "OpenQuestion"),
]


@contextmanager
def _checkpointer() -> Iterator[SqliteSaver]:
    conn = sqlite3.connect(str(CKPT_DB), check_same_thread=False)
    try:
        serde = JsonPlusSerializer(allowed_msgpack_modules=SERDE_MODULES)
        yield SqliteSaver(conn, serde=serde)
    finally:
        conn.close()


def _get(value: Any, key: str, default: Any = None) -> Any:
    if isinstance(value, dict):
        return value.get(key, default)
    return getattr(value, key, default)


def _artifact_path(artifact: Any) -> str:
    return _get(artifact, "path") or _get(artifact, "latest") or ""


def _is_interrupted(snapshot: Any) -> bool:
    for task in getattr(snapshot, "tasks", ()) or ():
        if getattr(task, "interrupts", None):
            return True
    return False


def _print_findings(gate: Any) -> None:
    for finding in _get(gate, "findings", []) or []:
        severity = _get(finding, "severity", "?")
        title = _get(finding, "title", "")
        finding_id = _get(finding, "id", "?")
        location = _get(finding, "location", "")
        suffix = f" @{location}" if location else ""
        print(f"║    [{severity}] {finding_id} {title}{suffix}")


def _format_seconds(value: Any) -> str:
    try:
        seconds = float(value)
    except (TypeError, ValueError):
        seconds = 0.0
    if seconds <= 0:
        return "-"
    return f"{seconds:.1f}s"


def _cache_line(cache: dict[str, Any] | None) -> str:
    if not cache:
        return ""
    context = cache.get("context") or {}
    requested = cache.get("requested_engine") or context.get("requested_engine") or "-"
    selected = cache.get("selected_engine") or context.get("selected_engine") or "-"
    actual = cache.get("actual_engine") or selected
    status = cache.get("status") or "unknown"
    duration = cache.get("duration_seconds")
    if status == "running":
        started_epoch = cache.get("started_epoch")
        try:
            duration = max(0.0, time.time() - float(started_epoch))
        except (TypeError, ValueError):
            duration = 0.0
    path = cache.get("cache_path") or "-"
    timeout = cache.get("timeout_seconds") or "-"
    return (
        f"语义缓存：status={status} actual={actual} requested={requested} "
        f"elapsed={_format_seconds(duration)} timeout={timeout}s path={path}"
    )


def _print_gate_runtime(gate: Any, cache: dict[str, Any] | None) -> None:
    duration = _get(gate, "duration_seconds", 0.0)
    cache_path = _get(gate, "cache_path", "")
    cache_status = _get(gate, "cache_status", "")
    if duration or cache_path or cache_status:
        print(
            f"║    耗时：{_format_seconds(duration)} status={cache_status or 'completed'} cache={cache_path or '-'}"
        )
    if not cache:
        return
    line = _cache_line(cache)
    if line and cache_path != cache.get("cache_path"):
        print(f"║    {line}")


def _print_questions(values: dict[str, Any]) -> None:
    questions = [q for q in values.get("open_questions", []) or [] if _get(q, "blocking", True)]
    for question in questions:
        print(f"║    [待答] {_get(question, 'id', '?')} {_get(question, 'owner', '产品')}: {_get(question, 'text', '')}")


def show(prd_id: str) -> int:
    config = {"configurable": {"thread_id": prd_id}}
    with _checkpointer() as checkpointer:
        app = build_graph(checkpointer=checkpointer)
        snapshot = app.get_state(config)

    if not snapshot.values:
        print(f"{prd_id}: 还没跑过（无 checkpoint）。首跑: python engine/run.py {prd_id}")
        return 0

    values = snapshot.values
    gates = values.get("gates", {}) or {}
    artifacts = values.get("artifacts", {}) or {}
    attempts = values.get("attempts", {}) or {}

    print(f"╔══ {prd_id} jdknowledge LangGraph 台账 ══")
    for phase in PHASES:
        gate_name = f"{phase}_gate"
        artifact = artifacts.get(phase)
        artifact_text = _artifact_path(artifact)
        gate = gates.get(gate_name)
        cache = gate_cache_snapshot(prd_id, phase)
        attempt = attempts.get(phase, 0)
        if gate is None and not artifact_text:
            mark = "⏳ 语义 gate 运行中" if cache and cache.get("status") == "running" else "· 未开始"
        elif gate is None:
            mark = "⏳ 语义 gate 运行中" if cache and cache.get("status") == "running" else "⏳ 已产出，待 gate"
        elif _get(gate, "passed", False):
            mark = f"✅ 门禁通过 {_get(gate, 'level', '')}".rstrip()
        else:
            mark = f"❌ 门禁未过 {_get(gate, 'level', '')}（已跑{attempt}轮）".rstrip()
        print(f"║ {phase}: {mark}")
        print(f"║    阶段：{PHASE_DESC[phase]}")
        if artifact_text:
            print(f"║    产物：{artifact_text}")
        if gate is not None:
            engine = _get(gate, "engine", "") or values.get("gate_engine") or "-"
            requested = _get(gate, "requested_engine", "") or values.get("gate_engine_requested") or "-"
            print(f"║    gate：actual={engine} requested={requested} level={_get(gate, 'level', '-')}")
            progress = _get(gate, "goal_progress", "")
            review_path = _get(gate, "review_path", "")
            if progress:
                print(f"║    推进：{progress}")
            if review_path:
                print(f"║    评审：{review_path}")
            _print_gate_runtime(gate, cache)
            _print_findings(gate)
        elif cache:
            print(f"║    {_cache_line(cache)}")

    print("╠══ 当前 ══")
    _print_questions(values)
    if _is_interrupted(snapshot):
        print(f"║ 下一步：补齐答案后运行 python engine/run.py {prd_id} --resume")
    elif values.get("next_action") == "blocked":
        print("║ 下一步：人工处理上方 findings；不要盲目重跑。")
    elif values.get("current_node") == "done":
        print("║ 下一步：流程已到 END，可做人工对比和提交。")
    elif snapshot.next:
        print(f"║ 下一步：停在 {snapshot.next}，继续运行 python engine/run.py {prd_id} --resume")
    else:
        print(f"║ 下一步：查看产物后按需运行 python engine/run.py {prd_id} --resume")
    print(f"║ current_node: {values.get('current_node')}")
    print(f"║ next_action: {values.get('next_action')}")
    print("╚" + "═" * 28)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="查看 jdknowledge LangGraph PRD 引擎台账")
    parser.add_argument("prd_id", help="docs/prd/<PRD_ID> 对应的需求 ID")
    args = parser.parse_args()
    return show(args.prd_id)


if __name__ == "__main__":
    sys.exit(main())
