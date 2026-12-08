package com.jd.fin.pointmall.domain.point.service.converter;

import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderBO;
import com.jd.fin.pointmall.infra.score.dataobject.PointBO;

public class PointBOConverter {
    public static PointBO buildScorePointsBO(ExchangeOrderBO exchangeOrderBO) {
        PointBO pointBO = new PointBO();
        pointBO.setRequestId(exchangeOrderBO.getRequestId());
        pointBO.setShopId(exchangeOrderBO.getShopId());
        pointBO.setSkuId(exchangeOrderBO.getSkuId());
        pointBO.setUserPin(exchangeOrderBO.getUserPin());
        pointBO.setPointPay(exchangeOrderBO.getPointNum());
        pointBO.setExchangeOrderId(exchangeOrderBO.getId());
        pointBO.setSkuShowName(exchangeOrderBO.getSkuShowName());
        pointBO.setPointNumber(exchangeOrderBO.getPointNum());
        pointBO.setBizType(exchangeOrderBO.getBizType());
        pointBO.setOrderType(exchangeOrderBO.getOrderType().getCode());
        pointBO.setCreateTime(exchangeOrderBO.getCreated());
        return pointBO;
    }
}
