package com.jd.fin.pointmall.client.exchange.dto;

import java.util.Date;
import java.util.Map;

public class ExchangeOrderDTO {

    private static final long serialVersionUID = 4118731531285057949L;

    /**
     * 老兑换id
     */
    private String oldExchangeId;
    /**
     * 兑换记录ID
     */
    private String exchangeId;
    /**
     * 店铺Id
     */
    private Integer shopId;
    /**
     * 类型（活动商品兑换，非活动商品兑换）
     */
    private Integer type;
    /**
     * 状态
     */
    private Integer status;
    /**
     * 类目ID
     */
    private Long categoryId;
    /**
     * 类目名称
     */
    private String categoryName;
    /**
     * 活动ID
     */
    private String activityId;
    /**
     * 活动名称
     */
    private String activityName;
    /**
     * 商品sku
     */
    @Deprecated
    private String skuId;
    /**
     * 商品展示名称
     */
    @Deprecated
    private String skuShowName;
    /**
     * 商家ID
     */
    private Long venderId;
    /**
     * 商家名称
     */
    private String venderName;
    /**
     * 兑换数量
     */
    private Integer quantity;
    /**
     * 商品兑换积分
     */
    private Integer exchangeScore;
    /**
     * 商品主图
     */
    private String wareMainImg;
    /**
     * 用户pin
     */
    private String userPin;
    /**
     * 用户收货姓名
     */
    private String userName;
    /**
     * 用户联系方式
     */
    private String userPhone;
    /**
     * 用户收货地址
     */
    private String userAddress;
    /**
     * 物流公司编码
     */
    private String logisticsCompanyCode;
    /**
     * 物流公司名称
     */
    private String logisticsCompanyName;

    /**
     * 业务订单号
     */
    private String businessOrderId;

    /**
     * 物流运单号
     */
    private String logisticsOrderNum;
    /**
     * 兑换时间时间
     */
    private Date exchangeTime;

    /**
     * 商品展示名称
     */
    private String wareShowName;

    /**
     * 兑换商品类型: 1-实物，2-优惠券
     */
    private Integer exchangeWareType;
    /**
     * 商品业务ID,实物是skuId,券是batchID
     */
    private String wareBusinessId;
    /**
     * 配送方式：1-快递，2-自提
     */
    private Integer deliveryMode;


    /**
     * 扩展字段，用于存放各兑换商品类型的个性化字段
     */
    private Map<String, Object> wareExtMap;
    /**
     * 发货返回状态原因码Code
     */
    private String statusCauseCode;
    /**
     * 发货返回状态原因描述desc
     */
    private String statusCauseDesc;

    /**
     * 业务组:1-宠物小程序；2-品牌卡包；3-万家精挑好货；4-物流免费抢券；5-店铺会员
     */
    private Integer businessGroup;
    /**
     * 使用提醒
     */
    private String useReminderDesc;

    /**
     * 是否可以修改地址  - 默认不可以
     */
    private Boolean enableModifyAddress = false;

    /**
     * 1-京东系账户；2-非京东系账户
     */
    private Integer userType;

    /**
     * 支付类型:1-积分支付，2-混合支付，默认1
     */
    private Integer payType;

    /**
     * 支付渠道：1-京东、2-微信
     */
    private Integer payChannel;

    /**
     * 商户提供的唯一交易流水号（字母和数字）
     */
    private String payMerchantOrderId;

    /**
     * 京东支付交易订单号
     */
    private String payOrderId;

    /**
     * 金额 单位：分 数据库存储值
     */
    private Long payAmount;

    /**
     * 金额 单位：元  前端传参，展示使用该字段
     */
    private String payAmountStr;

    /**
     * 订单状态，"0":"建立";"1","处理中";"2","成功";"3","关闭";"4","失败"
     */
    private Integer payOrderStatus;

    /**
     * 订单创建时间
     */
    private Date payCreatedDate;

