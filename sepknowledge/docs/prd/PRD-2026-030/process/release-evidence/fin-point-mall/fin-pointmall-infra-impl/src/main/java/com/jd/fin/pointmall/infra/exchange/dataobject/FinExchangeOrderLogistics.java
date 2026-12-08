package com.jd.fin.pointmall.infra.exchange.dataobject;

import java.io.Serializable;
import java.util.Date;
import java.util.Objects;

/**
 * @description 兑换单物流信息
 * @author zhuchangqing5
 * @date 2025-07-26
 */
public class FinExchangeOrderLogistics implements Serializable {

    private static final long serialVersionUID = 1L;

    /**
     * 兑换权益业务id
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
     * 用户名字
     */
    private String userName;

    /**
     * 用户联系方式
     */
    private String userPhoneIndex;

    /**
     * 用户联系方式
     */
    private String userPhoneEncrypt;

    /**
     * 用户收货地址id
     */
    private String userAddressId;

    /**
     * 用户收货地址
     */
    private String userAddressEncrypt;

    /**
     * 省ID
     */
    private Long provinceId;

    /**
     * 省名称
     */
    private String provinceName;

    /**
     * 市id
     */
    private Long cityId;

    /**
     * 市名称
     */
    private String cityName;

    /**
     * 县id
     */
    private Long countyId;

    /**
     * 县名称
     */
    private String countyName;

    /**
     * 镇id
     */
    private Long townId;

    /**
     * 镇名称
     */
    private String townName;

    /**
     * 详情地址
     */
    private String addressDetail;

    /**
     * 提交京东物流订单状态：未锁定、已锁定
     */
    private String eclpSubmitStatus;

    /**
     * 物流公司编码
     */
    private String logisticsCompanyCode;

    /**
     * 物流公司名称
     */
    private String logisticsCompanyName;

    /**
     * 物流运单号
     */
    private String logisticsOrderNumIndex;

    /**
     * 物流运单号
     */
    private String logisticsOrderNumEncrypt;

    /**
     * 外部用户地址表id，非京东系账户才有值
     */
    private Long addrCode;

    /**
     * 地址修改次数
     */
    private Integer addressModifyNum;

    /**
     * 地址修改时间
     */
    private Date addressModifyTime;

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

    /**
     * 详情地址加密
     */
    private String addressDetailEncrypt;


