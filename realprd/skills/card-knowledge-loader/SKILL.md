---
name: card-knowledge-loader
description: 查证卡中台业务知识、源码口径或主动追问，记录本轮依据。
---

# 卡中台知识查证
从 knowledge/index.md 定位模块，按需核 knowledge/core/ 的代码事实、knowledge/modules/ 和 knowledge/product-facts/ 的产品口径。核对 knowledge/_meta/source-registry.yaml 的来源级别与 freshness.yaml 的更新时间；资金与权限服从 knowledge/domain/card-platform-constitution.md。产品口述不能覆盖相反的已核代码现状。
优先用 `bash hooks/query-cards.sh <业务关键词>` 或 rg 找相关条目，再逐需求运行 `python3 hooks/prd_flow.py read <PRD-ID> R1 <真实文件> --start <行号> --end <行号>`，阅读命令实际返回的原文。它保存本次运行、需求原意、定位及摘录，同时生成 process/source-lookup-record.md。只做业务问答时，直接查库并给来源即可。
需要按场景或 H2 槽位读取时，用 `bash hooks/kb-v2.sh read --query "<业务关键词>" --scene prd-review`（库入口 `knowledge/KB_V2.md`）。该通道只返回命中槽位并自动追加 `_usage/usage.jsonl`；结果标 tentative 或 stale 时必须显式提示，不得当成人工已确认。旧 `query-cards.sh` 继续用于旧 ID、代码符号和原文行区间定位；两条通道命中后都按上句回读真实原文。
现状、历史先例与本期新增决定分别判断。查不到不等于能力不存在。提问时说清缺哪条口径、影响什么，留实际真人回答或明确未决。问答的命令和宿主消息定位见 docs/prd-flow.md。

历史终稿只说明当时的需求和方案。现行资金、授权与状态事实回到相应版本的知识或源码核实；冲突记录在该需求的过程材料。
每个编号实际查库。已知位置直接 read 对应业务规则。未知位置先运行 `python3 hooks/prd_flow.py search <PRD-ID> R1 需求原词 [同义词...]`，再 read 命中的适用规则。无命中也留存关键词、范围与结果。检查目标版本及适用范围。归档、培训和模板只能提供线索。已明确的新需求可引用原始决定，转述时在 search 加 --input-quote 登记本项决定或原文明确共用的说明。仍会改变金额、资格、状态、顺序、时限或验收的缺口，先说明建议及其影响，再实际发问并登记为阻塞项。
卡中台模块从 `knowledge/modules/global.md` 的现行模块表选择，对应产品域包在 `knowledge/product-prd-framework/03_domain_packs/<模块>/`。跨模块改动同时核对 `knowledge/domain/cross-module-rules.md` 中命中的规则。
已有引文足以判断该条规则及其适用范围时，转入下一条。只为尚未确定、会改变本期方案或验收的差异继续查证；现有材料无法裁定业务取舍时，向相应负责人提问。
阻塞问题沿用原需求编号和问题消息 ID。PM 回复尚未拍板时用 answer --pending，确实给出业务决定才用 answer --decided，保留原话供独立复核；未注明时仅登记已回复。

当清单或原话仍在问谁承担、谁能用、额度、状态或时限时，按该编号读取同时交代业务对象、触发条件和答案的原句。没有适用原句，带上已查到什么、建议及其影响，实际向对应负责人发问，按阻塞项登记。已有明确适用规则即可继续。
