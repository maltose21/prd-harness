# 图生成任务 · 接力包（HANDOFF）

> 新对话从这份文件接手。读完即可无缝继续做"PRD 流程/AI 自主化"的图，不用回溯原对话。
> 生成日期：2026-07-22。项目根：`/Users/cuizhaoming1/Documents/trae_projects/sepknowledge`

## 一、任务是什么

给积分商城 PRD 知识库项目画流程图，讲清两件事：
1. **这一轮优化在做什么**：降低人工参与——不让 AI 什么都甩给人当选择题，让 AI 能自己定的自己拍，人只终审。
2. **PRD 生成线性流程 + 每个 skill 的运作节点和效果**。

PM 明确要求：**图要真出成图片（PNG），说人话，别堆术语。**

## 二、已产出（都在 `docs/diagrams/`，均未 git 提交）

| 文件 | 是什么 | 状态 |
|------|--------|------|
| `ai-autonomy-flow.mmd` / `.png` | 竖向流程图：三道闸(自决优先/判定/方案)+两道对抗关+两种loop，人只终审 | 已渲染，PM 反馈"没看到 skill 说明" |
| `prd-flow-by-skill.mmd` / `.png` | **泳道图**：每个 skill 一个色块泳道+运作节点+黄色"效果"说明框。PM 选的就是这版 | 已渲染，1844×2744，PM 认可方向 |

**当前最新/主推 = `prd-flow-by-skill`**（泳道图）。ai-autonomy-flow 是前一版，可留作"纯流程视角"备份。

## 三、怎么渲染（本地 mmdc 坏了，用 mermaid.ink 在线服务）

⚠️ 本机 `mmdc` 报 ERR_MODULE_NOT_FOUND（Node 环境坏），**别用 mmdc**。用这个可复现命令（python3 + curl 都在）：

```bash
cd /Users/cuizhaoming1/Documents/trae_projects/sepknowledge
URL=$(python3 -c "
import base64, pathlib
mmd = pathlib.Path('docs/diagrams/<图名>.mmd').read_text()
b = base64.urlsafe_b64encode(mmd.encode('utf-8')).decode('ascii')
print('https://mermaid.ink/img/' + b + '?type=png&bgColor=white')
")
curl -sL "$URL" -o docs/diagrams/<图名>.png
file docs/diagrams/<图名>.png   # 确认是 PNG image data 不是报错文本
```
渲染后**必须用 Read 工具看一眼 PNG** 确认没乱、箭头对、说明框对位。

## 四、内容真相源（画图前必读，别凭记忆编）

- **三道闸 + 最近改动**：`~/.claude/projects/-Users-cuizhaoming1-Documents-trae-projects-sepknowledge/memory/sepknowledge-flow-gate-gaps-2026-07.md`（自决优先闸/§3A交互必含/prototype真实渲染默认档，2026-07-22 复盘修的）
- **判定闸内部逻辑**：`domains/finance/knowledge/gap-judgment.md`（三档复用/配置/要改底层、★深查铁律、codegraph取尺子、判定对抗）
- **线性流程序列**：`pipeline-templates/points-prd-flow-v1.yaml`（extract→design可选→draft→deliver + 旁路 harvest/distill/intake/learn/ground-check/ask）
- **各 skill 正文**：`common/skills/*/` + `domains/finance/skills/*/`（23个）
- **本轮优化全貌**：memory 里 `sepknowledge-skill-audit-2026-07.md`（agent→skill迁移+23skill审计）

### 线性流程 + skill 对应（画图基准，已核对）
| 步 | 命令 | 主 skill | 参与 skill | 效果 |
|---|---|---|---|---|
| 澄清+判定 | /extract | extract-pipeline | question-router(追问路由,含🏗️架构决策)、scope-filter(fork独立判越界) | 提需求+闸1自决优先+闸2判定闸门(codegraph查全清单) |
| 方案(按需) | /design | solution-design | 对抗 subagent | 只对"要改底层"点走五段证据链+对抗loop |
| 写PRD | /draft | draft-pipeline 编排 prd-writer↔prd-reviewer | scope-filter | Writer前向构建(读design翻产品语言)+Reviewer三阶段隔离,循环L1+ |
| 交付 | /deliver | deliver-pipeline | language-compliance+completeness-checker | 裁剪+§3A交互必含 |

三道闸(降人工核心)：闸1自决优先(该不该问人)→闸2判定闸门(要不要改代码)→闸3方案设计。两道对抗关：判定对抗+方案对抗，干净subagent独立查代码打穿。人只在终审+3轮不收敛时介入。

## 五、待办 / 可继续的方向（PM 未定，新对话先问）

- PM 可能要：调整泳道图细节 / 加旁路知识运营(harvest等)的图 / 合并成一张总图 / 改配色排版 / 出其他视角。
- 两张图**尚未 commit**——PM 说要新开对话做，commit 时机由 PM 定。
- 若 PM 要改图：改 `.mmd` 源 → 重渲染 → Read 确认 → 再给 PM。

## 六、避坑
- 别用 mmdc（环境坏），用 mermaid.ink。
- mermaid 节点文字避免裸括号/特殊字符导致解析失败；中文标点安全。
- 说人话：图里少堆术语，"效果"用大白话。
- 图渲完必须 Read 看一眼，别直接说"生成好了"。
