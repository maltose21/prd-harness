# jpos-board 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：docs/training/arch-analysis/14-jpos_board.md 第 4/8/9 节（覆盖范围自报与口径差异）。
> 本仓为统计读模型，风险多为"口径差异/缓存时效/降级行为"，非账务一致性风险。

## 关键技术约束/降级行为

- **实时累计无 UV，仅金额**：实时收发链路中"领豆 UV/花豆 UV"的 hash 去重写入已被注释停用（RealTimeDataServiceImpl.java:57,60,65,68），实时看板查询 UV 走 hLen 但写入侧不再 hSet，实时 UV 实际恒为空/0。仅历史明细侧有 UV（且退化为按单流水计 1）。读实时 UV 需知此约束。[arch §8 + RealTimeDataServiceImpl.java]
- **实时累计值可能为负**：读取时对负值取绝对值是防御性兜底（BR-BOARD-04），说明收支方向累加在边界场景可能写出负值，展示层依赖该兜底保证非负。
- **活动监控/年度汇总有缓存时效**：活动监控结果缓存 60 秒（BR-BOARD-15），年度汇总 Redis 覆盖式无 TTL（BR-BOARD-40），看板数据非强实时；降级开关命中时监控直接返回空（BR-BOARD-14），看板可能短暂"看不到数据"≠"无数据"。
- **豆池→ERP 映射依赖昨天同步表**：实时按申请人维度累计依赖"看板活动同步表（统计日期取昨天）"反查 ERP（BR-BOARD-06），同步表未及时落地或当天新活动时 ERP 反查为空，该笔只计入"全部"维度、不计入申请人维度（BR-BOARD-05），申请人维度数据会偏少。

## 口径差异（易踩坑）

- **UV 双口径不一致**：实时 Redis UV（hash 去重计数，且当前写入停用）与历史明细 UV（退化为单流水计 1，JingBeanBusinessServiceImpl.java:262-270）口径完全不同，跨场景对比 UV 会得出错误结论。[arch §8]
- **统计区间老/新版并存**：用户持有量阶梯有老版 6 档（UserHoldRatioController）与新版 15 档（UserHoldRatioNewController）两套（BR-BOARD-24）；用户活跃度亦有 UserActiveRatioController/UserActiveRatioNewController 并存。引用区间口径须确认走哪一版 Controller。

## 已知风险点（来自业务规则）

- **删数据仅清报警表、统计表清理已停用**：当前删数据任务仅清理报警日志表，多张统计表的清理代码已注释停用——不仅 v1/旧表（系统已不再读取），**仍在使用中的 v3 统计表清理同样被停用**（源码注释明写"目前系统仍在使用"）。即在用统计表的物理增长也不再由本仓任务回收，存储膨胀风险范围比仅停用旧表更大，需重点关注。[BR-BOARD-35，medium 置信度——依据代码注释判断]
- **数据权限边界**：单 ERP 最多 2 条权限配置，超限抛异常（BR-BOARD-11）；管理员后门（adminErps 白名单）可绕过普通权限访问数据权限管理页（BR-BOARD-12），白名单治理需谨慎。
- **临期预警依赖配置与白名单**：临期未审批 deadline 由 DUCC 审批截止天数决定（默认 3 天，BR-BOARD-18），"已到开始时间未审批"预警按白名单活动 ID 字符串 ",id," 匹配剔除（BR-BOARD-19），白名单格式错误会导致漏剔/误剔。

## 跨库/跨系统依赖风险

- **运营平台库为表外只读依赖**：本仓多数据源直连京豆运营平台库读活动信息（BR-BOARD-39），不拥有其写权；该库结构/数据变更由 income/活动运营域控制，本仓被动受影响，属"board 只读消费方"。
- **明细取数强依赖京豆系统 JSF**：历史明细取数依赖京豆系统 detailBeans 接口（带 MD5 签名），返回码非 0000 即终止并记错（BR-BOARD-32/36），上游接口不可用时历史统计直接缺数。

## 分析覆盖盲区（来自 arch §9 跳过区域）

> 以下区域分析时未逐行精读，引用相关精确边界前需补读，标注以免误用为"已确认"：

- MyBatis mapper XML 的具体 SQL 未逐条阅读——阶梯统计的 SQL CASE 切分边界（各档区间的开闭区间精确值）从 Java 调用方与 Controller 表头还原，足够还原业务规则但如需精确 SQL 边界需另读 XML。
- 部分纯转发 Service（BusinessCategoryService/DeptService 查询分支、ReportStatusServiceImpl、UserServiceImpl/UserDbServiceImpl 的 HR 同步细节）只读关键方法，未逐行。
- 前端页面/静态资源/JS 未分析（仅后端 Java 范围，jpos-board-frontend 为独立仓）。

## 历史坑与已排除方案

- [待PM补充]
