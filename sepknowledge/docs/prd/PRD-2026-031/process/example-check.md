# BRD URL 示例检查

2026-11-12 使用 Python 标准库 urllib.parse 对 BRD 的示例进行编码、解析和拼参验证：5 项通过、0 项失败。

| 检查 | 结果 |
|---|---|
| 整个回跳地址编码后，returnUrl 仍是结算链接中的一个独立参数 | 通过 |
| 解析 returnUrl 后，地址及 exchangeScore=3、linePrice=5900、categoryId=331702 原样恢复 | 通过 |
| businessGroup=7007、businessType=118502、activityId=1413805、skuId=100088689258、sourceCode=zszicon 未被回跳地址截断 | 通过 |
| 回跳时原地址与其已有参数没有重算或丢失 | 通过 |
| 新追加 exchangeTime、orderId、exchangeId 三项，示例共六个回跳参数 | 通过 |

这只是需求示例的编码与拼参检查，不是积分商城或 PLUS 的产品实现测试，也未确认 exchangeTime 的实际传参格式。示例中的 xxx/xxxx 沿用 BRD 占位值，不是生产数据。

BRD 引用检查：0 张图片、3 条 URL 示例。没有用无图的输入补造原型。
