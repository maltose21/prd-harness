---
name: sepknowledge-extract-reviewer-added
description: "2026-07-27 给 extract 补对称\"清单 Reviewer\"(extract-reviewer skill)——补上 extract→PRD 这段唯一没有独立审查的缺口"
metadata: 
  node_type: memory
  type: project
  originSessionId: 3d0529dd-a787-402a-87a1-5ca1c9977405
  modified: 2026-07-27T06:48:50.363Z
---

**做了什么**:给 extract 新增 `extract-reviewer` skill(domains/finance/skills/),补上流程里唯一的审查空白。

**Why(缘起,非显然)**:extract→draft→deliver 每步都有独立审查,唯独 **extract 产出的整份需求清单裸奔**——判定"那一个点"有对抗 subagent(extract-pipeline Step 4.5),但整份清单(需求点全不全/代拍决策对不对/边界准不准)没人审。且现有 Reviewer(prd-reviewer)靶子是**知识库/代码**,**不读 extract 产出**——所以"PRD 偏离 extract"(漏需求点/越界/破 PM 砍掉的边界)这一维现在无人管。用 TRD 类比:任务书(extract)→代码(PRD)之间**缺验收测试**。

**设计要点(PM 拍板)**:
- 形态:新建独立 skill,对称 draft 的 prd-reviewer(不并入、不当子步)。
- 靶子:**双轨**——因子库/spines/gap-judgment 管准确性+完整性;leader 七问④反作弊+⑥取舍补现有弱项(这俩是项目原本的弱项)。
- 隔离:extract 是**单文件** v{N}.md(不像 draft 分 PRD+reasoning 两物理文件),所以隔离靠**采信隔离**(阶段1 只采信结论骨架、蒙住依据层,落盘钉死;阶段2 才采信依据对照),等效 prd-reviewer 的物理双文件隔离。
- 五维:D1准确性/D2完整性/D3反作弊/D4取舍/D5越界破边界。3 轮不收敛降级不阻塞(对齐 draft)。
- 顺带:extract 产出**定形为全量快照**(Step 6),不再写"只记变化/详见上一版"增量 diff——因为审核者审的就是这份清单,diff 形态下它得自己拼历史。

**接线**:extract-pipeline Step 4.7 + extract.yaml additionalSkills/qualityGates + tests/test-extract-reviewer.sh(38 断言)。

**验收**:用 [[leader-skill-and-adversarial-acceptance]] 的"造缺陷样本盲审"法,两侧盲审(缺陷侧报 3 真+纠正 1 个我埋错的、干净侧不误杀)通过。

**How to apply**: 以后 PRD 流程再有"某段产出没被独立审"的缺口,照这个对称补法(独立 skill+context:fork+三阶段隔离+因子库/七问双轨靶子)。是本次改造用 leader 半托型任务书规划的,见 [[leader-skill-and-adversarial-acceptance]]。
