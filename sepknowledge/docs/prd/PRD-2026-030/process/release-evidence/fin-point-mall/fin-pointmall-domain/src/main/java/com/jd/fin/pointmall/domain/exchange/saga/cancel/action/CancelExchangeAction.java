package com.jd.fin.pointmall.domain.exchange.saga.cancel.action;

import com.jd.tx.common.annotations.saga.SagaAction;
import com.jd.tx.common.domain.BusinessContext;

public interface CancelExchangeAction {

    @SagaAction(name="CancelExchangeAction" , compensateMethod = "compensate")
    boolean action(BusinessContext businessContext);

    boolean compensate(BusinessContext businessContext);
}
