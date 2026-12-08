package com.jd.sep.api.param;

import com.jd.sep.api.param.base.BaseParam;

import java.io.Serializable;
import java.math.BigDecimal;
import java.util.List;
import java.util.Map;

/**
 * Created by wangxiaodi1 on 2018/6/20.
 */
public class ExchangeWareParam extends BaseParam implements Serializable {

    private static final long serialVersionUID = 5430799863423170148L;
    /**
     * UUID（请求唯一标识、防重索引、反查索引）
     */
    private String uuid;
    /**
     * 活动ID
     */
    private Long activityId;
    /**
     * 类型（活动商品兑换，非活动商品兑换）
     */
    private Integer type;
    /**
     * 商品sku
     */
    @Deprecated
    private Long skuId;
    /**
     * 兑换数量
     */
    private Integer quantity;
    /**
     * 商品兑换积分
     *
     * 不要以传入的积分值为准
     */
    @Deprecated
    private Integer exchangeScore;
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
     * 兑换备注
     */
    private String remark;
    /**
     * 兑换商品类型，默认1-实物
     */
    private Integer exchangeWareType = 1;
    /**
     * 商品业务id，如skuId,优惠券批次等
     */
    private String wareBusinessId;

    /**
     * 一级地址
     */
    private Integer provinceId;
    /**
     * 二级地址
     */
    private Integer cityId;
    /**
     * 三级地址
     */
    private Integer countyId;
    /**
     * 四级地址
     */
    private Integer townId;
    /**
     * 详细地址
     */
    private String addressDetail;
    /**
     * 领取方式
     */
    private Integer deliveryMode=1;

    /**
     * userIp
     * @return
     */
    private String userIp;

    /**
     * userType
     */
    private Integer userType;

    private Long addrCode;

    /**
     * 总库存的活动商品id
     */
    private Long activityWareId;
    /**
     * 总库存的活动商品id
     */
    private Long parentActivityWareId;
    /**
     * 父活动ID
     */
    private Long parentActivityId;
    /**
     * 库存使用类型:1使用子库存,2使用总库存
     */
    private Integer stockType;

    /**
     *上级商户编码，null 表示顶级商户
     */
    private Integer upperBusinessType;

    /**
     * 无须履约
     * 只下单不发货，用于项目融合，双写阶段，只在一个系统中履约
     * 1确认无须履约   null 或 0 需要履约
     */
    private Integer doNotPerformance = 0;

    /**
     * 兑换渠道：1,app 2,小程序 3,h5 4,其他
     */
    private Integer channelType;
    /**
     * 扩展字段，用于存放个性化字段
     */
    private Map<String, Object> extMap;

    /**
     * 商品id（主键）
     */
    private Long wareId;

    /**
     * 接收卡密信息的手机号
     */
    private String secretCodePhone;

    /**
     * 订单类型 1erp订单 2sep订单
     */
    private Integer orderType;

    /**
     * 短信验证码
     */
    private String messageCode;

    /**
     * 订单运费(单位：元)
     */
    private BigDecimal farePrice;
    /**
     * 必填 客户端类型，传入：m、android、apple
     */
    private String jdOrderClient;
    /**
     * 必填 客户端ip地址
     */
    private String jdOrderIp;

    /**
     * 优惠券
     */
    private List<String> couponIds;

    /**
     * 优惠券减免金额
     */
    private BigDecimal couponAmount;

    /**
     * 宙斯传入，需业务校验
     */
    private Long venderId;

    /**
     * 业务分组
     */
    private Integer businessGroup;

    /**
     * 业务商家ID,联系积分商城相关人员获取具体值
     * 业务商家ID（32位可用，删除时拼接_主键） se_business 表 out_business_id
     */
    private String outBusinessId;

    /**
     * 卡号
     */
    private String cardNumber;

    /**
     * 核销门店CODE
     */
    private String writeOffCounterCode;

