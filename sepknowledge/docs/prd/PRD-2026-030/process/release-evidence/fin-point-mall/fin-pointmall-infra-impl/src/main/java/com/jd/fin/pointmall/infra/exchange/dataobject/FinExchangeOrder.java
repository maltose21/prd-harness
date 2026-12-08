package com.jd.fin.pointmall.infra.exchange.dataobject;

import com.jd.fin.pointmall.utils.BigDecimalUtil;

import java.io.Serializable;
import java.math.BigDecimal;
import java.util.Date;
import java.util.Objects;

/**
 * 兑换单表
 *
 * @author system
 * @since 2025-08-12 11:28:26
 */
public class FinExchangeOrder implements Serializable {

    private static final long serialVersionUID = 1L;

    /**
     * 兑换单编号，使用DongSequence根据userPin生成，全局唯一
     */
    private String id;

    /**
     * 老库写的兑换单id，如果是老数据，是老库的兑换单表id，如果是新库数据，则与exchange_id字段相同
     */
    private String oldExchangeId;

    /**
     * 业务类型
     */
    private String shopId;

    /**
     * 兑换商品id
     */
    private String skuId;

    /**
     * 活动ID
     */
    private String activityId;

    /**
     * 活动商品id
     */
    private String activityWareId;

    /**
     * 商品名称
     */
    private String skuShowName;

    /**
     * 业务组code(编码)，原busines_group表的group_code
     */
    private Integer bizType;

    /**
     * 请求id，用作幂等字段
     */
    private String requestId;

    /**
     * 兑换单状态
     */
    private String status;

    /**
     * 用户pin
     */
    private String userPin;

    /**
     * 用户类型：京东账号，非京东账号
     */
    private String userType;

    /**
     * 渠道类型：app、小程序、h5、其他。
     */
    private String channelType;

    /**
     * 备注信息
     */
    private String remark;

    /**
     * 积分数量
     */
    private Integer pointNum;

    /**
     * 销售总价格（京东价）
     */
    private BigDecimal salePrice;

    /**
     * 支付价格：优惠前（除积分外的现金部分）
     */
    private BigDecimal payPrice;

    /**
     * 运费价格：减免前
     */
    private BigDecimal freightPrice;

    /**
     * 税费价格：减免前
     */
    private BigDecimal taxPrice;

    /**
     * 兑换类型：活动、非活动
     */
    private String exchangeType;

    /**
     * 类目id
     */
    private String categoryId;

    /**
     * 商品类型
     */
    private String wareType;

    /**
     * 商品表主键
     */
    private String wareId;
    /**
     * 商品主图
     */
    private String wareMainImg;
    /**
     * 兑换单创建时间
     */
    private Date createOrderTime;

    /**
     * 兑换单完成时间
     */
    private Date finishOrderTime;

    /**
     * 配送信息：快递、自提、系统发放
     */
    private String deliveryMode;

    /**
     * 支付获取时间
     */
    private Date payExpireTime;

    /**
     * 业务订单号
     */
    private String businessOrderId;

    /**
     * 订单类型
     */
    private String orderType;

    /**
     * 划线价
     */
    private BigDecimal linePrice;

    /**
     * 商品版本
     */
    private String skuVersion;

    /**
     * 扩展字段
     */
    private String extInfo;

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


    public String getId() {
        return id;
    }

    public void setId(String id) {
        this.id = id;
    }

    public String getOldExchangeId() {
        return oldExchangeId;
    }

    public void setOldExchangeId(String oldExchangeId) {
        this.oldExchangeId = oldExchangeId;
    }

    public String getShopId() {
        return shopId;
    }

    public void setShopId(String shopId) {
        this.shopId = shopId;
    }

    public String getSkuId() {
        return skuId;
    }

    public void setSkuId(String skuId) {
        this.skuId = skuId;
    }

    public String getActivityId() {
        return activityId;
    }

    public void setActivityId(String activityId) {
        this.activityId = activityId;
    }

    public String getActivityWareId() {
        return activityWareId;
    }

    public void setActivityWareId(String activityWareId) {
        this.activityWareId = activityWareId;
    }

    public String getSkuShowName() {
        return skuShowName;
    }

    public void setSkuShowName(String skuShowName) {
        this.skuShowName = skuShowName;
    }

    public Integer getBizType() {
        return bizType;
    }

    public void setBizType(Integer bizType) {
        this.bizType = bizType;
    }

    public String getRequestId() {
        return requestId;
    }

    public void setRequestId(String requestId) {
        this.requestId = requestId;
    }

    public String getStatus() {
        return status;
    }

    public void setStatus(String status) {
        this.status = status;
    }

    public String getUserPin() {
        return userPin;
    }

    public void setUserPin(String userPin) {
        this.userPin = userPin;
    }

    public String getUserType() {
        return userType;
    }

    public void setUserType(String userType) {
        this.userType = userType;
    }

    public String getChannelType() {
        return channelType;
    }

    public void setChannelType(String channelType) {
        this.channelType = channelType;
    }

    public String getRemark() {
        return remark;
    }

    public void setRemark(String remark) {
        this.remark = remark;
    }

    public Integer getPointNum() {
        return pointNum;
    }

    public void setPointNum(Integer pointNum) {
        this.pointNum = pointNum;
    }

    public BigDecimal getSalePrice() {
        return salePrice;
    }

