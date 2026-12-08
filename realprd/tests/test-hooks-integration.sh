#!/usr/bin/env bash
# Integration test: verify hooks.json structure
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HOOKS="$SCRIPT_DIR/hooks/hooks.json"
PASS=0
FAIL=0

check() {
  local desc="$1" cmd="$2"
  if eval "$cmd" >/dev/null 2>&1; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc"
    FAIL=$((FAIL + 1))
  fi
}

echo "=== Test Suite: hooks.json integration ==="
echo ""

echo "--- Structure ---"
check "hooks.json is valid JSON" "python3 -c 'import json; json.load(open(\"$HOOKS\"))'"
check "has SessionStart" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"SessionStart\" in d[\"hooks\"]'"
check "has PreToolUse" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"PreToolUse\" in d[\"hooks\"]'"
check "has PostToolUse" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"PostToolUse\" in d[\"hooks\"]'"
check "has Stop" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"Stop\" in d[\"hooks\"]'"
check "all command hooks point to executable scripts" "python3 - <<'PY'
from pathlib import Path
import json
import re
root = Path('$SCRIPT_DIR')
data = json.loads(Path('$HOOKS').read_text())
bad = []
for event, matchers in data.get('hooks', {}).items():
    for matcher in matchers:
        for hook in matcher.get('hooks', []):
            if hook.get('type') != 'command':
                continue
            command = hook.get('command', '')
            if not command:
                bad.append(f'{event}/{matcher.get(\"matcher\", \"\")}: empty command')
                continue
            # 命令统一为 PLUGIN_ROOT 环境变量回退定位，脚本名从 "hooks/xxx.sh" 中提取
            if 'PLUGIN_ROOT' not in command:
                bad.append(f'{event}/{matcher.get(\"matcher\", \"\")}: command 未用 PLUGIN_ROOT 回退定位: {command[:60]}')
                continue
            names = re.findall(r'PLUGIN_ROOT/hooks/([A-Za-z0-9_.-]+)', command)
            if not names:
                bad.append(f'{event}/{matcher.get(\"matcher\", \"\")}: 提取不到 hooks 脚本名: {command[:60]}')
                continue
            for name in names:
                path = root / 'hooks' / name
                if not path.is_file():
                    bad.append(f'{event}/{matcher.get(\"matcher\", \"\")}: missing {name}')
                elif not path.stat().st_mode & 0o111:
                    bad.append(f'{event}/{matcher.get(\"matcher\", \"\")}: not executable {name}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"

echo ""
echo "--- PreToolUse/Write is command type ---"
check "Write hook is command type" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"Write\"]
assert len(write_hooks) == 1
assert write_hooks[0][\"hooks\"][0][\"type\"] == \"command\"
'"
check "PreToolUse Edit runs PRD write validator" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
edit_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"Edit\"]
assert len(edit_hooks) == 1
commands = [hook.get(\"command\", \"\") for hook in edit_hooks[0][\"hooks\"] if hook.get(\"type\") == \"command\"]
assert any(\"validate-prd-write\" in command for command in commands)
'"
check "PreToolUse Edit keeps semantic prompt gates" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
edit_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"Edit\"]
prompts = \"\\n\".join(hook.get(\"prompt\", \"\") for hook in edit_hooks[0][\"hooks\"] if hook.get(\"type\") == \"prompt\")
assert \"发现知识矛盾\" in prompts
assert \"追问职责边界校验\" in prompts
'"
check "PreToolUse MultiEdit mirrors Edit gates" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
multi_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"MultiEdit\"]
assert len(multi_hooks) == 1
commands = [hook.get(\"command\", \"\") for hook in multi_hooks[0][\"hooks\"] if hook.get(\"type\") == \"command\"]
prompts = \"\\n\".join(hook.get(\"prompt\", \"\") for hook in multi_hooks[0][\"hooks\"] if hook.get(\"type\") == \"prompt\")
assert any(\"validate-prd-write\" in command for command in commands)
assert \"发现知识矛盾\" in prompts
assert \"追问职责边界校验\" in prompts
'"
check "PreToolUse Write includes knowledge format prompt" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"Write\"]
assert len(write_hooks) == 1
prompts = \"\\n\".join(hook.get(\"prompt\", \"\") for hook in write_hooks[0][\"hooks\"] if hook.get(\"type\") == \"prompt\")
assert \"核心层标准格式\" in prompts
assert \"新建/整体重写文件必须包含\" in prompts
assert \"Product 层标准格式\" in prompts
'"
check "knowledge format prompts stay identical across write tools" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompts = []
for matcher in [\"Write\", \"Edit\", \"MultiEdit\"]:
    group = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == matcher]
    assert len(group) == 1
    matched = [hook.get(\"prompt\", \"\") for hook in group[0][\"hooks\"] if \"核心层标准格式\" in hook.get(\"prompt\", \"\")]
    assert len(matched) == 1
    prompts.append(matched[0])
assert len(set(prompts)) == 1
'"
check "PRD hook prompts exclude reasoning sidecars from formal drafts" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompt_text = \"\\n\".join(
    hook.get(\"prompt\", \"\")
    for groups in d[\"hooks\"].values()
    for group in groups
    for hook in group.get(\"hooks\", [])
)
assert \"draft/v*.md\" not in prompt_text
assert \"draft/vN.md 或 vN.N.md\" in prompt_text
assert \"vN.reasoning.md\" in prompt_text
'"
check "knowledge prompts cover nested core/module files" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompt_text = \"\\n\".join(
    hook.get(\"prompt\", \"\")
    for group in d[\"hooks\"][\"PreToolUse\"]
    for hook in group[\"hooks\"]
)
assert \"knowledge/core/**/*.md\" in prompt_text
assert \"knowledge/modules/**/*.md\" in prompt_text
assert \"含 _aggregate\" in prompt_text
assert \"knowledge/core/*.md（核心层知识文件）\" not in prompt_text
'"
check "contradiction prompt covers fact-domain knowledge" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompt_text = \"\\n\".join(
    hook.get(\"prompt\", \"\")
    for group in d[\"hooks\"][\"PreToolUse\"]
    for hook in group[\"hooks\"]
)
for expected in [
    \"knowledge/domain/cross-module-rules.md\",
    \"knowledge/domain/glossary.md\",
    \"knowledge/domain/learned-rules.md\",
    \"knowledge/judgment-cards/**/*.md\",
    \"能力判断冲突\",
    \"术语冲突\",
    \"判断卡不得覆盖 Core\",
]:
    assert expected in prompt_text, expected
'"
check "contradiction prompt avoids methodology overblocking" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompt_text = \"\\n\".join(
    hook.get(\"prompt\", \"\")
    for group in d[\"hooks\"][\"PreToolUse\"]
    for hook in group[\"hooks\"]
)
assert \"knowledge/domain/thinking-factors.md\" in prompt_text
assert \"knowledge/process/**/*.md\" in prompt_text
assert \"不按业务事实矛盾门禁拦截\" in prompt_text
assert \"PRD分析方法论分类\" in prompt_text
'"
check "contradiction prompts stay identical across write tools" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompts = []
for matcher in [\"Write\", \"Edit\", \"MultiEdit\"]:
    group = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == matcher]
    assert len(group) == 1
    matched = [hook.get(\"prompt\", \"\") for hook in group[0][\"hooks\"] if \"发现知识矛盾\" in hook.get(\"prompt\", \"\")]
    assert len(matched) == 1
    prompts.append(matched[0])
assert len(set(prompts)) == 1
'"
check "core format prompt avoids stale fixed sections" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompt_text = \"\\n\".join(
    hook.get(\"prompt\", \"\")
    for group in d[\"hooks\"][\"PreToolUse\"]
    for hook in group[\"hooks\"]
)
assert \"模块概览/对外能力/流程/依赖/状态机/配置\" in prompt_text
assert \"横切派生说明\" in prompt_text
assert \"模块定位\" not in prompt_text
assert \"关键约束\" not in prompt_text
'"
check "product format prompt mirrors current module sections" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompt_text = \"\\n\".join(
    hook.get(\"prompt\", \"\")
    for group in d[\"hooks\"][\"PreToolUse\"]
    for hook in group[\"hooks\"]
)
assert \"需求分析必确认维度\" in prompt_text
assert \"待定事项\" in prompt_text
assert \"历史坑与已排除方案\" in prompt_text
assert \"关键历史决策\" in prompt_text
'"

echo ""
echo "--- PostToolUse/Write exists ---"
check "PostToolUse Write hook starts with source coverage command" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PostToolUse\"] if h[\"matcher\"] == \"Write\"]
assert len(write_hooks) == 1
assert write_hooks[0][\"hooks\"][0][\"type\"] == \"command\"
assert \"validate-prd-source-coverage\" in write_hooks[0][\"hooks\"][0][\"command\"]
'"
check "PostToolUse Write runs type-structure command" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PostToolUse\"] if h[\"matcher\"] == \"Write\"]
commands = [hook.get(\"command\", \"\") for hook in write_hooks[0][\"hooks\"] if hook.get(\"type\") == \"command\"]
assert any(\"validate-prd-type-structure\" in command for command in commands)
'"
check "PostToolUse Write runs reasoning-coverage command" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PostToolUse\"] if h[\"matcher\"] == \"Write\"]
commands = [hook.get(\"command\", \"\") for hook in write_hooks[0][\"hooks\"] if hook.get(\"type\") == \"command\"]
assert any(\"validate-prd-reasoning-coverage\" in command for command in commands)
'"
check "PostToolUse Write runs module-dimensions command" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PostToolUse\"] if h[\"matcher\"] == \"Write\"]
commands = [hook.get(\"command\", \"\") for hook in write_hooks[0][\"hooks\"] if hook.get(\"type\") == \"command\"]
assert any(\"validate-module-dimensions\" in command for command in commands)
'"
check "PostToolUse Write runs knowledge postwrite command" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PostToolUse\"] if h[\"matcher\"] == \"Write\"]
commands = [hook.get(\"command\", \"\") for hook in write_hooks[0][\"hooks\"] if hook.get(\"type\") == \"command\"]
assert any(\"check-knowledge-postwrite\" in command for command in commands)
'"
check "PostToolUse Edit runs module-dimensions command" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
edit_hooks = [h for h in d[\"hooks\"][\"PostToolUse\"] if h[\"matcher\"] == \"Edit\"]
assert len(edit_hooks) == 1
commands = [hook.get(\"command\", \"\") for hook in edit_hooks[0][\"hooks\"] if hook.get(\"type\") == \"command\"]
assert any(\"validate-module-dimensions\" in command for command in commands)
'"
check "PostToolUse Edit runs PRD structure feedback commands" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
edit_hooks = [h for h in d[\"hooks\"][\"PostToolUse\"] if h[\"matcher\"] == \"Edit\"]
commands = [hook.get(\"command\", \"\") for hook in edit_hooks[0][\"hooks\"] if hook.get(\"type\") == \"command\"]
assert any(\"validate-prd-source-coverage\" in command for command in commands)
assert any(\"validate-prd-type-structure\" in command for command in commands)
assert any(\"validate-prd-reasoning-coverage\" in command for command in commands)
assert any(\"check-knowledge-postwrite\" in command for command in commands)
'"
check "PostToolUse MultiEdit runs PRD feedback commands" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
multi_hooks = [h for h in d[\"hooks\"][\"PostToolUse\"] if h[\"matcher\"] == \"MultiEdit\"]
assert len(multi_hooks) == 1
commands = [hook.get(\"command\", \"\") for hook in multi_hooks[0][\"hooks\"] if hook.get(\"type\") == \"command\"]
assert any(\"validate-prd-source-coverage\" in command for command in commands)
assert any(\"validate-prd-type-structure\" in command for command in commands)
assert any(\"validate-prd-reasoning-coverage\" in command for command in commands)
assert any(\"validate-module-dimensions\" in command for command in commands)
assert any(\"check-knowledge-postwrite\" in command for command in commands)
'"

echo ""
echo "--- Stop is two-layer: command gate (hard) then agent (semantic) ---"
check "Stop[0] is command gate (validate-prd-l0.sh)" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
stop = d[\"hooks\"][\"Stop\"][0][\"hooks\"]
assert stop[0][\"type\"] == \"command\"
assert \"validate-prd-l0\" in stop[0][\"command\"]
'"
check "Stop[1] is semantic agent with tools" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
stop = d[\"hooks\"][\"Stop\"][0][\"hooks\"]
assert stop[1][\"type\"] == \"agent\"
assert \"tools\" in stop[1]
'"
check "Stop agent no longer duplicates tech-term check" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
agent_prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][1][\"prompt\"]
assert \"技术用语检查\" not in agent_prompt
'"
check "Stop semantic prompt avoids legacy agent role wording" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
agent_prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][1][\"prompt\"]
assert \"语义复核器\" in agent_prompt
assert \"验证 agent\" not in agent_prompt
assert not agent_prompt.startswith(\"你是一个 PRD 完成度验证 agent\")
'"
check "Stop agent does not suggest harvest for intermediate PRDs" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
agent_prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][1][\"prompt\"]
assert \"不建议 /harvest\" in agent_prompt
assert \"/extract、/design、/draft、/deliver 阶段不写入知识库\" in agent_prompt
assert \"PM 明确告知\" in agent_prompt
assert \"已评审通过且已上线落地\" in agent_prompt
assert \"终版确认后建议运行 /harvest\" not in agent_prompt
'"
check "Stop agent confirms before recording gaps" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
agent_prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][1][\"prompt\"]
assert \"经用户确认后记录到 knowledge/_meta/gaps.md\" in agent_prompt
assert \"不得静默写入\" in agent_prompt
'"
check "Stop agent separates draft and deliver contracts" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
agent_prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][1][\"prompt\"]
assert \"不要用 draft 的 §8/§9 要求判 deliver\" in agent_prompt
assert \"deliver：不要求 §8\" in agent_prompt
assert \"裁剪后业务规则是否仍完整\" in agent_prompt
'"
check "Stop agent checks source truth across §3-§5" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
agent_prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][1][\"prompt\"]
assert \"§3-§5\" in agent_prompt
assert \"验收标准或非功能条目\" in agent_prompt
assert \"抽查 §3 中\" not in agent_prompt
'"
check "Stop agent owns matrix and feature-list soft warnings" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
agent_prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][1][\"prompt\"]
assert \"feature list/矩阵/需求类型完整性检查\" in agent_prompt
assert \"§0.5 组合矩阵存在已由脚本硬卡，你判断**质量**\" in agent_prompt
assert \"L0 软提醒提示矩阵/feature list/历史蓝图数量不一致\" in agent_prompt
assert \"/design feature list 是当前功能点骨架契约\" in agent_prompt
assert \"历史 §0.6 只作兼容线索\" in agent_prompt
assert \"没有业务解释就按 L1 语义违规\" in agent_prompt
'"
check "Stop agent uses business transfer wording" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
agent_prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][1][\"prompt\"]
assert \"领取/撤回/退回的重复触发结果\" in agent_prompt
assert \"claim/revoke\" not in agent_prompt
'"
check "Stop agent uses business dedupe wording" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
agent_prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][1][\"prompt\"]
assert \"业务去重语义\" in agent_prompt
assert \"技术去重键\" in agent_prompt
assert \"幂等键\" not in agent_prompt
assert \"去重表\" not in agent_prompt
'"
check "Stop agent blocks missing asset-risk facts without deliver analysis labels" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
agent_prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][1][\"prompt\"]
for required in [
    \"对照基准\",
    \"产品可定义的出错场景\",
    \"业务处置或待确认\",
    \"关键资金/权益/补偿约束缺失仍按 L1 处理\",
    \"draft的风险判断留内部记录\",
    \"deliver不要求「资损高危：是/否」等分析标签\",
    \"不为标签再复制业务规则\",
]:
    assert required in agent_prompt, required
'"

echo ""
echo "--- SessionStart is deterministic command ---"
check "SessionStart runs knowledge session command" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
hook = d[\"hooks\"][\"SessionStart\"][0][\"hooks\"][0]
assert hook[\"type\"] == \"command\"
assert \"check-knowledge-session\" in hook[\"command\"]
'"

echo ""
echo "--- validate-prd-write.sh exists and is executable ---"
check "knowledge session script exists" "test -f $SCRIPT_DIR/hooks/check-knowledge-session.sh"
check "knowledge session script is executable" "test -x $SCRIPT_DIR/hooks/check-knowledge-session.sh"
check "validator script exists" "test -f $SCRIPT_DIR/hooks/validate-prd-write.sh"
check "validator script is executable" "test -x $SCRIPT_DIR/hooks/validate-prd-write.sh"
check "source coverage script exists" "test -f $SCRIPT_DIR/hooks/validate-prd-source-coverage.sh"
check "source coverage script is executable" "test -x $SCRIPT_DIR/hooks/validate-prd-source-coverage.sh"
check "type structure script exists" "test -f $SCRIPT_DIR/hooks/validate-prd-type-structure.sh"
check "type structure script is executable" "test -x $SCRIPT_DIR/hooks/validate-prd-type-structure.sh"
check "module dimensions script exists" "test -f $SCRIPT_DIR/hooks/validate-module-dimensions.sh"
check "module dimensions script is executable" "test -x $SCRIPT_DIR/hooks/validate-module-dimensions.sh"

echo ""
echo "--- validate-prd-l0.sh (Stop gate) exists and is executable ---"
check "L0 gate script exists" "test -f $SCRIPT_DIR/hooks/validate-prd-l0.sh"
check "L0 gate script is executable" "test -x $SCRIPT_DIR/hooks/validate-prd-l0.sh"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
