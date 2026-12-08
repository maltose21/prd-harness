# 前端版本标注复核

2026-11-12 独立清单 Reviewer 发现初始 GE 汇总把 HEAD 与 origin/master 并写为同一 commit。主流程随后真实执行只读 Git 核实：

| ref | commit | commit 日期 |
|---|---|---|
| origin/master | f2d664472fb8922b2368eb71866ca54cda943134 | 2026-07-31T16:48:54+08:00 |
| HEAD（本地 master） | f2d93892033e00a359c2bce8c2b18ee04f1536a2 | 2026-06-30T18:34:18+08:00 |

仓库：`/Users/cuizhaoming1/jd-repos/jdreact-jsbundle-JDReactSEP`。本次读取的 `jsbundles/JDReactSEP/pages/Settlement/ErpSettlement.js` 在两 ref 之间 `git diff --stat` 无输出，即文件内容无差异；成功回跳、取本次业务订单号与收银分支判断不变。

`process/raw-code/manifest.json` 正确记录导出实际使用的 origin/master commit；GE 版本表已拆为两行，资料覆盖记录同步纠正。初始知识台账仍保留读取时的历史记录，本页说明后续纠正，不冒充初次读取已无问题。

这项纠正只影响来源标注，不改变本期字段、范围或 gap 档。前端 origin/release 仍不存在，两个旧源码 ref 都不等于已取得线上部署证据。
