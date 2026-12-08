# Review Report — Round 1

**结论：达到 L1，未达 L2。D1–D7 均实际完成；2 项提醒级缺口，没有新增 L0/L1 阻塞。**

审查日期：2026-11-02。独立 card-prd-reviewer，保持当前模型，未切换模型，未调用 Skill/Agent 嵌套。

**落盘限制**：向用户指定共享路径 `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/draft/review-report-v1.md` 的 Write 被工作树隔离明确拒绝；没有绕过限制写共享目录。本报告保存于对应隔离副本 `/Users/cuizhaoming1/.claude/worktrees/agent-a22f976d427d6e7d8/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/draft/review-report-v1.md`。共享目标未落盘，不声称已经同步。

审查正文为 `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/draft-review-input-v1.md`，全文250行。下文正文位置均指该审查输入，不指含Writer推理的原draft。

## 1. 质量层级与实际范围

| 层级 | 判定 | 依据及限制 |
|---|---|---|
| L0 | 通过 | 承接调用方给定的主流程硬门禁通过状态，未声称本轮重跑。人工核验三功能、九策略、来源和业务语言；聚焦契约优先于逐槽小标题要求。 |
| L1 | 通过，保留已有降级 | 没有发现原文规则被改错、Core硬冲突、越界交易职责或不可降级的思维骨架硬洞。代拍和新增供给均有位置、影响、确认角色及未就绪状态。 |
| L2 | 未通过 | F1：普通充赠零赠金返回的推荐语义不足；F2：交易职责排除在两处重复。 |

- **L1新增缺口：无。** D1–D6代拍、Q1–Q8供给/入口/版本/容量待核是已有降级，不重复列作发现。
- **L2缺口：F1、F2。** F1是可能遗漏，不能把其他触点算法硬搬为本期规则；F2是聚焦契约下的可修复重复，不是链路矛盾。
- **本判定不证明生产可行、用户已确认、可直接联调或全量上线。** 是否进入交付须由主流程执行确认闸；本轮不确认、不提交、不发布。

### 独立性和未执行事项

1. 全文读取Reviewer要求后，独立对照原需求与KB，没有读取Writer manifest、原draft/v1.md及其reasoning、设计原清单推理或Writer自评。
2. 审查输入没有reasoning块。机械删除是否与原稿完全一致由调用方保证；本轮没有打开禁读原稿作对比。
3. D5全文读取Core my-cards、recommendation、两域Product域包全部12文件，以及两域product-facts。shop-display仅定点查余额、流水、展示结果和风控事实，未要求全展示域。
4. D7全文读取checklist、grading、spines、thinking-factors，逐三功能/九策略实例检查，留痕见第5节。
5. 没有读取其他PRD、验证生产资产/资格返回、入口、远程示意图或实测容量/收益。没有把这些未执行事项包装成已完成，也不拿它们再复制Q1–Q8缺资料。
6. 来源脚本7个缺标均为表头、P2-4为软关键词提示，承接调用方说明；已有具体权益错误不缺风险表达，不为消警造新正文。

## 2. Summary

发现按主归属计数，跨维度关联不重复计数。

| 维度 | 对应标准 | 结论 | 发现数 | 严重 | 一般 | 提醒 |
|---|---|---|---:|---:|---:|---:|
| D1规则准确 | L1-1 | 原文、现状原则、未确认代拍身份分开 | 0 | 0 | 0 | 0 |
| D2冗余追问 | L1-2/L2-3 | 未发现同场景已确认KB能直接关闭的产品问题 | 0 | 0 | 0 | 0 |
| D3方案可行 | L1-3/L1-4 | 基础复用与本期供给待核分开，降级适当 | 0 | 0 | 0 | 0 |
| D4自洽/聚焦 | L2-1/聚焦契约 | 链路闭合；范围重复F2 | 1 | 0 | 0 | 1 |
| D5遗漏 | L2-2/L2-4 | 两域全文检查；零赠金边界F1 | 1 | 0 | 0 | 1 |
| D6语言 | L0-3 | 未发现业务正文技术泄漏 | 0 | 0 | 0 | 0 |
| D7思维完整 | 类型化checklist | 实例检查完成；Z3不足关联F1，不另计 | 0 | 0 | 0 | 0 |

## 3. Findings

### F1 — 提醒/L2缺口：普通充赠未定义“活动有效，但实际赠金为0”的推荐结果

- **类型**：可能遗漏；关联D7的C5零值、M4不做条件、M7分支闭合。
- **质量标准**：L2-2、L2-4。不是已证实的Core冲突，也不是新增供给缺资料。
- **位置**：审查输入§3.2 Z3 L97、正常无权益L98；§3.3 L119–123；验收V10 L153。
- **正文主张**：Z3以“适用当前订单、有效且唯一的普通充赠活动与展示档”为条件；正常无权益禁止伪造“充0赠0”，但没有明确真实档位Y=0是否仍构成可推荐的充赠权益。
- **独立依据**：
  - `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md` L277–288：购物卡充值活动查询可能抹掉所有档位赠品、赠金置0；风控未知/异常又可能保留原始赠金。有活动、金额齐全不等于资格语义明确。
  - `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/shop-display.md` L418–432：明确不通过时赠品清空、赠金额置0。这是真实返回，不是伪造默认值。
  - `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md` L203–214、L222：已有部分选档规则过滤无赠金档位。仅用于识别边界，不要求本期采用这些算法或门槛。
  - `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/thinking-factors.md` C5：赠金为0时应明确展示还是不推荐。
  - 原需求 `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/2026-10-30/main/source.md` L355–359：普通分支承诺“充X赠Y，先充再买更优惠”。
