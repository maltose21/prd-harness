# PRD 采集清单 — PRD-2026-023

> 采集目录:`/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/docs/prd/PRD-2026-023`  
> 所属项目:`/Users/cuizhaoming1/Documents/trae_projects/sepknowledge`  
> 生成时间:2026-09-17 16:58:27  
> **状态:待确认**(采集器已停,不会自动往下分析。核对/纠正后回一句『确认』,再用 `--confirm` 把状态翻成『已确认』)

**怎么读这份清单**:每一项都标了「找到的路径 + 靠什么找到的 + 置信度」。置信度分 确定/推测/存疑/未发现。你可以直接改下面任何一项的判定或路径——比如把某个『疑似无关』的对话改成『属于本次』,或指出真正的初版是哪个文件。

## 1. 终版(定稿)
- **最可能**:`deliver/final.md`(置信度:确定)
  - 修改时间 2026-09-14 16:38,50 行,.md
  - 依据:文件名/路径含终版词 ['final', 'deliver']; 正文带交付版/定稿标记; 修改时间最晚; 处于最靠后的交付阶段目录
  - 其他候选:
    - `deliver/final.docx`(分 6.0):文件名/路径含终版词 ['final', 'deliver']; 处于最靠后的交付阶段目录; .docx 导出件,常为对外定稿
    - `draft/v2.md`(分 -0.5):正文最完整(行数最多); 含初版词 ['draft'],降低终版可能
    - `draft/v1.md`(分 -0.5):正文最完整(行数最多); 含初版词 ['v1', 'draft'],降低终版可能

## 2. 初版(第一次产出的草稿)
- **最可能**:`extract/v1.md`(置信度:确定)
  - 修改时间 2026-09-13 00:59,164 行,.md
  - 依据:处于流水线最靠前的阶段目录(阶段序比时间戳可靠); 文件名/路径含初版词 ['v1', 'extract']; 版本号 v1; 修改时间最早
  - 其他候选:
    - `extract/v2.md`(分 6.0):处于流水线最靠前的阶段目录(阶段序比时间戳可靠); 文件名/路径含初版词 ['extract']
    - `draft/v1.md`(分 4.5):文件名/路径含初版词 ['v1', 'draft']; 版本号 v1
    - `draft/v2.md`(分 2.5):文件名/路径含初版词 ['draft']

## 3. 中间版本链
| 顺序 | 版本 | 阶段 | 路径 | 修改时间 |
|---|---|---|---|---|
| 1 | v1 | extract | `extract/v1.md` | 2026-09-13 00:59 |
| 2 | v2 | extract | `extract/v2.md` | 2026-09-13 01:02 |
| 3 | v1 | draft | `draft/v1.md` | 2026-09-13 09:45 |
| 4 | v2 | draft | `draft/v2.md` | 2026-09-13 10:31 |

共 4 个带版本号的产物,看得出迭代了几轮。

