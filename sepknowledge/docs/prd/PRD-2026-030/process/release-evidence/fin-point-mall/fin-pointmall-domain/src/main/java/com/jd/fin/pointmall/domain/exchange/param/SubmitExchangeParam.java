package com.jd.fin.pointmall.domain.exchange.param;

import com.jd.fin.pointmall.enums.DeliveryModeEnum;

import java.math.BigDecimal;
import java.util.List;

public class SubmitExchangeParam {

    /**
     * UUID（请求唯一标识、防重索引、反查索引）
     */
    private String requestId;

    /**
     * 店铺id = 老项目中的 int businessType
     */
    private String shopId;
    /**
     * 活动ID
     */
    private Long activityId;
    /**
     * 总库存的活动商品id
     */
    private Long activityWareId;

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

    /**
     * 用户pin
     */
    private String userPin;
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
     * 兑换数量
     */
    private Integer quantity;

    /**
     * 领取方式
     */
    private Integer deliveryMode = DeliveryModeEnum.EXPRESS_DELIVERY.getCode();

    /**
     * 用户收货姓名
     */
    private String userName;
    /**
     * 用户联系方式
     */
    private String userPhone;


    /**
     * 地址ID
     */
    private Long addrCode;

    /**
     * 订单运费(单位：元)
     */
    private BigDecimal farePrice;

    /**
     * 优惠券减免金额
     */
    private BigDecimal couponAmount;

    /**
     * 接收卡密信息的手机号
     */
    private String secretCodePhone;

    /**
     * 订单税费(单位：元)
     */
    private BigDecimal taxAmount;

    /**
     * 订单类型 1erp订单 2sep订单
     */
    private Integer orderType;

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
     * 类型（活动商品兑换，非活动商品兑换）
     */
    private Integer type;

    /**
     * 兑换商品类型，默认1-实物
     */
    private Integer exchangeWareType;

    /**
     * 商品业务id，如skuId,优惠券批次等
     */
    private String wareBusinessId;

    /**
     * 优惠券
     */
    private List<String> couponIds;

    /**
     * 父活动id
     */
    private Long parentActivityId;

    /**
     * skuId
     */
    private Long skuId;

    /**
     * 库存使用类型:1使用子库存,2使用总库存
     */
    private Integer stockType;

    /**
     *上级商户编码，null 表示顶级商户
     */
    private Integer upperBusinessType;

    /**
     * 兑换渠道：1,app 2,小程序 3,h5 4,其他
     */
    private Integer channelType;
    /**
     * userIp
     */
    private String userIp;
    /**
     * plus运费减免金额
     */
    private BigDecimal rightTotalAmount;
    /**
     * 是否为plus用户
     */
    private boolean isPlusUser = false;
    /**
     * 是否全球购
     */
    private boolean isOverseaPurchase = false;
    /**
     * 短信验证码
     */
    private String messageCode;

    /**
     * 必填 客户端类型，传入：m、android、apple
     */
    private String jdOrderClient;
    /**
     * 必填 客户端ip地址
     */
    private String jdOrderIp;



    public Integer getChannelType() {
        return channelType;
    }

    public void setChannelType(Integer channelType) {
        this.channelType = channelType;
    }

    public BigDecimal getTaxAmount() {
        return taxAmount;
    }

    public void setTaxAmount(BigDecimal taxAmount) {
        this.taxAmount = taxAmount;
    }

    public String getRequestId() {
        return requestId;
    }

    public void setRequestId(String requestId) {
        this.requestId = requestId;
    }

    public BigDecimal getFarePrice() {
        return farePrice;
    }

    public BigDecimal getCouponAmount() {
        return couponAmount;
    }

    public void setCouponAmount(BigDecimal couponAmount) {
        this.couponAmount = couponAmount;
    }

    public void setFarePrice(BigDecimal farePrice) {
        this.farePrice = farePrice;
    }

    public Long getActivityId() {
        return activityId;
    }

    public void setActivityId(Long activityId) {
        this.activityId = activityId;
    }

    public Long getActivityWareId() {
        return activityWareId;
    }

    public Long getAddrCode() {
        return addrCode;
    }

    public void setAddrCode(Long addrCode) {
        this.addrCode = addrCode;
    }

    public void setActivityWareId(Long activityWareId) {
        this.activityWareId = activityWareId;
    }

    public String getUserPin() {
        return userPin;
    }

    public void setUserPin(String userPin) {
        this.userPin = userPin;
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

    public String getShopId() {
        return shopId;
    }

    public void setShopId(String shopId) {
        this.shopId = shopId;
    }

    public Integer getQuantity() {
        return quantity;
    }

    public void setQuantity(Integer quantity) {
        this.quantity = quantity;
    }

    public Integer getDeliveryMode() {
        return deliveryMode;
    }

    public void setDeliveryMode(Integer deliveryMode) {
        this.deliveryMode = deliveryMode;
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

    public String getSecretCodePhone() {
        return secretCodePhone;
    }

    public void setSecretCodePhone(String secretCodePhone) {
        this.secretCodePhone = secretCodePhone;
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


    public Integer getOrderType() {
        return orderType;
    }

    public void setOrderType(Integer orderType) {
        this.orderType = orderType;
    }

    public Integer getType() {
        return type;
    }

    public void setType(Integer type) {
        this.type = type;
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

    public List<String> getCouponIds() {
        return couponIds;
    }

    public void setCouponIds(List<String> couponIds) {
        this.couponIds = couponIds;
    }

    public DeviceInfoDTO getDeviceInfoDTO() {
        return deviceInfoDTO;
    }

    public void setDeviceInfoDTO(DeviceInfoDTO deviceInfoDTO) {
        this.deviceInfoDTO = deviceInfoDTO;
    }

    public Long getParentActivityId() {
        return parentActivityId;
    }

    public void setParentActivityId(Long parentActivityId) {
        this.parentActivityId = parentActivityId;
    }

    public Long getSkuId() {
        return skuId;
    }

    public void setSkuId(Long skuId) {
        this.skuId = skuId;
    }

    public BigDecimal getRightTotalAmount() {
        return rightTotalAmount;
    }

    public void setRightTotalAmount(BigDecimal rightTotalAmount) {
        this.rightTotalAmount = rightTotalAmount;
    }


    public boolean isPlusUser() {
        return isPlusUser;
    }

    public void setPlusUser(boolean plusUser) {
        isPlusUser = plusUser;
    }

    public boolean isOverseaPurchase() {
        return isOverseaPurchase;
    }

    public void setOverseaPurchase(boolean overseaPurchase) {
        isOverseaPurchase = overseaPurchase;
    }

    public String getUserIp() {
        return userIp;
    }

    public void setUserIp(String userIp) {
        this.userIp = userIp;
    }

    public String getMessageCode() {
        return messageCode;
    }

    public void setMessageCode(String messageCode) {
        this.messageCode = messageCode;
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
}
