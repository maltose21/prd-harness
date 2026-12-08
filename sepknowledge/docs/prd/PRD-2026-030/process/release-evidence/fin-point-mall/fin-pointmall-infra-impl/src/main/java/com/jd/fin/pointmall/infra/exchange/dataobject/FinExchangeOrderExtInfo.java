package com.jd.fin.pointmall.infra.exchange.dataobject;

import java.util.Date;
import java.util.Objects;

/**
 * 兑换单扩展信息
 */
public class FinExchangeOrderExtInfo {

    /**
     * 类目名称
     */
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

    public String getCategoryName() {
        return categoryName;
    }

    public void setCategoryName(String categoryName) {
        this.categoryName = categoryName;
    }

    public String getActivityName() {
        return activityName;
    }

    public void setActivityName(String activityName) {
        this.activityName = activityName;
    }

    public Long getVendorId() {
        return vendorId;
    }

    public void setVendorId(Long vendorId) {
        this.vendorId = vendorId;
    }

    public String getVenderName() {
        return venderName;
    }

    public void setVenderName(String venderName) {
        this.venderName = venderName;
    }

    public Integer getQuantity() {
        return quantity;
    }

    public void setQuantity(Integer quantity) {
        this.quantity = quantity;
    }

    public Integer getUpperBusinessType() {
        return upperBusinessType;
    }

    public void setUpperBusinessType(Integer upperBusinessType) {
        this.upperBusinessType = upperBusinessType;
    }


    public Long getParentActivityId() {
        return parentActivityId;
    }

    public void setParentActivityId(Long parentActivityId) {
        this.parentActivityId = parentActivityId;
    }

    public String getStatusCauseCode() {
        return statusCauseCode;
    }

    public void setStatusCauseCode(String statusCauseCode) {
        this.statusCauseCode = statusCauseCode;
    }

    public String getStatusCauseDesc() {
        return statusCauseDesc;
    }

    public void setStatusCauseDesc(String statusCauseDesc) {
        this.statusCauseDesc = statusCauseDesc;
    }

    public String getStockType() {
        return stockType;
    }

    public void setStockType(String stockType) {
        this.stockType = stockType;
    }

    public String getWriteOffStatus() {
        return writeOffStatus;
    }

    public void setWriteOffStatus(String writeOffStatus) {
        this.writeOffStatus = writeOffStatus;
    }

    public Date getWriteOffTime() {
        return writeOffTime;
    }

    public void setWriteOffTime(Date writeOffTime) {
        this.writeOffTime = writeOffTime;
    }

    public String getWriteOffCounterCode() {
        return writeOffCounterCode;
    }

    public void setWriteOffCounterCode(String writeOffCounterCode) {
        this.writeOffCounterCode = writeOffCounterCode;
    }

    public String getWriteOffCounterName() {
        return writeOffCounterName;
    }

    public void setWriteOffCounterName(String writeOffCounterName) {
        this.writeOffCounterName = writeOffCounterName;
    }

    public String getFeatures() {
        return features;
    }

    public void setFeatures(String features) {
        this.features = features;
    }

    public String getSecretCodePhone() {
        return secretCodePhone;
    }

    public void setSecretCodePhone(String secretCodePhone) {
        this.secretCodePhone = secretCodePhone;
    }

    public String getCouponRequestId() {
        return couponRequestId;
    }

    public void setCouponRequestId(String couponRequestId) {
        this.couponRequestId = couponRequestId;
    }

    @Override
    public boolean equals(Object o) {
        if (o == null || getClass() != o.getClass()) return false;
        FinExchangeOrderExtInfo that = (FinExchangeOrderExtInfo) o;
        return Objects.equals(categoryName, that.categoryName)
                && Objects.equals(activityName, that.activityName)
                && Objects.equals(vendorId, that.vendorId)
                && Objects.equals(venderName, that.venderName)
                && Objects.equals(quantity, that.quantity)
                && Objects.equals(upperBusinessType, that.upperBusinessType)
                && Objects.equals(stockType, that.stockType)
                && Objects.equals(parentActivityId, that.parentActivityId)
                && Objects.equals(statusCauseCode, that.statusCauseCode)
                && Objects.equals(statusCauseDesc, that.statusCauseDesc)
                && Objects.equals(writeOffStatus, that.writeOffStatus)
                && Objects.equals(writeOffTime, that.writeOffTime)
                && Objects.equals(writeOffCounterCode, that.writeOffCounterCode)
                && Objects.equals(writeOffCounterName, that.writeOffCounterName)
                && Objects.equals(features, that.features)
                && Objects.equals(secretCodePhone, that.secretCodePhone)
                && Objects.equals(couponRequestId, that.couponRequestId);
    }

    @Override
    public int hashCode() {
        return Objects.hash(categoryName, activityName, vendorId, venderName, quantity, upperBusinessType, stockType, parentActivityId, statusCauseCode, statusCauseDesc, writeOffStatus, writeOffTime, writeOffCounterCode, writeOffCounterName, features, secretCodePhone, couponRequestId);}
}
