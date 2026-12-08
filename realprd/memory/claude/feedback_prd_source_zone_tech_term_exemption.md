---
name: feedback-prd-source-zone-tech-term-exemption
description: PRD技术术语门禁必须豁免§8溯源/§9知识库变更提议区——这两区合法引用代码类名做验证锚点
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 793c0f8c-0b4a-4abf-a52c-a135063ab967
---

PRD 的 draft 版 **§8 溯源记录** 和 **§9 知识库变更提议** 区会合法地引用代码类名（如 `GroupRecommendRechargeInfoStrategy`、`IGiftCardQueryService`）作为来源/验证锚点。任何"全文零技术术语"的门禁脚本（如 hooks/validate-prd-write.sh、hooks/validate-prd-l0.sh）**必须先剥离 §8/§9 再做术语正则检查**，否则会误杀带溯源的真实 PRD。

**Why:** CLAUDE.md 核心原则2"全文业务语言"管的是 PRD 的产品内容（§0-§7、§10），目的是产品交付物不混入研发细节。但 §8 溯源记录的职责恰恰是"标注每条规则的代码真相来源"，引用类名是它的本职；§9 是知识库沉淀提议，同样要点名 Core 层对象。这两区是"技术信息仅供内部验证"的合法栖息地，且都会在 deliver 版被裁掉——交付物里根本不含它们。2026-06-24 实测发现旧脚本因未豁免，对 PRD-2026-009/v3、008/v2 等已确认成品返回 exit 2 误杀。

**How to apply:**
- 写/改任何 PRD 术语检查时，先用 awk 把 §8/§9 段落 skip 掉（§0-§7、§10 留在检查范围），再跑 grep 正则。
- deliver 版没有 §8/§9，豁免逻辑对它是 no-op，无副作用。
- 这条是 [[feedback-no-code-mapping-in-prd]] 的执行面补充：原则说"正文不写代码映射"，这条说"溯源区例外、工具要认这个例外"。
- 任何 PRD 质量门禁改动后，必须用真实成品 PRD（金样本）做回归断言 exit 0，防误杀。
