# 内容评估定向源码核验

仅当前本地origin/release，未fetch、不代表线上。

## jd-sep/jd-sep-domain/src/main/java/com/jd/sep/domain/dto/activityWare/ExchangeRestrictionDTO.java

Commit: 4841d4baa1f0f922e9c6794b989af4e13a5d395f；范围1—32

```java
package com.jd.sep.domain.dto.activityWare;

import lombok.Data;

@Data
public class ExchangeRestrictionDTO {

    /**
     * 限制类型：CROWD_PACKAGE（本期）、BLACK_WHITE_LIST（预留）
     */
    private String exchangeRestrictionType;

    /**
     * 人群包ID，多个用英文逗号分隔
     */
    private String crowdPackageIds;

    /**
     * 人群包限制策略：ENABLE-仅人群包可兑换；DISABLE-人群包用户不可兑换
     */
    private String crowdPolicyType;

    /**
     * 不可兑标题（最长20）
     */
    private String nonExchangeTitle;

    /**
     * 不可兑描述（最长40）
     */
    private String nonExchangeDesc;
}
```

## jd-sep/jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ExchangeRestrictionTypeEnum.java

Commit: 4841d4baa1f0f922e9c6794b989af4e13a5d395f；范围1—37

```java
package com.jd.sep.domain.enums;

/**
 * 兑换限制类型
 * 人群包限制、黑白名单限制（本期仅人群包限制生效）
 */
public enum ExchangeRestrictionTypeEnum {
    CROWD_PACKAGE("CROWD_PACKAGE", "人群包限制"),
    BLACK_WHITE_LIST("BLACK_WHITE_LIST", "黑白名单限制");

    private final String code;
    private final String name;

    ExchangeRestrictionTypeEnum(String code, String name) {
        this.code = code;
        this.name = name;
    }

    public static ExchangeRestrictionTypeEnum findByCode(String code){
        for (ExchangeRestrictionTypeEnum enm : ExchangeRestrictionTypeEnum.values()) {
            if (enm.getCode().equals(code)) {
                return enm;
            }
        }
        return null;
    }

    public String getCode() {
        return code;
    }

    public String getName() {
        return name;
    }
}

 
```

## jd-sep/jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ExchangeCrowdPolicyTypeEnum.java

Commit: 4841d4baa1f0f922e9c6794b989af4e13a5d395f；范围1—36

```java
package com.jd.sep.domain.enums;

/**
 * 人群限制策略类型
 */
public enum ExchangeCrowdPolicyTypeEnum {
    ENABLE("ENABLE", "仅人群包可兑换"),
    DISABLE("DISABLE", "人群包用户不可兑换");

    private final String code;
    private final String name;

    ExchangeCrowdPolicyTypeEnum(String code, String name) {
        this.code = code;
        this.name = name;
    }

    public static ExchangeCrowdPolicyTypeEnum findByCode(String code){
        for (ExchangeCrowdPolicyTypeEnum enm : ExchangeCrowdPolicyTypeEnum.values()) {
            if (enm.getCode().equals(code)) {
                return enm;
            }
        }
        return null;
    }

    public String getCode() {
        return code;
    }

    public String getName() {
        return name;
    }
}

 
```

## jd-sep/jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ActivityWareFlagBitEnum.java

Commit: 4841d4baa1f0f922e9c6794b989af4e13a5d395f；范围35—65

```java
     * 取消后库存不退回：活动商品库存不退回，已兑数量不加回
     */
    EXCHANGE_CANCEL_NOT_ROLLBACK_STOCK(9, "exchangeCancelNotRollbackStock", "是否启用取消之后不退回库存"),
    ;
    private int index;
    private String key;
    private String desc;

    ActivityWareFlagBitEnum(int index, String key, String desc) {
        this.index = index;
        this.key = key;
        this.desc = desc;
    }
    public static Integer buildActivityWareFlag(Map<ActivityWareFlagBitEnum,Integer> map){
        return BitOptEnumTool.buildFlag(map);
    }

    public static  Integer getBitByIndex(Integer flag, ActivityWareFlagBitEnum e){
        return BitOptEnumTool.getBitByIndex(flag,e) ;
    }

    public static boolean isOpen(int flag,ActivityWareFlagBitEnum bitSwitchEnum){
        return BitOptEnumTool.isOn(flag,bitSwitchEnum);
    }

    public static boolean isOff(int flag,ActivityWareFlagBitEnum bitSwitchEnum){
        return BitOptEnumTool.isOff(flag,bitSwitchEnum);
    }

    @Override
    public int getIndex() {
```