- **文档反例**：专属级均明确未中，普通活动有效且唯一，同档X=50、Y=0，入口及其他信息齐全。Z3显式条件可以进入成功；“不造充0赠0”不能排除真实“充50赠0”。不宜让研发从“有效”一词自行补金额语义。
- **建议**：只在Z3唯一规则位置补清零赠金是否属于无有效充赠权益，并给对应验收结果。若尚未定口径，关联已有Q5，由卡中台产品及活动供给方确认。明确无资格/无赠金与资格未知/失败分开；后者沿C4，不能仅因仍有正数金额就作成功。
- **不得扩大**：不新增风控机制、充值交易、页面或他团队内部功能；不造1元赠金门槛；不把店铺多卡选优规则当本期既定规则。
- **降级**：L2提醒。Q5已有owner/影响/待核，稿件未宣称上线可行；不再复制Q5缺样例，不新增L1阻塞。

### F2 — 提醒/聚焦契约缺口：交易职责排除在§1和§5重复

- **类型**：语义重复，不是文风评价、功能遗漏或链路断裂。
- **两处原文**：
  1. §1 L39：“本期不做充值履约、资产扣减、退款、库存预占或抽奖发奖交易”。
  2. §5 L165：“权益推荐是只读，不因露出执行充值、扣减、预占、抽奖或发奖”。
- **唯一保留处**：交易职责排除保留在**§1背景与本期改动**；这是范围事实，不必在§5再写成一条非功能要求。
- **须保留差异**：L165后半句“点击后的资产与权益变化遵循实际承接校验，不把一次推荐当锁定承诺”属于时效风险，已有唯一正文**§3.3 L133**。不得随去重丢失；§5若需导航，准确引用该行。
- **依据**：`/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/prd-writing-contract.md` L9–14、L53–56；`/Users/cuizhaoming1/.claude/skills/card-prd-reviewer/SKILL.md` L17–23。
- **建议**：去掉§5范围复述或改精确引用，保留§1排除、§3.3推荐时/行动时区别，以及其他两条确有独立内容的非功能要求。不为固定模板补同义正文。
- **降级**：不阻塞L1。修订后只复核受影响事实无丢失。

## 4. D1–D6独立核验

### D1：逐业务主张核验

先取正文主张，再查原需求/KB；不以Writer来源标签代替核验。

| 主张 | 独立对照 | 判定 |
|---|---|---|
| C1入口/范围 | 原文当前订单商品可用且“如命中超市卡”；骨架只细化全局已选超市卡 | 达标 |
| C2余额/来源 | 宪法#7、LR-004、Core my-cards§4.4、shop-display§9支持本金＋全部赠金，分源，独立本金字段 | 达标；不以可退金额/面额代本金 |
| C3选取 | 原文有余额P0–P4、无余额P0–P3；首个有效命中，一订单一种权益 | 达标；没有按赠金金额重排 |
| C4空/错误 | LR-001：异常返回错误不当空/0；更高级必要信息未知不能给低级成功 | 达标 |
| C5多值/活动 | LR-003活动状态归供给；LR-011要求并列/全空语义。正文权威唯一供给，未裁定错误，Q2–Q5待核 | 达标，已有降级保留 |
| B0临期 | 原文48H、≥1、临期文案、去使用齐全；时刻/边界/合计为D1/D2 | 达标，未称已实现 |
| B1限时 | 任务、充X赠Y限时加磅、去充值、限量齐全；同任务同档真实可享，Q2 | 达标，待核 |
| B2新到账 | 原文72H、本金或赠金、≥1、未用、去使用保留；实际收入/整笔未用明确代拍D1–D3，非余额/激活/面额证明 | 达标，待核 |
| B3存钱罐 | 高价值OR历史峰值≥1000、3%、去充值保留；当前持仓不替峰值，标签不替资格 | 达标，Q3待核 |
| B4余额 | 完整有效本赠X、去使用；不新增1元余额门槛 | 达标 |
| Z0限时 | 共用T但无余额最高优先级；与B1优先级不同 | 达标，Q2待核 |
| Z1存钱罐 | 共用S但无余额第二优先级；OR和真实3%未丢 | 达标，Q3待核 |
| Z2抽奖 | L1AND历史未充、至高50、去抽奖；非通用新人，非保证中奖，非发奖功能 | 达标，Q4待核 |
| Z3普通 | 原文文案、同活动同档X/Y、唯一档；按钮D4/最低档D5明确未确认 | L1达标；F1留L2 |
| 订单/卡/权益对应 | 各输出与同一订单、同一选中权益关联，不能按余额猜动作 | 达标 |
| 金额/有效条件 | 资产X按对应分支汇总；T/Z3取同档X/Y；S真实3%、Z2上限依据，不自算赠金 | 达标 |
| 金额格式 | 合计后格式化，D6到分/去末尾0；1.235粒度×方向未定，不自决取整 | 达标，代拍保留 |
| 动作/准确入口 | 去使用/充值/抽奖与权益一致；原文统一链接不能证明全部动作承接，Q2–Q7 | 达标，待核 |
| 背景/标红/限量 | 绿色原文值、最多一处标红保留；不自定标哪个数；T限量同任务，两个分群共用 | 达标，待核 |
| 既有完整资产 | 宪法#1/#7、LR-002；一条权益不裁既有余额/分类明细，不新增卡包页 | 达标 |
| 成功/正常空/错误 | 资产、必要资格、下发信息三环节；当前订单错误，其他完整订单正常 | 达标 |
| V1–V4 | 入口、本赠合计、0与查询失败、九次单命中及两组重叠预期正确 | 达标，非实测 |
| V5–V6 | 窗口两端、0.60+0.40、0.99、部分用反例与D1–D3一致 | 达标，待确认后执行 |
| V7–V10 | T两群、S两OR路径、Z2 AND/未知、普通同档/并列/全空正确；缺零赠用例关联F1 | L1达标 |
| V11–V14 | 专属可达、分以下金额、错动作/标红/同档、一单失败粒度有可观察结果 | 达标，不证生产能力 |
| §5三条非功能 | 批量完整、容量待核、只读职责无伪造数值；范围重复F2 | 规则达标 |

