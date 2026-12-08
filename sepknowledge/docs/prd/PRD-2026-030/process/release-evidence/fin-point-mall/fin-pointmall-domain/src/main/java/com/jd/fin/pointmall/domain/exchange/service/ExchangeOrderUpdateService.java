package com.jd.fin.pointmall.domain.exchange.service;

import com.alibaba.fastjson.JSON;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.domain.exchange.bo.*;
import com.jd.fin.pointmall.domain.exchange.param.SubmitExchangeParam;
import com.jd.fin.pointmall.domain.exchange.repository.ExchangeOrderLimitRepository;
import com.jd.fin.pointmall.domain.exchange.repository.ExchangeOrderRepository;
import com.jd.fin.pointmall.domain.exchange.saga.submit.SubmitExchangeContext;
import com.jd.fin.pointmall.domain.exchange.saga.submit.SubmitSagaContextHelper;
import com.jd.fin.pointmall.domain.third.address.bo.AddressBO;
import com.jd.fin.pointmall.domain.third.address.service.FrequentUsedAddressService;
import com.jd.fin.pointmall.domain.ware.service.WareBusinessService;
import com.jd.fin.pointmall.enums.*;
import com.jd.fin.pointmall.exception.BizExceptionFactory;
import com.jd.fin.pointmall.infra.common.GatewayResult;
import com.jd.fin.pointmall.infra.dongdal.PointmallSequence;
import com.jd.fin.pointmall.infra.rights.dataobject.SendRightsResult;
import com.jd.fin.pointmall.infra.score.dataobject.DeductPointResult;
import com.jd.tx.common.domain.BusinessContext;
import lombok.extern.slf4j.Slf4j;
import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.math.BigDecimal;
import java.util.*;

@Slf4j
@Service
public class ExchangeOrderUpdateService {
    private final DongLogger logger = DongLogger.getLogger(ExchangeOrderUpdateService.class);

    @Resource
    private ExchangeOrderRepository exchangeOrderRepository;

    @Resource
    private ExchangeOrderLimitRepository exchangeOrderLimitRepository;

    @Resource
    private PointmallSequence pointmallSequence;

    @Resource
    private ExchangeOrderLogService exchangeOrderLogService;

    @Resource
    private FrequentUsedAddressService frequentUsedAddressService;

    @Resource
    private WareBusinessService wareBusinessService;

    /**
     * 兑换单兑换成功
     */
    public void produceSuccess(BusinessContext businessContext) {
        SubmitExchangeContext context = SubmitSagaContextHelper.getSubmitExchangeContext(businessContext);
        ActivityBO activity = SubmitSagaContextHelper.getActivity(businessContext);
        ActivityWareBO activityWare = SubmitSagaContextHelper.getActivityWare(businessContext);
        WareBaseBO ware = SubmitSagaContextHelper.getWare(businessContext);
        ExchangeOrderBO exchangeOrderBO = context.getExchangeOrderBO();
        // 获取店铺信息
        ShopBo shop = SubmitSagaContextHelper.getShop(businessContext);
        exchangeOrderBO.setBusinessOrderId(context.getSendRightsGatewayResult().getData().getBusinessOrderId());
        // 构建pay表 积分--已扣减、权益--已发放
        ExchangeOrderPayBO exchangeOrderPayBO = buildExchangeOrderPayBO(context, activity);
        exchangeOrderBO.setExchangePay(exchangeOrderPayBO);
        // 组装log日志集合
        List<ExchangeOrderLogBO> exchangeOrderLogList = exchangeOrderLogService.buildSaveExchangeOrderLogs(context);
        exchangeOrderBO.setExchangeOrderLogList(exchangeOrderLogList);
        // 组装用户兑换限制集合
        List<ExchangeOrderLimitBO> exchangeLimitList = getExchangeLimitList(context, activity, activityWare);
        exchangeOrderBO.setExchangeLimitList(exchangeLimitList);
        // 物流信息
        ExchangeWareTypeEnum exchangeWareType = exchangeOrderBO.getWareType();
        DeliveryModeEnum deliveryMode = exchangeOrderBO.getDeliveryMode();
        SubmitExchangeParam submitExchangeParam = context.getSubmitExchangeParam();
        ExchangeOrderLogisticsBO exchangeLogistics = buildExchangeOrderLogisticsBO(
                submitExchangeParam, shop, exchangeWareType, deliveryMode, exchangeOrderBO.getId(), ware);
        exchangeOrderBO.setExchangeLogistics(exchangeLogistics);
        exchangeOrderRepository.updateExchangeResultSuccess(exchangeOrderBO, activity);
    }


