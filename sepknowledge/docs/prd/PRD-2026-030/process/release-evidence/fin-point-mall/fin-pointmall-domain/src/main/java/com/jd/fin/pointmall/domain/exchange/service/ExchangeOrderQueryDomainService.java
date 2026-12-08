package com.jd.fin.pointmall.domain.exchange.service;

import com.alibaba.fastjson.JSON;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.domain.actvityware.repository.ActivityWareRepository;
import com.jd.fin.pointmall.domain.exchange.bo.*;
import com.jd.fin.pointmall.domain.exchange.param.CancelExchangeParam;
import com.jd.fin.pointmall.domain.exchange.param.PageQueryExchangeParam;
import com.jd.fin.pointmall.domain.exchange.param.QueryExchangeDetailParam;
import com.jd.fin.pointmall.domain.exchange.param.QueryExchangePayUrlParam;
import com.jd.fin.pointmall.domain.exchange.repository.ExchangeOrderRepository;
import com.jd.fin.pointmall.domain.shop.service.ShopService;
import com.jd.fin.pointmall.domain.third.jdpay.PayPlatformService;
import com.jd.fin.pointmall.domain.third.jdpay.enums.JdPayTradeStatus;
import com.jd.fin.pointmall.domain.ware.repository.WareRepository;
import com.jd.fin.pointmall.enums.*;
import com.jd.fin.pointmall.exception.BizException;
import com.jd.fin.pointmall.exception.BizExceptionFactory;
import com.jd.fin.pointmall.infra.ducc.gateway.DuccGateway;
import com.jd.fin.pointmall.page.Pagination;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;

import javax.annotation.Resource;
import java.math.BigDecimal;
import java.util.List;
import java.util.Objects;
import java.util.Optional;

@Service
public class ExchangeOrderQueryDomainService {
    private static final DongLogger log = DongLogger.getLogger(ExchangeOrderQueryDomainService.class);

    @Resource
    private ExchangeOrderRepository exchangeOrderRepository;
    @Resource
    private WareRepository wareRepository;


    @Resource
    private ShopService shopService;

    @Resource
    private DuccGateway duccGateway;

    @Resource
    private ActivityWareRepository activityWareRepository;

    @Resource
    private PayPlatformService payPlatformService;

    public Pagination<ExchangeOrderBO> queryExchangeOrderPage(PageQueryExchangeParam param) {
        int total = exchangeOrderRepository.queryPageTotalCount(param);
        if (total == 0) {
            return Pagination.empty();
        }
        List<ExchangeOrderBO> dataset = exchangeOrderRepository.queryExchangeOrderPage(param);
        return Pagination.init(total, dataset);
    }

