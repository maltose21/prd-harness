"""
阶段1 埋点验证 —— 第一步:纯技术链路验证。

只证明"Python subprocess 起 claude → 让它调一个 card- skill → 拿回产物"这条链路通。
采集埋点能不能采到是另一层(取决于用哪个 agent 环境),不在这一步。

用最轻的只读任务:让 agent 报告一个 card- skill 的用途,限权只读,不写任何文件。
"""
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def spawn_agent(prompt: str, timeout: int = 180) -> tuple[int, str, str]:
    """起一个非交互 claude,允许 Skill 工具,返回 (exit_code, stdout, stderr)。"""
    cmd = [
        "claude", "-p", prompt,
        "--allowedTools", "Skill", "Read", "Grep", "Glob",  # 关键:放开 Skill 工具
    ]
    proc = subprocess.run(
        cmd, cwd=str(REPO), capture_output=True, text=True, timeout=timeout,
    )
    return proc.returncode, proc.stdout, proc.stderr


if __name__ == "__main__":
    # 关键:必须让 agent 真的用 Skill 工具 invoke,而不是 Read 那个 md 文件。
    # 采集器 matcher 是 PostToolUse:Skill,只认 Skill 工具调用(Read 文件不算,见 CLAUDE.md 铁律)。
    prompt = (
        "请使用 Skill 工具调用 card-knowledge-loader 这个 skill(即执行 Skill(skill=\"card-knowledge-loader\"))。"
        "这是一次采集验证,目的就是触发一次真实的 Skill 工具调用。"
        "调用后用一句话说明这个 skill 加载了什么。"
    )
    print("=== 起 agent 中(最长等 180s,必须走 Skill 工具)... ===")
    try:
        code, out, err = spawn_agent(prompt)
    except subprocess.TimeoutExpired:
        print("❌ 超时:agent 180s 没返回")
        sys.exit(1)
    print(f"exit_code: {code}")
    print(f"--- stdout ---\n{out.strip()[:800]}")
    if err.strip():
        print(f"--- stderr ---\n{err.strip()[:400]}")
    if code == 0 and out.strip():
        print("\n✅ 技术链路通:Python subprocess 起 claude → 拿回产物")
    else:
        print("\n❌ 链路不通,看上面报错")
        sys.exit(1)
