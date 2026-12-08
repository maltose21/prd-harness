# Extract 清单审核报告 — PRD-2026-018 Round 1

> sep-extract-reviewer（context:fork 独立上下文）三阶段隔离审核。live 仓实时取证：fin-point-mall `216945b`、jd-sep `b04f3f2`。

## Verdict: 清单通过（0 严重；2 一般 + 4 提醒交 extract/研发追问，不阻塞进 draft）

核心判定（R1/R2 要改底层、两仓归属、gap 机制、LIM2 成对、ext 降本）**独立验证均 CONFIRMED**，非漏现成能力错判。

### 阶段1 独立判定表（看主流程依据前据结论骨架+自查落盘）

| 需求点 | 我判类型 | 独立查后判 gap 档 | 边界该怎么圈 | 代拍依据成不成立 | 越界? |
|--------|---------|-----------------|------------|----------------|-------|
| R1 活动级月/年限购 | 决策·配置型+消费写(LIM) | **要改底层**（两仓枚举仅4值无月/年；key builder else 分支 throw；深查 resetDay/anchorDay/billingCycle 两仓=空） | 月/年周期key串+重置锚点存储+TTL对齐+校验/扣减/回滚三触点+两仓扩值 | 成立：扣减(submit)+回滚(cancel)同一builder用order-create-time重建key→LIM2成对真实 | 无 |
| R2 活动商品级月/年限购 | 决策·配置型+消费写(LIM) | **要改底层**（ware枚举5值含4/5门店counter，无月/年） | 同R1+门店维度是否叠加月/年 | 部分成立：门店自决合理；ware实际扣减路径待确认(F2) | 无 |
| R3 长期活动容量/时序 | 消费写附带机制 | **要改底层附带[研发]**（TTL=showEndTime+1天→2049活动单key存活约23年） | 月/年key有效期缩到本周期末+对账监控 | 成立（但方向见F-GE-1-8修正） | 无 |
| 〇 架构定位 | 正交 | 两仓都改 | jd-sep Path A 与 fin-pm Saga 行为须一致 | 成立：jd-sep独立build key+DateUtil日串，非透传 | 无 |

### Findings（严重度排序）

| ID | 维度 | 严重度 | 位置 | Finding | 来源 |
|----|-----|--------|-----|---------|-----|
| F1 | D2 | 一般 | M5/自决/[研发] | 唯一新增配置项"重置点"的**值域/非法日期边界未覆盖**：每月31号(30天月/2月不存在)、每年2月29号(平年)、XX:XX:XX时刻值域，及非法兜底(落当月最后一天?顺延?)。配置型P10保存时校验+M7边界闭合缺口，错误重置日=错误周期边界=超兑/少资格相邻 | fin-pm DateUtil无自定义锚点方法；配置型spine P1/P10 |
| F2 | D1/D4 | 一般 | R2/GE-1-3 | R2以"同R1"概括扣减触点，但fin-pm submit saga `DeductUserLimitCountCacheActionImpl` 中**ware级计数扣减代码块被注释掉**(`// 商品`block)，当前仅活动级key在扣减。ware级限购实际扣减/回滚在哪条路径清单未点明，R2月/年若沿R1路径改可能漏ware实扣路径→ware超兑相邻。建议/design前独立确认ware-level扣减生效路径 | 独立读 DeductUserLimitCountCacheActionImpl.action `// 商品`注释块 |
| F3 | D1 | 提醒 | 对抗#3/GE-1-1 | "两仓枚举逐字节相同"不精确：fin-pm构造器4参(含codeStr)+i18n，jd-sep 3参无codeStr。VALUES语义一致但构造签名不同，新增月/年时两仓入参不同。对"要改底层"无影响，供/design精确 | 独立读两仓 ActivityLimitTypeEnum.java 构造器 |
| F4 | D2/LIM6 | 提醒 | R1/R2 acceptance | C端周期限购文案未细化：acceptance仅"提示已达上限"，月/年下更优为"本月/本年还可兑X个"。配置型豁免展示帧合理(过拟合守卫正确)，此点作/design可选DISP/LIM6提示，非阻塞 | factor-index LIM6/DISP |
| F5 | D0.5 | 提醒 | 取证基线 | fin-pm工作树检出在216945b(2026-06-16)，GE声称git show origin/release(2026-08-20)。核心枚举/key-gen稳定代码独立读取与GE逐项吻合，不影响结论；若origin/release 6月后前进，建议/design以最新origin/release复核运维清理接口等近期新增面 | kb-status全线TTL到期；repo HEAD commit |

### Summary
- 需求点数：清单3(R1/R2/R3)/我核应有3 — **差0，无漏需求点**
- D1判定档：Match 3(要改底层均独立CONFIRMED)/Mismatch 0/漏现成能力 0
- D2遗漏：漏需求点0/未落判定0/🔴因子缺0(P10重置点值域为部分缺→F1一般)
- D3反作弊未堵：**0**(自然月yyyyMM绕过最偷懒解法，对抗已主动点名堵死，强正信号)
- D4取舍未标：0(资损第一：超兑★★★★+LIM2成对约束置顶已守)
- D5越界/破边界：**0**(纯活动配置侧，无退现金/物流/积分发放/余额；伊藤自查合理)
- 阶段2分歧：主流程漏判0/判定档分歧0(仅F3表述微分歧)
- 阶段3上游闭环：上游诉求7/清单有落点7/漏需求点0
- Verdict: **清单通过**；回修项(严重)：**0项**

### 审核结论
高质量 extract 清单——Step4.5对抗做了深度codegraph、精准捕获"自然月yyyyMM神似而非"反作弊陷阱、独立核实LIM2成对与ext降本。Reviewer在live仓重新独立验证并CONFIRMED R1/R2"要改底层"(非过度设计、无漏现成能力)、两仓归属、gap机制。剩余2项一般(F1重置点值域边界、F2 R2 ware级扣减路径)为完整性追问，交/design消费，不阻塞进draft。

> ⚠️ 另注：第二轮取证 agent 补录 GE-1-7/8/9 到 gap-evidence-v1.md，其中 **GE-1-8 指出 v1 的 R3 方向说反**（月/年周期是减轻 key 膨胀而非加重，真实存量坑是"现有每天型+超长活动"）→ 已在 v2 修正。