    public ExchangeOrderBO queryExchangeOrder(QueryExchangeDetailParam param) {
        String userPin = param.getUserPin();
        String exchangeOrderId = param.getExchangeOrderId();
        String oldExchangeOrderId = param.getOldExchangeOrderId();
        if (!StringUtils.hasText(userPin)) {
            log.info("{} method.queryExchangeOrder failed, param:{}", getClass().getName(),
                    JSON.toJSONString(param));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_USERPIN_NOT_FOUND);
        }
        boolean isExchangeOrderIdExist = StringUtils.hasText(exchangeOrderId) || StringUtils.hasText(oldExchangeOrderId);
        boolean isRequestIdAndShopIdExist = StringUtils.hasText(param.getRequestId()) && StringUtils.hasText(param.getShopId());
        if (!isExchangeOrderIdExist && !isRequestIdAndShopIdExist) {
            log.info("{} method.queryExchangeOrder failed, param:{}", getClass().getName(),
                    JSON.toJSONString(param));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_ID_NOT_FOUND);
        }
        ExchangeOrderBO data = exchangeOrderRepository.findExchangeOrderByParam(param);
        if (data == null) {
            log.info("{} method.queryExchangeOrder failed, param:{}", getClass().getName(),
                    JSON.toJSONString(param));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_NO_EXCHANGE);
        }
        return data;
    }


    public ExchangeOrderBO queryExchangeOrderByExchangeOrderId(String exchangeOrderId) {
        ExchangeOrderBO data = exchangeOrderRepository.findExchangeOrderByExchangeOrderId(exchangeOrderId);
        if (data == null) {
            log.info("{} method.queryExchangeOrderByExchangeOrderId failed, param:{}", getClass().getName(),
                    exchangeOrderId);
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_NO_EXCHANGE);
        }
        return data;
    }

    public Boolean isCanCancel(PayOperateSourceEnum operateSourceEnum, ExchangeOrderBO exchange) {
        try {
            CancelExchangeParam param = new CancelExchangeParam();
            // todo 涉及混合支付的sep订单，需要查询京东支付状态来判断取消
            // Optional<JdPayTradeStatus> tradeStatusOptional = queryJdPayTradeStatus(exchange);
            checkCanCancel(param, operateSourceEnum, exchange, Optional.empty());
        } catch (BizException e) {
            // 只是用于判断是否能取消，所以这里不打印异常堆栈，info级别即可
            log.info("isCanCancel 当前商品订单不能取消兑换，exchangeId:{}, 原因：{}", exchange.getId(), e.getErrMsg());
            return false;
        } catch (Exception e) {
            log.error("isCanCancel 当前商品订单不能取消兑换，exchange={}", JSON.toJSONString(exchange), e);
            return false;
        }
        return true;
    }

    private void checkCanCancel(CancelExchangeParam param,
                                PayOperateSourceEnum operateSourceEnum,
                                ExchangeOrderBO exchange,
                                Optional<JdPayTradeStatus> tradeStatusOptional) {
        if (exchange.getOrderType().equals(OrderTypeEnum.ERP)) {
            //ERP订单只能从主站app取消，不支持在积分商城取消
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_ERP_CANNOT_CANCEL);
        }
        if (Objects.equals(PayOperateSourceEnum.USER, operateSourceEnum)) {
            checkUserCanCancel(param, exchange, tradeStatusOptional);
        } else {
            log.warn("{}.checkCanCancel error，operateSourceEnum:{}, exchange:{}", getClass().getName(), operateSourceEnum, JSON.toJSONString(exchange));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_PERMISSION_DENIED);
        }
    }

    /**
     * 验证用户端是否可取消
     */
    private void checkUserCanCancel(CancelExchangeParam param,
                                    ExchangeOrderBO exchange,
                                    Optional<JdPayTradeStatus> jdPayTradeStatusOptional) {
        PayTypeEnum payType = Optional.ofNullable(exchange.getExchangePay())
                .map(ExchangeOrderPayBO::getPayType)
                .orElse(null);
        if (PayTypeEnum.isMixedPay(payType)) {
            checkUserCanCancelMixPay(param, exchange, jdPayTradeStatusOptional); // 混合支付的走新校验，原来的走原校验方法
        } else {
            // 校验兑换状态及商品类型
            checkWareTypeAndStatus4User(exchange);
        }
        // 校验用户可取消的权限
        checkUserCanCancelAuth(exchange);
    }


    /**
     * 验证是否可取消
     * 1）商品类型：当前商品类型是否可以取消（枚举中有个字段）
     * 2）积分操作状态：已扣减 或 无需扣减
     * 3）兑换单状态：兑换中
     * 4）支付单状态：为空 或 待支付
     * 5）若是待支付状态，再判断一下收银台此时的状态
     */
    private void checkUserCanCancelMixPay(CancelExchangeParam param,
                                          ExchangeOrderBO exchange,
                                          Optional<JdPayTradeStatus> jdPayTradeStatusOptional) {
        // 用户取消只支持混合支付（不调整原逻辑）
        PayTypeEnum payType = Optional.ofNullable(exchange.getExchangePay())
                .map(ExchangeOrderPayBO::getPayType)
                .orElse(null);

        if (!PayTypeEnum.isMixedPay(payType)) {
            log.error("CancelExchangeHandler 用户取消订单只支持混合支付，exchange={}，param={}", JSON.toJSONString(exchange), JSON.toJSONString(param));
            throw new BizException(ResultCodeEnum.ERROR_CODE_EXCHANGE_ORDER_CANT_CANCEL.getCode(), "积分支付订单无法取消");
        }
        // 验证商品类型是否可以取消
        Integer exchangeWareType = Optional.ofNullable(exchange.getWareType())
                .map(ExchangeWareTypeEnum::getCode)
                .orElse(null);

        boolean canCancelExchange = ExchangeWareTypeEnum.canCancelExchange(exchangeWareType);
        if (!canCancelExchange) {
            log.error("CancelExchangeHandler 当前商品类型不能取消兑换，exchangeWareType={}，param={}", exchangeWareType, JSON.toJSONString(param));
            throw new BizException(ResultCodeEnum.ERROR_CODE_EXCHANGE_ORDER_CANT_CANCEL.getCode(), "该商品不支持取消订单");
        }
        // 校验积分扣减状态：已扣减 和 无需扣减 才可以取消
        Integer scoreOptStatus = Optional.ofNullable(exchange.getExchangePay())
                .map(ExchangeOrderPayBO::getPointStatus)
                .map(ScoreOptStatusEnum::getCode)
                .orElse(null);

        if (!ScoreOptStatusEnum.canCannel(scoreOptStatus)) {
            log.error("CancelExchangeHandler 当前积分扣减状态不能取消! exchange:{}", JSON.toJSONString(exchange));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_ORDER_CANT_CANCEL);
        }
        // 兑换单状态：兑换中 才可以取消
        Integer status = Optional.ofNullable(exchange.getStatus())
                .map(ExchangeOrderStatus::getCode)
                .orElse(null);
        if (!Objects.equals(ExchangeOrderStatus.WAIT_PAY.getCode(), status)) {
            log.error("CancelExchangeHandler 当前兑换状态不能取消! exchange:{}", JSON.toJSONString(exchange));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_ORDER_CANT_CANCEL);
        }
        // 支付单状态：为空 或 待支付  才可以取消
        Integer payOrderStatus = Optional.ofNullable(exchange.getExchangePay())
                .map(ExchangeOrderPayBO::getCashStatus)
                .map(PayOrderStatusEnum::getCode)
                .orElse(null);

        boolean payStateCan = payOrderStatus == null || PayOrderStatusEnum.WAIT_PAY.getCode().equals(payOrderStatus);
        if (!payStateCan) {
            log.error("CancelExchangeHandler 当前支付状态不能取消! exchange:{}", JSON.toJSONString(exchange));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_ORDER_CANT_CANCEL);
        }
        /**
         * 如果是待支付状态：
         * 还需要查一下收银台的状态，因为待支付状态时，有可能确实未去支付，也可能收银台已经支付成功但还未将状态回调给我方
         * （因为定的待支付即是支付中...，我方为待支付时，已在收银台已经创建了单子了，但用户不一定已经支付或不一定支付完成了）
         * 若收银台返回状态为未支付(即创建状态)，则触发撤销任务，返回其它状态均不可取消
         */
        if (PayOrderStatusEnum.WAIT_PAY.getCode().equals(payOrderStatus) && jdPayTradeStatusOptional.isPresent()) {
            boolean createFlag = JdPayTradeStatus.CREATED.getCode().equals(jdPayTradeStatusOptional.get().getCode());
            if (!createFlag) {
                log.error("CancelExchangeHandler 查询收银台当前支付状态不能取消! exchange:{}", JSON.toJSONString(exchange));
                throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_ORDER_CANT_CANCEL);
            }
        }
    }

    private void checkWareTypeAndStatus4User(ExchangeOrderBO exchange) {
        // 必须是兑换中、(已扣减或无需扣减），且商品类型为商家实物的兑换记录
        boolean checkWareAndExchangeStatus = isCheckWareAndExchangeStatus(exchange);
        if (!checkWareAndExchangeStatus) {
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_ORDER_CANT_CANCEL);
        }
        Integer scoreOptStatus = Optional.ofNullable(exchange.getExchangePay())
                .map(ExchangeOrderPayBO::getPointStatus)
                .map(ScoreOptStatusEnum::getCode)
                .orElse(null);

        if (!ScoreOptStatusEnum.canCannel(scoreOptStatus)) {
            log.info("【校验订单是否允许取消】兑换单ID={}，订单状态={}，订单类型={}，是否可取消=false",
                    exchange.getId(), exchange.getStatus(), exchange.getWareType().getCode());
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_ORDER_CANT_CANCEL);
        }
    }

    /**
     * 判断订单是否可以取消。
     *
     * @return 如果订单状态为等待生产且订单类型允许取消，则返回true；否则返回false。
     * ERP订单取消,非已取消订单都可以支持取消
     */
    public boolean isCheckWareAndExchangeStatus(ExchangeOrderBO exchangeOrderBO) {
        boolean canCancel = check(exchangeOrderBO);
        log.info("【校验订单是否允许取消】兑换单ID={}，订单状态={}，订单类型={}，是否可取消={}",
                exchangeOrderBO.getId(), exchangeOrderBO.getStatus(), exchangeOrderBO.getWareType().getCode(), canCancel);
        return canCancel;
    }

    private boolean check(ExchangeOrderBO exchangeOrderBO){
        if (OrderTypeEnum.ERP.equals(exchangeOrderBO.getOrderType())) {
            if (ExchangeOrderStatus.HAS_CANCEL.equals(exchangeOrderBO.getStatus())){
                return false;
            }
            return true;
        }
        if (exchangeOrderBO.getStatus().getCode().equals(ExchangeOrderStatus.WAIT_PRODUCE.getCode())) {
            return ExchangeWareTypeEnum.canCancelExchange(exchangeOrderBO.getWareType().getCode());
        } else if (exchangeOrderBO.getStatus().getCode().equals(ExchangeOrderStatus.PRODUCE_SUCCESS.getCode())) {
            if (Objects.nonNull(exchangeOrderBO.getShopId())) {
                // 只有plus店铺才允许取消优惠券
                ShopBo shopBO = shopService.queryByShopId(String.valueOf(exchangeOrderBO.getShopId()));
                if (duccGateway.isPlusBusinessGroup(shopBO.getBizType())) {
                    if (ExchangeWareTypeEnum.isCoupon(exchangeOrderBO.getWareType().getCode())) {
                        WareCouponBO wareCouponBO = (WareCouponBO) wareRepository.queryWareWithCache(String.valueOf(exchangeOrderBO.getShopId()), Long.valueOf(exchangeOrderBO.getWareId()));
                        if (Objects.nonNull(wareCouponBO) && Objects.nonNull(wareCouponBO.getCouponCategory())) {
                            CouponCategoryEnum categoryEnum = CouponCategoryEnum.valueOf(wareCouponBO.getCouponCategory());
                            if (Objects.nonNull(categoryEnum) && Objects.equals(categoryEnum, CouponCategoryEnum.SELF_MARKET)) {
                                return true;
                            }
                        }
                    }
                }
            }
            return ExchangeWareTypeEnum.canCancelExchangeOnSuccess(exchangeOrderBO.getWareType().getCode());
        }
        return false;
    }

    /**
     * 检查用户是否可以取消授权。
     *
     * @param exchange 交易信息对象，包含业务类型、交易方式、商品类型等信息。
     */
    private void checkUserCanCancelAuth(ExchangeOrderBO exchange) {
        boolean checkUserCanCancel = false;
        Integer exchangeWareType = exchange.getWareType().getCode();
        ShopBo shopBO = shopService.queryByShopId(String.valueOf(exchange.getShopId()));
        boolean isYiTeng = duccGateway.isYiTeng(exchange.getShopId());
        if (isYiTeng) {
            // 伊藤业务组下，伊藤商品和自定义商品，自提 允许c端取消
            checkUserCanCancel = (Objects.equals(ExchangeWareTypeEnum.GIFT.getCode(), exchangeWareType)
                    || Objects.equals(ExchangeWareTypeEnum.CUSTOM.getCode(), exchangeWareType))
                    && Objects.equals(exchange.getDeliveryMode().getCode(), DeliveryModeEnum.SELF_MENTION.getCode());
        } else if (Objects.equals(ExchangeWareTypeEnum.COUPON.getCode(), exchangeWareType)) {
            // 优化：仅允许“其他营销”类型（SELF_MARKET）的优惠券取消，其他类型一律不允许
            // 业务说明：只允许 CouponCategoryEnum.SELF_MARKET（code=10，“其他营销”）的优惠券类型取消
            if (duccGateway.isPlusBusinessGroup(shopBO.getBizType())) {
                try {
                    WareCouponBO wareCoupon = (WareCouponBO) wareRepository.queryWareWithCache(String.valueOf(exchange.getShopId()), Long.valueOf(exchange.getWareId()));
                    if (Objects.nonNull(wareCoupon)) {
                        CouponCategoryEnum categoryEnum = CouponCategoryEnum.valueOf(wareCoupon.getCouponCategory());
                        if (Objects.nonNull(categoryEnum) && Objects.equals(categoryEnum, CouponCategoryEnum.SELF_MARKET)) {
                            checkUserCanCancel = true;
                        }
                    }
                } catch (Exception e) {
                    // 查询优惠券类型失败，checkUserCanCancel为false走下面抛异常
                    log.error("订单取消，查询优惠券类型失败! exchange: {}, error: {}", JSON.toJSONString(exchange), e);
                }
            }
            // 其他类型优惠券一律不允许取消
        } else {
            // 非伊藤业务组，寄件、爱康 问诊允许、京东支付券（科技券）c端取消
            checkUserCanCancel = Objects.equals(ExchangeWareTypeEnum.EXPRESS.getCode(), exchangeWareType)
                    || Objects.equals(ExchangeWareTypeEnum.HEALTH_CHECK.getCode(), exchangeWareType)
                    || Objects.equals(ExchangeWareTypeEnum.ASK_DOCTOR.getCode(), exchangeWareType)
                    || Objects.equals(ExchangeWareTypeEnum.JD_PAY_COUPON.getCode(), exchangeWareType)
                    || Objects.equals(ExchangeWareTypeEnum.PLUS_COUPON_PACKAGE.getCode(), exchangeWareType)
            ;
        }
        if (!checkUserCanCancel) {
            log.error("{} method.checkUserCanCancel fail，exchangeWareType or deliveryMode! exchange:{}", getClass().getName(), JSON.toJSONString(exchange));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_ORDER_CANT_CANCEL);
        }
    }

    public BigDecimal queryPayAmount(ExchangeOrderBO exchangeOrder) {
        ExchangeOrderPayBO exchangePay = exchangeOrder.getExchangePay();
        if (exchangePay != null && exchangePay.getId() != null) {
            return exchangePay.getCashPay();
        }
        try {
            // 查询金额
            String shopId = String.valueOf(exchangeOrder.getShopId());
            Long activityWareId = Long.valueOf(exchangeOrder.getActivityWareId());
            ActivityWareBO activityWare = activityWareRepository.queryActivityWareByIdWithCache(shopId, activityWareId);
            if (Objects.nonNull(activityWare) && activityWare.getPayAmount() != null) {
                return activityWare.getPayAmount();
            }
            return null;
        } catch (Exception e) {
            log.error("queryPayAmount error", e);
            return null;
        }
    }

    public String queryPayUrl(QueryExchangePayUrlParam param) {
        // 老项目代码地址：com.jd.sep.soa.api.handler.api.QueryPayUrlHandler#doProcess
        ExchangeOrderBO exchange = exchangeOrderRepository.findExchangeOrderAndPayByExchangeOrderId(param.getExchangeOrderId(),param.getUserPin());
        if (Objects.isNull(exchange) || !Objects.equals(exchange.getUserPin(), param.getUserPin())) {
            log.error("{} 兑换单不存在, param: {}, exchange: {}", getClass().getName(), JSON.toJSONString(param), JSON.toJSONString(exchange));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_NOT_EXIST);
        }
        if (!OrderTypeEnum.isErpOrder( exchange.getOrderType().getCode())) {
            log.error("{} 当前订单不是erp订单支付, exchange: {}", getClass().getName(), JSON.toJSONString(exchange));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_NOT_ERP);
        }
        if (!Objects.equals(param.getUserPin(), exchange.getUserPin())) {
            log.error("{} 当前订单不属于当前用户, param: {}, exchange: {}", getClass().getName(), JSON.toJSONString(param), JSON.toJSONString(exchange));
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_EXCHANGE_NOT_BELONG_TO_CURRENT_USER);
        }
        String payUrl = payPlatformService.getPayReturnUrl(param, exchange);
        if (!StringUtils.hasText(payUrl)) {
            throw BizExceptionFactory.build(ResultCodeEnum.QUERY_USER_PAY_URL_ERROR);
        }
        return payUrl;
    }

}
