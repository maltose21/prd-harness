# PRD-2026-028 过程复盘与生成质量评估

执行日期 2026-11-06。工具包 **prd-process-analyzer-kit-1.10.0-2026-11-04.zip**（解包 /tmp/zero-prd-kit-110，与已安装版本逐文件 diff 一致，selfcheck 257 项全绿）。

## 交付产物

| 产物 | 内容 |
|---|---|
| [eval-report.md](eval-report.md) / [.html](eval-report.html) | 合并评估报告（prd-eval 总入口按固定模板拼） |
| [process-report.md](process-report.md) / [.html](process-report.html) | 过程复盘（②prd-process-analyzer），已自动上报 JoySpace |
| [process-score.md](process-score.md) · process-scored.json | 过程扣分 29（脚本算出，依据逐条可追） |
| [changepoint-score/changepoint-score.md](changepoint-score/changepoint-score.md) · scored.json | 改造点评分（③）：终版产物分 95/100，产物侧净分 −53 |

JoySpace 过程报告：https://joyspace.jd.com/pages/uHLDQYYGKYsORuMRY7rM （目录 2026.11.02-2026.11.08，创建人 cuizhaoming1）

## 核心数字

- 活跃 9.02 小时（18 工作块），其中 2.97 小时与 027 共享；日历跨度含隔夜，不作耗时
- 对话 13 次 = 纠错 4 + 澄清 0 + 其他 9；AI 全程 0 次提问
- 文本采纳率 4.3%（3/70）、语义采纳率 88.6%（62/70），口径 units-2026-10-24
- 净提效分 −82 = 产物侧净分 −53 − 过程噪声 29（记账制，无满分基准，不等于实测工时）

## 四阶段记录

- 01-collect：来源清单、扫描命令与可得性、产物清单、初版 v1.0 快照、三段扫描 JSON 与合并 scan.json
- 02-clean：清洗动作、纳入剔除决策、收敛信号、对话分桶与校验、token 去重核算、版本链清点
- 03-analyze：八项对账、互动决策路径、根因归因、流程还原、证据映射（含知识库 10 条明细）、两率三件套
- 04-render：格式遵循、渲染日志、交付自检、JoySpace 上报记录

## 未完成（如实保留）

- 独立审核 0 份完整报告：13 次尝试全部 API 错误（10-28 十次预算耗尽；11-02 三节点 499/429/429），旧预算未重开
- Word 全部分页未核：PDF 导出两次失败（-1728／-1708），soffice 未装
- HTML 桌面/窄屏/打印三态目视检查未执行
- 全部判定为 AI 初判，未经人复核；改 changepoints.json / process-judgements.json 重跑脚本即可重算
