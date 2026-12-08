# 本次数据来源与范围

执行日期：2026-11-04；技能版本：1.10.0。复盘对象仍是2026-10-27生成的PRD-2026-014，不是本次评估对话。

- 原产物根：/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry。
- 已归档的16份原产物由artifact-inventory.json定位；首稿为draft/v1.md，终稿为deliver/final.md。
- 会话原料是此前通过local-conversation-insight受认证接口取得的安全投影：3条核实用户输入，加1个最终交付时间端点。
- 本轮只复用这些原始证据，不复用旧scan、旧采纳判定ID或旧分数；不读取Zero原生日志或隐藏助手、工具、系统及推理内容。
- normalized.map.json将转换后1—4行分别映射到safe-message-projection.jsonl的1—4行，没有JSON容器行号歧义。
- 转换器识别为Claude兼容结构；这是API投影的结构，不是声称原会话使用Claude，也不是完整原生Zero事件流。
- 4条投影记录都有时间，但只覆盖稀疏节点；唯一助手记录正文为空、无usage。时间仅能估算片段，用量不可得。
- 原API采集与时间旁证：原PRD下eval/2026-10-29-quality-review/process-evidence.md。仅用原始归档事实，不用其手工评分。
- 排除本次重跑、此前评估和技能更新对话。普通豆补充属于原生成；弹窗选择有input/request.md记录但无独立API真人消息。

已初始化独立工作区process/runs/2026-11-04-v1.10.0；原process/55份文件的哈希基线保存在original-process-baseline.json。
本次不会重新生成PRD、重审产物业务对错、修改代码/知识或扩大安装为四件套。
