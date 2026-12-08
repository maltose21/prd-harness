# 知识库前后端全景关联升级 — 设计文档

> 2026-07-15 · 设计版 · 经干净上下文 subagent 对抗性验证后定型

---

## 1. 目标

把知识库从"前端一块、后端一块"升级为**每条能力一条贯通线**：串起 man 配置 → shop 设置 → C 端使用 → 接口契约 → 后端处理。PM 给需求 → PRD 生成器顺线准确定位"改哪端、哪页、哪接口、哪段后端、新增还是复用、有何风险"。

**PM 三条硬指令**：① 用干净 subagent 做对抗性验证（已做）；② 系统全局出发，不为单个需求裁剪；③ 全 56 条能力都做。

---

## 2. 对抗性验证结论与方案修正

干净 subagent（读了真实文件）否决了初版"56 个自包含 8 段胖档案"，核心批评有效并已吸收：

| 批评 | 证据 | 修正 |
|------|------|------|
| 粒度对不齐（能力↔页↔后端是三重多对多）| sep-good-manage 一页命中 4 能力；兑换一能力散 4 页 2 链 | 不以"一能力一胖档案"物化；改**薄链接 + join 表** |
| "数据流"段=cross-calls 低配复制，必漂移 | cross-calls 已到 file:line | 各源保持**唯一真相**，能力线只**链接**不抄内容 |
| 模糊索引键会抹平边界、误导 | "退款"不在积分商城域(XM-9/CN5) | 索引键带**边界消歧标注**，命中越界词返回"不在本域" |
| 物化冗余=腐化，违反奥卡姆 | capability-map/cross-calls 已"★修正"过 | 只物化**结构索引**（join），不物化**内容** |

**未采纳的批评**（因与 PM 指令冲突或已过时）：
- "需求驱动只建触到的" → PM 要全局全做，采全 56 条。
- "man 前端缺、C 端跑不起来致三角验证破产" → **已过时**：man 前端已 clone（sep-man-fe，React16+TS，24 页），C 端已证明可渲染。三端齐活。

---

## 3. 最终方案：薄链接 + join 图

### 3.1 三层真相源，各自唯一（不重复）

| 层 | 真相源 | 已有/新增 |
|----|--------|----------|
| 能力→系统归属 | `capability-map.md`（56 条）| 已有，扩"三端入口"链接列 |
| 后端调用图 | `cross-calls.md`（13 节）| 已有，不动 |
| 前端页面信息架构 | `frontend-context/`（man/shop/C 各页）| 补齐三端页面档案 |
| **贯通索引** | `capability-graph.yaml`（新增）| **唯一新增物化文件** |

### 3.2 capability-graph.yaml — 纯结构索引（不抄内容）

每条能力一个节点，只存**指针**（指向上面三层的具体位置），外加多入口反查索引：

```yaml
capabilities:
  exchange-submit:                    # 能力 id
    name: 兑换下单
    category: 兑换核心
    arch: [jd-sep, fin-point-mall]    # 后端归属（指向 capability-map 行）
    man:  []                          # man 配置入口（页面档案锚点，无则空）
    shop: [frontend-context/shop-brand/... #兑换]
    client: [frontend-context/jdreact-client/product-detail #立即兑换]
    api:  [functionId:SEP_ACTIVITY_WARE_DETAIL, route:ware/exchange]
    backend: [cross-calls#1-兑换两链路, code-context/fin-point-mall#submit-saga]
    risk: [thinking-factors#CN5逆向, cross-module-rules#XM-9]

indexes:                              # 多入口反查（模糊键带消歧）
  by_page: { "shop/订单管理": [exchange-submit, exchange-cancel], ... }
  by_action: { "兑换": [exchange-submit], "退款": {note: "不在积分商城域,见XM-9", caps: []} }
  by_term: { "预占库存": [stock-manage], ... }     # 键取自 glossary
  by_backend: { "fin-point-mall/submit-saga": [exchange-submit], ... }
```

- **指针不抄内容** → 源改了指针仍指向新内容，抗漂移。
- **模糊键消歧** → `by_action`/`by_term` 命中越界词返回边界说明，不误导。
- **机器可读** → PRD 生成器直接查 yaml，人读 capability-map + 页面档案。

### 3.3 PRD 生成接入（查询时现拼，不预物化贯通线）

`/extract`、`/draft` 新增一步：
1. 从需求文本命中能力（经 by_page/by_action/by_term/by_backend 任一钥匙）
2. 顺该能力的指针，**现场拼**出贯通线：三端影响面 + 接口 + 后端风险点
3. 喂给 PRD 的"涉及系统/改动点/待产研讨论/风险"

---

## 4. 数据来源：三端真实 + 后端已验证

| 端 | 来源 | 方法 |
|----|------|------|
| man | sep-man-fe（React16+TS，24 页）| playwright 渲染截图 + 抓接口（同 shop 方法）|
| shop | fed.shop-brand（35 页已截）| 已完成 |
| C 端 | jdreact-JDReactSEP（9 页已截）| 已完成 |
| 接口 | 前端抓包（shop 路由 / C 端 functionId / man 待抓）| playwright 拦截时记录 |
| 后端 | code-context + cross-calls | 已有，链接引用 |

三角验证：前端截图证明页面存在 + 接口抓包证明调用 + 后端 code-context 证明处理，一致才标 [已确认]。

---

## 5. 执行（按 /goal：最大算力、agent team、loop）

**loop 推进，先验证后铺开：**
1. **样板**：先跑「兑换下单」1 条完整能力线（三端指针 + 接口 + 后端 + 索引），PM 验结构。
2. **校准**：据样板问题修 yaml schema 与页面档案格式。
3. **补三端页面**：man 24 页 + 抓 man/C 接口（截图与信息架构）。
4. **agent team 并行铺 56 条**：按 capability-map 7 大类分组，每 agent 认领一类，产出该类能力的 graph 节点 + 补缺页面档案。主 agent 汇总去重、校验指针有效性。
5. **接入 PRD 流程**：改 extract/draft skill，加"能力命中→顺链现拼"步骤。
6. **防腐**：sync-core 扩展——代码更新时校验 graph 指针是否失效，失效标 ⚠️。

**质量闸**：每条线三角验证；每批 agent 产出由 reviewer agent 对抗性抽检；指针有效性脚本校验（引用的文件/锚点真实存在）。

---

## 6. 与项目原则一致性

| 原则 | 是否冲突 | 说明 |
|------|---------|------|
| 奥卡姆剃刀 | 遵循 | 只物化结构索引，内容不冗余；吸收了对抗验证的核心批评 |
| 代码为唯一来源 | 遵循 | 三端截图 + 接口 + code-context，标来源 |
| 边界消歧（scope-filter）| 强化 | 索引模糊键带越界标注，主动维护边界 |
| PRD 阶段不写知识库 | 不冲突 | graph 是知识资产非 PRD 产物 |

---

## 7. 待 PM 确认

1. 薄链接 + join 图方案（已选）；
2. 样板先做「兑换下单」是否合适；
3. graph 的 yaml schema（§3.2）字段是否够用。
