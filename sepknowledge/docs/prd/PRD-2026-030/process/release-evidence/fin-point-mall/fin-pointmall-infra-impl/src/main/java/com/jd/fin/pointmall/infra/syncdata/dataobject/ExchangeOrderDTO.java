package com.jd.fin.pointmall.infra.syncdata.dataobject;

import com.jd.fin.pointmall.infra.exchange.dataobject.FinExchangeOrder;
import com.jd.fin.pointmall.infra.exchange.dataobject.FinExchangeOrderLogistics;
import com.jd.fin.pointmall.infra.exchange.dataobject.FinExchangeOrderPay;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class ExchangeOrderDTO {

    /**
     * 兑换单信息
     */
    private FinExchangeOrder finExchangeOrder;

    /**
     * 兑换单物流信息
     */
    private FinExchangeOrderLogistics finExchangeOrderLogistics;

    /**
     * 兑换单支付信息
     */
    private FinExchangeOrderPay finExchangeOrderPay;

}
