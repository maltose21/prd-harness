# 标准：PRD 全文业务语言（无代码）

> Canonical 标准正文。适配层规则 `rules/no-code-in-prd.local.md` 指向本文件。
> 通用 PRD 方法论资产（common 层）。

## 适用范围

PRD 是产品交付物，全文必须使用业务语言。以下内容**绝对不允许**出现在 PRD 输出中。

## 禁止项（通用模式）

- **Java 类名**（驼峰命名 + Service/Strategy/Controller/Impl/DAO 等后缀）
- **方法名**（如 queryBalance、sendBean、checkLimit 等动词+名词驼峰）
- **接口协议细节**（如 `String pin`、`BigDecimal amount`、`int jfNum` 等类型+字段签名）
- **HTTP 状态码**（如 200、404、500）
- **数据库表名**（snake_case 表名模式）
- **代码实现映射**（如 "复用 xxx 模型"、"走 xxx RPC 通道"）

> 📌 下列具体词例来自**财经/京豆域**，作禁止模式的 illustrative 示例（其他域有自己的类名/表名，按同样模式识别）：
> - 类名示例：`IncomeJfDomainService`、`BeanWriteService`、`ConsumeCalcService`
> - 方法名示例：`queryBalance`、`sendBean`、`checkLimit`
> - 接口签名示例：`String pin`、`BigDecimal amount`、`int jfNum`
> - 表名示例：`jpos_income_log`、`bean_account`

## 允许的写法（业务语言）

> 下列示例为财经/京豆域写法，演示"如何用业务语言表达系统调用/入参/出参"：

- "调积分核心系统记录京豆收入"（业务语言级的系统调用）✅
- "入参：用户标识 + 京豆数量 + 业务来源"（业务含义的入参描述）✅
- "返回当前可用京豆余额"（业务含义的出参描述）✅

## 处置

发现违反时，将技术术语替换为业务语言后再写入。
