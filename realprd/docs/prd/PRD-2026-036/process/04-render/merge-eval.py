"""仅搬运既有两侧产出；评分只执行许可的净分减法，不重判。"""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
process_text = (root / "process-report.md").read_text()
product = json.loads((root / "changepoint-score/scored.json").read_text())
process = json.loads((root / "process-scored.json").read_text())
inputs = json.loads((root / "changepoint-score/changepoints.json").read_text())
knowledge = (root / "03-analyze/kb-inventory.md").read_text()
net = product["independent_gross"] - process["total_deduction"]
assert inputs["official_final_exists"] is False


def section(heading):
    return process_text.split("## " + heading + "\n", 1)[1].split("\n## ", 1)[0].strip()


parts = ["""# PRD-2026-036 生成质量评估

> 先看实际过程数据，再看评分。活跃时长不等于日历跨度，参考分不等于实测省时。
> 对象是本次生成尝试和当前未审阅读副本；没有正式终版。评估日期：2026-11-06。

## 总评

- **耗时与消耗**：主会话活跃估算4.13小时，分7个工作块；日历跨度65.38小时。各类token均不可得，不能估费用或节省量。
- **互动与采纳**：9次跟进互动，纠偏2、澄清0、其他7。正式终版缺失，文本和语义两项正式采纳率均不可算。
- **主要返工**：你先纠正执行流程，又纠正文稿太长；真正的阅读返工1次，才得到3节、1表、302字副本。两项核心目标初稿已写对，但完整生成和独立审核仍未完成，不能算成功正式交付。
- **待核与边界**：当前稿有1项场景表达范围待核，另有输入指代、异常适配和新契约/独立审核跟进项。源码核对不是生产验证；没有人工工时基线，实际提效幅度不可测。

## 一、提效事实

### 过程指标
""", section("一、提效事实：先看过程数据"), """
## 二、提效参考

### 账本

本部分降级为**当前未审阅读副本观察**，不是正式终版评价。以下分项直接搬评分脚本结果；全部为AI初判，可人工复核后重算。

| 账目 | 分 | 为什么 |
|---|---:|---|
"""]
detail = product["net_detail"]
parts.append(f"""| 它一次就做对的 | {detail['earn']:g} | 来源切换和四项新增两个核心目标初稿已写对 |
| 你纠了才对的 | −{detail['rescue']:g} | 没有归为纠后改对的产品改造点；不抹去流程/篇幅纠偏 |
| 它多做你收拾的 | −{detail['defect']:g} | 分析底稿裁剪不当冗余业务规则；不证明正式终版无缺陷 |
| 过程失误 | −{process['total_deduction']:g} | 调度约束、环境失败及篇幅纠偏，逐项原账可追溯 |
| **净提效分** | **{net:g}** | 无满分基准，仅权重记账，实际提效幅度不可测 |

两项核心目标一次写对；纠后改对0项、你后来补的0项、1条细规则待核。你的2轮纠偏主要针对执行流程和阅读篇幅，不是业务目标变化。

**计分口径**（完整公式，渲染时折叠到文末）

```
净提效分 S = P − Z
P、Z分别由改造点、过程评分脚本按权重推导；AI只给判定与依据。

P = 产物侧净分（真四舍五入取整，可为负）
  = 做对赚 A − 救援费 R − 终版缺陷 D
  · A = once_right大改造点数 × (100 ÷ B)，B为大改造点总数，分母不减。
    漏、多余、需人核、PM后补均占坑计0。
  · R = fixed_later大改造点数 × 10 + fixed_later细规则数 × 5。
  · D = 终版仍错的错/漏/多余按权重扣：big 30/40/10，rule 10/10/5，minor 5。
    删掉的多做内容、终版仍错的内容均进入参考账；missed归因input_gap不计。
  · 细规则只付救援费、不赚份额；演进未判全则P及参考分不可算。
    不以终版质量分顶替；救援费10/5为初值，调权重须重跑全部校准样本。

Z = Σ七类 min(同类递增累计, 单类封顶)，同类第N次扣per×N。
  · 不该问5/15，漏问10/30，判断错5/50，表述被纠3/9，
    啰嗦被纠3/9，结构不符5/15，环境故障2/6（per/cap）。
  · mapped_to只记录不扣，根因已进入产品救援费，两账不重复扣。
  · 必问加分只记录不折分。

本次P={product['independent_gross']:g}，Z={process['total_deduction']:g}，S={net:g}。
本次没有mapped_to，没有必问加分；P仅观察未审阅读副本，不代表正式终版。
本次无正式终版、无人工基线；正负不证明实际节省或浪费工时。
```

### 逐条判定

分列原样搬脚本逐条扣分；一次做对的收入只列账本，不另给条目分配分数。完整依据见下方对应证据编号。

| 改造点 | 判定·怎么来的·把握 | 分 | 一句话依据 | 谁判的 |
|---|---|---:|---|---|
""")
status_names = {"correct": "对", "needs_human": "待核"}
evolution_names = {"once_right": "一次就对", None: "尚待确认"}
confidence_names = {"high": "把握大", "medium": "把握中"}
for index, row in enumerate(product["rows"], 1):
    title = ("└ " if row["level"] == "rule" else "") + row["title"]
    verdict = "·".join((status_names[row["status"]], evolution_names[row["evolution"]], confidence_names[row["confidence"]]))
    parts.append(f"| {title} | {verdict} | {row['deduction']:g} | 原需求/版本及查证，见E{index:02} | AI先判 |")