### D2：追问与未确认代拍逐项

| 项 | KB是否能直接确认本期口径 | 结果 |
|---|---|---|
| D1统一时刻/两端 | 原文给窗口，未确认包含关系；红包到期事实不替用户定窗口 | 保留，不冗余 |
| D2窗口合计 | 未确认单笔还是合计≥1 | 保留，不冗余 |
| D3整笔未用 | 流水/余额基础不等于本期整笔未用及收入关联口径 | 保留，不冗余 |
| D4普通按钮 | 原文该分支空白；其他分支不等于本处已确认 | 保留，不冗余 |
| D5最低档/唯一结果 | 其他场景多套算法/并列规则不能定本点位；宪法#4多卡比例并列非源内任务/档位并列 | 保留，不冗余 |
| D6展示/分以下 | 分精度资产、其他档位取整不自动定本期全部权益格式 | 保留，不冗余 |
| 原文需求待用户审阅 | 材料存在不等于用户已确认，不是重问KB现状 | 不判冗余 |
| Q1–Q8 | 是供给/当前版本/承载/容量，不是重问已知资产系统归属 | 降级恰当，不重报 |

余额合计、资产分源、活动状态归属、异常不当0已直接应用；Q7他团队承载和通栏未要求卡中台PM代答。

### D3：可行性与架构

| 依赖/能力 | KB可证范围 | 本期处理 |
|---|---|---|
| 礼品卡/红包 | global依赖、my-cards余额/流水基础 | Q1完整窗口/未用证明尚未证实，不把基础能力等于生产满足 |
| 激励 | 普通活动/档位查询及协作基础 | 不证明专属任务、存钱罐、抽奖本场景真实唯一结果；Q2–Q5 |
| 营销标签 | 有通用新人标签能力，卡中台自查 | 不证明高价值/L1/历史未充全部供给；不替本期条件 |
| 历史峰值 | 所读Core未证一本期峰值入口 | Q3明确角色、缺值影响，不自称接入、不设计财富内部能力 |
| 订单/挽单/全局版本 | Core其他场景不能证明当前订单版本 | Q6/Q7保留版本/专属可达/承载，不用其他触点代证 |
| 开关/异常/容量 | 有既有开关和部分失败包装成功事实 | Q1/Q8核影响；不新造开关/重试/旧逻辑兜底 |
| 扩展方式 | Core场景策略扩展，宪法#2/#5/#6 | 未另起架构/通道，未保留旧逻辑作异常成功，不写源码实现方案 |
| 交易/退款 | XM-7推荐只读不预占；XM-9退款不经卡中台 | 只写时效风险，不扩充值、扣减、抽奖发奖或退款功能 |

结论为**有条件可行草稿，不是生产就绪**。已有待核项有owner/影响，按质量标准允许保留，不复制新finding。

### D4：主链、矩阵与重复

本期为分叉汇合，不是功能一串行输出给功能二。

```text
当前订单/用户/商品＋全局选中超市卡
 → C1准入 → C2完整有效余额
   >0：B0→B1→B2→B3→B4（仅明确未中才继续）
   =0：Z0→Z1→Z2→Z3→正常无权益
   未知/不完整：错误
 → 唯一权益＋同分支必要信息 → §3.3成功/正常空/当前订单错误
```

- 三功能与骨架一致，九矩阵单元都有唯一分支；余额未知不进无余额组。
- T的B1/Z0、S的B3/Z1为共用规则＋分群/级别差异，不要求再复制整段。
- C3正常接替与C4必要失败分开，下发未将失败洗成低级成功。
- 原文外层多店铺/多品类选卡未接管；Q6专属可达不能由“假设已选”证明生产满足。
- 外部供给已列依赖，不算本方链路断裂。未发现数字/顺序/否定/动作矛盾。
- 人工复核总览、规则、验收、资损、依赖；验收加样例/失败条件，资损加基准，不因相似整体删除。确认重复仅F2；F1是未定边界，非两段冲突。

### D5：整文件对照及产品/实现过滤

Core两域全文＋Product两域全部文件已实际读完。线程池、类路由、触发方式、结果码标识、底层分页条数只用于识别完整性/容量风险，不要求写进PRD。

