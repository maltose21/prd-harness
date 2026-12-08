package com.jd.fin.pointmall.domain.exchange.saga.cancel.action;

import com.jd.tx.common.annotations.saga.SagaAction;
import com.jd.tx.common.domain.BusinessContext;

/**
 * 受理取消订单取消申请
 *
 */
public interface DealCancelExchangeAction {

    @SagaAction(name="DealCancelExchangeAction" , compensateMethod = "compensate")
    boolean action(BusinessContext businessContext);

    boolean compensate(BusinessContext businessContext);
}
