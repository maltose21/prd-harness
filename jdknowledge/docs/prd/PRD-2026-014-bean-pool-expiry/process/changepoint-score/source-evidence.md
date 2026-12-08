# 本侧复核源码与非计分说明

源码根只认 /Users/cuizhaoming1/jd-repos，未读项目repos/作事实。
下面列完整相对源码根路径；评分JSON用文件名和行号引用，避免把长路径放正文。

## 实际复核

- jifen-soa/jifen-soa-service/src/main/java/com/jd/jpos/service/jingbean/impl/JingBeanExtensionServiceImpl.java
  370-441：参数校验、按豆池查询、营销标识/天数、活动信息和成功结果。
- jifen-soa/jifen-soa-portlet/jpos-soa-portlet-jd/src/main/java/com/jd/jpos/jingbean/rpc/jsf/impl/JingBeanPoolJsfFacadeImpl.java
  169-183：原请求透传，正常data/code/msg透传，异常捕获后返回SYSTEM_EXCEPTION。
- jingbean-core/jingbean-core-api/src/main/java/com/jd/jingbean/core/api/dto/JingBeanPoolInfo.java
  14-32及getter/setter：营销标识、可空有效期天数和活动起止是原字段。
- marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java
  557-568：营销豆按记录日期加配置天数，普通豆走另一个既有到期计算。
- marketingbeans/marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/DateUtil.java
  51-60：增加自然日后置对应日23:59:59。
- marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/AbstractService.java
  501-503：记录创建日期优先使用请求createDate，未传才用当前日期。

## 对‘异常不清’的核验边界

四份PRD材料不展示完整异常契约，并不能推出代码没有异常返回。
本侧补读外层接口后已确认读取异常有既有SYSTEM_EXCEPTION表达，故不判业务漏项或新增状态需求。
配置天数为null时，内层可返回成功且保持营销标识1；普通豆正常缺省为标识0。
两者具有可区分的类型信息，但接入说明仍宜明确，避免调用方仅看天数空值就同等处理。
终稿压缩中少了明确区分句，是可读性/验收说明建议；没有证据证明本期必须新建错误码或缺值状态。

查询实现对营销标识本身为null的处理有潜在空指针线索，外层会捕获异常；
本次不据此断言生产缺陷、也不把普通豆有效期可空扩大成任何无效豆池数据都必须成功。
这条线索不扩展为开发任务或评分扣分。

## 正向查遗漏与越界

原始确认的入口、营销豆规则、普通豆可空均有终稿对应，无可确认的错/漏/多余业务改造点。
不做历史明细、普通豆年度补齐、调用方页面、配置发放过期变更，没有越界。
非天/自定义只是内部核验假设，被关闭而非已确定需求被删，不判多余。
完整验收在draft/v2.md，终版去独立验收标题不算漏功能。

## 可评审，但不是生产验收

本地事实支持复用方案和进入评审；未调生产，不确认线上版本或真实配置一致性。
本期可作为既有查询能力的接入/验证与说明交付；若实际验收不符，再明确必要修正。
建议在终稿首屏更直接说明这点，且在接入样例中区分普通豆缺省、营销豆缺配置和读取异常。
这些建议未执行，不要求恢复长章、加新接口、加普通豆规则或强制生产联调才能评估。

## 人工复核

全部判定为AI初判。可人工改changepoints.json后重跑score.py，不把高记账分当无风险证明。
起算两条细则是后续补写原规则解释，不代表初稿已逐字写完所有细节；没有曾写错的证据，不计救援。