## jd-sep/jd-sep-domain/src/main/java/com/jd/sep/domain/util/ActivityWareExtInfoCheckUtil.java

Commit: 4841d4baa1f0f922e9c6794b989af4e13a5d395f；范围1—64

```java
package com.jd.sep.domain.util;

import com.alibaba.fastjson.JSON;
import com.jd.sep.domain.dto.activityWare.ExchangeRestrictionDTO;
import com.jd.sep.domain.enums.ExchangeCrowdPolicyTypeEnum;
import com.jd.sep.domain.enums.ExchangeRestrictionTypeEnum;
import lombok.extern.slf4j.Slf4j;
import org.apache.commons.lang3.StringUtils;

@Slf4j
public class ActivityWareExtInfoCheckUtil {

    // 兑换参数校验逻辑
    public static final CheckFunc<Object> exchangeRestrictionCheckFunc = new CheckFunc<Object>() {
        @Override
        public boolean check(Object o) {
            if (!(o instanceof ExchangeRestrictionDTO)) {
                log.error("兑换限制配置信息格式错误,param:{}", JSON.toJSONString(o));
                return false;
            }
            ExchangeRestrictionDTO exchangeRestrictionDTO = (ExchangeRestrictionDTO) o;
            if (StringUtils.isBlank(exchangeRestrictionDTO.getExchangeRestrictionType())
                    || StringUtils.isBlank(exchangeRestrictionDTO.getCrowdPackageIds())
                    || StringUtils.isBlank(exchangeRestrictionDTO.getCrowdPolicyType())
                    || StringUtils.isBlank(exchangeRestrictionDTO.getNonExchangeTitle())
                    || StringUtils.isBlank(exchangeRestrictionDTO.getNonExchangeDesc())) {
                log.error("人群包兑换限制失败 ,param:{}", JSON.toJSONString(exchangeRestrictionDTO));
                return false;
            }
            // 类型非法
            if (ExchangeRestrictionTypeEnum.findByCode(exchangeRestrictionDTO.getExchangeRestrictionType()) == null) {
                return false;
            }

            if (ExchangeCrowdPolicyTypeEnum.findByCode(exchangeRestrictionDTO.getCrowdPolicyType()) == null) {
                return false;
            }

            // 校验CrowdPackageIds：用逗号分割，最多不超过10个 TODO 待定
            String[] crowdPackageIds = exchangeRestrictionDTO.getCrowdPackageIds().split(",");
            if (crowdPackageIds.length > 10) {
                return false;
            }

            // 校验不可兑换标题：支持中英文标点数字，最长20位
            if (StringUtils.length(exchangeRestrictionDTO.getNonExchangeTitle()) > 20) {
                return false;
            }

            // 校验不可兑换描述：支持中英文标点数字，最长40位
            if (StringUtils.length(exchangeRestrictionDTO.getNonExchangeDesc()) > 40) {
                return false;
            }
            return true;
        }
    };


    @FunctionalInterface
    public interface CheckFunc<T> {
        boolean check(T t);
    }

}
```

## jd-sep/jd-sep-shop-api/src/main/java/com/jd/sep/api/shop/dto/ActivityWareDto.java

Commit: 4841d4baa1f0f922e9c6794b989af4e13a5d395f；范围271—328

```java
     * 京东价
     */
    private BigDecimal jdPrice;

    /**
     * 活动内不可兑换原因，可以为 null
     */
    private Integer nonExchangeReason;

    /**
     * 运费类型
     */
    private String freightType;

    /**
     * 兑换限制开关：0-关闭 1-开启
     */
    private Integer exchangeRestriction;

    /**
     * 通用扩展字段（extInfo），用于存储本功能的配置
     * key=exchangeRestriction,value=com.jd.sep.api.shop.param.activityWare.ExchangeRestrictionParam
     */
    private Map<String, String> extInfo;

    /**
     * 促销成本分摊记录
     * 示例：[{"skuId": "100013692249","costDetail": [{"deptName": "platform","costAmount": 9.89},{"deptName": "department","costAmount": 0.11}]}]
     * */
    private List<ActivityWarePromoCostDetailParam> promoCostDetail;

    /**
     * 京豆成本分摊记录
     * 示例：[{"skuId": "100013692249","costDetail": [{"deptName": "platform","jingbeanAmount": 0},{"deptName": "department","jingbeanAmount": 1}]}]
     * */
    private List<ActivityWareJingBeanCostDetailParam> jingbeanCostDetail;


    /**
     * 促销成本分摊开关，1开启，0关闭
     */
    private Integer promoCostDetailSwitch;

    /**
     * 积分收入分摊开关，1开启，0关闭
     */
    private Integer jingbeanCostDetailSwitch;

    /**
     * 取消之后不退回库存开关：0-退回 1-不退回
     */
    private Integer exchangeCancelNotRollbackStock;

    /**
     * 限购重置周期，格式：00-mm-dd HH:MM:SS
     */
    private String limitResetCycle;
}
```

## jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/api/QueryActivityWareByActivityIdHandler.java

Commit: 4841d4baa1f0f922e9c6794b989af4e13a5d395f；范围35—59

```java

    @Autowired
    WareService wareService;

    @Override
    protected QueryActivityWareResult doProcess(QueryActivityWareByActivityIdParam param, Integer businessType) {
        ActivityWareQuery query = new ActivityWareQuery();
        query.setBusinessType(businessType);
        query.setActivityId(param.getActivityId());
        query.setPageSize(param.getPageSize());
        query.setPageNum(param.getPage());
        if(param.getCategoryId() != null){
            query.setCategoryId(param.getCategoryId());
        }
        Activity activity = checkAndGetActivity(businessType,param.getActivityId());
        PaginatedArrayList<ActivityWare> pageList = activityWareService.getActivityWareListForPaginated(query,false);
        List<com.jd.sep.api.result.po.ActivityWare> activityWares = new ArrayList<>();
        pageList.forEach(activityWare -> activityWares.add(copyProperties(activityWare,activity)));
        QueryActivityWareResult result = new QueryActivityWareResult();
        result.setActivityWares(activityWares);
        result.setTotalCount(pageList.getTotalItem());
        return result;
    }

    @Override
```

## fin-point-mall/fin-pointmall-common/src/main/java/com/jd/fin/pointmall/enums/ExchangeRestrictionTypeEnum.java

Commit: d0e737787f8c1833053946e21ae08db188eb62f2；范围1—37

```java
package com.jd.fin.pointmall.enums;

/**
 * 兑换限制类型
 * 人群包限制、黑白名单限制（本期仅人群包限制生效）
 */
public enum ExchangeRestrictionTypeEnum {
    CROWD_PACKAGE("CROWD_PACKAGE", "人群包限制"),
    BLACK_WHITE_LIST("BLACK_WHITE_LIST", "黑白名单限制");

    private final String code;
    private final String name;

    ExchangeRestrictionTypeEnum(String code, String name) {
        this.code = code;
        this.name = name;
    }

    public static ExchangeRestrictionTypeEnum findByCode(String code){
        for (ExchangeRestrictionTypeEnum enm : ExchangeRestrictionTypeEnum.values()) {
            if (enm.getCode().equals(code)) {
                return enm;
            }
        }
        return null;
    }

    public String getCode() {
        return code;
    }

    public String getName() {
        return name;
    }
}

 
```

## fin-point-mall/fin-pointmall-common/src/main/java/com/jd/fin/pointmall/enums/ExchangeCrowdPolicyTypeEnum.java

Commit: d0e737787f8c1833053946e21ae08db188eb62f2；范围1—36

```java
package com.jd.fin.pointmall.enums;

/**
 * 人群限制策略类型
 */
public enum ExchangeCrowdPolicyTypeEnum {
    ENABLE("ENABLE", "仅人群包可兑换"),
    DISABLE("DISABLE", "人群包用户不可兑换");

    private final String code;
    private final String name;

    ExchangeCrowdPolicyTypeEnum(String code, String name) {
        this.code = code;
        this.name = name;
    }

    public static ExchangeCrowdPolicyTypeEnum findByCode(String code){
        for (ExchangeCrowdPolicyTypeEnum enm : ExchangeCrowdPolicyTypeEnum.values()) {
            if (enm.getCode().equals(code)) {
                return enm;
            }
        }
        return null;
    }

    public String getCode() {
        return code;
    }

    public String getName() {
        return name;
    }
}

 
```

## fin-point-mall/fin-pointmall-client/fin-pointmall-api/src/main/java/com/jd/fin/pointmall/client/activityware/ActivityWareQueryApi.java

Commit: d0e737787f8c1833053946e21ae08db188eb62f2；范围1—11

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