    /**
     * 兑换资格码
     */
    private String exchangeTicket;

     /**
     * 业务类型
     */
    private Integer businessType;


    /**
     * 非必传 用于区分订单来源
     */
    private String sourceCode;

    /**
     * 用户访问的客户端
     */
    private Integer userAgentId;

    /**
     * 设备信息（SOA链路参数透传）
     */
    private DeviceInfoDTO deviceInfoDTO;

    /**
     * plus运费减免金额
     */
    private BigDecimal rightTotalAmount;

    /**
     * 需要经过流量厂的许可
     * RSA加密数据（Base64编码）
     * 加密内容：pin_activityId_timestamp
     */
    private String sourceTicket;

    public String getUuid() {
        return uuid;
    }

    public void setUuid(String uuid) {
        this.uuid = uuid;
    }

    public Long getActivityId() {
        return activityId;
    }

    public void setActivityId(Long activityId) {
        this.activityId = activityId;
    }

    public Integer getType() {
        return type;
    }

    public void setType(Integer type) {
        this.type = type;
    }

    public Long getSkuId() {
        return skuId;
    }

    public void setSkuId(Long skuId) {
        this.skuId = skuId;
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

    public String getUserPin() {
        return userPin;
    }

    public void setUserPin(String userPin) {
        this.userPin = userPin;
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

    public String getRemark() {
        return remark;
    }

    public void setRemark(String remark) {
        this.remark = remark;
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

    public Integer getProvinceId() {
        return provinceId;
    }

    public void setProvinceId(Integer provinceId) {
        this.provinceId = provinceId;
    }

    public Integer getCityId() {
        return cityId;
    }

    public void setCityId(Integer cityId) {
        this.cityId = cityId;
    }

    public Integer getCountyId() {
        return countyId;
    }

    public void setCountyId(Integer countyId) {
        this.countyId = countyId;
    }

    public Integer getTownId() {
        return townId;
    }

    public void setTownId(Integer townId) {
        this.townId = townId;
    }

    public String getAddressDetail() {
        return addressDetail;
    }

    public void setAddressDetail(String addressDetail) {
        this.addressDetail = addressDetail;
    }

    public Integer getDeliveryMode() {
        return deliveryMode;
    }

    public void setDeliveryMode(Integer deliveryMode) {
        this.deliveryMode = deliveryMode;
    }

    public String getUserIp() {
        return userIp;
    }

    public void setUserIp(String userIp) {
        this.userIp = userIp;
    }

    public Integer getUserType() {
        return userType;
    }

    public void setUserType(Integer userType) {
        this.userType = userType;
    }

    public Long getAddrCode() {
        return addrCode;
    }

    public void setAddrCode(Long addrCode) {
        this.addrCode = addrCode;
    }


    public Long getActivityWareId() {
        return activityWareId;
    }

    public void setActivityWareId(Long activityWareId) {
        this.activityWareId = activityWareId;
    }

    public Long getParentActivityWareId() {
        return parentActivityWareId;
    }

    public void setParentActivityWareId(Long parentActivityWareId) {
        this.parentActivityWareId = parentActivityWareId;
    }

    public Long getParentActivityId() {
        return parentActivityId;
    }

    public void setParentActivityId(Long parentActivityId) {
        this.parentActivityId = parentActivityId;
    }

    public Integer getStockType() {
        return stockType;
    }

    public void setStockType(Integer stockType) {
        this.stockType = stockType;
    }

    public Integer getUpperBusinessType() {
        return upperBusinessType;
    }

    public void setUpperBusinessType(Integer upperBusinessType) {
        this.upperBusinessType = upperBusinessType;
    }

    public Integer getDoNotPerformance() {
        return doNotPerformance;
    }

    public void setDoNotPerformance(Integer doNotPerformance) {
        this.doNotPerformance = doNotPerformance;
    }

    public Integer getChannelType() {
        return channelType;
    }

    public void setChannelType(Integer channelType) {
        this.channelType = channelType;
    }

    public Map<String, Object> getExtMap() {
        return extMap;
    }

    public void setExtMap(Map<String, Object> extMap) {
        this.extMap = extMap;
    }

    public Long getWareId() {
        return wareId;
    }

    public void setWareId(Long wareId) {
        this.wareId = wareId;
    }

    public String getSecretCodePhone() {
        return secretCodePhone;
    }

    public void setSecretCodePhone(String secretCodePhone) {
        this.secretCodePhone = secretCodePhone;
    }

    public Integer getOrderType() {
        return orderType;
    }

    public void setOrderType(Integer orderType) {
        this.orderType = orderType;
    }

    public String getMessageCode() {
        return messageCode;
    }

    public void setMessageCode(String messageCode) {
        this.messageCode = messageCode;
    }

    public BigDecimal getFarePrice() {
        return farePrice;
    }

    public void setFarePrice(BigDecimal farePrice) {
        this.farePrice = farePrice;
    }

    public String getJdOrderClient() {
        return jdOrderClient;
    }

    public void setJdOrderClient(String jdOrderClient) {
        this.jdOrderClient = jdOrderClient;
    }

    public String getJdOrderIp() {
        return jdOrderIp;
    }

    public void setJdOrderIp(String jdOrderIp) {
        this.jdOrderIp = jdOrderIp;
    }

    public List<String> getCouponIds() {
        return couponIds;
    }

    public void setCouponIds(List<String> couponIds) {
        this.couponIds = couponIds;
    }

    public BigDecimal getCouponAmount() {
        return couponAmount;
    }

    public void setCouponAmount(BigDecimal couponAmount) {
        this.couponAmount = couponAmount;
    }

    public Long getVenderId() {
        return venderId;
    }

    public void setVenderId(Long venderId) {
        this.venderId = venderId;
    }

    public Integer getBusinessGroup() {
        return businessGroup;
    }

    public void setBusinessGroup(Integer businessGroup) {
        this.businessGroup = businessGroup;
    }

    public String getOutBusinessId() {
        return outBusinessId;
    }

    public void setOutBusinessId(String outBusinessId) {
        this.outBusinessId = outBusinessId;
    }

    public String getCardNumber() {
        return cardNumber;
    }

    public void setCardNumber(String cardNumber) {
        this.cardNumber = cardNumber;
    }

    public String getWriteOffCounterCode() {
        return writeOffCounterCode;
    }

    public void setWriteOffCounterCode(String writeOffCounterCode) {
        this.writeOffCounterCode = writeOffCounterCode;
    }

    public String getExchangeTicket() {
        return exchangeTicket;
    }

    public void setExchangeTicket(String exchangeTicket) {
        this.exchangeTicket = exchangeTicket;
    }

    public Integer getBusinessType() {
        return businessType;
    }

    public void setBusinessType(Integer businessType) {
        this.businessType = businessType;
    }

    public String getSourceCode() {
        return sourceCode;
    }

    public void setSourceCode(String sourceCode) {
        this.sourceCode = sourceCode;
    }

    public Integer getUserAgentId() {
        return userAgentId;
    }

    public void setUserAgentId(Integer userAgentId) {
        this.userAgentId = userAgentId;
    }

    public DeviceInfoDTO getDeviceInfoDTO() {
        return deviceInfoDTO;
    }

    public void setDeviceInfoDTO(DeviceInfoDTO deviceInfoDTO) {
        this.deviceInfoDTO = deviceInfoDTO;
    }

    public BigDecimal getRightTotalAmount() {
        return rightTotalAmount;
    }

    public void setRightTotalAmount(BigDecimal rightTotalAmount) {
        this.rightTotalAmount = rightTotalAmount;
    }

    public String getSourceTicket() {
        return sourceTicket;
    }

    public void setSourceTicket(String sourceTicket) {
        this.sourceTicket = sourceTicket;
    }
}