    /**
     * 订单支付时间
     */
    private Date payOrderDate;

    /**
     * 支付过期时间
     */
    private Date payExpireDate;

    /**
     * 撤销标识：0-不可撤销；1-可撤销
     */
    private Integer revokeFlag;

    /**
     * 需要跳转的收银台地址
     */
    private String payReturnUrl;

    /**
     * 商品子表主键
     */
    private Long wareId;

    /**
     * 核销状态 1:待核销  2:已核销  3:已过期
     */
    private Integer writeOffStatus;

    /**
     * 核销时间
     */
    private Date writeOffTime;

    /**
     * 核销截止时间
     */
    private Date writeOffEndTime;

    /**
     * 兑换单类型  1:普通单  2：核销单
     */
    private Integer exchangeOrderType;

    /**
     * 核销门店ID
     */
    private String writeOffCounterCode;

    /**
     * 核销门店名称
     */
    private String writeOffCounterName;

    /**
     * 自提地址,门店核销也会用到
     */
    private String selfMentionAddress;

    /**
     * 核销门店电话
     */
    private String writeOffCounterPhone;

    /**
     * 兑换活动规则
     */
    private String activityRuleDesc;

    /**
     * 是否可以取消订单  - 默认不可以
     */
    private Boolean enableCancel = false;

    /**
     * 更新时间
     */
    private Date modified;
    /**
     * 修改人
     */
    private String modifiedBy;

    /**
     * Erp订单支付链接
     */
    private String erpOrderPayUrl;

    /**
     * 是否需要操作积分
     */
    private Boolean needOptScore = true;

    /**
     * 划线价,类型为价格时单位为分
     */
    private Long linePrice;

    public String getExchangeId() {
        return exchangeId;
    }

    public void setExchangeId(String exchangeId) {
        this.exchangeId = exchangeId;
    }

    public Integer getType() {
        return type;
    }

    public void setType(Integer type) {
        this.type = type;
    }

    public Integer getStatus() {
        return status;
    }

    public void setStatus(Integer status) {
        this.status = status;
    }

    public Long getCategoryId() {
        return categoryId;
    }

    public void setCategoryId(Long categoryId) {
        this.categoryId = categoryId;
    }

    public String getCategoryName() {
        return categoryName;
    }

    public void setCategoryName(String categoryName) {
        this.categoryName = categoryName;
    }

    public String getActivityId() {
        return activityId;
    }

    public void setActivityId(String activityId) {
        this.activityId = activityId;
    }

    public String getActivityName() {
        return activityName;
    }

    public void setActivityName(String activityName) {
        this.activityName = activityName;
    }

    public String getSkuId() {
        return skuId;
    }

    public void setSkuId(String skuId) {
        this.skuId = skuId;
    }

    public String getSkuShowName() {
        return skuShowName;
    }

    public void setSkuShowName(String skuShowName) {
        this.skuShowName = skuShowName;
    }

    public String getVenderName() {
        return venderName;
    }

    public void setVenderName(String venderName) {
        this.venderName = venderName;
    }

    public String getBusinessOrderId() {
        return businessOrderId;
    }

    public void setBusinessOrderId(String businessOrderId) {
        this.businessOrderId = businessOrderId;
    }

    public Integer getQuantity() {
        return quantity;
    }

    public void setQuantity(Integer quantity) {
        this.quantity = quantity;
    }

    public Integer getExchangeScore() {
        return exchangeScore;
    }

    public void setExchangeScore(Integer exchangeScore) {
        this.exchangeScore = exchangeScore;
    }

    public Long getVenderId() {
        return venderId;
    }

    public void setVenderId(Long venderId) {
        this.venderId = venderId;
    }

    public String getWareMainImg() {
        return wareMainImg;
    }

    public void setWareMainImg(String wareMainImg) {
        this.wareMainImg = wareMainImg;
    }

    public String getUserPin() {
        return userPin;
    }