    /**
     * 组装用户兑换限制集合
     *
     * @param context
     * @param activity
     * @param activityWare
     * @return
     */
    private List<ExchangeOrderLimitBO> getExchangeLimitList(SubmitExchangeContext context, ActivityBO activity, ActivityWareBO activityWare) {
        try {
            ExchangeOrderBO exchangeOrderBO = context.getExchangeOrderBO();
            String shopId = exchangeOrderBO.getShopId().toString();
            String userPin = exchangeOrderBO.getUserPin();

            // 活动商品 缓存key
            String activityWareCacheKey = context.getExchangeOrderCacheKey(LimitCacheKeyEnum.ACTIVITE_WARE_LIMIT_CACHE_KEY);
            // 活动商品 限制类型
            ActivityWareLimitTypeEnum activityWareLimitType = activityWare.getLimitType();
            // 活动 缓存key
            String activityCaCheKey = context.getExchangeOrderCacheKey(LimitCacheKeyEnum.ACTIVITY_LIMIT_CACHE_KEY);
            // 活动 限制类型
            ActivityLimitTypeEnum activityLimitType = activity.getActivityLimitType();

            // 构建活动商品和活动兑换限制BO对象
            List<ExchangeOrderLimitBO> exchangeOrderLimitList = new ArrayList<>();
            exchangeOrderLimitList.add(buildEditExchangeLimitBO(activityWareCacheKey, userPin, shopId, activityWareLimitType.getCodeStr()));
            exchangeOrderLimitList.add(buildEditExchangeLimitBO(activityCaCheKey, userPin, shopId, activityLimitType.getCodeStr()));
            return exchangeOrderLimitList;
        } catch (Exception e) {
            logger.error("组装兑换限制集合失败", e);
            throw new RuntimeException("组装兑换限制集合失败");
        }
    }

    /**
     * 构建编辑兑换限制bo
     *
     * @param limitCacheKey 限制缓存钥匙
     * @param userPin       用户pin码
     * @param shopId        店铺id
     * @param limitType     限制类型
     * @return {@link ExchangeOrderLimitBO }
     */
    private ExchangeOrderLimitBO buildEditExchangeLimitBO(String limitCacheKey,
                                                          String userPin,
                                                          String shopId,
                                                          String limitType) {
        ExchangeOrderLimitBO exchangeOrderLimitBO = new ExchangeOrderLimitBO();
        exchangeOrderLimitBO.setId(pointmallSequence.getExchangeOrderLimitSequence(userPin));
        exchangeOrderLimitBO.setUserPin(userPin);
        exchangeOrderLimitBO.setShopId(shopId);
        exchangeOrderLimitBO.setLimitType(limitType);
        exchangeOrderLimitBO.setLimitKey(limitCacheKey);
        // 数据库中不存在, 说明是首次兑换限制, 值为1
        exchangeOrderLimitBO.setLimitValue(1);
        exchangeOrderLimitBO.setYn(YnEnum.VALID.getCode());
        exchangeOrderLimitBO.setCreated(new Date());
        exchangeOrderLimitBO.setModified(new Date());
        exchangeOrderLimitBO.setCreatedBy(userPin);
        exchangeOrderLimitBO.setModifiedBy(userPin);
        return exchangeOrderLimitBO;
    }