parts.append("\n### 证据备查\n")
for index, row in enumerate(product["rows"], 1):
    level = "大" if row["level"] == "big" else "细"
    parts.append(f"- E{index:02} / {row['id']}（{level}·{status_names[row['status']]}）：{row['evidence']}")
for row in process["rows"]:
    parts.append(f"- {row['id']}（过程原账，递增计价封顶前{row['this_deduction']:g}，该类实扣{row['applied_total']:g}）：{row['evidence']}")
parts.append("""
### 怎么走到终版的

本次实际没有正式终版：只有完整未审初稿和精简阅读副本。来源切换、四项信息新增两个核心目标从初稿就正确；没有归为你纠后才改对或你后来补的改造点，有1条细规则待核。你在流程和篇幅上纠偏2轮，业务主干未变；阅读稿经过一次压缩，独立写审完成轮次仍为0。不能把当前稿目标完整解释成一次自主完成了正式PRD。

### 待你确认 / 需求本来就没提的
""")
for row in product["rows"]:
    if row["status"] == "needs_human":
        parts.append(f"- {row['title']}：{row['evidence']}")
for row in inputs["unscored_followups"]:
    parts.append(f"- {row['id']} / {row['title']}（未另计分）：{row['evidence']}")
parts.append("""
这些待核项不是让PM代答生产参数或来源统计算法；新接口契约由直接对接方确认，独立审核仍需真实完成。

### 过程失误

| 失误 | 扣分 | 说明 |
|---|---:|---|
""")
labels = {
    "wrong_decision": ("模型调度参数违背继承/不覆盖约束", "12次，仅判工具字段，不推定实际API换模型"),
    "env_failure": ("注册、限流及独立执行异常", "12项，轻扣并封顶，不归为产品规则错"),
    "verbose_after_correction": ("阅读正文太长，被你纠后才压缩", "1次篇幅纠偏；不重复计成冗余产品规则"),
}
for kind, value in process["per_kind"].items():
    label, explanation = labels[kind]
    parts.append(f"| {label} | −{value['applied']:g} | {explanation} |")
