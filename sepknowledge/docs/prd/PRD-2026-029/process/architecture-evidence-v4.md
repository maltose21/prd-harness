# PRD-2026-029｜v4定点修复证据

2026-11-03。仅供内部写作与独审，不进交付正文。未修改业务代码、知识库或项目规则。

## 1. 核验基线与边界

- 本地 `origin/release`：jd-sep `4841d4baa1f0f922e9c6794b989af4e13a5d395f`；fin-point-mall `d0e737787f8c1833053946e21ae08db188eb62f2`。未fetch，不证明线上部署状态。
- 通过 `git show origin/release:<path>` 定向读取以下公开查询与实际转换片段；不是仅按文件名判断归属。
- 商超当前实际调用入口、部署版本及配置是否就绪仍未取得，本次不能写成线上事实。

## 2. 已有能力事实

### A4-01｜旧仓对外商品列表有真实处理链

- `jd-sep-api/src/main/java/com/jd/sep/api/SepService.java` 已核完整商品查询方法清单；按活动ID、活动时间、商品ID及详情等查询均存在。
- `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/SepServiceImpl.java:189-196,215-218`：三个列表方法分别转发至其实际处理器。
- `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/api/QueryActivityWareByActivityIdHandler.java:40-56`：按业务类型、活动ID和原分页条件查询活动商品，逐商品转换，返回列表及总数。
- `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/api/QueryActivityWareByActivityTimeHandler.java:105-147`：存在新内部查询分支及旧缓存/回源分支；无论内部来源如何，对外列表由该soa部署转换后返回。`127-139`逐商品转换新分支，`282-317`缓存分支分页转换，`705-735`回源分支逐商品转换并保留总数。
- `jd-sep-api/src/main/java/com/jd/sep/api/result/QueryActivityWareResult.java:13-39` 完整读取：列表与总数。
- 消费模型未显式声明完整六项人群信息的证据沿用GE-2-03；通用扩展映射不能证明现状已完整下发。

### A4-02｜新仓公开活动商品查询声明不能证明已实现同等商品列表

完整读取 `fin-pointmall-client/fin-pointmall-api/src/main/java/com/jd/fin/pointmall/client/activityware/ActivityWareQueryApi.java:1-11`：

```java
package com.jd.fin.pointmall.client.activityware;
import com.jd.fin.pointmall.client.ApiRequest;
import com.jd.fin.pointmall.client.ApiResponse;
import com.jd.fin.pointmall.client.exchange.dto.QueryExchangeOrderListApiResult;
import com.jd.fin.pointmall.client.exchange.param.QueryExchangeOrderListApiParam;
public interface ActivityWareQueryApi {
    ApiResponse<QueryExchangeOrderListApiResult> queryActivityWareList(ApiRequest<QueryExchangeOrderListApiParam> request);
}
```

- 方法存在，不能称“空接口”或“新仓无公开商品查询”。
- 当前签名使用兑换订单列表参数及结果，不能据方法名认定为可供本期复用的完整商品目录能力。
- 当前release全仓Java检索 `ActivityWareQueryApi` 只命中该声明，没有实现/注册引用。此为明确检索边界内未找到，不扩大成所有线上调用都不存在。
- 新仓既有人群资格检查照旧复用，不因字段返回新增跨仓资格查询、迁移或双写。

## 3. 本期规划归属（产品/架构默认，不伪称用户确认）

- **本期新增返回规划落在jd-sep的soa对外商品查询部署及共享消费返回契约**，在现有查询的活动商品结果上补齐六项人群信息；配置来源仍为jd-sep既有活动商品配置。
- 依据是A4-01真实列表及转换链，A4-02不足以证明新仓已提供同等可复用目录；最小改动，不增设新独立查询服务，不迁移兑换能力。
- 商超接入具体采用哪一个既有商品查询入口由双方研发联调核定；入口选择和承载方式是工程接入项，不再把“新增返回归哪仓/哪部署”留空。
- 若实际入口与规划不同，需要产研核对接入影响，不静默假定当前线上入口。不对就改。

## 4. 查询配置异常的业务默认（不是旧代码事实）

对应v3 Reviewer的严重finding：开启但配置缺失、不完整或不可识别时，**仅该活动商品的人群信息标识为异常；其他商品的人群信息、所有商品原有字段及原列表结果照常返回**。不得把异常标为关闭、无限制或缺项的正常完整成功；不因新增人群配置异常移除商品、改变原总数、排序或分页，也不令整次原查询失败。

依据：本期只补返回，新增信息的局部异常不扩大原查询失败范围。此为产品自决默认，未获新的真人确认；内部稿按代拍留痕，交付稿用确定业务规则。新增异常的具体承载字段/格式由双方研发实现核定，不把失败范围再交其选择。不对就改。

注意：既有原商品查询本身失败的情形仍沿用现状，本期不承诺覆盖或吞掉原查询失败。

## 5. 主流程辅助检查

针对draft/v3.md实际执行项目 `check_prd_focus.py`，退出0、无候选输出。只表示辅助检查执行成功，不替代独立人工语义审查，也不修复v3业务未通过结论。