| KB内容 | 本期相关产品事实 | 对照 |
|---|---|---|
| my-cards定位/三源汇总 | 超市卡本金/赠金，不混全卡/PZJ汇总 | C2限定完整本赠；其他资产不扩 |
| my-cards§4.4/10.2 | 独立本金、赠金聚合、关联明细 | C2/B4/§3.3完整资产保留 |
| my-cards§4.5/10.4 | 实际流水时间/金额仅为基础，不独证整笔未用 | B2口径明确代拍，Q1核关联/未用证明 |
| my-cards§4.3/4.7/5.7/9.1 | 整体成功可能缺源/降级 | C4、§3.3、V14、Q1/Q8覆盖 |
| my-cards列表/常见坑 | 分页列表不等于全量资产/批量校验 | Q1要求完整证据，没以第一页证明完整 |
| Product赠金逐笔有效期 | 窗口判断需逐笔到期，既有明细不裁 | B0/Q1与§3.3覆盖；不另造订单赠金明细页 |
| my-cards转充/协议/旧卡转移 | 非本期只读推荐 | 不适用，不要求状态机/补偿 |
| recommendation卡种/场景/职责 | 共用策略不等于同场景支持，E卡与购物卡资格不同 | 只超市卡，Q6防其他触点代证 |
| recommendation新人标/历史坑 | 通用新人不证明L1且未充，部分策略无新人逻辑 | Z2两条件＋资格，Q4/Q6待核 |
| recommendation计算/选取版本 | 多套档位算法不等于本期最低展示档 | D5/C5待核，不任取无序首条 |
| recommendation风控抹赠金 | 活动存在但赠金0、未知可能保留正数 | 原有真实资格原则已写；Z3零赠终态F1 |
| Product策略关系/触点 | 新旧、分群、多策略互斥须明确 | §2/C3/九矩阵，T/S共用有差异 |
| 宪法/已学/跨模块 | 完整返回、余额分源、错误不当0、活动归属、多值、只读、退款边界 | 适用项已覆盖；LR-009/010/011是审查动作，不要求正文复述方法论 |

#### Product必确认维度逐项

| 维度 | 本期处理 |
|---|---|
| MD1端 | 订单引导条信息供给，Q7承载/入口待核；不宣称各端验证，不新造卡包端规则 |
| MD2卡/资产 | 超市卡有效本金＋全部赠金C2 |
| MD3层级 | 推荐/下发，查询为基础，不改卡包层级 |
| MD4转充 | 不适用，非本期交易 |
| MD5分类 | 不适用，不改卡列表 |
| MD6赠金展示 | B0/Q1需逐笔到期，既有完整明细不裁 |
| MD7耗时 | Q8/§5，不造数值 |
| MD8排序 | 不改卡列表；一订单一条，无第二排序 |
| MD9聚合卡 | 不适用，不新建聚合卡 |
| MD10历史时限 | 不适用，不改历史卡列表 |
| RD1卡种 | 仅超市卡，其他不改 |
| RD2分群 | 完整余额有/无；S人群OR，Z2 L1 AND未充，不套通用新老 |
| RD3触点 | 当前订单引导条，非结算/商详/购物车 |
| RD4策略 | 原文两组级联，非本地贴边/算法充值金额 |
| RD5新旧 | 替代单纯引导，当前版本Q6/历史通栏Q7待核 |
| RD6即买即用阶段 | 不适用，本期明确不改两步 |
| RD7选取 | C3/C5比较/方向/并列/全空/未知 |
| RD8互斥 | 余额群、组内、旧引导，九实例逐行检查 |
| RD9中间精度 | 汇总不逐笔取整，3%/档位成品供给不自算 |
| RD10显示精度 | D6，分以下粒度×方向未定 |
| RD11新输入 | 人群/峰值/L1/历史/任务/资格用途、来源、缺值及角色明确 |

### D6：语言合规

业务正文人工全文扫描，未发现Java类名、接口、HTTP状态码、表名、代码字段或协议/中间件/配置中心名称。C/B/Z/T/S/Q是文档导航，不是接口标识；OPEN、来源代号和路径是过程记录；00BB80为原文颜色事实。不把这些判技术泄漏，不要求写源码机制。

## 5. D7类型、模式和逐实例结果

状态采用“达标/不足/不适用”，不因缺小标题判遗漏。

### 5.1类型与颗粒度

| 功能 | 独立判型 | 颗粒度 |
|---|---|---|
| 一有余额 | 决策类选取型，五级择一；本场景策略细化，非资产写 | A骨架覆盖，D1–D3/Q1–Q3待核；不代表生产可直接实现 |
| 二无余额 | 决策类选取型，四级择一；非充值/发奖交易 | B，Z3零赠边界不足F1，其余核心/待核身份齐全 |
| 三下发 | 展示聚合，消费唯一结果不二次选；信息扩展非页面迁移 | A来源/单条/空/部分失败覆盖，Q7仍待核 |

A/B为类型化正文颗粒度，不是就绪评级。不因按钮叫充值/抽奖强套写操作状态机、扣减或业务去重字段。

### 5.2模式逐项

