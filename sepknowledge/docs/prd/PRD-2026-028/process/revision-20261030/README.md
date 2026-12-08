# PRD-2026-028 v1.2 修订记录

这是2026-10-30至2026-11-02的v1.2修订阶段记录。当前阅读稿已压缩为v1.3，见 [精简修订](../revision-20261102-short/README.md)，仍待评审。下列工作稿、依据与校验是v1.2快照；deliver链接指向当前稿。仅028，没有修改027、业务代码、知识库或Skill。

## 当前文件

- 阅读稿：../../deliver/final.md
- Word：../../deliver/通用下单异常后的提单结果确认.docx
- 本轮工作稿：candidate.md；修订依据与上游风险逐项对应：candidate.reasoning.md。
- 原v1.1备份：baseline-v1.1/，含原Markdown、Word及提取文本。
- Word修订留痕：028-v1.2-修订留痕.docx；干净阅读版：028-v1.2-阅读版.docx。
- 核验：word-text-validation.json、final-validation.json；预览图：word-preview/028-v1.2-阅读版.docx.png。
- 源码：source-index.json，记录本机release SHA、文件路径和快照哈希；没有fetch，不证明最新远端。

## 核心改动

1. 京东成单与支付、兑换完成及履约分开，撤销旧零现金“成单即兑换成功”的暗示。
2. 待确认只保护已尝试通下而结果不明；本地校验和明确未发出失败仍按原补偿，不误伤其他兑换。
3. 两系统查无单、查询失败或重试用尽不直接退资源；兑换中与待支付都查单。
4. 撤销无依据24小时人工等待，沿现有自动查单节奏，上限用尽仍未知即告警人工；本地支付到期不证明京东取消。
5. 补齐成单后本方处理失败的接续、多个入口互斥、迟到成功与取消冲突，以及人工证据与结果回记要求。

## 真实执行状态

- 原始输入、旧稿、extract/gap与design/adversary已消费；主流程重新核本机release并保存快照。
- 源码事实代理499、Writer429、Reviewer429均未完成，实际结果见execution-status.json。主流程分析、工作稿与自检不能冒充独立Writer/Reviewer或完整SEP通过。
- Word按docx工作流，用Document库逐处标修订；每10处及最终Schema/Redlining校验通过，接受修订后逐段/逐表格单元与Markdown匹配。版本/作者元数据已同步，ZIP及全部XML解析通过。
- pack脚本未做soffice验证；Microsoft Word两种路径方式导出PDF均失败。QuickLook预览已实际打开检查，只作预览，不报告Word全部分页已核。
- 外部成功消息契约、最终失败证据、吞吐与人工承接仍是上线前依赖；未联调、未业务实施、未部署。
- 本轮未重启原10次审核预算，未生成canonical final.docx，不报告原完整流程完成或产研评审通过。

本轮收尾仅同步028过程说明与真实状态，无需要新增的长期记忆。
