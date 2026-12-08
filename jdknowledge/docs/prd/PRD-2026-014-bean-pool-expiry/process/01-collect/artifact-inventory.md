# 产物清点与版本认定

独立读取README、原始输入、草稿及终稿后认定：
首份完整PRD是 draft/v1.md；终稿是 deliver/final.md。
extract/v1.md属于输入提纯，不作PRD初稿。draft/v2.md是修订稿，不替换首稿基线。
原README、独立Reviewer均确认终稿已被AI压为两章24行，没有用户手改或接受证据。

| 文件 | 行数 | 字节 |
|---|---:|---:|
| README.md | 39 | 2585 |
| input/request.md | 20 | 1124 |
| input/interface-snapshot.md | 41 | 1881 |
| extract/context-pack.yaml | 70 | 3537 |
| extract/v1.md | 45 | 3304 |
| extract/v2.md | 44 | 2987 |
| draft/v1.md | 53 | 6168 |
| draft/v2.md | 50 | 6675 |
| deliver/final.md | 24 | 1348 |
| qa/content-validation.json | 104 | 3518 |
| qa/ground-check.md | 28 | 1826 |
| qa/neat-freak.md | 21 | 1585 |
| qa/prd-review.md | 117 | 11370 |
| qa/source-coverage-v1.txt | 11 | 584 |
| qa/source-coverage-v2.txt | 10 | 476 |
| qa/source-review.md | 35 | 2925 |

16份原产物共51893字节；本侧新增process/、旧eval/均不计入该规模。
文件哈希与mtime完整见 artifact-inventory.json；mtime只是落盘时点，不是模型活跃时长。

## 版本链闸

rework_trace.py已实际跑：5个阶段版本，extract与draft各发现1组对话轨迹缺口。
这是安全投影没有工具/改版日志所致，不能证明AI当时没有留痕。
独立Reviewer明确记录终稿曾删除重复验收章；最终验收仍保留在draft/v2.md。
草稿53→50、终稿24行要区分输入提纯、证据底稿与交付裁剪，不能把行数比当采纳率。