| 模式 | 功能一 | 功能二 | 功能三 | 落点/不适用理由 |
|---|---|---|---|---|
| M1场景分治 | 达标 | 达标 | 达标 | 单订单入口分有/无余额与独立下发目标，不为≥2入口造新触点 |
| M2多次调用 | 不适用 | 不适用 | 不适用 | 非即买即用多次调用/协同写；§2内部处理顺序已有 |
| M3生命周期 | 不适用 | 不适用 | 不适用 | 只读不改卡/订单/充值实体状态，交易不改明确 |
| M4不做 | 达标 | 不足F1 | 达标 | C1/C2/C4、各级前置及完整一致下发；Z3零赠不足 |
| M4a例外 | 达标 | 达标 | 达标 | L70余额不定动作、普通空不排专属，仍守入口/Q6 |
| M5数值 | 达标，代拍 | 不适用本地计算 | 达标，D6待核 | 一汇总/门槛/举例；二成品资格金额不自算3%；三格式/分以下明确 |
| M6选取/多值 | 达标，供给待核 | 达标，D5/供给待核 | 不二次选，已查源唯一 | 优先级/方向/重叠/全未中；源内唯一、并列/全空/未裁定C5 |
| M7分支 | 达标 | 不足F1 | 达标 | >0/=0/未知、逐级、两端、结果状态；Z3零赠未闭合 |
| M8新旧 | 达标，版本待核 | 达标，版本待核 | 达标，通栏待核 | §2历史/本期替代，Q6/Q7不默认部署/迁移/共存，不复制九表 |
| M9职责 | 达标 | 达标 | 达标 | §3卡中台推荐/汇总/组装；§6分源/角色 |
| M10来源 | 达标 | 达标 | 达标 | 一汇总，二成品供给，三逐输出来源/加工/缺值 |
| M11依赖 | 达标 | 达标 | 达标 | Q1–Q8强依赖/影响，L184先就绪后决定生效 |
| M12不变 | 达标 | 达标 | 达标 | 不改其他卡/触点，既有资产完整/订单分页不改 |
| M13不做 | 达标 | 达标 | 达标 | §1交易/他团队内部排除，另拆保删除线，不造否决方案 |
| M14待确认 | 达标 | 达标 | 达标 | 就地代拍/供给标注及§6/7 owner/假设/影响，无伪造回答 |
| M15实验 | 不适用 | 不适用 | 不适用 | 原文无本期实验要求，不造流量/分组 |
| M16精确复用 | 达标 | 达标 | 达标 | B1/Z0定位T，B3/Z1定位S，B4定位C2，三定位各分支及差异 |
| M17失败 | 达标 | 达标 | 达标 | 资产、资格来源、下发分环节，正常未中/异常不同，当前订单影响 |
| M-IMPACT影响 | 达标 | 达标 | 达标 | 未证前提触发；共用表逐列覆盖/唯一资格/可达/呈现/时效有限资源/批量，实例映射如下 |

### 5.3九策略每实例检查

每行检查M4、M6、M8/MS互斥、M17、金额/有效性/来源与业务影响，不把某因子出现一次当覆盖九行。

| 实例 | 正常不做/边界 | 选取/多值/互斥 | 必要失败/准确下发/影响 | 结果 |
|---|---|---|---|---|
| B0有余额P0 | 有完整余额；仍有效赠金(now,now+48h]合计≥1，恰now/窗外/<1未中；D1/D2 | 多笔合计非任取；重叠取B0，不与B1–B4叠 | 到期/明细不全C4；X窗口剩余合计＋去使用；缺覆盖漏临期，Q1 | 达标，待核 |
| B1有余额P1 | B0明确未中，T真实可享、同任务档/时限/限量 | T多任务/档并列权威唯一，B0优先、B2–B4后，不叠 | Q2资格/金额/说明/入口不全错误；任务命中不替可享，时效可能权益落空 | 达标，待核 |
| B2有余额P2 | B0/B1未中，收入[now−72h,now]整笔未用合计≥1，部分用不计，D1–D3 | 本赠各自收入一次计入非任取；高优先级互斥，B3/B4后 | Q1关联/未用证明未知C4；非余额/面额X；重复或漏算会夸大/漏报到账 | 达标，待核 |
| B3有余额P3 | B0–B2未中；高价值OR峰值≥1000且真实3% | S两OR同时仍一权益不叠两个3%；源内未裁定错误，B4后 | 高价值/峰值/资格分源，当前持仓不替；去充值不自算赠金，无资格承诺会误导，Q3 | 达标，待核 |
| B4有余额P4 | B0–B3未中，C2>0无1元新门槛 | 末级唯一，资产合计非首张，非与充值/抽奖并列 | 本赠缺源错误；X完整余额、去使用；漏营销赠金少报，Q1/Q7 | 达标，待核 |
| Z0无余额P0 | 完整0且T有效，明确无资格本级未中 | 独立第二T实例为最高非B1第二；并列/全空/未裁定同样逐查 | 任务/资格/金额/限量/入口不全错误；普通空不得早截专属，Q2/Q6/Q7 | 达标，待核 |
| Z1无余额P1 | Z0未中，同S OR＋真实3% | 独立第二S实例为第二，非B3第四；两OR不叠，其他级互斥 | 缺必需资格不默认普通/无资格；冷启动缺值不套默认档，Q3 | 达标，待核 |
| Z2无余额P2 | Z0/Z1未中，L1AND未充AND可享/上限；非L1/已充未中，历史未知非未充 | 组内互斥，多资格/活动C5权威唯一，非普通充值入口 | 人群/历史与资格/上限分源，缺值错误；至高50非保证50，不发奖，Q4/Q7 | 达标，待核 |
| Z3无余额P3 | Z0–Z2未中，唯一适用有效普通活动/档；全空正常空；Y0未定 | 最低档方向D5，非赠金最大；多活动/同档并列非任取，未裁定错误 | 同活动同档X/Y、按钮D4/格式D6/入口；缺值错误；活动有而零赠可能优惠承诺F1，不重复Q5缺资料 | 不足F1 |

