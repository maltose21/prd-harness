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
import com.jd.fin.pointmall.infra.mq.gateway.OrderCancelGateway;
import com.jd.fin.pointmall.utils.MigrateUtils;
import com.jd.xn.api.exception.ApiErrCodeException;
import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.Objects;
import java.util.UUID;

/**
 * @Author: ext.huwei51
 * @Version: V1.0
 * @Date: 2025/10/29 17:34
 * @FileEffect[功能描述]:
 */
@Service
public class OrderCancelGatewayImpl implements OrderCancelGateway {

    private static final DongLogger LOGGER = DongLogger.getLogger(OrderCancelGatewayImpl.class);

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
    public void doOrderCancel(OrderMsgBO orderMsgBo) {
        LOGGER.info("【订单取消消息】入参 req=={}", JSON.toJSONString(orderMsgBo));
        ExchangeOrderBO exchangeOrderBo = queryExchangeOrder(orderMsgBo);
        if (EXCHANGE_ID_LENGTH != String.valueOf(exchangeOrderBo.getOldExchangeId()).length()) {
            LOGGER.warn("【订单取消消息】新服务不处理老服务生成的订单。兑换单ID={}", exchangeOrderBo.getOldExchangeId());
            return;
        }

        if (exchangeOrderBo.getStatus().equals(ExchangeOrderStatus.HAS_CANCEL)) {
            LOGGER.warn("【订单取消消息】兑换单状态为已取消无需处理：兑换单ID：{}", exchangeOrderBo.getId());
            return;
        }
        if (!exchangeOrderBo.getOrderType().equals(OrderTypeEnum.ERP)) {
            LOGGER.warn("【订单取消消息】非ERP订单,req=={}", JSON.toJSONString(exchangeOrderBo));
            return;
        }
        if (!duccGateway.getErpOrderMqMigratePlusShopIdList().contains(exchangeOrderBo.getShopId())) {
            LOGGER.warn("【订单取消消息】非PLUS店铺,不处理,店铺ID={}", exchangeOrderBo.getShopId());
            return;
        }
//        if (MigrateUtils.compare(duccGateway.getMqMigratePinRRatio(), MigrateUtils.trafficSwitching(orderMsgBo.getUserPin(),duccGateway.getMigratePinWhiteList()))) {
//            LOGGER.info("【订单取消消息】命中pin维度切量 兑换单ID={}", exchangeOrderBo.getId());
//            orderCancelCore(exchangeOrderBo);
//        } else {
//            LOGGER.info("【订单取消消息】未命中pin维度切量 req={}", JSON.toJSONString(orderMsgBo));
//        }
        orderCancelCore(exchangeOrderBo);
    }

    private ExchangeOrderBO queryExchangeOrder(OrderMsgBO orderMsgBo) {
        if (Objects.isNull(orderMsgBo) || StringUtils.isBlank(orderMsgBo.getOrderId())) {
            throw new RuntimeException("【订单取消消息】订单号不存在");
        }
        ExchangeOrderBO exchangeOrderBO = exchangeOrderRepository.queryExchangeByBusinessOrderId(orderMsgBo.getOrderId(), orderMsgBo.getUserPin());
        if (Objects.isNull(exchangeOrderBO)) {
            throw new RuntimeException("兑换单不存在");
        }
        return exchangeOrderBO;
    }

    private void orderCancelCore(ExchangeOrderBO exchangeOrderBo) {
        try {
            CancelExchangeParam cancelExchangeParam = buildCancelParam(exchangeOrderBo);
            LOGGER.info("【订单取消消息】调用兑换单API取消接口 req={}", JSON.toJSONString(cancelExchangeParam));
            exchangeOrderDomainService.cancelExchange(cancelExchangeParam);
        } catch (Exception e) {
            //让saga节点自己重试 MQ不重试
            LOGGER.error("【订单取消消息】调用兑换单API取消接口失败 req={}", JSON.toJSONString(exchangeOrderBo), e);
        }
    }

    private static CancelExchangeParam buildCancelParam(ExchangeOrderBO exchangeOrderBo) {
        CancelExchangeParam cancelExchangeParam = new CancelExchangeParam();
        cancelExchangeParam.setExchangeOrderId(exchangeOrderBo.getId());
        cancelExchangeParam.setUserPin(exchangeOrderBo.getUserPin());
        cancelExchangeParam.setRequestId(UUID.randomUUID().toString());
        cancelExchangeParam.setShopId(exchangeOrderBo.getShopId());
        cancelExchangeParam.setAllowErpCancel(true);
        return cancelExchangeParam;
    }
}
