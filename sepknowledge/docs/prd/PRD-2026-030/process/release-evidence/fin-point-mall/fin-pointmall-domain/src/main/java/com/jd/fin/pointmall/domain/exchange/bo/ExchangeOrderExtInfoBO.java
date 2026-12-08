package com.jd.fin.pointmall.domain.exchange.bo;

import lombok.Data;

import java.util.Date;

@Data
public class ExchangeOrderExtInfoBO {

    private String categoryName;

    /**
     * 活动名称
     */
    private String activityName;

    /**
     * 商家ID
     */
    private Long vendorId;

    /**
     * 商家名称
     */
    private String venderName;

    /**
     * 数量
     */
    private Integer quantity;

    /**
     * 上级商户编码
     */
    private Integer upperBusinessType;

    /**
     * 库存使用类型:1使用子库存，2使用总库存
     */
    private String stockType;

    /**
     * 父活动id
     */
    private Long parentActivityId;

    /**
     * 错误原因码
     */
    private String statusCauseCode;

    /**
     * 错误原因描述
     */
    private String statusCauseDesc;

    /**
     * 核销状态 1:待核销 2:已核销 3:已过期
     */
    private String writeOffStatus;

    /**
     * 核销时间
     */
    private Date writeOffTime;

    /**
     * 核销门店CODE
     */
    private String writeOffCounterCode;

    /**
     * 核销门店名
     */
    private String writeOffCounterName;

    /**
     * 扩展信息
     */
    private String features;

    /**
     * 接收卡密信息的手机号
     */
    private String secretCodePhone;

    /**
     * 发放优惠券的幂等字段
     */
    private String couponRequestId;

    /**
     * 用户账号类型
     */
    private Integer plusCooperatorSkuType;

}
