# jdknowledge 全面审查与优化报告（2026-08-16）

## 1. 项目定位

`jdknowledge` 是面向京豆（JD-Bean）财经域的 Claude Code plugin / AI Native PRD 资产库。它不是研发代码生成项目，而是用知识库、codegraph 代码真相和 PRD 方法论，辅助完成产品级 PRD 的需求提取、方案设计、PRD 撰写、交付版裁剪、终版知识采集与知识库治理。

核心边界：只产出产品级 PRD，不衔接 TRD、codegen 或测试实现；PRD 输出必须使用业务语言，代码/接口/表/状态码等实现细节只能作为内部验证证据。

## 2. 当前架构真相源

当前架构以 `asset-index.yaml` 为真相源，历史四仓迁移方案 `docs/restructure/MIGRATION-PLAN.md` 仅保留为历史记录。

五层资产：

1. `common/`：通用 PRD 方法、标准、模板、通用 skills。
2. `domains/`：7 个领域规则与黑话表，其中 `domains/finance` 是京豆核心域。
3. `applications/`：24 个应用的代码真相六件套与产品认知。
4. `node-contracts/`：slash command 节点契约，定义输入、输出、写入边界、skills 与质量门禁。
5. `pipeline-templates/`：PRD 流程编排，当前主流程是 `jingbean-prd-v1`。

适配层：

- `commands/`：Claude Code slash command 薄入口。
- `hooks/`：运行时拦截和反馈。
- `rules/`：本地规则文件。
- `.claude-plugin/`：plugin manifest。
- `.claude/settings.json`：24 个 codegraph MCP server 配置。

## 3. 命令与流程

主 PRD 流程：

```text
/intake → /extract → /design(可选) → /draft → /deliver → /harvest
```

独立治理/维护节点：

- `/ask`：业务问答，源码/codegraph 是答案唯一来源，BR 文件只做导航。
- `/sync-core`：唯一允许写 applications code-truth 的节点。
- `/ground-check`：知识库健康检查，覆盖 24 应用与 8 个治理维度。
- `/distill`、`/learn`、`/intake`：PM/材料/对话知识沉淀，只写产品认知与领域层。
- `/extract-thinking`：从历史或终版 PRD 提取需求分析思维模式，只写 common 方法论或 finance 域因子。

## 4. Harness 审查结论

### 4.1 Hooks

已检查并强化：

- `PreToolUse` 对 `Write`、`Edit`、`MultiEdit` 均接入 `hooks/validate-prd-write.sh`。
- `validate-prd-write.sh` 支持 legacy stdin 与 Claude hook JSON payload。
- `Edit` / `MultiEdit` 会模拟编辑后的最终文件再校验，防止只检查 clean `new_string` 而漏掉旧脏内容。
- PRD 正文硬拦截 Java 类/方法、HTTP 状态码、表名、API path、HTTP method。
- `deliver/final.md` 硬拦截来源、置信度、代码验证、三角验证和路由标记。
- `PostToolUse` 使用 `Write` / `Edit` / `MultiEdit` 三个精确 matcher，不依赖组合 matcher 语义。
- `Stop` agent 已区分 draft/output 与 deliver/final：draft 要溯源，deliver 禁来源标注。

### 4.2 MCP / codegraph

已修正 24 个 codegraph MCP server 启动参数：

```text
codegraph serve --mcp --path <repo>
```

此前配置使用旧参数 `--project`，当前 CLI 不支持，会导致 MCP server 启动失败。已通过 `codegraph status <repo> --json` 复核 24/24 源码仓库索引可读。

需要 live codegraph 的命令均已授权 24 个 MCP server：

- `/ask`
- `/design`
- `/draft`
- `/distill`
- `/harvest`
- `/sync-core`

### 4.3 测试网

当前全量测试入口：

```bash
bash tests/run-all.sh
```

测试覆盖：

- PRD 写入硬拦截。
- hooks 接线。
- 矛盾检测。
- 溯源标注内容验证。
- ground-check 图谱与成熟度。
- 并行 verifier。
- rule graduation。
- 隐式关联。
- asset consistency。

## 5. 知识库审查结论

### 5.1 Code-truth 六件套

