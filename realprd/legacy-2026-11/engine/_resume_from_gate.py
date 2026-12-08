"""从 checkpoint 当前待执行节点(design_gate)续跑到 END。
用于 attempts 误杀修复后、update_state 已把图指回 design_gate 的场景。
非 interrupt 续跑，故用 invoke(None) 按现有 state 从 next 节点继续。"""
import warnings; warnings.filterwarnings("ignore")
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))  # engine/ 入 path
from langgraph.checkpoint.sqlite import SqliteSaver
from graph_real import build_graph

DB = str(Path(__file__).resolve().parent / ".engine-checkpoints.sqlite")
PRD = "PRD-2026-027V"

with SqliteSaver.from_conn_string(DB) as ckpt:
    app = build_graph(checkpointer=ckpt)
    cfg = {"configurable": {"thread_id": PRD}, "recursion_limit": 50}
    result = app.invoke(None, cfg)  # None = 不注入新输入，从 checkpoint next 节点继续
    print("=== 续跑完成 ===", flush=True)
    if "__interrupt__" in result:
        p = result["__interrupt__"][0].value
        print("⏸ 图已暂停,等 PM 回答:", p.get("reason", ""))
        for q in p.get("questions", []):
            print(f"  [{q['owner']}] {q['id']}: {q['text']}")
        print(f"→ 答完写 answers.md 后续跑")
    else:
        g = lambda k: result.get(k) if isinstance(result, dict) else getattr(result, k, None)
        print("next_action:", g("next_action"))
        arts = g("artifacts") or {}
        print("artifacts:", {k: (v.latest if hasattr(v, "latest") else str(v)[:50]) for k, v in arts.items()})
        if g("next_action") == "blocked":
            print("⚠️ blocked,需人工介入")
        elif g("next_action") == "can_advance":
            print("✅ 流程已推进完成")
