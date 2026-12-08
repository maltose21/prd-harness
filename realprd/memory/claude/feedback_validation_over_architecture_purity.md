---
name: validation-over-architecture-purity
description: RealPRD设计偏好——验证驱动、先能跑起来再纠结纯度;复用现有零件优先于新建架构;持续迭代优化
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e2d8da94-82da-48d4-8a66-3d1423da185e
---

# 验证驱动、先能跑、复用优先(RealPRD)

PM 在需求分析引擎设计中确立的工作方式偏好(2026-06-26 确认)。

**规则1:先能跑起来,别纠结实现纯度。**
当出现"指针vs内联""A架构vs B架构"这类纯度/洁癖之争时,若它属于"下一阶段(agent化)才会真正遇到"的问题,就不要在当前阶段(写方法论+手验)提前定死。选"先能跑起来,后续优化"。
**Why**:PM 路线是 C→B(先写方法论拿真实BRD手验,验明再agent化)。在真实BRD跑过之前纠结agent化形态,大概率白解——真实数据一跑,哪些有用/哪些重复自己暴露。PM 原话"先这么做,我们要持续优化"。
**How to apply**:遇到我(Claude)或验证agent之间吵出来的"洁癖型"分歧,先问"这是PM的需求,还是我们自己的洁癖?"——若是后者且属下阶段问题,默认"先能跑,标记待优化",不打断主线找PM拍板。

**规则2:复用现有零件 > 新建架构。**
为RealPRD加能力时,默认先盘点项目已有资产(agent/skill/spines/checklist/learned-rules/实证文件),能复用+改造的不新建。
**Why**:需求分析引擎初版设想"四盏灯+两遍委员会"全新架构,验证发现绝大部分是现有 reviewer 检测维度+5个现成agent的换名重打包。真正值得新建的极少(本例只有"价值排序"和"业务可答性分流"两件)。新建重复件违反PM两铁律之一"防过设计"。
**How to apply**:提新组件前,先列"这功能现有哪个资产已经在做/能改造来做"。只有确认无现成可复用,才新建。

**规则3:北极星压倒一切中间产物。**
RealPRD所有设计回扣一个北极星:把本来拖到产研评审(环5/6)才暴露的需求问题,前移到环0(业务输入即检测),压缩发现链路。任何中间产物(方法论文件/字段结构/验证框架)若不服务这个,就是过度设计。

关联 [[requirement-analysis-engine-corrected-direction]] [[must-read-project-empirical-evidence-first]] [[requirement-analysis-pivot]]。