    public void setSalePrice(BigDecimal salePrice) {
        this.salePrice = salePrice;
    }

    public BigDecimal getPayPrice() {
        return payPrice;
    }

    public void setPayPrice(BigDecimal payPrice) {
        this.payPrice = payPrice;
    }

    public BigDecimal getFreightPrice() {
        return freightPrice;
    }

    public void setFreightPrice(BigDecimal freightPrice) {
        this.freightPrice = freightPrice;
    }

    public BigDecimal getTaxPrice() {
        return taxPrice;
    }

    public void setTaxPrice(BigDecimal taxPrice) {
        this.taxPrice = taxPrice;
    }

    public String getExchangeType() {
        return exchangeType;
    }

    public void setExchangeType(String exchangeType) {
        this.exchangeType = exchangeType;
    }

    public String getCategoryId() {
        return categoryId;
    }

    public void setCategoryId(String categoryId) {
        this.categoryId = categoryId;
    }

    public String getWareType() {
        return wareType;
    }

    public void setWareType(String wareType) {
        this.wareType = wareType;
    }

    public String getWareId() {
        return wareId;
    }

    public void setWareId(String wareId) {
        this.wareId = wareId;
    }

    public Date getCreateOrderTime() {
        return createOrderTime;
    }

    public void setCreateOrderTime(Date createOrderTime) {
        this.createOrderTime = createOrderTime;
    }

    public Date getFinishOrderTime() {
        return finishOrderTime;
    }

    public void setFinishOrderTime(Date finishOrderTime) {
        this.finishOrderTime = finishOrderTime;
    }

    public String getDeliveryMode() {
        return deliveryMode;
    }

    public void setDeliveryMode(String deliveryMode) {
        this.deliveryMode = deliveryMode;
    }

    public Date getPayExpireTime() {
        return payExpireTime;
    }

    public void setPayExpireTime(Date payExpireTime) {
        this.payExpireTime = payExpireTime;
    }

    public String getBusinessOrderId() {
        return businessOrderId;
    }

    public void setBusinessOrderId(String businessOrderId) {
        this.businessOrderId = businessOrderId;
    }

    public String getOrderType() {
        return orderType;
    }

    public void setOrderType(String orderType) {
        this.orderType = orderType;
    }

    public BigDecimal getLinePrice() {
        return linePrice;
    }

    public void setLinePrice(BigDecimal linePrice) {
        this.linePrice = linePrice;
    }

    public String getExtInfo() {
        return extInfo;
    }

    public void setExtInfo(String extInfo) {
        this.extInfo = extInfo;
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

    public String getSkuVersion() {
        return skuVersion;
    }

    public void setSkuVersion(String skuVersion) {
        this.skuVersion = skuVersion;
    }

    public String getWareMainImg() {
        return wareMainImg;
    }

    public void setWareMainImg(String wareMainImg) {
        this.wareMainImg = wareMainImg;
    }

    @Override
    public boolean equals(Object o) {
        if (o == null || getClass() != o.getClass()) return false;
        FinExchangeOrder that = (FinExchangeOrder) o;
        return Objects.equals(oldExchangeId, that.oldExchangeId)
                && Objects.equals(shopId, that.shopId)
                && Objects.equals(skuId, that.skuId)
                && Objects.equals(activityId, that.activityId)
                && Objects.equals(activityWareId, that.activityWareId)
                && Objects.equals(skuShowName, that.skuShowName)
                && Objects.equals(bizType, that.bizType)
                && Objects.equals(requestId, that.requestId)
                && Objects.equals(status, that.status)
                && Objects.equals(userPin, that.userPin)
                && Objects.equals(userType, that.userType)
                && Objects.equals(channelType, that.channelType)
                && Objects.equals(remark, that.remark)
                && Objects.equals(pointNum, that.pointNum)
                && BigDecimalUtil.isEqual(salePrice, that.salePrice)
                && BigDecimalUtil.isEqual(payPrice, that.payPrice)
                && BigDecimalUtil.isEqual(freightPrice, that.freightPrice)
                && BigDecimalUtil.isEqual(taxPrice, that.taxPrice)
                && Objects.equals(exchangeType, that.exchangeType)
                && Objects.equals(categoryId, that.categoryId)
                && Objects.equals(wareType, that.wareType)
                && Objects.equals(wareId, that.wareId)
                && Objects.equals(wareMainImg, that.wareMainImg)
                && Objects.equals(deliveryMode, that.deliveryMode)
                && Objects.equals(businessOrderId, that.businessOrderId)
                && Objects.equals(orderType, that.orderType)
                && BigDecimalUtil.isEqual(linePrice, that.linePrice)
                && Objects.equals(yn, that.yn)
                && Objects.equals(createdBy, that.createdBy)
                && Objects.equals(modifiedBy, that.modifiedBy)
                && Objects.equals(skuVersion, that.skuVersion);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id, oldExchangeId, shopId, skuId, activityId, activityWareId, skuShowName, bizType, requestId, status, userPin, userType, channelType, remark, pointNum, salePrice, payPrice, freightPrice, taxPrice, exchangeType, categoryId, wareType, createOrderTime, finishOrderTime, deliveryMode, payExpireTime, businessOrderId, orderType, linePrice, yn, created, createdBy, modified, modifiedBy, skuVersion);
    }
}