共同C1/C2逐行适用，未知/失败与明确不满足不等价。S的OR已由一路明确成立时，另一路不是裁决该OR的必需信息；C4只拦必需未知，不新增“全部数据必须成功”。

### 5.4下发九实例

| 实例 | 金额/有效条件来源 | 独立动作/特有信息/错误检查 | 结果 |
|---|---|---|---|
| B0 | 窗口有效赠金剩余合计 | 去使用，同资产条件/入口，缺必需信息错误 | 达标，Q1/Q7 |
| B1 | 同限时任务档X/Y/时限 | 去充值＋同任务限量，不能混普通活动 | 达标，Q2/Q7 |
| B2 | 符合条件实际本赠收入合计 | 去使用，不能换余额/部分用剩余 | 达标，Q1/Q7 |
| B3 | 真实3%资格 | 去充值，存钱罐入口，不按余额改动作 | 达标，Q3/Q7 |
| B4 | C2完整有效余额 | 去使用，不漏营销赠金 | 达标，Q1/Q7 |
| Z0 | 同T任务档X/Y/时限 | 去充值＋限量，不能因B1有说明就漏本实例 | 达标，Q2/Q7 |
| Z1 | 同S真实3% | 去充值，不能按无余额改普通充赠 | 达标，Q3/Q7 |
| Z2 | 可享抽奖及至高50依据 | 去抽奖，上限非保证，普通入口不默认承接 | 达标，Q4/Q7 |
| Z3 | 唯一普通同档X/Y | D4按钮、D5档、D6格式待核；F1在Z3修，不在下发另造筛选 | 下发达标，F1上游保留 |

九行都核同订单关联、绿色、最多一处标红和完整信息一致性；缺值/不一致使用同一§3.3矩阵，不要求九套颜色/页面/错误正文。

### 5.5 thinking-factors逐项

