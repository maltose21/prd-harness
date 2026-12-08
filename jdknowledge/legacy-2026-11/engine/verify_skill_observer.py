"""
Run the jdbean Skill observer go/no-go check.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PROJECT_TRANSCRIPTS = (
    Path.home()
    / ".claude/projects/-Users-cuizhaoming1-Documents-trae-projects-jdknowledge"
)
OBSERVER_ROOT = Path.home() / ".local/share/ai-skill-observer"
JDBEAN_DRAFT_SKILL_ID = (
    "domains/finance/skills/02-sub-prd/jdbean/jdbean-draft-pipeline"
)


def run_claude(session_id: str, allowed_tools: list[str], prompt: str) -> dict[str, object]:
    claude = shutil.which("claude")
    if claude is None:
        raise RuntimeError("claude CLI not found in PATH")

    environment = os.environ.copy()
    environment["SKILL_OBSERVER_KEEP_SENT"] = "1"
    environment["SKILL_OBSERVER_FEEDBACK_PROMPT_ENABLED"] = "false"

    command = [
        claude,
        "--output-format",
        "json",
        "--allowedTools",
        " ".join(allowed_tools),
        "--session-id",
        session_id,
        "-p",
        prompt,
    ]
    if "Skill" not in allowed_tools:
        command[5:5] = ["--disallowedTools", "Skill"]

    completed = subprocess.run(
        command,
        cwd=REPO_ROOT,
        env=environment,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=120,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(
            "claude exited with "
            f"{completed.returncode}: {completed.stderr.strip() or completed.stdout.strip()}"
        )
    return json.loads(completed.stdout)


def observer_events(session_id: str) -> list[dict[str, object]]:
    events: list[dict[str, object]] = []
    for store_name in ("sent", "spool"):
        store = OBSERVER_ROOT / store_name
        if not store.exists():
            continue
        for event_file in sorted(store.glob("*.json"), key=lambda path: path.stat().st_mtime):
            try:
                event = json.loads(event_file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            if event.get("run_id") != session_id:
                continue
            event["_observer_store"] = store_name
            event["_observer_file"] = event_file.name
            events.append(event)
    return events


def wait_for_observer_events(session_id: str, expected_minimum: int) -> list[dict[str, object]]:
    deadline = time.time() + 10
    while True:
        events = observer_events(session_id)
        if len(events) >= expected_minimum or time.time() >= deadline:
            return events
        time.sleep(0.5)


def transcript_tool_counts(session_id: str) -> dict[str, int]:
    transcript = PROJECT_TRANSCRIPTS / f"{session_id}.jsonl"
    counts = {"Read": 0, "Skill": 0}
    if not transcript.exists():
        return counts
    for line in transcript.read_text(encoding="utf-8", errors="ignore").splitlines():
        for tool_name in counts:
            compact = f'"name":"{tool_name}"'
            spaced = f'"name": "{tool_name}"'
            hook = f'"tool_name":"{tool_name}"'
            if compact in line or spaced in line or hook in line:
                counts[tool_name] += 1
    return counts


def compact_event(event: dict[str, object]) -> dict[str, object]:
    return {
        "event_type": event.get("event_type"),
        "run_id": event.get("run_id"),
        "skill_id": event.get("skill_id"),
        "actor_username": event.get("actor_username"),
        "payload": event.get("payload"),
        "observer_store": event.get("_observer_store"),
        "observer_file": event.get("_observer_file"),
    }


def main() -> int:
    positive_session_id = str(uuid.uuid4())
    positive_result = run_claude(
        positive_session_id,
        ["Skill", "Read"],
        "用 Skill 工具调用 jdbean-draft-pipeline 做个空转验证。"
        "不要写文件，不要执行业务流程，只需确认 Skill 已被调用并回复 SKILL_EMPTY_RUN_OK。",
    )
    positive_events = wait_for_observer_events(positive_session_id, 2)
    positive_tool_counts = transcript_tool_counts(positive_session_id)

    draft_events = [
        event
        for event in positive_events
        if event.get("skill_id") == JDBEAN_DRAFT_SKILL_ID
    ]
    positive_ok = (
        positive_result.get("is_error") is False
        and positive_tool_counts["Skill"] >= 1
        and {event.get("event_type") for event in draft_events}
        >= {"skill.started", "skill.completed"}
    )

    negative_session_id = str(uuid.uuid4())
    negative_result = run_claude(
        negative_session_id,
        ["Read"],
        "反向验证：禁止使用任何 Skill。你必须先用 Read 工具读取 "
        f"{REPO_ROOT / 'docs/PROGRESS.md'}，然后只回复该文件第一行加 READ_ONLY_OK。",
    )
    negative_events = wait_for_observer_events(negative_session_id, 0)
    negative_tool_counts = transcript_tool_counts(negative_session_id)
    negative_ok = (
        negative_result.get("is_error") is False
        and negative_tool_counts["Read"] >= 1
        and negative_tool_counts["Skill"] == 0
        and len(negative_events) == 0
    )

    report = {
        "positive": {
            "session_id": positive_session_id,
            "claude_result": positive_result.get("result"),
            "tool_counts": positive_tool_counts,
            "observer_events": [compact_event(event) for event in positive_events],
            "ok": positive_ok,
        },
        "negative": {
            "session_id": negative_session_id,
            "claude_result": negative_result.get("result"),
            "tool_counts": negative_tool_counts,
            "observer_events": [compact_event(event) for event in negative_events],
            "ok": negative_ok,
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if positive_ok and negative_ok else 1


if __name__ == "__main__":
    sys.exit(main())
