# 前端知识层 + 原型生成闭环 — 设计文档

> 2026-07-15 · 设计版 · 待 PM 审阅

---

## 1. 背景与目标

知识库当前只有后端代码事实（`architecture/code-context/` 23 仓 + `cross-calls` + `capability-map`），缺"用户实际看到的页面"这一环。PM 拿到两个前端仓 git 地址，目标是：

1. **补齐前端知识** —— 把页面样式、信息架构纳入知识库，与后端事实同构。
2. **打通全链路** —— 页面 ↔ PRD 功能 ↔ 后端能力，让原型能自动关联到现有 code-context。
3. **原型生成闭环** —— 后续基于 PRD 输出"像京东真实样式"的可视原型，评审 + 汇报共用。

PM 三个决策（2026-07-15）：**要真实视觉感 + 全链路打通 + 混合工具**（外部渲染 + 自建喂料）。

---

## 2. 前端仓事实（已 clone 验证，非推测）

两个仓库均已 clone 到 `~/jd-repos/`，技术栈与样式存储方式经实际文件核实：

| 维度 | shop 端 `fed.shop-brand` | C 端 `jdreact-jsbundle-JDReactSEP` |
|------|--------------------------|-----------------------------------|
| git | `git@coding.jd.com:sep-fe/fed.shop-brand.git` | `git@coding.jd.com:jdreact/jdreact-jsbundle-JDReactSEP.git` |
| 技术栈 | Vue2 + Element UI + SCSS | React Native 0.59 + JDReact |
| 样式存储 | **集中式变量** `src/styles/variables/index.scss` | 散在 30 个 `StyleSheet.create` |
| 页面 | 14 个 `src/views/sep*`（sepGoodManage/sepActivity/sepExchangeManage/sepIntegralManage…） | 12 个 `jsbundles/JDReactSEP/pages/*`（ProductDetail/Settlement/OrderList/ScoreList…） |
| 能否运行 | 可（装 Vue 依赖） | **不可**（依赖京东私有包 @jdreact/@ares，本地起不来） |
| 提取难度 | 低（变量集中） | 中（值零散，逐页面扒） |

**已扒到的真实 design token（证据，非编造）**：
- shop 端主色 `$baseColor: #F0250B`（红）、`$--color-primary: #35a7ff`（Element 蓝）、字号 `12/13/14/15/16/18/20px`、灰阶 `#333/#666/#999/#ccc`、背景 `#F0F2F5`、边框 `#e3e3e3`。
- C 端商品详情：`fontSize:13`、`borderRadius:6`、蒙层 `rgba(0,0,0,0.55)`。

---

## 3. 已知缺口（不编造，明确标注）

| 缺口 | 影响 | 处理 |
|------|------|------|
| **man 后台前端仓未提供** | 积分商城 PRD 主战场是运营后台(man)/商家后台(shop)；当前 PRD-2026-002「补库存批量化」就是 man 功能，两个前端仓都不覆盖 | 待 PM 给 man 前端 git 地址；先用 shop+C 端跑通方法与结构 |
| **C 端跑不起来** | 拿不到运行时动态数据/接口真实返回 | 只静态扒样式与信息架构；运行时数据标 ⚠️[待补]，不推断 |
| 4 个卫星仓库前端(sep.shop.jd.com SPA 等) | 早已标 ⚠️[待补] | 维持现状，本次不涉及 |

---

## 4. 设计

### 4.1 前端知识放哪（复用五层，不新建概念）

后端事实在 `domains/finance/knowledge/architecture/code-context/`，前端平级新增 **`architecture/frontend-context/`**：

```
architecture/frontend-context/
├── index.md                    # 前端知识入口总索引（对齐 code-context/index.md 写法）
├── design-tokens.md            # 设计规范：主色/字号/间距/圆角/组件风格（原型"像京东"的基座）
├── shop-brand/
│   ├── _overview.md            # shop 端技术栈、路由、全局样式体系
│   └── sep-good-manage.md      # 单页信息架构：区块/表单字段/表格列/操作按钮（业务语言）
│   └── <其余页面>.md
└── jdreact-client/
    ├── _overview.md            # C 端技术栈、页面清单、StyleSheet 提取说明
    └── product-detail.md
    └── <其余页面>.md
```

