---
name: jdknowledge-upload-export
description: Desktop/jdknowledge-upload 是知识库导出包（供在线问答机器人批量上传），格式约束与再生成要点
metadata: 
  node_type: memory
  type: project
  originSessionId: 42d4f592-864b-49ab-b11a-1c1b8e004ca8
  modified: 2026-09-30T07:11:05.659Z
---

用户要把京豆知识库传到一个在线问答机器人，平台只支持 jpg/jpeg/png/pdf/ppt/pptx/docx/txt/md/jsonl，单文件 <50MB。2026-09-30 已导出到 `~/Desktop/jdknowledge-upload/`（353 文件，2.9MB，9 个前缀目录）。

**范围**：framework 全量（除 _template 空壳）+ 26 仓 system_facts + capability-map + prd-sources 方法论 + prd-quality-domain-pack + cards.json + 2 张架构图。**不含**：docs/training（防泄漏）、docs/prd（产物）、engine/hooks/commands（工具层）、legacy。

**要点**：
- yaml/csv 不支持 → 用 md 包装（内容进代码块原样保留，头部标注原路径）；cards.json → jsonl（952 行）
- 26 仓同名 business-rules.md 会拍平互覆盖 → 文件名加 `04-<repo>-` 前缀；域包同理 `03-<域>-`
- 导出脚本在 /tmp/export-jdkb.sh（临时，会丢）；KB 更新后用户要求重生成时按上述规则重写即可
- jq 在本机坏了（npm 版缺 commander），json 处理用 python3
