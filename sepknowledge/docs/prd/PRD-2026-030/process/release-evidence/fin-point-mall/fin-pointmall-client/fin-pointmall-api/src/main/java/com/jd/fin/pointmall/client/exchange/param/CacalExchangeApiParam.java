package com.jd.fin.pointmall.client.exchange.param;

import java.io.Serializable;

public class CacalExchangeApiParam implements Serializable {
    private static final long serialVersionUID = 4568220579955290444L;

    /**
     * 用户Pin
     */
    private String userPin;

    /**
     * old兑换记录ID
     */
    private String oldExchangeId;

    /**
     * 兑换记录ID
     */
    private String exchangeId;
    /**
     * 店铺ID
     */
    private Integer shopId;

    /**
     * 仅回滚积分，不作废权益 用数字类型
     * {@link RollBackTypeEnum}
     *
     */
    private Integer rollbackType = 0 ;


    public Integer getRollbackType() {
        return rollbackType;
    }

    public void setRollbackType(Integer rollbackType) {
        this.rollbackType = rollbackType;
    }

    public Integer getShopId() {
        return shopId;
    }

    public void setShopId(Integer shopId) {
        this.shopId = shopId;
    }

    public String getExchangeId() {
        return exchangeId;
    }

    public void setExchangeId(String exchangeId) {
        this.exchangeId = exchangeId;
    }

    public String getUserPin() {
        return userPin;
    }

    public void setUserPin(String userPin) {
        this.userPin = userPin;
    }

    public String getOldExchangeId() {
        return oldExchangeId;
    }

    public void setOldExchangeId(String oldExchangeId) {
        this.oldExchangeId = oldExchangeId;
    }
}