parts.append("""
三类原账合计59；25项完整事件证据在上方折叠备查及[过程分账](process-score.md)。判定为AI初判，可人工修订后重算；没有与产品账重复计价的映射项。

## 三、实际生成过程

### 输入完整度
""")
parts.append(section("最初需求哪些说清了、哪些没有"))
parts.append("\n### 我问了什么 / 你纠正了什么\n\n**提问与跟进**\n")
parts.append("- 弹窗0次，真正向PM提出的业务文字问题0批；扫描器4条候选是内部路由/日志，已剔除，不将用户核验技能当业务回答。")
parts.append("- 必问加分0、风险确认0、本可避免问题0、已证实漏问0；不从新契约缺失推演新的PM问题。")
parts.append("- 用户发起核验、授权重试、取稿、重生成、接口核对与再审共7次，归其他互动；取稿和要求重生成不等于采纳。")
parts.append("\n**纠正与后续落点**\n")
parts.append(section("纠错/补充盘点（纠偏2轮）"))
parts.append("用户核验" + section("互动决策路径：我为什么问、该不该问、问完方案怎么变").split("\n\n用户核验", 1)[1])
parts.append("""
### 流程还原

| 时间/阶段 | skill 调用+次序 | PM 关键输入 | 产出/偏差 |
|---|---|---|---|
| 冷启动核查 | extract失败→Read指引/知识 | 原始要求使用realprd | 分析记录，非完整阶段完成 |
| 方案与初稿 | 独审/Writer失败→主流程起草 | 原需求未变 | 长分析稿，未审核 |
| 完整恢复 | extract/loader加载→独立执行失败 | 完整流程、两次授权重试 | 仍受阻，最新批次5/10 |
| 阅读稿重生成 | Writer失败→主流程压缩 | 太长、要求重新生成 | 3节1表302字，未审副本 |
| 接口核对/审查 | Read代码→Reviewer失败 | 问上下游、对照审PRD | 定点意见，未改稿未独审 |
| 正式交付 | 未成功进入 | 无新业务要求 | 无正式终版，未完成 |

```text
原始需求 -> [指引已读] 知识/逻辑/职责核查
  -> [独立执行失败] 方案审核/Writer
  -> [主流程起草] 未审长稿
  -> [用户纠偏：完整流程] 恢复仍失败
  -> [用户纠偏：篇幅] Writer失败后主流程压缩
  -> [用户请求] 接口核对/定点查证
  -> [独立审核失败] 正式交付未完成
```

Skill入口21次、Agent12次；入口返回不等于阶段任务或独立审核完成，工具ok也可能包含API错误。
入口计数为extract7、loader5、writer3、neat-freak3、draft1、prd-reviewer1、solution-reviewer1。
Agent为general-purpose11、Explore1；工具层5返回成功、7失败，不代表成功完成独立审核。
最新恢复批次5/10，含2次429、2次中止、1次独立SDK预算/运行时问题，后5次未执行。
理想是提取、现状、方案独审、写审、干净复核及交付；实际仅工作稿和失败留痕。阅读返工1次，成功独立写审0轮。

### 查了哪些知识库

确实查询了本地产品边界、知识文件和源码，不是凭空生成；以下从过程分析的知识盘点搬入全部10行，不把文件访问当作生产验证。
""")
parts.extend(line for line in knowledge.splitlines() if line.startswith("|"))
parts.append("""
源码定位包括queryMonthlyCardRules、recommendRechargeInfo及月卡场景枚举；这些是定位符号/问题，不据此补造原文检索字符串。
知识文件简称沿用项目knowledge下的domain目录；源码根为项目knowledge/code-context/virtual-card-sdk，精确模块路径见[知识读取清单](knowledge-read-manifest.md)。
旧RPC依赖和请求转换已核对，普通/分组入口不能混同；已核对场景定义，但无调用方代码、生产日志或生产配置验证。
旧失败转空行为与错误状态原则不一致，初稿已留痕，后续核对再次确认。原则不是现状已实现的证明，新系统服务名和契约仍未知。

### hooks 与 memory
""")
parts.extend("- " + line for line in section("hooks 与 memory 效果").splitlines() if line)
parts.append("\n### 这份报告没算进去的\n")
parts.append(section("这份报告没算进去的（数据边界）"))
parts.append("""
- 本次评估也未新增独立业务全审或用户采纳证据；当前稿观察结果不能覆盖原流程受阻状态。
- 精确检索词未核实的统一记未留痕；文件内定位来自实际读取/阶段记录，符号和定位问题不冒充检索词。
- 本轮仅本地评估，未取得共享发布授权，未上传JoySpace。浏览器拦截本地HTML预览，未做视觉或窄屏检查；脚本渲染和静态校验另有记录。

## 四、优化建议
""")
parts.append(section("下次怎么少走弯路"))

# 只做物理软折行；证据与建议文字不删减，表格必须整行通过。
lines = []
for line in "\n".join(part.rstrip("\n") for part in parts).splitlines():
    if line.startswith("|"):
        assert len(line.encode()) <= 200, ("table line exceeds 200 bytes", line)
        lines.append(line)
        continue
    continuation = "  " if line.startswith("- ") or (line[:1].isdigit() and ". " in line[:4]) else ""
    remaining = line
    while len(remaining.encode()) > 200:
        length = 0
        cut = 0
        for character in remaining:
            if length + len(character.encode()) > 198:
                break
            length += len(character.encode())
            cut += 1
        boundary = max(remaining.rfind(char, 0, cut) for char in "。；，： ,;")
        if boundary > cut // 2:
            cut = boundary + 1
        lines.append(remaining[:cut].rstrip())
        remaining = continuation + remaining[cut:].lstrip()
    lines.append(remaining)
text = "\n".join(lines).strip() + "\n"
assert "100 / 100" not in text and "合理对话" not in text
assert all(len(line.encode()) <= 200 for line in text.splitlines())
(root / "eval-report.md").write_text(text)
print(f"合并完成：{len(text.splitlines())}行；最长{max(len(x.encode()) for x in text.splitlines())}字节；参考分{net:g}")
