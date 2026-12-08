# 知识库查询明细（kb-inventory）

## 知识库/模板文件（显式 Read，11 次 + skill 注入）

| 要回答什么问题 | 先查哪个入口/机制 | 检索词/定位 | 命中文件 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|---|---|
| 这个需求归谁做、边界在哪 | 流程必读（sep-knowledge-loader） | 全文件通读（域知识整档加载） | domains/finance/knowledge/system-overview.md | 系统全景 | 确认架构归属 jd-sep | 无 |
| 有没有历史教训 | 流程必读 | 全文件通读 | domains/finance/knowledge/learned-rules.md | 命中规则 | 约束 PRD 写法 | 无 |
| 兑换模块现状 | 按模块加载 | 全文件通读 | applications/exchange/knowledge/{responsibilities,business-rules}.md、applications/ware-stock/knowledge/business-rules.md | 兑换链路职责 | 功能点架构定位 | 无 |
| 宪法约束/业务规则/术语 | Phase 2 自动加载 | 全文件通读 | domains/finance/knowledge/{constitution,business-rules,glossary,product-scope}.md | 域约束 | 语言合规+越界过滤 | 无 |
| 人群包限制业务规则有没有档 | 关键词检索 | `grep -n -B2 -A2 "人群包\|P-1062" domains/finance/knowledge/error-codes.md`（L139） | domains/finance/knowledge/error-codes.md | **错误码库有码（P-1062）无业务规则** | 促成 v2 §9 知识库变更提议（候选 harvest 项） | **人群包兑换限制无业务规则档——真缺口** |
| gap 判定怎么判 | 流程必读 | 全文件通读 | domains/finance/knowledge/gap-judgment.md | 三档判据 | 复用/配置/要改底层分档 | 无 |
| 需求类型路由 | Writer 必读 | 全文件通读 | domains/finance/knowledge/requirement-type-spines.md | 展示聚合类骨架 | §3.1 走 M10 字段来源表 | 无 |
| 能力贯通线定位 | 顺指针 | `grep -n "ware-manage:\|exchange-query:\|limit-manage"` capability-graph.yaml（L359） | capability-graph.yaml | ware-manage/exchange-query 等锚点 | 定位 C端接口/商家配置入口 | 无 |
| 前端页面现状 | 顺指针 | `grep -rn "活动商品管理\|activityShopManage" domains/finance/knowledge/architecture/frontend-context/`（L374） | frontend-context | shop-brand activityShopManage 档案 | 确认配置界面已存在 | 无 |
| 交付版模板 | deliver 流程必读 | 全文件通读 | common/templates/prd-deliver-template.md | 极简裁剪规则 | 裁剪依据（但基准仍拿错） | 无 |

## 代码仓（全部 jd-sep/fin-point-mall/fed.shop-brand，经 ~/jd-repos，release 分支）

| 要回答什么问题 | 查了什么 | 查到什么 | 采纳 |
|---|---|---|---|
| 人群包限制后端能力是否存在 | ExchangeRestrictionTypeEnum/ExchangeRestrictionDTO/ActivityWareExtInfoCheckUtil/ExchangeWareStandardServiceImpl/PinGroupCheckServiceImpl（jd-sep）；UserCheckHandler/DuccConfiguration（fin-point-mall） | 配置+拦截全链路已存在（GE-1） | ✅ 功能点 3.3 判"现状保持" |
| 租户开关是否存在 | BusinessOrderConfig/BusinessOrderConfigController/BusinessOrderConfigVo | man 端配置档已存在（GE-2） | ✅ 功能点 3.2 判"零开发只开通" |
| 商家配置界面是否存在 | fed.shop-brand activityShopManage/index.vue L609-650、L1001-1009 | UI 已存在+租户门控（GE-3） | ✅ 同上 |
| C 端出参有没有人群包字段 | ActivityWare.java（40+字段清单）+ AbstractCommonSepApiService.copyProperties + QueryActivityWare*Handler 全系 | **无字段——唯一 gap（GE-4）** | ✅ 功能点 3.1 判"要改底层" |
| 5/10 矛盾 | index.vue 行内注释 vs ActivityWareExtInfoCheckUtil 硬校验 | 前端建议 5（不渲染）/后端硬校验 10 | ✅ D2 代拍按代码口径 |

## 查询冗余

- 文件命中 338 次/去重 136 文件，冗余比 0.6——**多为本次 PRD 自产文件被反复读**（final.md 46 次、gap-evidence 19 次），知识库本体无过度重复检索
- 显式检索 43 次仅 1 种重复查询（final.md 重复 Read 1 次）——检索量克制

## 关键知识步数

- 核心域知识前 10 步全命中（system-overview 第1步/learned-rules 第2步/…/gap-judgment 第10步）——**知识加载路径直，零绕路**
- requirement-type-spines 第 30 步首显式命中——Writer 阶段才查（合理，draft 前不需要）

## 知识库健康度

- **真缺口 1 个**：人群包兑换限制有错误码（P-1062）无业务规则——已列 v2 §9 harvest 候选
- 其余域知识齐备，检索路径符合规范入口
