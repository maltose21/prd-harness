package com.jd.fin.pointmall.infra.score.dataobject;

import java.util.Date;

public class PointBO {
    /**
     * 请求id，用作幂等字段
     */
    private String requestId;
    /**
     * 兑换单编号，使用DongSequence根据userPin生成，全局唯一
     */
    private String exchangeOrderId;
    /**
     * 业务类型
     */
    private Integer shopId;


    /**
     * 兑换商品id
     */
    private String skuId;
    /**
     * 兑换商品名称
     */
    public String skuShowName;


    /**
     * 用户pin
     */
    private String userPin;
    /**
     * 扣减积分数量
     */
    private Integer pointPay;

    /**
     * 积分数量（应付）
     */
    private Integer pointNumber;

    /**
     * 业务组code（编码），原busines_group表的group_code
     */
    private Integer bizType;

    private String operateRemark;

    private Integer orderType;

    private Date createTime;

    public String getOperateRemark() {
        return operateRemark;
    }

    public void setOperateRemark(String operateRemark) {
        this.operateRemark = operateRemark;
    }

    public String getRequestId() {
        return requestId;
    }

    public void setRequestId(String requestId) {
        this.requestId = requestId;
    }

    public String getExchangeOrderId() {
        return exchangeOrderId;
    }

    public void setExchangeOrderId(String exchangeOrderId) {
        this.exchangeOrderId = exchangeOrderId;
    }

    public Integer getShopId() {
        return shopId;
    }

    public void setShopId(Integer shopId) {
        this.shopId = shopId;
    }

    public String getSkuId() {
        return skuId;
    }

    public void setSkuId(String skuId) {
        this.skuId = skuId;
    }

    public String getUserPin() {
        return userPin;
    }

    public void setUserPin(String userPin) {
        this.userPin = userPin;
    }

    public Integer getPointPay() {
        return pointPay;
    }

    public void setPointPay(Integer pointPay) {
        this.pointPay = pointPay;
    }

    public Integer getBizType() {
        return bizType;
    }

    public void setBizType(Integer bizType) {
        this.bizType = bizType;
    }


    public Integer getPointNumber() {
        return pointNumber;
    }

    public void setPointNumber(Integer pointNumber) {
        this.pointNumber = pointNumber;
    }

    public String getSkuShowName() {
        return skuShowName;
    }

    public void setSkuShowName(String skuShowName) {
        this.skuShowName = skuShowName;
    }

    public Integer getOrderType() {
        return orderType;
    }

    public void setOrderType(Integer orderType) {
        this.orderType = orderType;
    }

    public Date getCreateTime() {
        return createTime;
    }

    public void setCreateTime(Date createTime) {
        this.createTime = createTime;
    }
}
