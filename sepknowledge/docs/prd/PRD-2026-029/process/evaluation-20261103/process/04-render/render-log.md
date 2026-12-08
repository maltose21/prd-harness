# 渲染与验证记录 — PRD-2026-029 / 2026-11-03

## 输入及范围

- 本评估根：`docs/prd/PRD-2026-029/process/evaluation-20261103/`，以下O指其`process/`。
- 初稿v3、编号修正后的final只读；主会话1665—2661为生成范围，2668评估请求及后续执行不计回生成。
- 过程源：分桶、用量去重、v2留存、互动/根因/知识/流程分析、过程判定及脚本分账。
- 内容源：changepoint-score下13项判定、完整证据和score.py分账；全部AI初判。

## 实际生成顺序

1. `python3 -I O/04-render/build_reports.py O process`。
2. 用prd-process-analyzer现有`render_html.py`渲染process-report.md。
3. 用prd-eval现有`check_process_report.py`检查本评估根，记录实际exit与输出到process-gate.txt；最终exit0。
4. `python3 -I O/04-render/build_reports.py O merge`，只搬两源并做一次减法。
5. 用prd-eval现有`render_html.py`渲染eval-report.md。两份HTML均来自技能脚本。
6. `python3 -I O/04-render/verify_reports.py O`复核八指标源账、13项标题与完整证据、38项知识表、形态、折叠、锚点及保护哈希。

技能实际脚本目录以本轮已读取的SKILL.md为准：
- `/Users/cuizhaoming1/.claude/skills/prd-eval/scripts/`
- `/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer/scripts/`

## 失败与修复

- 首次表格渲染失败：分割知识表时误切数据单元，修为只切一次；准入同时要求耗时数值列明确活跃。
- 收尾发现长标题及知识表短述被截断、ASCII代码名称被拆开；恢复完整标题和首项源记录，按200字符折行且避开代码名称与行内代码。
- 公式段缺“公式”字样，未命中现有渲染器折叠条件；补齐模板触发文字，复渲染后公式与证据各有一个默认折叠块。
- 渲染器不消费原生details标签；从源改为其支持的普通正文，不在生成HTML中兜底。
- 根规则目录层级探测一度错位；改以保护清单绝对路径核对，两份根规则均存在且未变。
- 浏览器不支持直接file导航。改用仅监听127.0.0.1的临时只读预览，仅提供两份已生成HTML及宽度检查容器，不提供原始日志或任意本地文件。
- 浏览器滚动调用曾填写无效索引；之后使用实际快照索引，不涉及业务修订。
- 上述均是评估执行问题，不混入冻结的PRD生成时长、互动、调用或评分。

## 实做版式检查

- 自动化浏览器新建Zero使用的标签页；没有替换或读取用户原有京ME控制台。
- 主评估与过程HTML均实际打开；桌面摘要、目录、标题和正文可读。
- 390px容器实际渲染了同一评估HTML；摘要单列、两率和0澄清正常显示，未观察到首屏或指标卡文字重叠。
- 桌面13行改造点表实际查看，完整标题可读；窄屏宽表的全部滚动位置未逐一目测，局部滚动规则已静态核验。
- 浏览器实际点开了证据折叠；完整13项原文另由脚本与源账逐条核对。
- 公式默认折叠与文末位置、目录锚点、七列表格、离线依赖及打印规则按实际HTML静态核验。
- 打印CSS包含表头重复、表格自动换行及折叠内容可见规则；未生成全纸张打印件、未验证真实分页。

## 截图证据

`screenshots/desktop-summary.png`、`narrow-summary-390.png`、`narrow-metrics-390.png`、`desktop-rules.png`。

## 保护与未处理

保护清单中的PRD双版、项目根规则、旧评估三文件共7项，逐一重新比对SHA256。结果见static-verification.json。
本评估不补v4独立复审、两维交付独审、商超入口及版本、配置时效或伊藤回归；不能用本评估替代这些结论。
不发布或上报JoySpace，不改知识库、项目规则、技能、业务代码、权重或持久记忆。
