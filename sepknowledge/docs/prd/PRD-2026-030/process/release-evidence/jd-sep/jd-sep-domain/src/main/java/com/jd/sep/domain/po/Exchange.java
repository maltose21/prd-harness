package com.jd.sep.domain.po;

import com.jd.sep.domain.util.BigDecimalUtil;
import lombok.Data;

import java.io.Serializable;
import java.math.BigDecimal;
import java.util.Date;
import java.util.Map;
import java.util.Objects;

/**
 * 兑换记录PO
 * Created by quhailong on 2018/6/14.
 */
@Data
public class Exchange implements Serializable {
    private static final long serialVersionUID = -418366360105379710L;

    /**
     * 主键
     */
    private Long id;
    /**
     * 业务类型
     */
    private Integer businessType;
    /**
     * UUID（唯一索引、防重索引、反查索引）
     */
    private String uuid;
    /**
     * 类型
     */
    private Integer type;
    /**
     * 状态
     */
    private Integer status;

    /**
     * 积分操作状态
     */
    private Integer scoreOptStatus;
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
    private Long activityId;
    /**
     * 活动名称
     */
    private String activityName;
    /**
     * 商品sku
     */
    @Deprecated
    private Long skuId;
    /**
     * 商品展示名称
     */
 //    private String skuShowName;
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
     * 商品子表主键
     */
    private Long wareId;
    /**
     * 兑换数量
     */
    private Integer quantity;
    /**
     * 商品兑换积分
     */
    private Integer exchangeScore;
    /**
     * erpOrderId;
     */
    private Long erpOrderId;
    /**
     * 积分兑换时的销售价（单位：元）
     */
    private BigDecimal salePrice;

    /**
     * 商家ID
     */
    private Long venderId;
    /**
     * 商家名称
     */
    private String venderName;
    /**
     * 商品主图
     */
    private String wareMainImg;
    /**
     * 用户pin
     */
    private String userPin;
    /**
     * 配送方式 领取方式：1-快递；2-自提
     */
    private Integer deliveryMode;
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
     * 用户收货地址
     */
    private String userAddressId;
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
    private String logisticsOrderNum;

    /**
     * 有效状态
     */
    private Integer yn;
    /**
     * 下单时间
     */
    private Date createOrderTime;
    /**
     * 兑换单完成时间
     */
    private Date finishOrderTime;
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
     * 兑换备注
     */
    private String remark;
    /**
     * 扩展字段
     */
    private String features;
    /**
     * userIp
     */
    private String userIp;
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
     *
     */
    private Integer businessGroup;
    /**
     * 使用提醒
     */
    private String useReminderDesc;

    /**
     * 四级地址id及名称
     */
    private Long provinceId;
    /**
     * 省名称
     */
    private String provinceName;
    /**
     * 市ID
     */
    private Long cityId;
    /**
     * 市名称
     */
    private String cityName;
    /**
     * 县ID
     */
    private Long countyId;
    /**
     * 县名称
     */
    private String countyName;
    /**
     * 镇ID
     */
    private Long townId;
    /**
     * 镇名称
     */
    private String townName;

    /**
     * 详细地址（四级地址之外的补充地址）
     */
    private String addressDetail;

    /**
     * 提交京东物流订单状态 1-未锁定 2-已锁定
     */
    private Integer eclpSubmitStatus;

    /**
     * 地址修改次数
     */
    private Integer addressModifyNum;

    /**
     * 最后一次地址修改时间, 没修改过是空值
     */
    private Date addressModifyTime;

    /**
     * 用户类型
     */
    private Integer userType;

    /**
     * 非京东系账号，地址编号
     */
    private Long addrCode;

    /**
     * 业务类型名称
     */
    private String businessTypeName;

    /**
     * 上级商户编码，-1 表示顶级商户
     */
    private Integer upperBusinessType;

    /**
     * 库存使用类型:1使用子库存,2使用总库存
     */
    private Integer stockType;