    /**
     * 构建支付对象BO
     *
     * @param context
     * @return
     */
    private ExchangeOrderPayBO buildExchangeOrderPayBO(SubmitExchangeContext context, ActivityBO activityBO) {
        ExchangeOrderBO exchangeOrderBO = context.getExchangeOrderBO();
        GatewayResult<DeductPointResult> deductPointGatewayResult = context.getDeductPointGatewayResult();
        GatewayResult<SendRightsResult> sendRightsGatewayResult = context.getSendRightsGatewayResult();
        if (Objects.equals(deductPointGatewayResult, null) && Objects.equals(sendRightsGatewayResult, null)) {
            logger.warn("【提交兑换UpdateExchangeResultAction正向接口】扣减积分和发放权益网关结果为空,exchangeOrderId={}", exchangeOrderBO.getId());
            return null;
        }
        ExchangeOrderPayBO exchangeOrderPayBO = new ExchangeOrderPayBO();
        Date date = new Date();
        if (!Objects.equals(deductPointGatewayResult, null) && deductPointGatewayResult.isSuccess()) {
            exchangeOrderPayBO.setPointStatus(ScoreOptStatusEnum.HasReduced);
        }
        if (!Objects.equals(sendRightsGatewayResult, null) && sendRightsGatewayResult.isSuccess()) {
            exchangeOrderPayBO.setRightStatus(RightStatusEnum.SUCCESS);
        }

        Date tradeTime = null;
        Date finishTime = null;
        if (deductPointGatewayResult != null) {
            DeductPointResult deductPointResult = deductPointGatewayResult.getData();
            if (deductPointResult != null) {
                tradeTime = deductPointResult.getDeductTime();
                finishTime = deductPointResult.getDeductFinishedTime();
            }
        }
        exchangeOrderPayBO.setTradeTime(tradeTime);
        exchangeOrderPayBO.setFinishTime(finishTime);

        exchangeOrderPayBO.setId(pointmallSequence.getExchangeOrderPaySequence(exchangeOrderBO.getUserPin()));
        exchangeOrderPayBO.setExchangeOrderId(exchangeOrderBO.getId());
        exchangeOrderPayBO.setUserPin(exchangeOrderBO.getUserPin());
        exchangeOrderPayBO.setShopId(exchangeOrderBO.getShopId());
        exchangeOrderPayBO.setPointPay(exchangeOrderBO.getPointNum());
        exchangeOrderPayBO.setPointRefund(0);

        boolean isErp = OrderTypeEnum.isErpOrder(activityBO.getActivityOrderType().getCode());
        boolean zeroOrder = ZeroOrderEnum.zeroOrderActivity(activityBO.getActivityType(), activityBO.getZeroOrder());
        if (isErp && !zeroOrder) {
            exchangeOrderPayBO.setCashStatus(PayOrderStatusEnum.WAIT_PAY);
        } else {
            exchangeOrderPayBO.setCashStatus(PayOrderStatusEnum.NO_PAY);
        }

        BigDecimal payAmount = Optional.ofNullable(sendRightsGatewayResult)
                .map(GatewayResult::getData)
                .map(SendRightsResult::getFactOrderAmount)
                .orElse(BigDecimal.ZERO);

        exchangeOrderPayBO.setCashPay(payAmount);
        exchangeOrderPayBO.setCashRefund(0.0);

        boolean isMixedPay = OrderTypeEnum.isErpOrder(activityBO.getActivityOrderType().getCode());
        if (isMixedPay) {
            exchangeOrderPayBO.setPayType(PayTypeEnum.SCORE_AND_MONEY);
        } else {
            exchangeOrderPayBO.setPayType(PayTypeEnum.SCORE);
        }

        exchangeOrderPayBO.setYn(YnEnum.VALID);
        exchangeOrderPayBO.setCreatedBy(exchangeOrderBO.getUserPin());
        exchangeOrderPayBO.setModifiedBy(exchangeOrderBO.getModifiedBy());
        exchangeOrderPayBO.setCreated(date);
        exchangeOrderPayBO.setModified(date);
        return exchangeOrderPayBO;
    }

