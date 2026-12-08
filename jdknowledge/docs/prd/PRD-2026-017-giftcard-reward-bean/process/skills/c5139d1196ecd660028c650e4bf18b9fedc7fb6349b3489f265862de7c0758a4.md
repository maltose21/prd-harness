---
name: jdbean-extract-pipeline
description: 从原始需求抽清单，启动京豆本地 PRD 生成与恢复。
---

# 京豆需求清单
用户说“写 PRD / 从 BRD 出 PRD”即从此入口启动。先保存业务原话，运行 `python3 hooks/prd_flow.py start <PRD-ID> <原始材料文本路径>`。如原始材料是图、表或链接，保留原件与可读正文，标出未读范围。只要求抽取时在清单处返回；要求生成时继续到已审交付或明确待确认。
在 `docs/prd/<PRD-ID>/extract/v1.md` 中逐行写 `- R1：独立业务需求及必要边界`，编号跨版本稳定；记录原文出处、涉及方及确认人。已有清单从最新 vN 迭代。先与原始材料逐项对账，包括反向动作、金额和未决限制。
调用本项目 `jdbean-knowledge-loader` 逐项查项目知识库。依据不够时，说明待定事项与影响并实际发问。查找记录由工具在 extract 阶段落盘。运行 `python3 hooks/prd_flow.py ground <PRD-ID>`，随后使用 `jdbean-prd-writer`、独立审核入口和 `jdbean-deliver-pipeline`。流程只在正文阶段有审核循环。

保留原需求的范围、否定条件和例外，关联每个编号的原话。库中查到的新能力只可作为依据，新增业务目标须有用户授权。

start 会为原文中明确列出的需求显示 L 行号。清单逐项承接，同编号或沿用整项原话时自动关联。转述、拆分或合并时，可在对应需求末尾写 `〔来源 L3,L5〕`。原话、例外和条件仍须逐项核对。