- **design-tokens.md**：从 shop 端 `variables/index.scss` 直接扒 + C 端 StyleSheet 补充。每个值标来源 `[from:前端代码 <file>]`。这是原型引入即"像京东"的唯一真相源。
- **单页 `<页面>.md`**：与后端 code-context 同构写法——业务语言描述该页有哪些功能区、表单字段、表格列、操作按钮、状态。**不写 Vue/RN 类名**（延续核心原则 #2 业务语言），只描述"用户看到什么、能操作什么"。

### 4.2 全链路打通（扩现有文件，不新建图谱）

页面不是孤立的，它是"后端能力的入口"。因此：
- **页面 ↔ 后端能力** → 挂到现有 `capability-map.md`：每个能力补一列"前端入口"（哪个页面/区块触发）。
- **页面 ↔ 后端调用** → 挂到现有 `cross-calls.md`：补"页面 → BFF → soa"这一跳（shop 端 157 consumer→soa 是现成证据）。

前端只是给这两张已有的图补上"入口"环，不新建平行图谱（奥卡姆剃刀）。

### 4.3 原型生成闭环（混合工具）

| 分工 | 组件 | 职责 |
|------|------|------|
| 视觉功底 | 外部 `baoyu-design` skill（全局装） | 把 HTML 做漂亮，自包含产物，Opus 4.8 最佳 |
| 业务喂料 | 本插件新增薄 skill `/prototype` | 把 `design-tokens + 目标页面信息架构 + 目标PRD` 拼成上下文，喂给 baoyu-design |

- 产物落 `docs/prototypes/<PRD-id>/`，**不污染知识库**（延续原则 #13 PRD 阶段产物与知识分离）。
- `/prototype` 是薄编排层，不重造视觉能力（复用外部），只负责"懂积分商城业务"这件外部工具做不到的事。

---

## 5. 实施：先垂直切片证明价值，再批量铺开

不一上来全铺。**第一步只做一条完整垂直切片**，跑通 PM 认可后再规模化。

### Phase 1 — 垂直切片（本次执行，出实物）
选 shop 端 `sepGoodManage`（商品管理，字段多、有代表性）走完整链：
1. 提取 `design-tokens.md`（全局一次性，后续复用）
2. 提取 `shop-brand/sep-good-manage.md`（该页信息架构）
3. 接后端：在 capability-map/cross-calls 标该页对应能力与调用
4. 写 `/prototype` skill + 生成一个 sepGoodManage 真实原型 HTML 给 PM 看

**验收**：PM 看到的原型"像京东 shop 后台"，字段来自真实前端，且能说清这页调哪个后端能力。

### Phase 2 — 批量铺开（Phase 1 认可后）
- shop 端其余 13 页信息架构
- C 端 12 页（静态扒，运行时标 ⚠️[待补]）
- man 前端（待 PM 给地址）

---

## 6. 与现有原则的一致性检查

| 原则 | 是否冲突 | 说明 |
|------|---------|------|
| #2 全文业务语言 | 否 | 单页知识用业务语言写；design-tokens 是**新可视产物**的规范，不进 PRD 正文 |
| #13 PRD 阶段产物与知识分离 | 否 | 原型落 `docs/prototypes/`，不写知识库 |
| 元原则#4 奥卡姆剃刀 | 遵循 | 复用五层 + 扩现有图谱 + 复用外部渲染，最小新增 |
| 元原则#1 第一性/代码为准 | 遵循 | token 与信息架构均从前端代码扒，标来源，不编造 |

---

## 7. 待 PM 确认

1. 骨架是否认可（frontend-context 平级 + 扩现有图谱 + 混合原型）。
2. man 后台前端 git 地址是否可提供。
3. Phase 1 切片选 `sepGoodManage` 是否合适，还是换你更关心的页面。
