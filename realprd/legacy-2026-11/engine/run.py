"""
orchestrator 入口 —— 用 LangGraph 原生 checkpointer + interrupt 驱动整张图。

一个入口取代手动敲 /extract /design /draft /deliver:
- 首跑:python run.py <PRD_ID>  → 从 START 跑,遇 interrupt(extract 未清零)停下打印问题。
- 续跑:PM 把回答写进 docs/prd/<PRD_ID>/extract/answers.md,再 python run.py <PRD_ID> --resume
  → checkpointer 按 thread_id 从断点恢复,不重跑已完成节点。

续跑靠 checkpointer(SqliteSaver)+ 固定 thread_id=PRD_ID,不再手搓 current_node。
中断靠 interrupt():图在 extract_gate 暂停,__interrupt__ 带出待答问题。
"""
from __future__ import annotations
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command

from state import PRDState
from graph_real import build_graph

REPO = Path(__file__).resolve().parent.parent
# checkpointer 落盘位置(仓外或 gitignore):所有 PRD 的续跑状态存这一个 sqlite
CKPT_DB = REPO / "engine" / ".engine-checkpoints.sqlite"


def _print_state(snapshot: dict):
    print("=== writer/gate 轨迹 ===")
    for h in snapshot.get("history", []):
        node = h.node if hasattr(h, "node") else h.get("node")
        result = h.result if hasattr(h, "result") else h.get("result")
        print(f"  -> {node}: {result}")
    print("=== 当前状态 ===")
    print("next_action:", snapshot.get("next_action"))
    arts = snapshot.get("artifacts", {})
    print("artifacts:", {k: (v.latest if v and hasattr(v, "latest") else v) for k, v in arts.items()})


def run(prd_id: str, resume: bool = False):
    config = {"configurable": {"thread_id": prd_id}, "recursion_limit": 50}

    with SqliteSaver.from_conn_string(str(CKPT_DB)) as ckpt:
        app = build_graph(checkpointer=ckpt)

        if resume:
            print(f"=== 续跑 {prd_id}(从断点恢复)===", flush=True)
            result = app.invoke(Command(resume=True), config)
        else:
            print(f"=== 首跑 {prd_id} ===", flush=True)
            result = app.invoke(PRDState(prd_id=prd_id), config)

        # 检测 interrupt:图在 extract_gate 暂停,等 PM 答题
        if "__interrupt__" in result:
            intr = result["__interrupt__"]
            payload = intr[0].value if isinstance(intr, (list, tuple)) else intr
            print("\n=== ⏸ 图已暂停,等 PM 回答 ===")
            print(payload.get("reason", ""))
            for q in payload.get("questions", []):
                print(f"  [{q['owner']}] {q['id']}: {q['text']}")
            print(f"\n{payload.get('how_to_resume', '')}")
            print(f"→ 答完运行: python3 engine/run.py {prd_id} --resume")
            return

        _print_state(result)
        if result.get("next_action") == "blocked":
            print("\n⚠️ 有节点未能结果达标或达到自动修复上限，需人工介入(见轨迹/findings)")
        elif result.get("next_action") == "can_advance":
            print("\n✅ 流程已按结果门禁推进完成")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 engine/run.py <PRD_ID> [--resume]")
        sys.exit(1)
    run(sys.argv[1], resume="--resume" in sys.argv)