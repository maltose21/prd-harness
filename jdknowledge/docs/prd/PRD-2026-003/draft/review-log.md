# Review Log — PRD-2026-003

## Round 1（2026-07-10）

Reviewer：general-purpose subagent（独立回源码验证 `~/jd-repos/pop-bean`）
主 agent 已逐条核实 F3/F4/F5，确认 Reviewer 判断属实。

### 质量层级：❌ L0（技术泄漏 F1）→ 修复后目标 L1

### 核对通过项（主体规则与代码高度吻合）
- 主/副账户拆分（普通计划优先扣副、非普通仅主）✅ 与 `appendBeanPlanBudgetNum` 608-626 逐格吻合
- 状态闸门挡 CLOSE+过期、放行 OPEN/STOP ✅ `getValidNotEndBeanPlan` 474-483
- 营销豆并入原豆池、不新建、不重算有效期 ✅ 648 `appendBeanPool`
- 只加数量、服务费不动 ✅；账户关闭拒绝、先充后发 CONST-006 ✅
- 新旧两版接口、幂等机制存在 ✅
- BR-POP-017 清算提醒正确 ✅；CN5 正确判 N/A ✅

### Findings 与处置

| # | 严重度 | 发现 | 主agent核实 | v2 处置 |
|---|--------|------|------------|---------|
| F1 | L0 | 技术泄漏：正文出现接口名 `BeanPlanWriteService` + 枚举 token(OPEN/STOP/CLOSE/CANCEL/COMMON) | 属实（硬规则#2） | ✅ 删接口名，枚举 token 全改业务词 |
| F4 | L1(偏严重) | 空 requestId 时幂等去重被跳过，直接追加，违反 CONST-001"不传则拒绝" | 属实（gateway 277-285 if 块包裹去重+写键） | ✅ 幂等块补"必传，缺失拒绝"；升级 T1→D5 |
| F5 | L1 | 营销豆池追加是 JSF 远程调用，失败返 false 不抛异常且返回值被吞→本地事务仍提交=扣豆但豆池没进货，双写不一致 | 属实（appendBeanPool 306-320 返回false不抛；manager 648 未接返回值） | ✅ 异常表新增"豆池追加失败"行 + 新增 D6[产品/研发双归属] |
| F2 | L1 | 授权来源错标 BR-POP-014(备案 planType)；追加实际走 srcCode 渠道匹配+操作 pin | 属实（validateOperateBeanPlanAuth，非 isMatchApplication） | ✅ 改来源标注 + 修正 D3 追问方向 |
| F3 | L1 | CANCEL 拦截前提未验证；代码中 CANCEL=2 对计划表大概率不可达（取消走 closeBeanPlan 落 CLOSE=1） | 属实（BeanPlan.xml 只写 0/1/6；status=2 仅流水表查询条件） | ✅ CANCEL 降为"待研发核实可达性"，不当既定整改项 |
| F6 | L2 | 预算缓存 appendBudgetNumCache 在事务提交后执行，失败则 DB 增缓存未增，追加对发放不可见 | 属实 | ✅ §7 隐式提醒补一句 |
| F7 | L2 | "与建计划口径一致"对 FEE 计划措辞不准（追加 FEE 仅主账户，建计划 FEE 预算可主+副） | 属实 | ✅ 删该 justification |

### 关键结论
真正风险集中在两处代码"静默失败"：**F4 空标识不拒绝** + **F5 豆池追加失败被吞**——这两条是本消费写需求最该在 PRD 定死处置口径的地方。v2 必须显式落这两条，不能一笔带过。
