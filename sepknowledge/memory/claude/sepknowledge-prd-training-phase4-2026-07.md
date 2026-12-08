---
name: sepknowledge-prd-training-phase4-2026-07
description: 2026-07 Phase4训练——18篇plus生活服务包PDF全读(人工亲读+删除线+读图)，新建E9/T6因子+增强STK3/M9/P10/D8，5条迭代矛盾链
metadata: 
  node_type: memory
  type: project
  originSessionId: ef7c7b9a-f4b3-4687-a986-5664aad85416
---

# Phase 4 PRD训练（2026-07-17）— plus生活服务包批次

接续 [[prd-training-handoff-2026-07]]，PM导出18篇PDF放桌面「训练 prd」文件夹继续训练。

## 关键做法（PM明确要求）
- **全部人工亲读，不外包转录**（PM选"最慢最准"）。18篇165页PDF + 121含图页全读。
- 图片处理：fitz(PyMuPDF)提取文本+渲染页面为PNG交多模态读；删除线用横线穿字检测(非PDF注解)。工具在 `.training/tools/`(probe/detect_strike/extract/render_pages.py)。
- 删除线=被否决想法，保留标注不删——PM强调看产品思维演化。
- 语料/产物：`.training/clean-prds-v2/`(带删除线md) + `.training/page-images/` + `.training/findings/phase4-*.md`(4份:log逐篇/synthesis矛盾链/calibration-decision对抗晋升/adversarial-and-wrapup)。

## 本批语料特征（vs上一轮33篇）
- 高度聚焦**单一S级项目**(PLUS生活服务包,给plus用户发积分兑家政/洗车/洗衣/寄件/问诊/读书/体检)的纵深迭代,补"同需求跨版本演化"样本。
- 删除线密集(98处)=决策过程可见。原型图丰富=prototype样板。

## 框架改动（6处,防过拟合克制:2新建+4增强）
- **新建 E9**(🔴)错误码→用户文案映射+配置化下放(4篇实证:物流逆向/家政/大促异业/品牌日流水)。贯穿thinking-factors+factor-index+checklist(B19b)+spines回扫。
- **新建 T6**(🟡)定时触发运营动作(库存追加,幂等只执行一次/过期不补),兑现上一轮"时间调度轴"观察项。周期化仍标前沿。
- 增强 STK3(名额型vs物理产能型归还分叉,产能型如洗车归还反超运载能力→可配不补)、M9(动态归位=复杂度坍缩)、P10(跨层校验:前端体验+后端强制兜底)、新增维度D8(监控预警非功能,标"观察可能删")。
- 测试8套件全过。

## 5条迭代矛盾链（本批独特价值）
1. plus身份识别:自己扛→归位通下(依赖就位后归位,复杂度坍缩)
2. 库存归还:归还非清零→物理产能型可不补(库存语义决定归还策略)
3. 校验位置:前端→后端强制兜底(接口暴露被绕过)
4. 逆向触发:统一处理→区分是否退权益(下游冲突逼出粒度)
5. 方案落地:通用能力→ducc硬配(deadline驱动,配置债累积→配置简化三期还债)

## 产品思维主线(反复出现=真信号)
效期精确守恒/校验顺序资格>库存>积分/能力归位坍缩/前置提体验+后端保安全/错误码文案配置化(最强4+次)/临时方案标生命周期/可变性按活动开始封板/异步终态独立状态文案。

## 两个观察项(标注待证,勿急晋升)
- T6周期化调度(每日/每月)——仅"未来支持"未落地。
- D8监控降级作为产品需求——偏非功能,可能删。

## 未尽
- 121图页已渲染存 `.training/page-images/`,原型模式已沉淀到 adversarial-and-wrapup.md 第三节,供 prototype-generate skill 未来引用。
- 部分E9/T6示例待更充实PRD回填真实好例。
