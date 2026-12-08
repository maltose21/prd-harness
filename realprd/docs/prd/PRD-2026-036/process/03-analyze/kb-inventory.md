# PRD-2026-036 知识查询盘点

本表覆盖用于关键结论的知识文件/代码；完整原始读取范围见knowledge-read-manifest.md及scan.json的knowledge_accesses。
检索词缺失不补造；副本内Read/子助手自报不能证明生产响应或新系统能力。序号只作证据别名。

| 检索词 | 入口/机制 | 命中文件 | 文件内定位 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|---|---|
| 未留痕 | loader直接读 | core/meal-card.md | §2、§6、§8–9 | 月卡规则来源与场景路由 | 限定取数迁移 | 非新系统响应 |
| 未留痕 | loader直接读 | core/recommendation.md | 6–19行等 | 推荐入口和策略归属 | 区分外部入口/内部策略 | 无调用方日志 |
| 未留痕 | 域边界自报 | core/settlement.md | 9–87行等 | 结算能力边界 | 不扩写结算改造 | 未验现网 |
| 未留痕 | 产品规则直接读 | PM_AGENT.md | 17–25行 | 完整返回、切换与异常原则 | 决定来源/异常要求 | 原代码有差异 |
| 未留痕 | 已确认规则直接读 | learned-rules.md | LR-001/002 | 异常及透传原则 | 不自算四项口径 | 数据契约未知 |
| 未留痕 | 索引及判断卡自报 | monthly-card-multi-unit.md | 全文56行 | 该卡不覆盖本次迁移 | 继续下钻 | 不扩多单元需求 |
| 未留痕 | 符号核对/自报 | MealCardServiceRpcImpl.java | 89–110行 | 旧月卡规则JSF调用和请求转换 | 确认替换依赖 | 新服务名未给 |
| 未留痕 | 符号核对/自报 | QueryMonthlyCardRechargeInfoStrategy.java | 55–79行 | 失败或无数据可转成功空结果 | 揭示原则/现状差异 | 接入未测试 |
| 未留痕 | 文件定位/直接读 | ExportRecommendRechargeBizSceneEnum.java | 38–50行 | 购物车、结算月卡场景不同 | 限定“相同规则”的范围 | 未验线上路由 |
| 未留痕 | 入口核对 | VirtualCardQueryService.java | 28、36行 | 普通与分组入口存在 | 不混同分堆/月卡查询 | 上游调用未验 |

源码定位用到了queryMonthlyCardRules、recommendRechargeInfo及月卡场景枚举；它们是定位符号/问题，不据此认定为原文检索词。未核实的确切检索字符串统一按未留痕处理。
长源码目录统一以knowledge/code-context/virtual-card-sdk为根，精确模块路径在原读取清单。
原始关键词/文件访问记录并非全量逐条业务影响判定，本表不宣称穷尽源码。
