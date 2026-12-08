# 判断卡（Judgment Cards）

> 需求处理链最上游的**判断依据层**：拿到新的、可能模糊、甚至自带方案的 BRD/诉求时，照这里的卡去想——发现里面的问题，给出更靠谱的方案。一卡一个判断点，是知识库最小按需加载单元。

## 这层是什么、不是什么

- **是**：从真实判断里沉淀的"思考回放"——原始诉求怎么说的、当时怎么一步步逼到真问题、最后给了什么方案、常见误判是什么。
- **不是**：业务事实本体（积分商城业务事实在 `domains/finance/knowledge/` 域文件与 `applications/<module>/knowledge/` 模块文件，卡只引用不复制）；也不是抽象清单（判断力靠类比真实案例迁移，不靠对清单打勾）。

## 卡片格式

每张卡一个 `.md`，frontmatter + 正文契约见 `domains/finance/templates/judgment-card-template.md`。要点：

- **id**：`finance-JDG-NNN`（三位序号自增，不改不复用——内容演化升 `last_verified`，语义变了新建卡 + `related` 指旧卡）
- **frontmatter 必填**：schema_version/id/type(judgment)/title/domain/tags/summary/confidence/source_refs/last_verified
- **正文骨架**：`# 判断卡：{标题}` + blockquote 头（覆盖判断/来源/快照警告）+ 原始诉求 + 判断依据（思考回放）+ 能搬走的 + （有明确反面警告时）常见误判 + 关联
- **正文保真**：迁移自真实案例的卡逐字保留原判断过程，只加包装不重写内容

## 怎么长出来（不许空想）

判断卡**只从真实判断里沉淀**，不预先空想。流程：

1. 跑一次真实需求判断（BRD 评审/需求沟通/深查）
2. 把"当时怎么想的、常见误判是什么"沉淀成卡（来源走 `/intake` 对话摄入、`/extract-thinking` 思维提炼）
3. 旧判断被推翻就改那张卡（升 `last_verified`）；新判断点追加新卡
4. **不编号成体系、不预设有几条**——怕的是下一份纪要冒出新东西，框装不下

## 现有卡片

| id | 判断点 | 迁移自 |
|----|--------|--------|
| finance-JDG-001 | 诉求自带方案，先验证方案在底层模型里成不成立 | requirement-judgment-cases.md C1 |
| finance-JDG-002 | 先判这事落在谁的系统域，能不能感知到 | C2 |
| finance-JDG-003 | 用底层模型当尺子，照出方案的真实复杂度 | C3 |
| finance-JDG-004 | "全部/所有"类诉求，先按类型拆开再判 | C4 |
| finance-JDG-005 | 规则和展示分开，能用提示解决就不动规则 | C5 |
| finance-JDG-006 | 拒绝"系统自动兜底"的诱惑 | C6 |

> 来源：BRD评审-生活服务包需求又来了！（2026-06-24，参与：王赫/邱语韬/邹晓佳/崔兆明）。

## 检索

卡片入 L0 索引（`_index/cards.json`，type=judgment，line=1..EOF 整卡即范围）：

```bash
bash common/hooks/query-cards.sh --type judgment          # 列全部判断卡
bash common/hooks/query-cards.sh 底层模型                 # 按关键词查
bash common/hooks/query-cards.sh --id finance-JDG-001     # 按稳定 ID 查
```

写入/改卡后跑 `bash common/hooks/build-card-index.sh` 重建索引（frontmatter 必填字段、id 唯一性、source_refs 锚点可解析由 `tests/test-card-index-consistency.sh` 守卫）。