    /**
     * 父活动id
     */
    private Long parentActivityId;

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
     * 商户提供的唯一交易流水号（字母和数字）【退款】
     */
    private String payMerchantRefundOrderId;

    /**
     * 商户提供的唯一交易流水号（字母和数字）【撤销】
     */
    private String payMerchantRevokeOrderId;

    /**
     * 京东支付交易订单号
     */
    private String payOrderId;

    /**
     * 金额
     */
    private Long payAmount;

    /**
     * 退款金额,分
     */
    private Integer payRefundAmount;

    /**
     * 需要跳转的收银台地址
     */
    private String payReturnUrl;

    /**
     * 订单状态，"0":"待处理";"1","处理中";"2","成功";"3","关闭";"4","失败"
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
     * 订单生成时间，格式为“yyyyMMddHHmmss”
     */
    private String tradeTime;

    /**
     *兑换渠道：1,app 2,小程序 3,h5 4,其他
     */
    private Integer channelType;
    /**
     * 接收卡密信息的手机号
     */
    private String secretCodePhone;

    /**
     * 业务订单号
     */
    private String businessOrderId;
    /**
     * 订单类型1erp订单2sep订单
     */
    private Integer orderType;
    /**
     * 订单运费(单位：元)
     */
    private BigDecimal farePrice;
    /**
     * 下单扩展字段
     */
    private Map<String,String> extMap;

    /**
     * 核销状态 1:待核销  2:已核销  3:已过期
     */
    private Integer writeOffStatus;

    /**
     * 核销时间
     */
    private Date writeOffTime;
    /**
     * 订单表序号
     */
    private String tableIndex;
    /**
     * 操作积分时间
     */
    private Date operateScoreDate;

    /**
     * 核销门店CODE(外部门店ID)
     */
    private String writeOffCounterCode;

    /**
     * 核销门店名称
     */
    private String writeOffCounterName;

    /**
     * 门店活动商品ID
     */
    private Long activityCounterWareId;

    /**
     * 积分账号
     */
    private String scoreAccount;

    /**
     * 支付url
     */
    private String erpOrderPayUrl;

    /**
     * 订单税费(单位：元)
     */
    private BigDecimal taxAmount;

    /**
     * 划线价,类型为价格时单位为分
     */
    private Long linePrice;

