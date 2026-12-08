package com.jd.fin.pointmall.infra.exchange.dataobject;

import com.jd.fin.pointmall.utils.BigDecimalUtil;

import java.io.Serializable;
import java.math.BigDecimal;
import java.util.Date;
import java.util.Objects;

/**
 * @description 兑换单支付信息
 * @author zhuchangqing5
 * @date 2025-07-26
 */
public class FinExchangeOrderPay implements Serializable {

    private static final long serialVersionUID = 1L;

    /**
     * 兑换支付业务id
     */
    private String id;

    /**
     * 兑换单id
     */
    private String exchangeOrderId;

    /**
     * 用户pin
     */
    private String userPin;

    /**
     * 店铺id
     */
    private String shopId;

    /**
     * 积分扣减状态（仅有已扣减，没有待扣减）
     */
    private String pointStatus;

    /**
     * 权益发放状态
     */
    private String rightStatus;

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
    private String cashStatus;

    /**
     * 现金支付金额
     */
    private BigDecimal cashPay;

    /**
     * 现金退款金额
     */
    private BigDecimal cashRefund;

    /**
     * 支付类型：积分支付、混合支付
     */
    private String payType;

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
    private Integer yn;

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

    public FinExchangeOrderPay() {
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

    public String getShopId() {
        return shopId;
    }

    public void setShopId(String shopId) {
        this.shopId = shopId;
    }

    public void setPointStatus(String pointStatus) {
        this.pointStatus = pointStatus;
    }

    public String getPointStatus() {
        return pointStatus;
    }

    public String getRightStatus() {
        return rightStatus;
    }

    public void setRightStatus(String rightStatus) {
        this.rightStatus = rightStatus;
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

    public String getCashStatus() {
        return cashStatus;
    }

    public void setCashStatus(String cashStatus) {
        this.cashStatus = cashStatus;
    }

    public BigDecimal getCashPay() {
        return cashPay;
    }

    public void setCashPay(BigDecimal cashPay) {
        this.cashPay = cashPay;
    }

    public BigDecimal getCashRefund() {
        return cashRefund;
    }

    public void setCashRefund(BigDecimal cashRefund) {
        this.cashRefund = cashRefund;
    }

    public String getPayType() {
        return payType;
    }

    public void setPayType(String payType) {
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

    public Integer getYn() {
        return yn;
    }

    public void setYn(Integer yn) {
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

    @Override
    public boolean equals(Object o) {
        if (o == null || getClass() != o.getClass()) return false;
        FinExchangeOrderPay that = (FinExchangeOrderPay) o;
        return Objects.equals(userPin, that.userPin)
                && Objects.equals(shopId, that.shopId)
                && Objects.equals(pointStatus, that.pointStatus)
                && Objects.equals(rightStatus, that.rightStatus)
                && Objects.equals(pointPay, that.pointPay)
                && Objects.equals(pointRefund, that.pointRefund)
                && Objects.equals(cashStatus, that.cashStatus)
                && BigDecimalUtil.isEqual(cashPay, that.cashPay)
                && BigDecimalUtil.isEqual(cashRefund, that.cashRefund)
                && Objects.equals(payType, that.payType)
                && Objects.equals(tradeTime, that.tradeTime)
                && Objects.equals(finishTime, that.finishTime)
                && Objects.equals(payExpireTime, that.payExpireTime)
                && Objects.equals(yn, that.yn);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id, exchangeOrderId, userPin, shopId, pointStatus, rightStatus, pointPay, pointRefund, cashStatus, cashPay, cashRefund, payType, tradeTime, finishTime, payExpireTime, yn, created, createdBy, modified, modifiedBy);
    }
}