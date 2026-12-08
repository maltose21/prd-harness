"""
jdknowledge LangGraph 单一入口。

首跑：python engine/run.py <PRD_ID>
续跑：python engine/run.py <PRD_ID> --resume
"""

from __future__ import annotations

import argparse
import sqlite3
import sys
import warnings
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

warnings.filterwarnings("ignore")

from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command

from graph_real import build_graph
from nodes import _requested_gate_engine
from state import HistoryEntry, PRDState


REPO = Path(__file__).resolve().parent.parent
CKPT_DB = REPO / "engine" / "engine-checkpoints.sqlite"
RECURSION_LIMIT = 80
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
    CKPT_DB.parent.mkdir(parents=True, exist_ok=True)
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


def _input_exists(prd_id: str) -> bool:
    prd_dir = REPO / "docs" / "prd" / prd_id
    return any(
        path.is_file()
        for path in (
            prd_dir / "input_intake" / "_input.md",
            prd_dir / "extract" / "_input.md",
            prd_dir / "_input.md",
        )
    )


def _interrupt_payload(result: Any, snapshot: Any) -> dict[str, Any] | None:
    if isinstance(result, dict) and result.get("__interrupt__"):
        return _unwrap_interrupt(result["__interrupt__"])
    for task in getattr(snapshot, "tasks", ()) or ():
        interrupts = getattr(task, "interrupts", None) or ()
        if interrupts:
            return _unwrap_interrupt(interrupts)
    return None


def _unwrap_interrupt(raw: Any) -> dict[str, Any]:
    item = raw[0] if isinstance(raw, (list, tuple)) else raw
    value = getattr(item, "value", item)
    return value if isinstance(value, dict) else {"reason": str(value)}


def _artifact_path(artifact: Any) -> str:
    return _get(artifact, "path") or _get(artifact, "latest") or ""


def _print_interrupt(prd_id: str, payload: dict[str, Any]) -> None:
    answer_file = payload.get("answer_file") or f"docs/prd/{prd_id}/answers.md"
    print("\n=== ⏸ 图已暂停，等待 PM 答题 ===")
    print(payload.get("reason", "存在阻塞问题，需补齐后再续跑。"))
    for question in payload.get("questions", []):
        print(f"  [{question.get('owner', '产品')}] {question.get('id', '?')}: {question.get('text', '')}")
    print(f"\n请把答案写入: {answer_file}")
    print(f"续跑命令: python engine/run.py {prd_id} --resume")


def _print_state(values: dict[str, Any]) -> None:
    print("\n=== writer/gate 轨迹 ===")
    for entry in values.get("history", []):
        print(f"  -> {_get(entry, 'node')}: {_get(entry, 'result', '')}")

    print("\n=== 当前状态 ===")
    print("current_node:", values.get("current_node"))
    print("next_action:", values.get("next_action"))
    print("gate_engine:", values.get("gate_engine") or "-")
    artifacts = values.get("artifacts", {}) or {}
    print("artifacts:")
    for phase, artifact in artifacts.items():
        path = _artifact_path(artifact)
        if path:
            print(f"  - {phase}: {path}")


def _gate_error_phase(values: dict[str, Any]) -> str | None:
    if values.get("next_action") != "blocked":
        return None
    phase = values.get("current_node")
    if not phase or phase == "done":
        return None
    gate = (values.get("gates") or {}).get(f"{phase}_gate")
    return phase if _get(gate, "level") == "GATE_ERROR" else None


def _revive_gate_error(app: Any, config: dict[str, Any], values: dict[str, Any]) -> dict[str, Any]:
    phase = _gate_error_phase(values)
    if not phase:
        return config
    requested = _requested_gate_engine(phase=phase)

    attempts = dict(values.get("attempts") or {})
    attempts[phase] = min(attempts.get(phase, 0), PRDState.MAX_ATTEMPTS - 1)
    history = list(values.get("history") or [])
    history.append(
        HistoryEntry(
            node=f"{phase}_gate",
            at="T",
            result=f"外部 gate error 后按阶段 gate 策略 requested_engine={requested} 恢复重试当前 gate；不重跑上游 writer",
        )
    )
    return app.update_state(
        config,
        {
            "next_action": "retry_gate",
            "attempts": attempts,
            "history": history,
            "gate_engine_requested": requested,
        },
        as_node=f"{phase}_gate",
    )


def run(prd_id: str, resume: bool = False) -> int:
    config = {"configurable": {"thread_id": prd_id}, "recursion_limit": RECURSION_LIMIT}
    with _checkpointer() as checkpointer:
        app = build_graph(checkpointer=checkpointer)
        existing = app.get_state(config)
        if resume and not existing.values:
            print(f"{prd_id}: 没有 checkpoint，无法续跑。先执行: python engine/run.py {prd_id}")
            return 1
        if not resume and existing.values:
            print(f"{prd_id}: 已存在 checkpoint。为避免重跑已完成节点，请执行: python engine/run.py {prd_id} --resume")
            return 1
        if not resume and not _input_exists(prd_id):
            print(f"{prd_id}: 未找到输入。请先创建 docs/prd/{prd_id}/input_intake/_input.md")
            return 1

        if resume:
            print(f"=== 续跑 {prd_id}（从 checkpoint 断点恢复）===", flush=True)
            config = _revive_gate_error(app, config, existing.values or {})
            result = app.invoke(Command(resume=True), config)
        else:
            print(f"=== 首跑 {prd_id} ===", flush=True)
            result = app.invoke(PRDState(prd_id=prd_id), config)
        snapshot = app.get_state(config)

    payload = _interrupt_payload(result, snapshot)
    if payload:
        _print_interrupt(prd_id, payload)
        return 0

    values = snapshot.values or (result if isinstance(result, dict) else {})
    _print_state(values)
    next_action = values.get("next_action")
    if next_action == "blocked":
        print("\n⚠️ 流程已停止：有 gate 未通过或达到自动修复上限，请先看 status/findings。")
    elif values.get("current_node") == "done":
        print("\n✅ 流程已到 END，终版/反馈产物已按图生成。")
    else:
        print(f"\nℹ️ 当前 next_action={next_action}，可查看: python engine/status.py {prd_id}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="运行 jdknowledge LangGraph PRD 引擎")
    parser.add_argument("prd_id", help="docs/prd/<PRD_ID> 对应的需求 ID")
    parser.add_argument("--resume", action="store_true", help="从 checkpoint interrupt 断点续跑")
    args = parser.parse_args()
    return run(args.prd_id, resume=args.resume)


if __name__ == "__main__":
    sys.exit(main())
