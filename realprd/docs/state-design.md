# 共享状态设计 — state.json（供审）

> 图的地基。4 个节点(extract/design/draft/deliver)全靠读写这一份状态联通。
> 原则:在你现有 meta.yaml 基础上升级,不另起炉灶。meta.yaml 的静态档案原样保留,只补"让机器能判断走不走得下去"的字段。

---

## 一、你现在有什么 vs 要补什么

| 现有 meta.yaml(保留) | 性质 | 要补的(state.json 新增) | 为什么补 |
|---------------------|------|------------------------|---------|
| prd_id/title/source_* | 静态档案 | — | 够用,不动 |
| analysis_scope | 静态档案 | — | 够用,不动 |
| requirement_types | 静态档案 | — | 够用,不动 |
| status: "phase-3-..." 一个字符串 | 人能读机器难判 | **current_node**: 枚举(extract/design/draft/deliver/done) | orchestrator 靠它知道该跑哪个节点 |
| — | 无 | **gates**: 每道门禁过没过(布尔+证据) | orchestrator 靠它判断能不能往下走 |
| extract/answers.md 散文 | 非结构化 | **open_questions**: 未决问题列表(结构化) | 机器能数"还剩几个阻塞",清零才放行 |
| 靠文件名 v1/v2 约定 | 隐式 | **artifacts**: 各节点产物路径+版本号 | 节点间明确交接,不靠猜文件名 |
| — | 无 | **history**: 走过的节点轨迹+时间 | 出错能回溯、能断点续跑 |

---

## 二、state.json 长这样(草案)

```json
{
  "prd_id": "PRD-2026-007",

  "current_node": "draft",           // ← 现在停在哪:extract/design/draft/deliver/done
  "next_action": "await_pm",         // ← 等你拍板 / 可自动推进 / 卡住了

  "gates": {                          // ← 每道门禁的状态(orchestrator 读这个决定走不走)
    "extract_questions_cleared": {"passed": true,  "evidence": "extract/v3.md 问题清零"},
    "design_reviewed":           {"passed": true,  "evidence": "design/review-v2.md 严重findings=0"},
    "draft_reached_L1":          {"passed": false, "evidence": "draft/review-log.md 仍有1个L0"}
  },

  "open_questions": [                 // ← 未决问题(结构化,不再是散文)
    {"id": "Q3", "owner": "产品", "text": "...", "blocking": true}
  ],

  "artifacts": {                      // ← 各节点产物(明确交接,不靠猜文件名)
    "extract": {"latest": "extract/v3.md", "version": 3},
    "design":  {"latest": "design/feature-list-v2.md", "version": 2},
    "draft":   {"latest": "draft/v1.md", "version": 1},
    "deliver": null
  },

  "history": [                        // ← 轨迹(能回溯、能断点续跑)
    {"node": "extract", "at": "2026-08-21T10:00", "result": "问题清零,3轮"},
    {"node": "design",  "at": "2026-08-21T11:00", "result": "reviewer过,2轮"}
  ]
}
```

---

## 三、要你拍板的 3 个点

**① meta.yaml 和 state.json 什么关系?**
- 方案A(推荐):meta.yaml 管静态档案(不变的:编号/来源/范围),state.json 管动态状态(在变的:走到哪/门禁/问题)。两个文件各管一摊。
- 方案B:合并成一个,state.json 里也塞静态字段。少一个文件,但静态和动态混一起。

**② open_questions 未决问题,存到什么颗粒度?**
- 方案A(推荐):只存"阻塞往下走的问题"(blocking:true 那些),非阻塞的留在 answers.md 散文里。够 orchestrator 判断即可。
- 方案B:所有问题都结构化进 state,answers.md 退役。彻底但工作量大。

**③ gates 门禁的"过没过",谁来判?**
- 方案A(推荐):节点跑完,由该节点内部的 reviewer/hook 判定,写回 gates。orchestrator 只读结果不重判。
- 方案B:orchestrator 自己重新判一遍。更独立,但和节点内 reviewer 重复劳动。
