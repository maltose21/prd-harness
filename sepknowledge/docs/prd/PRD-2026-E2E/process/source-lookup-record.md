# 口径来源与查找记录 — 积分兑换幂等

## 第 0 部分 · 需求成立性四问（强制，先于一切）

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 成立性1 该能力是否已有现成接口 | domains/finance/knowledge/business-rules.md L11 | 查到 | 兑换幂等已有现成实现 R001 |
| 成立性2 调用方能否直接调而不经本方 | domains/finance/knowledge/business-rules.md L12 | 查到 | Saga 状态机在本方 fin-point-mall |
| 成立性3 「本方代码零引用」是否等于「必须新接」 | domains/finance/knowledge/business-rules.md L14 | 查到 | 责任链校验已有引用 |
| 成立性4 页面侧归谁 | BRD 原文 | 没查到 | 页面归属待确认 |

## 第 1 部分 · 查找记录（查了什么，查到没有）

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 兑换幂等语义 | domains/finance/knowledge/business-rules.md L11 | 查到 | 相同 requestId 不重复创建 |
| 兑换取消 Saga | domains/finance/knowledge/business-rules.md L13 | 查到 | 取消回滚权益/积分/限购/库存 |

## 第 2 部分 · 比对记录（有先例的，和先例差在哪）

| 本次方案 | 对标的先例 | 一致还是不同 | 不同的理由 |
|---|---|---|---|
| 兑换幂等增强 | 现有 R001 幂等规则 | 一致 | 沿用 |

## 第 3 部分 · 没查到的怎么处理

| 没查到的口径 | 本期怎么定 | 谁来确认 | 阻塞排期吗 |
|---|---|---|---|
| 成立性4 页面归属 | 待产品确认 | 产品 | 是 |
