package com.jd.fin.pointmall.domain.exchange.bo;

import com.jd.fin.pointmall.enums.*;
import lombok.Data;

import java.math.BigDecimal;
import java.util.*;

@Data
public class ExchangeOrderBO {

    /**
     * 兑换单编号，使用DongSequence根据userPin生成，全局唯一
     */
    private String id;

    /**
     * 老库写的兑换单id，如果是老数据，是老库的兑换单表id，如果是新库数据，则与exchange_id字段相同
     */
    private String oldExchangeId;

    /**
     * 实名链接
     * @return
     */
    private String realNameVerificationReturnUrl;

    /**
     * 业务类型
     */
    private Integer shopId;

    /**
     * 商品ID
     */
    private String wareId;

    /**
     * 兑换商品id
     */
    private String skuId;

    /**
     * 活动id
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
     * 业务组code（编码），原busines_group表的group_code
     */
    private Integer bizType;

    /**
     * 请求id，用作幂等字段
     */
    private String requestId;

    /**
     * 兑换单状态
     */
    private ExchangeOrderStatus status;

    /**
     * 用户pin
     */
    private String userPin;

    /**
     * 用户类型：京东账号，非京东账号
     */
    private UserTypeEnum userType;

    /**
     * 渠道类型：app、小程序、h5、其他。
     */
    private ChannelTypeEnum channelType;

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
    private ExchangeTypeEnum exchangeType;

    /**
     * 兑换商品类型
     */
    private ExchangeWareTypeEnum wareType;

    /**
     * 类目id
     */
    private String categoryId;

    /**
     * 扩展字段
     */
    private ExchangeOrderExtInfoBO extInfo;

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
    private DeliveryModeEnum deliveryMode;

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

    /**
     * 商品版本
     */
    private String skuVersion;

    /**
     * 兑换限制
     */
    private List<ExchangeOrderLimitBO> exchangeLimitList;

    /**
     * 兑换地址
     */
    private ExchangeOrderLogisticsBO exchangeLogistics;

    /**
     * 兑换操作记录
     */
    private List<ExchangeOrderOperateBO> exchangeOperateList;

    /**
     * 兑换支付记录
     */
    private ExchangeOrderPayBO exchangePay;

    /**
     * 兑换log
     */
    private List<ExchangeOrderLogBO> exchangeOrderLogList;

    /**
     * 订单类型
     * */
    private OrderTypeEnum orderType;

    /**
     * 商家ID
     */
    private Long venderId;

    /**
     * 业务订单id
     * */
    private String businessOrderId;

    /**
     * 商品主图
     */
    private String wareMainImg;

    /**
     * 划线价
     */
    private BigDecimal linePrice;


    /**
     * 兑换单取消标记
     * */
    private boolean cancelIdempotentFlag = false;
    /**
     * 根据操作类型获取对应日志记录
     * @param operateType
     * @return
     */
    public ExchangeOrderLogBO queryExchangeOrderLogByOperateType(ExchangeLogOperateTypeEnum operateType) {
        if (Objects.isNull(exchangeOrderLogList)) {
            exchangeOrderLogList = new ArrayList<>();
        }
        for (ExchangeOrderLogBO exchangeOrderLog : exchangeOrderLogList) {
            if (Objects.equals(exchangeOrderLog.getOperateType().getCode(), operateType.getCode())) {
                return exchangeOrderLog;
            }
        }
        return null;
    }

    /**
     * 根据操作类型获取对应操作记录
     * @param operateType
     * @return
     */
    public ExchangeOrderOperateBO queryExchangeOrderOperateByOperateTypeAndStatus(ExchangeOperateTypeEnum operateType, OperateStatusEnum operateStatus) {
        if (Objects.isNull(exchangeOperateList)) {
            exchangeOperateList = new ArrayList<>();
        }
        for (ExchangeOrderOperateBO exchangeOrderOperateBO : exchangeOperateList) {
            if (Objects.equals(exchangeOrderOperateBO.getOperateType().getCode(), operateType.getCode())
            && Objects.equals(exchangeOrderOperateBO.getStatus().getCodeStr(), operateStatus.getCodeStr())) {
                return exchangeOrderOperateBO;
            }
        }
        return null;
    }


    /**
     * 是否可以跳过取消兑换
     * */
    public  boolean isSkipCancelExchange() {
        return cancelIdempotentFlag;
    }
}
