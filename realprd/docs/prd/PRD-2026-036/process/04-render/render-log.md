# 渲染报告记录 — PRD-2026-036

日期：2026-11-06。仅本地评估，不修改业务PRD或恢复原生成流程。

## 输入

- ../process-report.md：过程事实与完整根因建议，官方准入检查通过。
- ../process-scored.json：过程实扣59，判定及脚本结果保留。
- ../changepoint-score/scored.json：当前未审阅读副本观察结果，产物侧净分100。
- ../changepoint-score/changepoints.json：评估范围、11条判定及3条未计分跟进。
- ../03-analyze/kb-inventory.md：全部10行知识盘点。

## 实际动作与命令

prd-eval技能目录：
/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-eval

PRD目录：
/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-036

实际调用使用上述绝对路径，以下用占位短名展示：

```bash
python3 -I '<prd-eval技能目录>/scripts/check_process_report.py' '<PRD目录>'
python3 -I '<PRD目录>/process/04-render/merge-eval.py'
python3 -I '<prd-eval技能目录>/scripts/render_html.py' '<PRD目录>/process/eval-report.md'
```

merge-eval.py只搬两侧事实与判定，评分仅做允许的一次减法；不重新判业务，不按两率补分。
HTML始终由官方脚本生成，没有手工HTML兜底，也没有直接手改合并报告达标。
静态校验的Python命令完整保留于本次Zero会话工具记录，结果落check-results.json。

## 发现与处理

1. 第一版拼装在表头和数据之间多出空行，校验识别成9张表。
   调整本地拼装器的段落连接方式，回模板重新生成；最终为6张表，列数和行数均通过。
2. 公式说明缺少渲染器识别所需的“公式”字样，只有证据折叠。
   补齐拼装模板的公式说明，再由官方脚本重渲染；最终证据、公式两个折叠块默认收起。
3. 扩展核验原过程HTML时，直接拿带Markdown标记的建议全文比对HTML纯文本，出现假失败。
   没有再改报告，改为去格式后逐条核验；两份HTML的30行建议正文全部匹配。

## 输出与检查

- [合并Markdown](../eval-report.md)：316行，28,856字节，最长物理行197字节。
- [合并HTML](../eval-report.html)：46,991字节，自包含离线文件。
- [机器校验结果](check-results.json)：完整证据39条均保留，五条建议原样保留。
- 表格行数：8/5/11/3/6/10；列数：3/3/5/3/4/7。
- 指标同序、分账41、两率不可算、全部AI初判及无正式终版边界已核对。
- HTML无加粗星号泄漏，无远程资源；两个折叠块、五个建议卡片及五个内部链接/锚点通过。
- 原业务文件合并/渲染前后10份指纹一致；原full-run仍blocked，deliver/final.md不存在。

## 未执行

- browser_action访问本地process-report.html返回blocked；未重试、未改用本地服务绕过。
  因而两份报告均未完成浏览器视觉、截图或窄屏检查。
- 没有共享发布授权，未调用report_to_joyspace.py，未创建joyspace-upload.json。
- 未启动旧独立审查、未改模型或目录授权、未修改知识库/技能/生产代码、未提交Git。

## 增量对账

沿用此前neat-freak指导：评估报告保持“当前阅读副本未审、完整生成受阻”的真实状态。
新增材料均为评估产物；根规则、原PRD、正式交付资格及旧失败日志不因评估而改为通过。
长期篇幅与评估口径反馈已有记忆，本次不重复保存临时进度，不直接改memory文件。
