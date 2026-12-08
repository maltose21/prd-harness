package com.jd.sep.domain.third.jdpay;

import lombok.Data;

@Data
public class RefundPayOrderParam {

    /**
     * 业务类型
     */
    private Integer businessType;

    /**
     * 交易流水号
     */
    private String tradeNum;

    /**
     * 原交易流水号
     */
    private String oTradeNum;

    /**
     * 交易金额
     */
    private Long amount;

    /**
     * 交易时间
     */
    private String tradeTime;

    /**
     * 交易时间
     */
    private String note;

}
