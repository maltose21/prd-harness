---
name: sepknowledge-deliver-md-word-dual
description: PM 固定要求交付版出 md + Word 双版，原型图直接嵌 Word；PDF 摄入依赖官方 pdf skill
metadata: 
  node_type: memory
  type: project
  originSessionId: 6b875357-3dc9-4fb1-9a58-ecaa07340759
  modified: 2026-07-23T06:10:13.113Z
---

2026-07-23 PM 明确要求（固定交付习惯，不是一次性）：**每次 PRD 交付版都要 md + Word 两版，原型图直接放进 Word 里**。

**How to apply**：
- deliver-pipeline 已加 Step 2.5：`cd docs/prd/{id}/deliver && pandoc final.md -o final.docx --resource-path=.:../../../prototypes/{id}`。§3A 的 `![](png)` 真图会自动嵌进 `word/media/`（PRD-2026-003-final 7 张真图实测通过）。
- 契约 deliver.yaml outputs 已加 final.docx。
- **通用样式，不套京东品牌模板**（PM 定"通用够用"）。要品牌样式才上 `--reference-doc=模板`。
- 工具事实：环境有 pandoc 3.9，**没有 soffice/libreoffice**——md→docx 只用 pandoc 不需要 LibreOffice。官方 anthropics docx skill（docx-js 从零生成+soffice 验证）本场景用不上，杀鸡不用牛刀。

**PDF 摄入软依赖**：chat-intake 已加"遇 .pdf 优先调环境里的官方 `pdf` skill 抽取（扫描件走 OCR），无则 Read 直读+提示装"。软依赖=有则用无则降级，本插件不自带 PDF 解析、不 copy 官方 skill 进仓（那些是 Proprietary 许可，让用户各自 /plugin install 更干净）。训练摄入大批 PDF 同理。

**为何不 copy 官方 pdf/docx/xlsx 进插件仓**：三个都是 `license: Proprietary`，checkin+分发有许可风险；且 pandoc 已够用。只 xlsx 场景本项目完全不碰。

关联 [[sepknowledge-skill-frontmatter-upgrade-2026-07]]、[[three-phase-prd-flow]]、[[sepknowledge-flow-gate-gaps-2026-07]]（§3A 真图硬闸门）。