    private ExchangeOrderLogisticsBO buildExchangeOrderLogisticsBO(SubmitExchangeParam param,
                                                                   ShopBo shop,
                                                                   ExchangeWareTypeEnum exchangeWareType,
                                                                   DeliveryModeEnum deliveryMode,
                                                                   String exchangeOrderId,
                                                                   WareBaseBO ware) {
        boolean isNeedAddress = needAddress(exchangeWareType, deliveryMode, shop);
        //校验手机号-手机号模式【手机号履约相关业务】
        boolean checkPerformUserPhoneResult = wareBusinessService.checkWareCustomProductModel(ware, PlusCooperatorSkuTypeEnum.PHONE_PHONE.getCode());
        log.info("buildExchangeOrderLogisticsBO#ware={}", JSON.toJSONString(ware));
        log.info("buildExchangeOrderLogisticsBO#isNeedAddress={}, checkPerformUserPhoneResult={}", isNeedAddress, checkPerformUserPhoneResult);
        if (!isNeedAddress && !checkPerformUserPhoneResult) {
            return null;
        }
        ExchangeOrderLogisticsBO exchangeOrderLogisticsBO = new ExchangeOrderLogisticsBO();
        exchangeOrderLogisticsBO.setId(pointmallSequence.getExchangeOrderLogisticsSequence(param.getUserPin()));
        exchangeOrderLogisticsBO.setExchangeOrderId(exchangeOrderId);
        exchangeOrderLogisticsBO.setUserPin(param.getUserPin());
        exchangeOrderLogisticsBO.setShopId(Integer.valueOf(param.getShopId()));

        if (checkPerformUserPhoneResult) {
            exchangeOrderLogisticsBO.setUserName(param.getUserPin());
            exchangeOrderLogisticsBO.setUserPhoneIndex(param.getUserPhone());
            exchangeOrderLogisticsBO.setUserPhoneEncrypt(param.getUserPhone());
            exchangeOrderLogisticsBO.setEclpSubmitStatus(EclpSubmitStatusEnum.UN_LOCK.getCodeStr());
            Date date = new Date();
            exchangeOrderLogisticsBO.setYn(YnEnum.VALID.getCode());
            exchangeOrderLogisticsBO.setCreated(date);
            exchangeOrderLogisticsBO.setModified(date);
            exchangeOrderLogisticsBO.setCreatedBy(param.getUserPin());
            exchangeOrderLogisticsBO.setModifiedBy(param.getUserPin());
            return exchangeOrderLogisticsBO;
        }

        if (Objects.isNull(param.getActivityId()) || Objects.isNull(param.getCityId()) || StringUtils.isAnyBlank(param.getAddressDetail())) {
            logger.error("CreateExchangeOrderActionImpl.buildExchangeOrderLogisticsBO method.checkParam fail ,sth is null param:" + param);
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_PARAM_ERROR);
        }
        String userPin = param.getUserPin();
        Long addrCode = param.getAddrCode();
        // 获取用户地址信息
        AddressBO addressBO = frequentUsedAddressService.queryAddressByUserPinAndAddrCode(userPin, addrCode);
        if (Objects.isNull(addressBO)) {
            logger.error("CreateExchangeOrderActionImpl.buildExchangeOrderLogisticsBO method.地址不正确, userPin:{}, addrCode:{}, addressBO:{}", userPin, addrCode, JSON.toJSONString(addressBO));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_USER_ADDRESS_ERROR);
        }

        Long addressId = addressBO.getAddressId();
        String fullAddress = addressBO.getFullAddress();
        exchangeOrderLogisticsBO.setUserName(param.getUserName());
        exchangeOrderLogisticsBO.setUserPhoneIndex(param.getUserPhone());
        exchangeOrderLogisticsBO.setUserPhoneEncrypt(param.getUserPhone());
        exchangeOrderLogisticsBO.setUserAddressId(String.valueOf(addressId));
        exchangeOrderLogisticsBO.setUserAddressEncrypt(fullAddress);
        exchangeOrderLogisticsBO.setEclpSubmitStatus(EclpSubmitStatusEnum.UN_LOCK.getCodeStr());
        exchangeOrderLogisticsBO.setAddrCode(addrCode);
        // 刚兑换,物流信息还是空,以下字段暂不赋值
//        exchangeOrderLogisticsBO.setAddressModifyNum(0);
//        exchangeOrderLogisticsBO.setLogisticsCompanyCode("");
//        exchangeOrderLogisticsBO.setLogisticsCompanyName("");
//        exchangeOrderLogisticsBO.setLogisticsOrderNumIndex("");
//        exchangeOrderLogisticsBO.setLogisticsOrderNumEncrypt("");
        // 地址信息
        exchangeOrderLogisticsBO.setProvinceId(addressBO.getProvinceId());
        exchangeOrderLogisticsBO.setProvinceName(addressBO.getProvinceName());
        exchangeOrderLogisticsBO.setCityId(addressBO.getCityId());
        exchangeOrderLogisticsBO.setCityName(addressBO.getCityName());
        exchangeOrderLogisticsBO.setCountyId(addressBO.getCountyId());
        exchangeOrderLogisticsBO.setCountyName(addressBO.getCountyName());
        exchangeOrderLogisticsBO.setTownId(addressBO.getTownId());
        exchangeOrderLogisticsBO.setTownName(addressBO.getTownName());
        exchangeOrderLogisticsBO.setAddressDetail(param.getAddressDetail());
        // 创建信息
        Date date = new Date();
        exchangeOrderLogisticsBO.setAddressModifyTime(date);
        exchangeOrderLogisticsBO.setYn(YnEnum.VALID.getCode());
        exchangeOrderLogisticsBO.setCreated(date);
        exchangeOrderLogisticsBO.setModified(date);
        exchangeOrderLogisticsBO.setCreatedBy(userPin);
        exchangeOrderLogisticsBO.setModifiedBy(userPin);
        return exchangeOrderLogisticsBO;

    }

    /**
     * 需要地址
     *
     * @param exchangeWareType 兑换商品类型
     * @param deliveryMode     交付方式
     * @param shop             店铺
     * @return boolean
     */
    private static boolean needAddress(ExchangeWareTypeEnum exchangeWareType, DeliveryModeEnum deliveryMode, ShopBo shop) {
        if (ExchangeWareTypeEnum.isVopProduct(exchangeWareType.getCode())) {
            // 京东自营实物
            return true;
        }
        if (ExchangeWareTypeEnum.isSku(exchangeWareType.getCode())
                && DeliveryModeEnum.needAddress(deliveryMode.getCode())
                && shop.getBizType() != 1) {
            return true;
        } else {
            return false;
        }
    }
}
