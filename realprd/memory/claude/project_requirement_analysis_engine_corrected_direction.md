---
name: requirement-analysis-engine-corrected-direction
description: "需求分析引擎经3轮agent-team验证后的修正方向——复用+前移+校准,而非新建四盏灯/两遍委员会架构"
metadata: 
  node_type: memory
  type: project
  originSessionId: e2d8da94-82da-48d4-8a66-3d1423da185e
---

# 需求分析引擎:修正后的方向(2026-06-25 三轮验证后)

初版 design doc(2026-06-25-requirement-analysis-engine-design.md)经红队 + 6探针对抗验证后,**导向不变(BRD输入期需求澄清前移),但实现方式被实证扭转**。

**导向(不变)**:重心前移到环0,把本来拖到产研评审才暴露的需求问题前移到业务输入即检测。最痛=缺失识别。排序键=破坏半径。终局=面向业务方的自助澄清助手。

**实现方式(修正)**:
1. **种子清单改用 SYNTHESIS 20份实证排名**,不用手挑案例:IDEM幂等(13/15缺,头号,"价值大于所有其他增量之和")> SM4失败非对称路由 > M-IMPACT早退 > CN5逆向辨别 > CN1定义视角不切写操作视角。我原来手挑的"越界依赖/数据源空想"落在 type-spines 自己警告的决策类过拟合盆地。

2. **不新建"四盏灯+两遍委员会"平行架构**。它们≈现有 prd-reviewer D2/D5/D7 + 现存校验 skill(scope-filter/prd-reviewer 为活跃;constitution-checker/contradiction-detector 等旧 linter 已并入 hooks 归档 agents/_deprecated/)。前移=让现有 spines/checklist/learned-rules/skill "在BRD上跑一遍",即"同一真相源的第三个调用者"(extract Step2.5 已是灯A胚胎)。真正全新、无家可归的只有两样:(a)失效模式价值排序元数据(破坏半径/原发现环节/目标前移到)(b)性能可得性探测(nonfunc/经海路QPS)。

3. **方案生成留在 /draft 不塞 /extract**。接缝:/extract=识别(合理性+缺失+需求盲评)、/draft=方案。零新命令、不塌三阶段边界。

4. **业务可答性天然三分流**(复用 question-router 4路 + 去黑话呈现层):意图/策略类→业务方(M-IMPACT影响/CN1先扣谁,业务方主场)、机制类→研发(IDEM键/SM4 saga,业务方只答结果切片)、已知/默认类→auto-resolve不问任何人(CN5走XM-9/IDEM默认算一次)。**铁律:业务方答完意图后,对应研发机制项保持OPEN,意图答案不得当作机制项的关闭凭证**(防假性关闭:业务方说"重复算一次"≠MQ重投双发奖被解决)。

5. **IDEM检测落地**:触发器锚业务动词(核销/发奖/转充/扣款)非"是否依赖MQ"(MQ环0常未知);环0只前移"检测+追问"不前移"🔴阻断"(阻断留draft/reviewer已知MQ依赖时);追问拆成[产品/业务]"重复触发业务期望返回什么"+[研发]"幂等键字段"非阻塞路由。

**防漂移硬约束(最大剩余风险)**:新文件 requirement-analysis-spines.md 每条失效模式的"探测规则"字段**只能写指针**(对照Core依赖表/对照非功能基线/查learned-rules),禁止内联复制检测逻辑,否则换个文件复刻双写漂移。现有两个金样本(F-越界依赖/F-数据源空想)的指针写法=格式铁律。

**必补缺口**:把 prd-reviewer D5 的"产品事实 vs 实现事实"前置过滤(L83-92)显式接到灯B能力diff,否则对原始BRD做diff会暴报假遗漏(Core实现细节当缺失)→逼出over-engineering(违反核心原则2/4)。

**验证方法(防作弊)**:answer key 已现成=thinking-prd-NN.md的❌矩阵;但 prd-01~27 全是训练集,C阶段验证必须用编号28+的held-out新样本、只喂背景/需求输入段藏正文、真值优先用PM口述的真实后置暴露记录、预登记二元过线条(命中该案头部盲区+新增空转追问≤Y,召回与精度成对考核防Goodhart)。

**仍欠的测试**:认款/转赠是同分布测试(它们本就是消费写/状态流转子域),不算真反过拟合。真测试要套到展示聚合/纯决策子域,确认IDEM/CN1/SM4在那里正确地不触发。

关联 [[requirement-analysis-pivot]] [[must-read-project-empirical-evidence-first]] [[card-platform-real-requirement-chain]]。
