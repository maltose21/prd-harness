package com.jd.fin.pointmall.domain.exchange.bo;

import com.jd.fin.pointmall.enums.*;

import java.math.BigDecimal;
import java.util.Date;

public class ExchangeOrderPayBO {

    /**
     * 兑换支付业务id
     */
    private String id;

    /**
     * 兑换单id
     */
    private String exchangeOrderId;

    /**
     * 需要跳转的收银台地址
     */
    private String payReturnUrl;

    /**
     * 用户pin
     */
    private String userPin;

    /**
     * 店铺id
     */
    private Integer shopId;

    /**
     * 积分扣减状态（仅有已扣减，没有待扣减）
     */
    private ScoreOptStatusEnum pointStatus;

    /**
     * 权益发放状态
     */
    private RightStatusEnum rightStatus;

    /**
     * 扣减积分数量
     */
    private Integer pointPay;

    /**
     * 归还的积分数量
     */
    private Integer pointRefund;

    /**
     * 现金支付状态
     */
    private PayOrderStatusEnum cashStatus;

    /**
     * 现金支付金额
     */
    private BigDecimal cashPay;

    /**
     * 现金退款金额
     */
    private Double cashRefund;

    /**
     * 支付类型：积分支付、混合支付
     */
    private PayTypeEnum payType;

    /**
     * 交易时间
     */
    private Date tradeTime;

    /**
     * 完成时间
     */
    private Date finishTime;

    /**
     * 支付获取时间
     */
    private Date payExpireTime;

    /**
     * 有效状态
     */
    private YnEnum yn;

    /**
     * 创建时间
     */
    private Date created;

    /**
     * 创建人
     */
    private String createdBy;

    /**
     * 更新时间
     */
    private Date modified;

    /**
     * 修改人
     */
    private String modifiedBy;




    public ExchangeOrderPayBO() {
    }

    public String getId() {
        return id;
    }

    public void setId(String id) {
        this.id = id;
    }

    public String getExchangeOrderId() {
        return exchangeOrderId;
    }

    public void setExchangeOrderId(String exchangeOrderId) {
        this.exchangeOrderId = exchangeOrderId;
    }

    public String getUserPin() {
        return userPin;
    }

    public void setUserPin(String userPin) {
        this.userPin = userPin;
    }

    public Integer getShopId() {
        return shopId;
    }

    public void setShopId(Integer shopId) {
        this.shopId = shopId;
    }

    public void setPointStatus(ScoreOptStatusEnum pointStatus) {
        this.pointStatus = pointStatus;
    }

    public ScoreOptStatusEnum getPointStatus() {
        return pointStatus;
    }

    public Integer getPointPay() {
        return pointPay;
    }

    public void setPointPay(Integer pointPay) {
        this.pointPay = pointPay;
    }

    public Integer getPointRefund() {
        return pointRefund;
    }

    public void setPointRefund(Integer pointRefund) {
        this.pointRefund = pointRefund;
    }

    public PayOrderStatusEnum getCashStatus() {
        return cashStatus;
    }

    public void setCashStatus(PayOrderStatusEnum cashStatus) {
        this.cashStatus = cashStatus;
    }

    public BigDecimal getCashPay() {
        return cashPay;
    }

    public void setCashPay(BigDecimal cashPay) {
        this.cashPay = cashPay;
    }

    public Double getCashRefund() {
        return cashRefund;
    }

    public void setCashRefund(Double cashRefund) {
        this.cashRefund = cashRefund;
    }

    public PayTypeEnum getPayType() {
        return payType;
    }

    public void setPayType(PayTypeEnum payType) {
        this.payType = payType;
    }

    public Date getTradeTime() {
        return tradeTime;
    }

    public void setTradeTime(Date tradeTime) {
        this.tradeTime = tradeTime;
    }

    public Date getFinishTime() {
        return finishTime;
    }

    public void setFinishTime(Date finishTime) {
        this.finishTime = finishTime;
    }

    public Date getPayExpireTime() {
        return payExpireTime;
    }

    public void setPayExpireTime(Date payExpireTime) {
        this.payExpireTime = payExpireTime;
    }

    public YnEnum getYn() {
        return yn;
    }

    public void setYn(YnEnum yn) {
        this.yn = yn;
    }

    public Date getCreated() {
        return created;
    }

    public void setCreated(Date created) {
        this.created = created;
    }

    public String getCreatedBy() {
        return createdBy;
    }

    public void setCreatedBy(String createdBy) {
        this.createdBy = createdBy;
    }

    public Date getModified() {
        return modified;
    }

    public void setModified(Date modified) {
        this.modified = modified;
    }

    public String getModifiedBy() {
        return modifiedBy;
    }

    public void setModifiedBy(String modifiedBy) {
        this.modifiedBy = modifiedBy;
    }

    public String getPayReturnUrl() {
        return payReturnUrl;
    }

    public void setPayReturnUrl(String payReturnUrl) {
        this.payReturnUrl = payReturnUrl;
    }

    public RightStatusEnum getRightStatus() {
        return rightStatus;
    }

    public void setRightStatus(RightStatusEnum rightStatus) {
        this.rightStatus = rightStatus;
    }
}
