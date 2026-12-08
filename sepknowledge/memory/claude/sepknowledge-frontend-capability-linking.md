---
name: sepknowledge-frontend-capability-linking
description: 2026-07 前后端全景关联升级任务——三端真实渲染打通 + 能力关联图 schema，进行中待续
metadata: 
  node_type: memory
  type: project
  originSessionId: 80437040-89d5-44cd-9e6a-acf16e866fc1
---

# 前后端全景关联升级（2026-07-15 起，进行中）

**目标**：知识库从"前后端分块"升级为"每条能力一条贯通线"（man配置→shop设置→C端使用→接口→后端处理），让 PM 给需求能准确生成 PRD（定位改哪端/哪页/哪接口/哪段后端/新增还是复用）。

**Why**：PM 定级为最重要任务，要求最大算力、不走捷径、agent team、loop 机制、每步对抗验证防过拟合。

**How to apply / 接续**：
- ⭐ 新会话冷启动读 `docs/superpowers/specs/2026-07-16-capability-upgrade-HANDOFF.md`（自包含交接文档，含已完成/待办Phase B-D/约束/验证）。
- 设计文档 `docs/superpowers/specs/2026-07-15-capability-line-linking-design.md`。
- 产物 `domains/finance/knowledge/architecture/capability-graph.yaml`（schema v0.3，兑换 1 条样板已过八闸）。
- 细化 memory：指针规则/八闸校验脚本见 [[sepknowledge-capability-graph-upgrade]]；man 渲染方法见 [[sepknowledge-man-fe-rendering]]。

**关键决策（对抗验证得出，别推翻）**：
- 三端前端仓已 clone（shop=Vue2/C端=RN/man=React16）。shop 35页+C端9页+man 18页真图已截；man 16 页档案已建（`frontend-context/man-fe/`）。真实渲染方法固化在 `frontend-context/index.md` + man 专项见 [[sepknowledge-man-fe-rendering]]。
- 关联用**薄链接 + capability-graph.yaml**，不物化胖档案（干净 subagent 对抗验证否决胖档案：能力↔页↔后端三重多对多必漂移）。
- 指针**两段式**（真锚 grep 可验 + 定位符逐字关键词），禁裸类名，缺锚诚实标 ⚠️。四视角对抗+真实限购需求实战定型，详见 [[sepknowledge-capability-graph-upgrade]]。
- schema 经多轮空白 subagent 对抗验证校准：shape 复用 [[cuizhaoming-requirement-thinking]] 四类需求类型、trigger 列表、frontends 可空、external 独立、slug 防假锚、6 条 KB 消歧。

**下一步**：**Phase A/B/C/D 全部完成 ✅(2026-07-16)**。A 三端39页档案+schema。B 铺满33条节点(33ac944,0error)。C 接入 PRD 流程(c748350,knowledge-loader+extract S4+draft Step5.6,优雅降级)。D sync-core 断链防腐(18aa1ed)。能力关联升级主线收官。遗留:jd-sep 侧黑名单未进 capability-map(已诚实标⚠️,待 codegraph 核实补 core);实战验证——拿真实需求跑 /extract+/draft 看能否顺能力线拼三端影响面(尚未做端到端实测)。

**关联**：[[feedback-core-update-from-code]]（代码为准）、[[sepknowledge-project]]。
