# 证据映射与知识库查询盘点 · PRD-2026-033

## 知识库查询明细（kb-inventory）
| 疑问 | 入口/机制 | 检索词 | 文件定位 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|---|---|
| 区域校验现状 | 知识库加载 | 区域校验/地址准入 | exchange/business-rules 前置校验链；architecture/frontend-context 结算页§97-116 | 前置校验链含区域环节、拦截弹窗分流 | v1 据此判「复用」 | 知识库把区域校验当一件事，漏三段结构（E30 实测） |
| 地址非常用文案 | 知识库 | 常用地址/文案码 | error-codes.md:141 P-3057 | 非常用地址提示文案 | 文案沿用家政成立 | — |
| 近期未消费 | 知识库 | 近期未消费 | error-codes.md:142 P-3058 | 第二类拦截文案 | 复用会带入该维度 | 入参无业务维度（E35/E39 实测） |
| 服务覆盖未开通 | 代码实测 | limit.error.sku.list | DuccConfiguration.java:1003 + AreaCheckHandler 第2段 | 仅 ERP 单门控，C端内部单跳过 | 推翻「配置即生效」→ 要改 | — |
| 异常放行口径 | 代码实测 | isValidateAreaDegrade/return true | AreaCheckHandler 第3段 | 空结果放行、降级共用 | 异常独立分支需加 | — |
| 下游接口 | 代码实测 | houseKeepingAreaValidate | HouseKeepingValidateGatewayImpl + jsf-consumer.xml:34-39 | 家政 hk-openservice getPlusRiskInfo | 回答「家政调的哪个接口」（R5） | — |
| 洗衣商品属性 | 穷举检索 | 洗衣/商品类型/配送方式 | 全库 grep | 未找到（12 项负向证据） | 配送方式决定复用能否触发 | 商品类型/配送方式零记录，列 D5 必答 |
| 伊藤隔离 | 知识库+检索 | 伊藤/业务组 | gap-evidence-v2 E18/E19 | 业务组 7007 vs 2025、独立库存链路 | 硬约束「不全局开启」成立 | 更硬依据「清单命中才触发」 |

## hooks/memory 效果
- 术语闸（validate-prd-write.sh）：交付时 1 次 BLOCK（标题含「新增页面」被 Check9 命中），改后 PASS
- focus 检查（check_prd_focus.py）：0 候选
- 未观测到本会话内显式 memory 读写对 PRD 生成的直接干预（复盘后补记 2 条 memory 属事后，不计入生成过程）

## 数据边界
- token 不可得；子 agent 未回传 usage
- metrics.md 与 transcript 的「必问」矛盾（见 raw-scan-notes）