## 4. 过程留痕(决策记录/skill调用链/日志/reviewer/reasoning 等)
| 路径 | 大小 | 靠什么找到 |
|---|---|---|
| `deliver/final.userdraft.bak.md` | 489.1KB | 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |
| `draft/review-report-v1.md` | 15.6KB | 文件名含留痕词 ['review']; 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |
| `draft/v1.reasoning.md` | 12.1KB | 文件名含留痕词 ['reasoning']; 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |
| `draft/v2.reasoning.md` | 12.1KB | 文件名含留痕词 ['reasoning']; 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |
| `eval/decision-record.md` | 51.8KB | 位于留痕/过程子目录; 文件名含留痕词 ['decision', 'eval', 'record']; 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |
| `eval/judge-gen.json` | 4.4KB | 位于留痕/过程子目录; 文件名含留痕词 ['judge', 'eval'] |
| `eval/judge-v2.json` | 7.9KB | 位于留痕/过程子目录; 文件名含留痕词 ['judge', 'eval'] |
| `eval/judge.json` | 6.6KB | 位于留痕/过程子目录; 文件名含留痕词 ['judge', 'eval'] |
| `eval/observability.json` | 1.9KB | 位于留痕/过程子目录; 文件名含留痕词 ['observability', 'eval'] |
| `eval/original-input.md` | 7.7KB | 位于留痕/过程子目录; 文件名含留痕词 ['eval'] |
| `eval/pipeline-dir/output.md` | 3.4KB | 位于留痕/过程子目录; 文件名含留痕词 ['eval'] |
| `eval/pipeline-dir/process/decision-record.md` | 51.8KB | 位于留痕/过程子目录; 文件名含留痕词 ['process', 'decision', 'eval', 'record']; 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |
| `eval/pipeline-dir/sources/original-input.md` | 7.7KB | 位于留痕/过程子目录; 文件名含留痕词 ['eval'] |
| `eval/pipeline-gen/output.md` | 36.2KB | 位于留痕/过程子目录; 文件名含留痕词 ['eval'] |
| `eval/pipeline-gen/process/decision-record.md` | 51.8KB | 位于留痕/过程子目录; 文件名含留痕词 ['process', 'decision', 'eval', 'record']; 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |
| `eval/pipeline-gen/process/owner-final-baseline.md` | 3.4KB | 位于留痕/过程子目录; 文件名含留痕词 ['process', 'eval'] |
| `eval/pipeline-gen/sources/original-input.md` | 7.7KB | 位于留痕/过程子目录; 文件名含留痕词 ['eval'] |
| `eval/quality-card-gen.md` | 5.7KB | 位于留痕/过程子目录; 文件名含留痕词 ['quality', 'eval'] |
| `eval/quality-card-v2.md` | 8.8KB | 位于留痕/过程子目录; 文件名含留痕词 ['quality', 'eval'] |
| `eval/quality-card.md` | 7.5KB | 位于留痕/过程子目录; 文件名含留痕词 ['quality', 'eval'] |
| `eval/quality-report-gen.json` | 8.2KB | 位于留痕/过程子目录; 文件名含留痕词 ['quality', 'eval'] |
| `eval/quality-report-v2.json` | 13.7KB | 位于留痕/过程子目录; 文件名含留痕词 ['quality', 'eval'] |
| `eval/quality-report.json` | 12.4KB | 位于留痕/过程子目录; 文件名含留痕词 ['quality', 'eval'] |
| `extract/answers.md` | 678B | 文件名含留痕词 ['answers']; 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |
| `process/README.md` | 1.0KB | 位于留痕/过程子目录; 文件名含留痕词 ['process'] |
| `process/gap-evidence-v1.md` | 17.1KB | 位于留痕/过程子目录; 文件名含留痕词 ['process', 'gap']; 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |
| `process/gap-evidence-v2.md` | 20.1KB | 位于留痕/过程子目录; 文件名含留痕词 ['process', 'gap']; 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |
| `process/metrics.md` | 2.9KB | 位于留痕/过程子目录; 文件名含留痕词 ['process', 'metrics']; 衍生留痕件(reasoning/备份/评审等次级后缀,非 PRD 正文) |

共 28 份留痕。

## 5. 对话 transcript(生成时的对话记录)

> ⚠️ 这一步最容易张冠李戴:同一个编号会在别的对话里被顺带提到。判定不看『提了几次』,看『有没有在真编辑本 PRD 的产物』。请重点核对下面标『疑似无关』『疑似复盘』的,以及『待人判定』的——它们是否真属于本次生成。

**从项目对话库里扫到的候选**(按主体可能性排序):

| 对话文件 | 判定 | 置信度 | 提编号次数 | 编辑产物 | 碰process | cwd匹配 | 首条真人消息 |
|---|---|---|---|---|---|---|---|
| `bec262ee-f2f` | 生成主体 | 确定 | 248 | 449 | 66 | 是 | 基于以下沟通内容生成 prd：邱语韬 08月19日 15:24 @付萌 萌姐 可 |
| `ac2f4618-0fb` | 待人判定 | 存疑 | 24 | 2 | 16 | 是 | 目前有一个多币种的玩法，可以参考桌面文件：【已评】多币种-京豆+积分商城屏蔽.p |
| `fb522a57-5c5` | 疑似无关 | 存疑 | 1 | 0 | 0 | 是 | 基于以下需求生成 prd：plus 生活服务包业务组，异业兑换增加一种模式： 英 |

**逐条依据**:
- `bec262ee-f2f`(生成主体):对话工作目录就在本 PRD 所在项目; 大量编辑本 PRD 产物(449 处),是在'做'这份 PRD
- `ac2f4618-0fb`(待人判定):对话工作目录就在本 PRD 所在项目; 提到编号 24 次(密度 0.014)、编辑产物 2 处,既非明显主体也非明显无关
- `fb522a57-5c5`(疑似无关):对话工作目录就在本 PRD 所在项目; 仅零星提到编号(1 次)、无产物编辑

## 待你确认

逐项核对上面的判定。若都对,回一句『确认』;若要改,直接说明(如『初版应该是 X』『Y 这个对话不属于本次』『还有个留痕在 Z 漏了』)。
确认后,采集器会把本文件顶部状态从『待确认』改成『已确认』,这份清单即成为后续过程分析 / 改造点评分的干净输入。**在此之前采集器停在这里,不做任何评分或分析。**

<!-- STATUS:pending_confirmation -->
