---
name: sep-vs-jdbean-domain-routing
description: "积分商城需求走 sepknowledge 不是 jdknowledge，别按\"fin-point-mall 仓在哪个知识库\"误判"
metadata:
  node_type: memory
  type: feedback
  originSessionId: fa19ff0f-38db-47cd-a4c5-96a6be981524
  modified: 2026-12-02T09:06:46.929Z
---

用户 2026-12-02 纠正：PLUS 积分兑换订单写经纬度这个需求，应属**积分商城（sepknowledge）**，不是京豆（jdknowledge）。

**Why:** 两个项目的知识库都索引了 fin-point-mall / jd-sep 这些仓（CODE_REPOS 重叠），所以单看"涉及哪个仓"判断不了归属。判据是**业务域**：兑换订单、地址、提单页、VTP 卡券发码这类是积分商城能力，走 sepknowledge；京豆余额、返豆、扣豆、账本才是 jdknowledge。

**How to apply:** 接需求先问"这是兑换/下单链路，还是京豆余额/返豆链路"。兑换类 → sepknowledge（入口 `common/skills/sep-extract-pipeline/SKILL.md`），返豆/扣豆类 → jdknowledge。拿不准先看 sepknowledge 的 `domains/finance/knowledge/system-overview.md` 里"本系统只是京豆账本的调用方"这句来定边界。
