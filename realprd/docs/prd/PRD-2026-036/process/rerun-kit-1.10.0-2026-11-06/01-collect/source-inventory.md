# 重跑来源与范围 — PRD-2026-036

执行日：2026-11-06。指定包：/Users/cuizhaoming1/Desktop/prd-process-analyzer-kit-1.10.0-2026-11-04.zip。
包SHA256：7b7dcea080c46d19666a59c40b4d94bb2465368f82c85a35cb01bf9cba4d1920。

## 版本与执行来源

- 包含49个技能文件，逐个与当前安装的prd-process-analyzer核对，49/49一致；不是其他版本。
- 实际脚本目录：/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer/scripts。
- selfcheck.py实跑：Python3.9.6，11个CLI帮助可调用，257项测试全绿。仅证明本地分析/渲染，不证明远程上报就绪。
- 包隔离解压用于核验，实际使用已安装的逐字节一致版本；未覆盖技能目录或全局配置。

## 原始会话

- /Users/cuizhaoming1/.zero/sessions/2026.10.27/4c64daa9-07ed-4b1b-8be6-965aa6528448.jsonl。
- 本轮重新用包内convert_transcript.py --format zero转换，输出zero-normalized.jsonl及.map.json；不复用旧scan.json。
- 全转换1816行，重新以精确真人消息“评估这次 prd 的生成效果”定位评估起点1504，扫描1–1503。
- 纳入原始生成、失败恢复、精简阅读稿重生成、接口核对及定点审查；两次评估及其他任务不纳入。
- 时间范围：2026-10-27T10:12:36.701Z至2026-10-30T03:35:40.495Z。
- 原Claude旧路径此前已证实缺失，本轮用实际存在的同次Zero原记录；不拿摘要补计数。

## 产物与保护

原需求根：/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-036。
只读原BRD、初稿、阅读副本、审核记录、全流程状态及历史读取清单。
本轮新工作区位于原process/rerun-kit-1.10.0-2026-11-06，保留旧过程/合并报告及分账。
重跑前记录原有61份文件指纹，结束前复验；详见preexisting-file-fingerprints.json。

## 数据边界

主会话有时间戳、没有usage；子助手内部计量和读取链不全。映射按原JSONL行定位，非容器起始行。
新系统契约、实际现网调用、正式独立审核及正式终版仍未取得。本轮不重新生成或重审业务PRD，不发布共享目录。
完整执行元数据见run-manifest.json。