    @Override
    public boolean equals(Object o) {
        if (this == o) {
            return true;
        }
        if (o == null || getClass() != o.getClass()) {
            return false;
        }
        Exchange exchange = (Exchange) o;
        return Objects.equals(id, exchange.id) &&
                Objects.equals(businessType, exchange.businessType) &&
                Objects.equals(uuid, exchange.uuid) &&
                Objects.equals(type, exchange.type) &&
                Objects.equals(status, exchange.status) &&
                Objects.equals(scoreOptStatus, exchange.scoreOptStatus) &&
                Objects.equals(categoryId, exchange.categoryId) &&
                Objects.equals(categoryName, exchange.categoryName) &&
                Objects.equals(activityId, exchange.activityId) &&
                Objects.equals(activityName, exchange.activityName) &&
                Objects.equals(skuId, exchange.skuId) &&
                Objects.equals(wareShowName, exchange.wareShowName) &&
                Objects.equals(exchangeWareType, exchange.exchangeWareType) &&
                Objects.equals(wareBusinessId, exchange.wareBusinessId) &&
                Objects.equals(wareId, exchange.wareId) &&
                Objects.equals(quantity, exchange.quantity) &&
                Objects.equals(exchangeScore, exchange.exchangeScore) &&
                Objects.equals(erpOrderId, exchange.erpOrderId) &&
                BigDecimalUtil.equals(salePrice, exchange.salePrice) &&
                Objects.equals(venderId, exchange.venderId) &&
                Objects.equals(venderName, exchange.venderName) &&
                Objects.equals(wareMainImg, exchange.wareMainImg) &&
                Objects.equals(userPin, exchange.userPin) &&
                Objects.equals(deliveryMode, exchange.deliveryMode) &&
                Objects.equals(userName, exchange.userName) &&
                Objects.equals(userPhone, exchange.userPhone) &&
                Objects.equals(userAddress, exchange.userAddress) &&
                Objects.equals(userAddressId, exchange.userAddressId) &&
                Objects.equals(logisticsCompanyCode, exchange.logisticsCompanyCode) &&
                Objects.equals(logisticsCompanyName, exchange.logisticsCompanyName) &&
                Objects.equals(logisticsOrderNum, exchange.logisticsOrderNum) &&
                Objects.equals(yn, exchange.yn) &&
                Objects.equals(createdBy, exchange.createdBy) &&
                Objects.equals(modifiedBy, exchange.modifiedBy) &&
                Objects.equals(remark, exchange.remark) &&
                Objects.equals(features, exchange.features) &&
                Objects.equals(userIp, exchange.userIp) &&
                Objects.equals(statusCauseCode, exchange.statusCauseCode) &&
                Objects.equals(statusCauseDesc, exchange.statusCauseDesc) &&
                Objects.equals(businessGroup, exchange.businessGroup) &&
                Objects.equals(useReminderDesc, exchange.useReminderDesc) &&
                Objects.equals(provinceId, exchange.provinceId) &&
                Objects.equals(provinceName, exchange.provinceName) &&
                Objects.equals(cityId, exchange.cityId) &&
                Objects.equals(cityName, exchange.cityName) &&
                Objects.equals(countyId, exchange.countyId) &&
                Objects.equals(countyName, exchange.countyName) &&
                Objects.equals(townId, exchange.townId) &&
                Objects.equals(townName, exchange.townName) &&
                Objects.equals(addressDetail, exchange.addressDetail) &&
                Objects.equals(eclpSubmitStatus, exchange.eclpSubmitStatus) &&
                Objects.equals(addressModifyNum, exchange.addressModifyNum) &&
                Objects.equals(addressModifyTime, exchange.addressModifyTime) &&
                Objects.equals(userType, exchange.userType) &&
                Objects.equals(addrCode, exchange.addrCode) &&
                Objects.equals(businessTypeName, exchange.businessTypeName) &&
                Objects.equals(upperBusinessType, exchange.upperBusinessType) &&
                Objects.equals(stockType, exchange.stockType) &&
                Objects.equals(parentActivityId, exchange.parentActivityId) &&
                Objects.equals(payType, exchange.payType) &&
                Objects.equals(payChannel, exchange.payChannel) &&
                Objects.equals(payMerchantOrderId, exchange.payMerchantOrderId) &&
                Objects.equals(payMerchantRefundOrderId, exchange.payMerchantRefundOrderId) &&
                Objects.equals(payMerchantRevokeOrderId, exchange.payMerchantRevokeOrderId) &&
                Objects.equals(payOrderId, exchange.payOrderId) &&
                Objects.equals(payAmount, exchange.payAmount) &&
                Objects.equals(payRefundAmount, exchange.payRefundAmount) &&
                Objects.equals(payReturnUrl, exchange.payReturnUrl) &&
                Objects.equals(payOrderStatus, exchange.payOrderStatus) &&
                Objects.equals(payCreatedDate, exchange.payCreatedDate) &&
                Objects.equals(payOrderDate, exchange.payOrderDate) &&
                Objects.equals(payExpireDate, exchange.payExpireDate) &&
                Objects.equals(tradeTime, exchange.tradeTime) &&
                Objects.equals(channelType, exchange.channelType) &&
                Objects.equals(secretCodePhone, exchange.secretCodePhone) &&
                Objects.equals(businessOrderId, exchange.businessOrderId) &&
                Objects.equals(orderType, exchange.orderType) &&
                BigDecimalUtil.equals(farePrice, exchange.farePrice) &&
                BigDecimalUtil.equals(taxAmount, exchange.taxAmount) &&
                Objects.equals(linePrice,exchange.linePrice);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id, businessType, uuid, type, status, activityId, userPin, userName, yn);
    }
}