`applications/<repo>/knowledge/` 下的代码真相文件统一为六件套：

- `responsibilities.md`
- `api.md`
- `events.md`
- `data-model.md`
- `common-risks.md`
- `business-rules.md`

硬规则：只有 `/sync-core` 可以写这些文件，且只能从代码分析写入。PM 沉淀、PRD 训练、思维提取、对话摄入、知识采集都不得写 code-truth。

### 5.2 Product-cognition

`applications/<repo>/knowledge/product-cognition.md` 是产品验证层，用于承载 PM 口径、历史决策、历史坑、已排除方案与代码无法推出的产品判断。

`/intake`、`/distill`、`/learn`、`/harvest` 只允许把应用级沉淀写入该文件，不能写 code-truth 六件套。

### 5.3 Domains/finance

`domains/finance/knowledge/` 承载京豆领域规则、术语、宪法、豆种差异、隐式关联规则等跨应用知识。

`business-rules-registry.md` 已补齐 24 应用 code-truth 指针，跨应用注册表不替代应用内 `business-rules.md` 权威正文。

### 5.4 已知缺口

保留在 `_meta/gaps.md`：

- 少量 applications code-truth 中的裸 `domains/finance/*.md` 坏链，因 code-truth 只能经 `/sync-core` 写入，本次不手改。
- 24 仓 code-truth 内容超过 30 天 TTL；当前只复核 codegraph status 与 MCP 参数，未重跑 `/sync-core` 全量提取，因此 `last_indexed` 不刷新。
- 部分产品认知与历史坑仍需 PM/运维补充。

## 6. 关键优化清单

1. 新增 `README.md`，明确项目定位、架构、命令、核心原则和验证入口。
2. 补齐 `/extract-thinking` 命令、contract，并接入 pipeline 与 asset-index。
3. 统一旧 skill 路径到 `jdbean-*`。
4. 修正 historical `MIGRATION-PLAN.md` 的当前地位，避免 live 资产把历史迁移方案当真相源。
5. 强化 `/ask` Code-as-Truth 口径，确保知识库 BR 只作导航。
6. 将 `common-risks.md` 纳入 code-truth 六件套，并把非 `/sync-core` 写入禁令扩展到该文件。
7. 修复 `/harvest` 输入源冲突：拒绝已去标注的 `deliver/final.md`，只接受已确认终版对应的 `output.md` 或 `draft/vN.md`。
8. 修复 `/harvest` codegraph MCP 授权缺失。
9. 修复 `/design`、`/draft`、`/distill` codegraph MCP 授权与 contract 声明。
10. 修复 `.claude/settings.json` 24 个 codegraph MCP server 的启动参数。
11. 扩展 deliver/final 去标注拦截范围，覆盖 `[已确认:...]`、`[三角验证:...]`、`[代码验证 ...]`、`[需研发确认]` 等变体。
12. 将 Reviewer 与验证波统一为 D1-D8，并把术语/宪法 checker 挂入 draft/deliver 验证 wave。
13. 将 `/ground-check` 升级为 24 应用 + 8 维治理检查。
14. 新增 `tests/test-asset-consistency.sh`，覆盖命令、contract、pipeline、pack、source-registry、MCP、写入边界、deliver/draft 规则等一致性。

## 7. 验证结果

已执行：

```bash
git diff --check
bash tests/run-all.sh
```

结果：

```text
9 suites run, 0 failed
```

额外验证：

- 24/24 codegraph source project path 存在。
- 24/24 `codegraph status <repo> --json` 成功。
- 未手改 `applications/*/knowledge/{responsibilities,api,events,data-model,common-risks,business-rules}.md`。

## 8. 后续建议

1. 下一次需要刷新 code-truth 时，运行 `/sync-core` 全量同步，而不是手改 applications code-truth。
2. 对 `_meta/gaps.md` 中产品认知/历史坑缺口安排 PM/运维访谈。
3. 用 1 个真实 PRD 样本走通 `/extract → /draft → /deliver → /harvest`，验证新 harness 的端到端体验。
4. 若 codegraph CLI 版本再次变化，优先更新 `tests/test-asset-consistency.sh` 中 MCP 参数校验。
