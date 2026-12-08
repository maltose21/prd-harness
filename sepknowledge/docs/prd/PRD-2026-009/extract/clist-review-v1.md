# Extract 清单审核报告 — Round 1

> 由 extract-reviewer skill（context:fork 独立上下文，read-only）产出，主流程代持久化。三阶段隔离：先独立查两仓代码落盘判定，再对照主流程依据。

## Verdict: 有严重需回修（1 项严重）

### 阶段1 独立判定表（看主流程依据前落盘，不得回改）

| 需求点 | 我判类型 | 我独立查后判的gap档 | 我判边界该怎么圈 | 代拍依据成不成立 | 有无越界/破边界 |
|--------|---------|-------------------|----------------|-------------------|---------------|
| R1 批量创建 | 写类/新增入口 | **要改底层** ✓（Param 全标量无 List；AddHandler 建单条；mapper save 单行 INSERT；无 supplement 批量 insert） | 每条展开=单条任务逐条过 checkParam+同 worker；规模上限须 PM 拍 | 成立（worker/校验/落库/uuId 可复用；bySpuIdAddStock 是即时批量非定时，只作参考） | 无 |
| R2 批次归组+批量撤销 | 写类/表结构 | **要改底层** ✓（表 15 列无 batch/group；buildInventoryJobModifyData 未落 uuId；需新增批次列+按批次批量软删） | 撤销仅对待执行(Processing)；软删 yn；已执行历史保留 | 成立。提醒：clist 称"单条 deleteJob"实无此方法，删除经 Edit→yn=UN_VALID | 无 |
| R3-a 状态+失败原因透出 | 读类/展示 | **⚠️ 比"配置/展示"更重**：selectCols 含 status,remark，但 ①Query PO 无 remark 字段(静默丢弃) ②**致命：shop 列表 buildActivityWareInventoryQuery 硬编码 status=Processing(2359)+supplement_time>now(2368)，已执行行结构性永不返回**。补字段不够 | 需放开查询硬过滤才能看执行结果 | **不成立**：clist"补两字段+列展示即可无需改worker"遗漏查询硬过滤，落地即失效 | 无 |
| R3-b 实际追加量 | 写类/表结构 | **要改底层** ✓（buildIsStock 仅内存 setStock；成功 dto 无 .stock()；update SET 无 stock） | 新增列+worker 回写+返回带出 | 成立 | 无 |
| 伊藤/青绿/架构 | 边界 | 正确排除 | worker doProcess 无 GIFT 分支转 DEV-2；addStock 路径无青绿禁令；全 jd-sep | 成立 | 无越界 |

### 阶段2 对照表

| 需求点 | 主流程判/我判 | 依据对照 | 主流程漏判? | 分歧? | 处置 |
|--------|-------------|---------|-----------|-------|------|
| R1 | 要改底层/要改底层 | 一致；对抗5项与我 grep 吻合 | 否 | 无 | 通过 |
| R2 | 要改底层/要改底层 | 一致 | 否 | 措辞小分歧(deleteJob) | 提醒 |
| **R3-a** | 配置/展示不走design直接draft/**基线不成立** | 主流程"补 Result 字段+列展示即可无需改worker/表"。我核：查询硬编码 status=Processing+supplement_time>now，已执行行永不返回；Query PO 无 remark | **是——漏判查询硬过滤这一决定性阻断** | **重大分歧** | **以我为准，严重回修** |
| R3-b | 要改底层/要改底层 | 一致 | 否 | 无 | 通过（联动：成功行同受 R3-a 硬过滤遮蔽） |
| F-放大坑 DEV-1 | 坑+3缓解/坑成立 | worker for 串行一致；"repeatCheck 分布式锁跨分钟拒绝重入"机制描述有误(key 含分钟戳跨分钟不同 key)，真因是精确分钟扫描无补扫，缓解(b)正好命中真因 | 否 | 机制措辞分歧 | 坑+≥1缓解达标，机制描述一般 |

### Findings

| ID | 维度 | 严重度 | 位置 | Finding | 来源 |
|----|-----|--------|------|---------|------|
| F1 | D1(Mismatch)/D2 | **严重** | R3-a + M6 + gap小结 | R3-a 判"配置/展示、补字段即可、不走 /design 直接 draft"，但 shop 列表查询 `buildActivityWareInventoryQuery` 硬编码 status=Processing(2359)+supplement_time>now(2368)，已执行(Success/Fail)行、过去时刻行结构性永不返回；即使补 Result 字段列表仍只显示"未来待执行"，R3 验收无法满足。Query PO 亦无 remark 字段(静默丢弃)。真正改动=放开该查询硬过滤(M6 未列)，且 R3-a 绕过 /design 直进 draft，此阻断无人兜底→落地即失效。**建议 R3-a 一并进 /design** | ShopHandlerUtilService.java:2359,2368,2303-2313; mapper:7,31-36; Query PO 无remark; Result:16-52 |
| F2 | D3反作弊 | 一般 | R1 | 批量提交幂等：单条用 uuId Redis 去重，批量一次多条时 uuId 粒度(整批一 uuId vs 每行)未在清单钉死。双提交致重复排任务(每条仍过 buildIsStock 只补可用，非资损，故一般) | AddHandler:102-116 |
| F3 | D1依据 | 一般 | DEV-1 | "repeatCheck 分布式锁跨分钟拒绝重入"机制不准(key 含分钟戳)，真因是精确分钟扫描无补扫；缓解(b)恰命中真因，不阻塞 | ServiceImpl:347-352; mapper:135-145 |
| F4 | D1措辞 | 提醒 | R2依据 | "单条 deleteJob 软删"无此方法(经 Edit→yn)；"getInventoryBySupplementDate 列表查询"定位错(实为 worker 扫描)。结论仍成立 | ShopHandlerUtilService:2326,2344 |

### Summary
- 需求点：清单 3 / 应有 3（无漏需求点，3 诉求全落）
- D1：Match 3(R1/R2/R3-b) / **Mismatch 1(R3-a 基线不成立)** / 漏现成能力 0
- D5 越界：0（伊藤/青绿/架构均正确排除）
- 回修项（严重）：**1**（F1：R3-a 须补"放开列表查询硬过滤"，建议一并进 /design）