    public void setUserPin(String userPin) {
        this.userPin = userPin;
    }

    public Integer getUserType() {
        return userType;
    }

    public void setUserType(Integer userType) {
        this.userType = userType;
    }

    public String getUserName() {
        return userName;
    }

    public void setUserName(String userName) {
        this.userName = userName;
    }

    public String getUserPhone() {
        return userPhone;
    }

    public void setUserPhone(String userPhone) {
        this.userPhone = userPhone;
    }

    public String getUserAddress() {
        return userAddress;
    }

    public void setUserAddress(String userAddress) {
        this.userAddress = userAddress;
    }

    public String getLogisticsCompanyCode() {
        return logisticsCompanyCode;
    }

    public void setLogisticsCompanyCode(String logisticsCompanyCode) {
        this.logisticsCompanyCode = logisticsCompanyCode;
    }

    public String getLogisticsOrderNum() {
        return logisticsOrderNum;
    }

    public void setLogisticsOrderNum(String logisticsOrderNum) {
        this.logisticsOrderNum = logisticsOrderNum;
    }

    public Integer getShopId() {
        return shopId;
    }

    public void setShopId(Integer shopId) {
        this.shopId = shopId;
    }

    public Date getExchangeTime() {
        return exchangeTime;
    }

    public void setExchangeTime(Date exchangeTime) {
        this.exchangeTime = exchangeTime;
    }

    public String getLogisticsCompanyName() {
        return logisticsCompanyName;
    }

    public void setLogisticsCompanyName(String logisticsCompanyName) {
        this.logisticsCompanyName = logisticsCompanyName;
    }

    public String getWareShowName() {
        return wareShowName;
    }

    public void setWareShowName(String wareShowName) {
        this.wareShowName = wareShowName;
    }

    public Integer getExchangeWareType() {
        return exchangeWareType;
    }

    public void setExchangeWareType(Integer exchangeWareType) {
        this.exchangeWareType = exchangeWareType;
    }

    public String getWareBusinessId() {
        return wareBusinessId;
    }

    public void setWareBusinessId(String wareBusinessId) {
        this.wareBusinessId = wareBusinessId;
    }

    public Integer getDeliveryMode() {
        return deliveryMode;
    }

    public void setDeliveryMode(Integer deliveryMode) {
        this.deliveryMode = deliveryMode;
    }

    public Map<String, Object> getWareExtMap() {
        return wareExtMap;
    }