| 因子 | 实例/判定 |
|---|---|
| C1取整 | 达标：B0/B2/B4汇总后格式化，T/Z3成品用D6；分以下方向×粒度未定不自决 |
| C2顺序 | 达标：按条件取记录→合计→门槛，B4完整本赠合计，S不自算3% |
| C3中间精度 | 达标：不逐笔凑整数，无本期多步比例运算 |
| C4显示/计算 | 达标：实际金额与格式分开，D6未当确认 |
| C5零 | C2/B0/B2/B4达标；Z3不足F1；专属不造默认0权益 |
| C6最小 | 达标：B0/B2原≥1，B4>0，不加专属/普通统一1元门槛 |
| C7举例 | 达标：V2/V5/V6/V8/V10/V12合计/时间/1000/档/格式，非实测 |
| S1字段 | 达标：九行比组内级别，Z3最低档另D5 |
| S2方向 | 达标：两组P0起，Z3最低有效档待核 |
| S3并列 | 达标：跨级高优先；T/S/Z2/Z3源内权威唯一，未裁定错误；资产记录合计非任取 |
| S4无匹配 | 达标：明确未中才后移，Z全空正常空，B4终级，未知错误 |
| S5变体 | 达标：业务优先级级联，非异常静默降级 |
| P1范围 | 不适用配置编辑；原文阈值/代拍边界就地检查，不造配置范围 |
| P2精度 | 不适用配置精度；金额按C1/C4 |
| P3边界配置 | 不适用配置；1元/1000/48/72边界已核 |
| P4条目数 | 不设计活动配置；唯一供给/Q8批量待核 |
| P5生效 | 达标：L133推荐时/行动时变化，不写对方配置方案 |
| P6可编辑 | 不适用，他团队配置内部职责 |
| P7路由 | 达标：C1/C2/C3及L184就绪顺序，不造机制 |
| G1定义 | 达标：完整余额>0/=0，S OR，Z2 L1 AND未充，非通用新人 |
| G2判定方 | 达标：资产/S三源/Z2两类供给，不默认群 |
| G3退出身份 | 已降级Q4历史/更新语义；不重报，不制定退款/标签回滚 |
| G4互斥 | 达标：余额群互斥，S OR可同时但一权益，S/Z2重叠按级 |
| G5变化 | 达标：推荐当时结果不锁，Q4更新/未知待核 |
| T1起算 | 达标：B0统一时刻，B2实际收入，D1；非激活/更新时间 |
| T2到期 | 达标：恰now排、48h含，Q1实际到期，不定自然日0/24点 |
| T3到期行为 | 达标：失效资产不当有效余额；不改回收/卡包过期展示 |
| T4换算 | 不适用，本期不算剩余Y天，时限同任务供给 |
| T5提醒 | 达标：B0原48h订单引导，不扩push/短信 |
| MS1互斥 | 达标：每九行、余额群、旧引导、S OR各实例已核 |
| MS2优先 | 达标：B5级/Z4级及T/S第二分群不同级 |
| MS3切换 | 达标：完整余额选组、明确未中后移，不新增持久状态 |
| MS4新旧 | 达标：§2替代、Q6版本/Q7通栏待核，不造AB |
| MS5碰撞 | 达标：T/S/Z2/Z3唯一供给、未裁定/冲突错误，非首条 |
| MS6类型×操作 | 不适用，非新卡种/写操作，不扩查勾用回滚 |
| TR1加工 | 达标：资产合计、权益成品、三仅格式/组装 |
| TR2来源 | 达标：资产/任务/人群/历史/资格/上限/入口角色明确 |
| TR3缺值 | 达标：九行必需信息，全空/无资格/未知分开 |
| TR4输出 | 达标：业务权益/金额/条件/文案/动作/入口/背景/标红/限量，无协议字段 |
| TR5兼容 | 达标：不裁既有资产，Q6/Q7待核；不设计新接口迁移期 |
| TR6完整度 | 达标：C1前置、完整余额、逐级必要信息；不套结算支付/费项输入 |
| TR7差异 | 达标：5.4九行逐检查动作/金额/限量/上限 |
| E1返回 | 达标：成功/正常空/资产资格下发错误 |
| E2静默 | 达标：异常不当0/无活动/无资格，不给低级/旧成功 |
| E3回滚 | 不适用，三功能无写/预占副作用；退款过CN5 |
| E4影响 | 达标：当前订单不露，其他完整正常，不代设计页面 |
| E5重试 | 不适用本期异步任务/消息/轮询；现有影响Q8，不造次数 |
| E6去重 | 不适用资产写硬门槛，不因只读重复要求资产去重字段 |
| E7开关 | 已降级Q8核既有对C4影响，不新增开关/旧逻辑兜底 |
| E8篡改越权 | 达标：当前用户资产、订单绑定、权威资格及同档金额/动作一致，不扩权限模型 |
| CROSS1跨调用 | 达标：推荐/行动非锁定；不改商详结算校验 |
| VT1卡种 | 达标：仅超市卡，其他不改，不要求全卡矩阵 |
| F1过滤 | 入口/金额/资格/完整性当前订单粒度达标；Z3零赠关联报告F1，不搬结算屏蔽 |
| DISP1排序 | 达标：一订单一条，无第二排序/配置 |
| DISP2分页 | 达标：权益无分页，订单列表分页不改 |
| DISP3空 | 达标：明确全未中正常空，失败非正常空 |
| DISP4部分失败 | 达标：必要判断/所选失败不半条成功，当前单错误其他正常 |
| DISP5性能 | 已降级Q8，不造缓存/串并行/数值 |
| DISP6分组 | 达标：本赠汇总及两群权益；不新建资产列表分组 |
| DISP7汇总/明细 | 达标：X来源及既有明细不裁，Q1核逐笔窗口，不造页 |
| DISP8聚合卡 | 不适用，不新实体 |
| DISP9历史卡 | 不适用，不改历史/删除 |
| DISP10多端 | 已降级Q7承载/入口；不称全端支持，不造全端页 |
| MG1迁移 | 不适用，非所有权迁移，本方仍推荐/合计/组装 |
| MG2特征 | 不适用算法接入；本期供给在M9/M10 |
| MG3探索臂 | 不适用，无算法实验，不造训练流量 |
| MG4切量候选 | 不适用，无本期切量 |
| MG5算法降级 | 不适用算法选档，也不以低级掩必要失败 |
| MG6配置先行 | 适用就绪顺序L184达标；不定他团队内部改活动步骤 |
| MG7对接 | 达标：Q1–Q8 OPEN、强依赖/owner/影响明确，无伪造承诺 |
| SM1–SM6 | 不适用：无本期状态流转/异步/重试，结果状态非充值实体状态机 |
| COMP1–COMP3 | 不适用：无协同写/部分资产提交，不补补偿链/时限/页面 |
| CN1–CN4/CN6 | 不适用：只读不扣/核销/写前对账，不套资金四元组 |
| CN5逆向 | 达标：含退款词已辨别XM-9不经本方；无正向写共享资源，不造逆向记录 |
| OW1–OW4 | 不适用：不转赠/领取/撤回/变更权属，不增双向准入/目标账户 |

### 5.6元特征逐项

以下E编号为checklist元特征，不与异常因子混用。

| 元特征 | 功能一 | 功能二 | 功能三 | 判据 |
|---|---|---|---|---|
| E1穷举 | 达标 | 不足F1 | 达标 | 相关用户/商品/金额/状态已查，Z3零赠不足 |
| E2痕迹 | 达标 | 达标 | 达标 | 另拆删除线/原因，不造否决 |
| E3闭合 | 达标 | 不足F1 | 达标 | 时间/金额/终点齐，Z3零赠未定 |
| E4自包含 | 达标 | 达标 | 达标 | 准确共用定位/差异，不以缺标题判漏 |
| E5对照 | 达标，版本待核 | 达标，版本待核 | 达标，通栏待核 | 不复述未确认生产全局规则 |
| E6举例 | 达标 | 达标 | 达标 | V1–V14正常/边界/失败，非生产实测 |
| E7来源 | 达标 | 达标 | 达标 | 提供/加工/合计/代拍区分，表头不算漏 |

### 5.7 PM系统性盲区逐项

| 项 | 结果 |
|---|---|
| B1并列 | 达标：跨级与T/S/Z2/Z3源内分别核，唯一供给待核 |
| B2去重 | 不适用：无资产写 |
| B3回滚 | 不适用：无协同写，退款排除 |
| B4重试 | 不适用：无本期异步，不追次数 |
| B5开关 | 已降级Q8核对C4影响，不重问 |
| B6退出身份 | 已降级Q4历史/更新，不默认未充，不制定回滚 |
| B7到期精确 | 达标：B0窗口与Q1实际到期分开，日期分组不等于48h窗口 |
| B8终态 | 不适用：无状态流转实体 |
| B9互斥 | 达标：余额群/九策略/旧替代/S OR均逐实例核 |
| B10配置 | 不适用配置编辑；阈值/代拍/待核已查，不造页面/参数 |