    public FinExchangeOrderLogistics() {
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

    public String getUserName() {
        return userName;
    }

    public void setUserName(String userName) {
        this.userName = userName;
    }

    public String getUserPhoneIndex() {
        return userPhoneIndex;
    }

    public void setUserPhoneIndex(String userPhoneIndex) {
        this.userPhoneIndex = userPhoneIndex;
    }

    public String getUserPhoneEncrypt() {
        return userPhoneEncrypt;
    }

    public void setUserPhoneEncrypt(String userPhoneEncrypt) {
        this.userPhoneEncrypt = userPhoneEncrypt;
    }

    public String getUserAddressId() {
        return userAddressId;
    }

    public void setUserAddressId(String userAddressId) {
        this.userAddressId = userAddressId;
    }

    public String getUserAddressEncrypt() {
        return userAddressEncrypt;
    }

    public void setUserAddressEncrypt(String userAddressEncrypt) {
        this.userAddressEncrypt = userAddressEncrypt;
    }

    public Long getProvinceId() {
        return provinceId;
    }

    public void setProvinceId(Long provinceId) {
        this.provinceId = provinceId;
    }

    public String getProvinceName() {
        return provinceName;
    }

    public void setProvinceName(String provinceName) {
        this.provinceName = provinceName;
    }

    public Long getCityId() {
        return cityId;
    }

    public void setCityId(Long cityId) {
        this.cityId = cityId;
    }

    public String getCityName() {
        return cityName;
    }

    public void setCityName(String cityName) {
        this.cityName = cityName;
    }

    public Long getCountyId() {
        return countyId;
    }

    public void setCountyId(Long countyId) {
        this.countyId = countyId;
    }

    public String getCountyName() {
        return countyName;
    }

    public void setCountyName(String countyName) {
        this.countyName = countyName;
    }

    public Long getTownId() {
        return townId;
    }

    public void setTownId(Long townId) {
        this.townId = townId;
    }

    public String getTownName() {
        return townName;
    }

    public void setTownName(String townName) {
        this.townName = townName;
    }

    public String getAddressDetail() {
        return addressDetail;
    }

    public void setAddressDetail(String addressDetail) {
        this.addressDetail = addressDetail;
    }

    public String getEclpSubmitStatus() {
        return eclpSubmitStatus;
    }

    public void setEclpSubmitStatus(String eclpSubmitStatus) {
        this.eclpSubmitStatus = eclpSubmitStatus;
    }

    public String getLogisticsCompanyCode() {
        return logisticsCompanyCode;
    }

    public void setLogisticsCompanyCode(String logisticsCompanyCode) {
        this.logisticsCompanyCode = logisticsCompanyCode;
    }

    public String getLogisticsCompanyName() {
        return logisticsCompanyName;
    }

    public void setLogisticsCompanyName(String logisticsCompanyName) {
        this.logisticsCompanyName = logisticsCompanyName;
    }

    public String getLogisticsOrderNumIndex() {
        return logisticsOrderNumIndex;
    }

    public void setLogisticsOrderNumIndex(String logisticsOrderNumIndex) {
        this.logisticsOrderNumIndex = logisticsOrderNumIndex;
    }

    public String getLogisticsOrderNumEncrypt() {
        return logisticsOrderNumEncrypt;
    }

    public void setLogisticsOrderNumEncrypt(String logisticsOrderNumEncrypt) {
        this.logisticsOrderNumEncrypt = logisticsOrderNumEncrypt;
    }

    public Long getAddrCode() {
        return addrCode;
    }

    public void setAddrCode(Long addrCode) {
        this.addrCode = addrCode;
    }

    public Integer getAddressModifyNum() {
        return addressModifyNum;
    }

    public void setAddressModifyNum(Integer addressModifyNum) {
        this.addressModifyNum = addressModifyNum;
    }

    public Date getAddressModifyTime() {
        return addressModifyTime;
    }

    public void setAddressModifyTime(Date addressModifyTime) {
        this.addressModifyTime = addressModifyTime;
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

    public String getAddressDetailEncrypt() {
        return addressDetailEncrypt;
    }

    public void setAddressDetailEncrypt(String addressDetailEncrypt) {
        this.addressDetailEncrypt = addressDetailEncrypt;
    }

    @Override
    public boolean equals(Object o) {
        if (o == null || getClass() != o.getClass()) return false;
        FinExchangeOrderLogistics that = (FinExchangeOrderLogistics) o;
        return Objects.equals(userPin, that.userPin)
                && Objects.equals(shopId, that.shopId)
                && Objects.equals(userName, that.userName)
                && Objects.equals(userPhoneIndex, that.userPhoneIndex)
                && Objects.equals(userPhoneEncrypt, that.userPhoneEncrypt)
                && Objects.equals(userAddressId, that.userAddressId)
                && Objects.equals(userAddressEncrypt, that.userAddressEncrypt)
                && Objects.equals(provinceId, that.provinceId)
                && Objects.equals(provinceName, that.provinceName)
                && Objects.equals(cityId, that.cityId)
                && Objects.equals(cityName, that.cityName)
                && Objects.equals(countyId, that.countyId)
                && Objects.equals(countyName, that.countyName)
                && Objects.equals(townId, that.townId)
                && Objects.equals(townName, that.townName)
                && Objects.equals(addressDetail, that.addressDetail)
                && Objects.equals(eclpSubmitStatus, that.eclpSubmitStatus)
                && Objects.equals(logisticsCompanyCode, that.logisticsCompanyCode)
                && Objects.equals(logisticsCompanyName, that.logisticsCompanyName)
                && Objects.equals(logisticsOrderNumIndex, that.logisticsOrderNumIndex)
                && Objects.equals(logisticsOrderNumEncrypt, that.logisticsOrderNumEncrypt)
                && Objects.equals(addrCode, that.addrCode)
                && Objects.equals(addressModifyNum, that.addressModifyNum)
                && Objects.equals(yn, that.yn)
                && Objects.equals(createdBy, that.createdBy)
                && Objects.equals(modifiedBy, that.modifiedBy)
                && Objects.equals(addressDetailEncrypt, that.addressDetailEncrypt);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id, exchangeOrderId, userPin, shopId, userName, userPhoneIndex, userPhoneEncrypt, userAddressId, userAddressEncrypt, provinceId, provinceName, cityId, cityName, countyId, countyName, townId, townName, addressDetail, eclpSubmitStatus, logisticsCompanyCode, logisticsCompanyName, logisticsOrderNumIndex, logisticsOrderNumEncrypt, addrCode, addressModifyNum, addressModifyTime, yn, created, createdBy, modified, modifiedBy);
    }
}