    public void setWareExtMap(Map<String, Object> wareExtMap) {
        this.wareExtMap = wareExtMap;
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

    public Integer getBusinessGroup() {
        return businessGroup;
    }

    public void setBusinessGroup(Integer businessGroup) {
        this.businessGroup = businessGroup;
    }

    public String getUseReminderDesc() {
        return useReminderDesc;
    }

    public void setUseReminderDesc(String useReminderDesc) {
        this.useReminderDesc = useReminderDesc;
    }

    public Boolean getEnableModifyAddress() {
        return enableModifyAddress;
    }

    public void setEnableModifyAddress(Boolean enableModifyAddress) {
        this.enableModifyAddress = enableModifyAddress;
    }

    public Integer getPayType() {
        return payType;
    }

    public void setPayType(Integer payType) {
        this.payType = payType;
    }

    public Integer getPayChannel() {
        return payChannel;
    }

    public void setPayChannel(Integer payChannel) {
        this.payChannel = payChannel;
    }

    public String getPayMerchantOrderId() {
        return payMerchantOrderId;
    }

    public void setPayMerchantOrderId(String payMerchantOrderId) {
        this.payMerchantOrderId = payMerchantOrderId;
    }

    public String getPayOrderId() {
        return payOrderId;
    }

    public void setPayOrderId(String payOrderId) {
        this.payOrderId = payOrderId;
    }

    public Long getPayAmount() {
        return payAmount;
    }

    public void setPayAmount(Long payAmount) {
        this.payAmount = payAmount;
    }

    public String getPayAmountStr() {
        return payAmountStr;
    }

    public void setPayAmountStr(String payAmountStr) {
        this.payAmountStr = payAmountStr;
    }

    public Integer getPayOrderStatus() {
        return payOrderStatus;
    }

    public void setPayOrderStatus(Integer payOrderStatus) {
        this.payOrderStatus = payOrderStatus;
    }

    public Date getPayCreatedDate() {
        return payCreatedDate;
    }

    public void setPayCreatedDate(Date payCreatedDate) {
        this.payCreatedDate = payCreatedDate;
    }

    public Date getPayOrderDate() {
        return payOrderDate;
    }

    public void setPayOrderDate(Date payOrderDate) {
        this.payOrderDate = payOrderDate;
    }

    public Date getPayExpireDate() {
        return payExpireDate;
    }

    public void setPayExpireDate(Date payExpireDate) {
        this.payExpireDate = payExpireDate;
    }

    public Integer getRevokeFlag() {
        return revokeFlag;
    }

    public void setRevokeFlag(Integer revokeFlag) {
        this.revokeFlag = revokeFlag;
    }

    public String getPayReturnUrl() {
        return payReturnUrl;
    }

    public void setPayReturnUrl(String payReturnUrl) {
        this.payReturnUrl = payReturnUrl;
    }

    public Long getWareId() {
        return wareId;
    }

    public void setWareId(Long wareId) {
        this.wareId = wareId;
    }

    public Integer getWriteOffStatus() {
        return writeOffStatus;
    }

    public void setWriteOffStatus(Integer writeOffStatus) {
        this.writeOffStatus = writeOffStatus;
    }

    public Date getWriteOffTime() {
        return writeOffTime;
    }

    public void setWriteOffTime(Date writeOffTime) {
        this.writeOffTime = writeOffTime;
    }

    public Date getWriteOffEndTime() {
        return writeOffEndTime;
    }

    public void setWriteOffEndTime(Date writeOffEndTime) {
        this.writeOffEndTime = writeOffEndTime;
    }

    public Integer getExchangeOrderType() {
        return exchangeOrderType;
    }

    public void setExchangeOrderType(Integer exchangeOrderType) {
        this.exchangeOrderType = exchangeOrderType;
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

    public String getSelfMentionAddress() {
        return selfMentionAddress;
    }

    public void setSelfMentionAddress(String selfMentionAddress) {
        this.selfMentionAddress = selfMentionAddress;
    }

    public String getWriteOffCounterPhone() {
        return writeOffCounterPhone;
    }

    public void setWriteOffCounterPhone(String writeOffCounterPhone) {
        this.writeOffCounterPhone = writeOffCounterPhone;
    }

    public String getActivityRuleDesc() {
        return activityRuleDesc;
    }

    public void setActivityRuleDesc(String activityRuleDesc) {
        this.activityRuleDesc = activityRuleDesc;
    }

    public Boolean getEnableCancel() {
        return enableCancel;
    }

    public void setEnableCancel(Boolean enableCancel) {
        this.enableCancel = enableCancel;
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

    public String getErpOrderPayUrl() {
        return erpOrderPayUrl;
    }

    public void setErpOrderPayUrl(String erpOrderPayUrl) {
        this.erpOrderPayUrl = erpOrderPayUrl;
    }

    public Boolean getNeedOptScore() {
        return needOptScore;
    }

    public void setNeedOptScore(Boolean needOptScore) {
        this.needOptScore = needOptScore;
    }

    public Long getLinePrice() {
        return linePrice;
    }

    public void setLinePrice(Long linePrice) {
        this.linePrice = linePrice;
    }

    public String getOldExchangeId() {
        return oldExchangeId;
    }

    public void setOldExchangeId(String oldExchangeId) {
        this.oldExchangeId = oldExchangeId;
    }
}
