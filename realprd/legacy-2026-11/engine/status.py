"""
审计台账 + 状态查看 —— 展示 writer/gate 分离后的结果导向推进状态。

用法: python3 engine/status.py <PRD_ID>
"""
from __future__ import annotations
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

from langgraph.checkpoint.sqlite import SqliteSaver

from graph_real import build_graph

REPO = Path(__file__).resolve().parent.parent
CKPT_DB = REPO / "engine" / ".engine-checkpoints.sqlite"

PHASES = [
    ("extract", None, "Phase1 需求提取"),
    ("design", "design_outcome_gate", "Phase1.5 功能点设计"),
    ("draft", "draft_outcome_gate", "Phase2 PRD正文"),
    ("deliver", "deliver_outcome_gate", "Phase3 交付版"),
]

LEGACY_GATES = {
    "design": "design_reviewed",
    "draft": "draft_reached_L1",
    "deliver": "deliver_verified",
}


def _get(obj, key, default=None):
    return getattr(obj, key, obj.get(key, default) if isinstance(obj, dict) else default)


def show(prd_id: str):
    config = {"configurable": {"thread_id": prd_id}}
    with SqliteSaver.from_conn_string(str(CKPT_DB)) as ckpt:
        app = build_graph(checkpointer=ckpt)
        snap = app.get_state(config)

    if not snap.values:
        print(f"{prd_id}: 还没跑过(无 checkpoint)。首跑: python3 engine/run.py {prd_id}")
        return

    v = snap.values
    gates = v.get("gates", {})
    arts = v.get("artifacts", {})
    attempts = v.get("attempts", {})

    print(f"╔══ {prd_id} RealPRD 结果导向台账 ══")
    for phase, gate_name, cn in PHASES:
        art = arts.get(phase)
        art_s = _get(art, "latest") if art else None
        if phase == "extract":
            oq = [q for q in v.get("open_questions", []) if _get(q, "blocking", True)]
            if art_s and not oq:
                mark = "✅ 阻塞问题清零"
            elif art_s:
                mark = f"⏸ {len(oq)}问待答"
            else:
                mark = "· 未开始"
            print(f"║ {cn}: {mark}" + (f"  → {art_s}" if art_s else ""))
            continue

        g = gates.get(gate_name) or gates.get(LEGACY_GATES.get(phase, ""))
        passed = _get(g, "passed") if g else None
        level = _get(g, "level", "") if g else ""
        att = attempts.get(phase, 0)
        if g is None:
            mark = "· 未开始"
        elif passed:
            mark = f"✅ 结果门禁通过 {level}"
        else:
            mark = f"❌ 结果门禁未过 {level}(已跑{att}轮)"
        print(f"║ {cn}: {mark}" + (f"  → {art_s}" if art_s else ""))
        if g:
            progress = _get(g, "goal_progress", "")
            review_path = _get(g, "review_path", "")
            if progress:
                print(f"║    目标推进：{progress}")
            if review_path:
                print(f"║    评审报告：{review_path}")

        if g and not passed:
            findings = _get(g, "findings", [])
            for f in findings:
                print(f"║    [{_get(f,'severity')}] {_get(f,'id')} {_get(f,'title')}" + (f" @{_get(f,'location','')}" if _get(f,'location','') else ""))
            signals = _get(g, "framework_signals", [])
            for s in signals:
                print(f"║    [框架信号] {_get(s,'id')} {_get(s,'title')}")

    print("╠══ 当前 ══")
    nxt = snap.next
    if not nxt:
        print("║ 流程已停止/跑完(END)。若 next_action=blocked，请看上方 findings 后人工处理。")
    elif "__interrupt__" in v or (snap.tasks and any(getattr(t, "interrupts", None) for t in snap.tasks)):
        print(f"║ ⏸ 暂停等 PM 答题 → 答完写 answers.md 或对应说明文件，运行: python3 engine/run.py {prd_id} --resume")
    else:
        print(f"║ 停在节点: {nxt} → 继续: python3 engine/run.py {prd_id}")
    print(f"║ next_action: {v.get('next_action')}")
    print("╚" + "═" * 20)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 engine/status.py <PRD_ID>")
        sys.exit(1)
    show(sys.argv[1])