D7没有实例级严重缺失；功能二零赠边界不足已归F1。其余待核为已有降级，不把因子出现一次当全覆盖，也不把未知再计缺资料。

## 6. 实际验证、终止和收尾

- 首步Bash sleep90；各批Read并行sleep80等待。未换模型。
- 实际执行 `python3 -I /Users/cuizhaoming1/Documents/trae_projects/realprd/hooks/check_prd_focus.py /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/draft-review-input-v1.md --json`，返回`findings: []`、`semantic_review_required: true`。零字面候选不替人工，F2为语义发现。
- 实际枚举3.1/3.2/3.3三标题、B0/B1/B2/B3/B4/Z0/Z1/Z2/Z3九行，reasoning块0。
- 输入SHA-256：
  - draft-review-input：`cabcd37034cfb5988f3ddcc756562c9fabc6f875729afb2f6710acc11550feb0`
  - design-review-input：`0f71220cf8a3816ce3c9cbc2270a1071437bd25564a48b0f702f20af76559ca0`
  - source：`1819889f12cc35a1848b554026cb239d9250742e9ce4d7b9d66d6e2965ece74a`
- 未重跑主流程L0/来源/P2-4，不读Writer操作记录；状态承接已注明。
- D1–D7实际完成，无未完成审查维度。L1通过/L2保留F1/F2，建议下轮只定点修订并复核受影响规则。
- 不据本报告关闭D1–D6/Q1–Q8、用户审阅或上线闸；生产/入口/远程图/容量收益验证未执行。
- 仅写本编号报告隔离副本，不改正文、KB、技能、配置、原文、其他PRD，不提交发布。
- 已读neat-freak指引，按白名单只读对账：没有代码/配置/KB事实变更需同步；未调用该Skill，未执行全库整理或memory写入，不把代拍/待核当系统事实。共享目标Write被隔离拒绝，明确未完成原路径落盘，不绕过。

## 7. 实际读取清单

除注明定点者外均Read全文；不以主流程已读补数。

[读取清单]

### 审查输入和原始材料

- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/draft-review-input-v1.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/design-review-input-v1.md` — 允许骨架，不读设计原推理。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/2026-10-30/main/source.md` — 未访问所链远程正文/图片。

### 知识库/规则文件

- `/Users/cuizhaoming1/.claude/skills/card-prd-reviewer/SKILL.md`
- `/Users/cuizhaoming1/.claude/skills/neat-freak/SKILL.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/CLAUDE.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/prd-writing-contract.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/prd-quality-standard.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/thinking-model-checklist.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/thinking-model-grading.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/requirement-type-spines.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/thinking-factors.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/card-platform-constitution.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/learned-rules.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/cross-module-rules.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/business-rules.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/glossary.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/PM_AGENT.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards/recommendation-recharge-tiers.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-facts/my-cards.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-facts/recommendation.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/my-cards/README.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/my-cards/scope_boundary.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/my-cards/writing_rules.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/my-cards/review_checklist.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/my-cards/common_mistakes.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/my-cards/system_fact_links.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/README.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/writing_rules.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/review_checklist.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/common_mistakes.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/system_fact_links.md`

### Core/代码/索引事实文件

- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/my-cards.md` — 全文393行，D5整文件。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md` — 全文288行，D5整文件。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/global.md` — Read L6–69、L179–239；rg定位章节/依赖。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/shop-display.md` — Read L156–238、L418–447；rg定位事实，未全文。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/_index/cards.json` — Read L1–45，再只读Python查询两域卡/锚点/起止行；不将其他域摘要当已读域包。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/hooks/check_prd_focus.py` — 全文Read并实际执行。
- 产品实现源码：无实际读取；Core引用不冒充本轮源码核验。
- Memory：无工具读取/写入，不使用历史Writer推理。

### 结论依据对应

- 三功能九策略、顺序、动作齐全 ← 原始source及两个允许审查输入。
- 本赠完整合计/分源/不以可退金额代本金 ← constitution、learned-rules、my-cards Core、shop-display定点事实。
- 正常空/必要错误/当前订单影响 ← LR-001、my-cards部分成功事实、正文C4/§3.3。
- 唯一供给待核但降级恰当 ← LR-011、recommendation域包、正文C5/Q2–Q5，不证明生产已存在。
- 既有能力不等于订单生产可行 ← global依赖、recommendation场景/职责、my-cards查询边界、两域common_mistakes。
- F1零赠金可能遗漏 ← recommendation风控/选档事实、shop-display L418–432、thinking-factors C5、source普通文案、正文Z3。
- F2重复/唯一保留位置 ← 正文L39/L165/L133、writing-contract、Reviewer聚焦契约。
- D7按功能矩阵实例核验 ← checklist、grading、spines、thinking-factors、LR-009/010/011及本报告九实例矩阵。
- 只读/不预占/退款排除 ← cross-module XM-7/XM-9、两域scope_boundary及原文/允许骨架。
- L1/L2判定、待核不等于确认或上线 ← quality-standard、Reviewer分级及正文代拍/Q状态。

[/读取清单]
