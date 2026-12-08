---
description: 从代码库同步最新代码事实到 Core 层知识库
argument-hint: 模块名（如 consume）或留空全量同步
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill", "mcp__codegraph-jifen-soa__*", "mcp__codegraph-marketingbeans__*", "mcp__codegraph-pop-bean__*", "mcp__codegraph-pop-bean-man__*", "mcp__codegraph-jingbean-core__*", "mcp__codegraph-bean-deduction-rule__*", "mcp__codegraph-jingbean-binlake__*", "mcp__codegraph-newadmin-jpos__*", "mcp__codegraph-jingbean-erp__*", "mcp__codegraph-newsoa-jpos__*", "mcp__codegraph-jingbean-databack-worker__*", "mcp__codegraph-points-expire__*", "mcp__codegraph-jbeanAccount__*", "mcp__codegraph-jpos-work__*", "mcp__codegraph-jingbean-data-work__*", "mcp__codegraph-jpos-board__*", "mcp__codegraph-jpos-board-frontend__*", "mcp__codegraph-jd-sep__*", "mcp__codegraph-jposMiddleware__*", "mcp__codegraph-dispatchsvc__*", "mcp__codegraph-shoppingbeans__*", "mcp__codegraph-fin-point-mall__*", "mcp__codegraph-point-shop-sep__*", "mcp__codegraph-point-shop-sep-score__*"]
---

# /sync-core — Core 层（代码真相）同步命令

> 适配层薄入口 · 节点契约：`node-contracts/program/sync-core.yaml` · 全库唯一允许写 applications code-truth 的节点

定期从代码分析结果获取最新代码事实，更新各应用的代码真相层 `applications/<repo>/knowledge/`（responsibilities/api/events/data-model/common-risks/business-rules）。

## 触发场景

- 研发提供了新版代码或代码分析结果
- 代码真相层知识过期（超过 30 天未更新）
- `/ground-check` 报告 code-truth 与 product-cognition 不一致

## 京豆代码源

京豆系统由 24 个代码库 = 24 个应用组成，分属 7 域（见 `applications/_overview.md` + `asset-index.yaml` domainsMap），全部 codegraph 索引于 `~/jd-repos`。核心 4 仓（多数 PRD 落此）：
- **jifen-soa** — 京豆账务核心（收入/消费/余额/明细/过期/回滚冲正）
- **marketingbeans** — 营销京豆统一台账（普通豆+营销豆）
- **pop-bean** — POP 商家京豆（账户/发放计划/发送/回收）
- **pop-bean-man** — POP 运维管理（接入审批/网关/监控）

其余 20 应用按域分布：finance 另含 jingbean-core(用户交易TCC)/bean-deduction-rule(抵扣)/jingbean-binlake(回源)/newadmin.jpos(运营后台)；budget=jingbean_erp；jobs=newsoa.jpos/jingbean.dataBack.worker/points-expire/jbeanAccount/jpos.work/jingbean-data-work；board=jpos-board(+frontend)；sep=jd-sep/jposMiddleware/dispatchsvc；shoppingbeans=admin.shoppingbeans；mall=fin-point-mall/point-shop-sep/point-shop-sep-score。

代码事实以业务语言摘要形式存放在各应用的 `applications/<repo>/knowledge/`。能力→主仓库映射见 `common/skills/jdbean-knowledge-loader` 的路由表。实时代码事实经 codegraph 查询（CLI：`codegraph query "<符号>" -p ~/jd-repos/<repo> -j`，或 MCP）。

## 流程

### Step 1: 确认同步范围

- **$ARGUMENTS 有内容**：解析为目标模块名（income/consume/balance/activity/pop-bean）→ 映射到主仓库
- **$ARGUMENTS 为空**：全量同步所有 24 个应用（或按域：finance/budget/jobs/board/sep/shoppingbeans/mall）

### Step 2: 检查代码分析就绪性

1. 检查 codegraph MCP 是否可用，或对应 `applications/<repo>/knowledge/` 是否存在且非空
2. 如有更新的代码分析需要导入，提醒用户先更新代码索引
3. 检查代码分析的时间戳与 `_meta/freshness.yaml` 的 TTL（code_context=30天）

### Step 3: 提取代码事实

对每个目标应用：
1. 通过 codegraph MCP（codegraph_explore/codegraph_search）或读取现有代码事实摘要
2. 调用 `common/skills/jdbean-distill-extractor` skill，指定只提取代码事实（接口能力、状态机、扩展点、数据模型、配置开关、依赖等）
3. 输出按代码真相层格式标注 `[来源:代码验证]`

### Step 4: 对比现有 Core 层

对每个应用，对比新提取结果与 `applications/<repo>/knowledge/`（responsibilities/api/events/data-model/common-risks/business-rules）现有内容：
- **新增条目**：标记为 `[新增]`
- **变更条目**：展示 diff（旧 → 新）
- **删除条目**：原有但新代码中不再存在的，标记为 `[可能已废弃]`
- **无变化**：跳过

### Step 5: PM 确认

展示变更摘要。PM 操作：
- **纯代码事实变更**（接口/扩展点/状态枚举等）→ 自动更新，无需逐条确认
- **涉及业务语义变更**（规则逻辑变化、流程重构等）→ 逐条确认
- **可能已废弃的条目** → PM 决定是否移除

### Step 6: 写入 Core 层

1. 更新 `applications/<repo>/knowledge/`（responsibilities/api/events/data-model/common-risks/business-rules）
2. 更新 `applications/_overview.md`（如有跨应用变更）
3. 更新 `_meta/evolution-log.md`

### Step 7: Cross-Layer 冲突扫描

Core 更新后，自动扫描对应 `applications/<repo>/knowledge/product-cognition.md`：
- 如果 code-truth 变更导致与产品认知层出现新冲突 → 输出告警
- 建议 PM 决定是否同步更新产品认知层

## 约束

- 代码真相层只接受代码可验证的事实，不接受主观判断
- 每条写入必须有代码分析来源溯源（应用 + [代码验证]）
- 不修改产品认知层（product-cognition.md），只报告冲突
