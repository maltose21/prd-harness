package com.jd.fin.pointmall.infra.mq.impl;

import com.alibaba.fastjson.JSON;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderBO;
import com.jd.fin.pointmall.domain.exchange.param.CancelExchangeParam;
import com.jd.fin.pointmall.domain.exchange.repository.ExchangeOrderRepository;
import com.jd.fin.pointmall.domain.exchange.service.ExchangeOrderDomainService;
import com.jd.fin.pointmall.enums.ExchangeOrderStatus;
import com.jd.fin.pointmall.enums.OrderTypeEnum;
import com.jd.fin.pointmall.infra.ducc.gateway.DuccGateway;
import com.jd.fin.pointmall.infra.jim.LockUtils;
import com.jd.fin.pointmall.infra.mq.dataobject.OrderMsgBO;
import com.jd.fin.pointmall.infra.mq.gateway.OrderRefundGateway;
import com.jd.fin.pointmall.utils.MigrateUtils;
import com.jd.xn.api.exception.ApiErrCodeException;
import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.UUID;

/**
 * @Author: ext.huwei51
 * @Version: V1.0
 * @Date: 2025/10/31 10:04
 * @FileEffect[功能描述]:
 */
@Service
public class OrderRefundGatewayImpl implements OrderRefundGateway {

    private static final DongLogger LOGGER = DongLogger.getLogger(OrderRefundGatewayImpl.class);

    @Resource
    private ExchangeOrderRepository exchangeOrderRepository;

    @Resource
    private ExchangeOrderDomainService exchangeOrderDomainService;

    @Resource
    private DuccGateway duccGateway;

    /**
     * 兑换单ID长度，新积分商城中的长度
     */
    public static final Integer EXCHANGE_ID_LENGTH = 16;


    @Override
    public void doOrderRefund(OrderMsgBO orderMsg) {
        LOGGER.info("【订单退款消息】入参 req={}", JSON.toJSONString(orderMsg));
        //1、订单号查询兑换单
        ExchangeOrderBO exchangeOrderBo = queryExchangeOrder(orderMsg);
        if (EXCHANGE_ID_LENGTH != String.valueOf(exchangeOrderBo.getOldExchangeId()).length()) {
            LOGGER.warn("【订单退款消息】新服务不处理老服务生成的订单。兑换单ID={}", exchangeOrderBo.getOldExchangeId());
            return;
        }
        if (exchangeOrderBo.getStatus().equals(ExchangeOrderStatus.HAS_CANCEL)) {
            LOGGER.warn("【订单退款消息】兑换单已取消,无需处理 兑换单ID={}", exchangeOrderBo.getId());
            return;
        }
        if (!exchangeOrderBo.getOrderType().equals(OrderTypeEnum.ERP)) {
            LOGGER.warn("【订单退款消息】非ERP订单,req=={}", JSON.toJSONString(exchangeOrderBo));
            return;
        }
        if (!duccGateway.getErpOrderMqMigratePlusShopIdList().contains(exchangeOrderBo.getShopId())) {
            LOGGER.warn("【订单退款消息】非PLUS店铺,不处理,店铺ID={}", exchangeOrderBo.getShopId());
            return;
        }
        //等待取消service能支持回滚老订单的限制
//        if (MigrateUtils.compare(duccGateway.getMqMigratePinRRatio(), MigrateUtils.trafficSwitching(orderMsg.getUserPin(), duccGateway.getMigratePinWhiteList()))) {
//            LOGGER.info("【订单退款消息】命中pin维度切量 兑换单ID={}", exchangeOrderBo.getId());
//            orderRefundCore(exchangeOrderBo, orderMsg.getUserPin());
//        } else {
//            LOGGER.info("【订单退款消息】未命中pin维度切量 req={}", JSON.toJSONString(orderMsg));
//        }
        orderRefundCore(exchangeOrderBo, orderMsg.getUserPin());

    }

    private ExchangeOrderBO queryExchangeOrder(OrderMsgBO orderMsgBo) {
        if (Objects.isNull(orderMsgBo) || StringUtils.isBlank(orderMsgBo.getOrderId())) {
            throw new RuntimeException("【订单退款消息】订单号不存在");
        }
        ExchangeOrderBO exchangeOrderBO = exchangeOrderRepository.queryExchangeByBusinessOrderId(orderMsgBo.getOrderId(), orderMsgBo.getUserPin());
        if (Objects.isNull(exchangeOrderBO)) {
            throw new RuntimeException("兑换单不存在");
        }
        return exchangeOrderBO;
    }

    private void orderRefundCore(ExchangeOrderBO exchangeOrderBo, String userPin) {
        try {
            CancelExchangeParam cancelExchangeParam = new CancelExchangeParam();
            cancelExchangeParam.setExchangeOrderId(exchangeOrderBo.getId());
            cancelExchangeParam.setUserPin(userPin);
            cancelExchangeParam.setRequestId(UUID.randomUUID().toString());
            cancelExchangeParam.setShopId(exchangeOrderBo.getShopId());
            cancelExchangeParam.setAllowErpCancel(true);
            LOGGER.info("【订单退款消息】调用兑换单API取消接口 req={}", JSON.toJSONString(cancelExchangeParam));
            exchangeOrderDomainService.cancelExchange(cancelExchangeParam);
        } catch (Exception e) {
            LOGGER.info("【订单退款消息】调用兑换单API取消接口失败 req={}", JSON.toJSONString(exchangeOrderBo));
        }
    }
}
