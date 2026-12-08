package com.jd.sep.paas.core.exchange.ability;

import com.jd.matrix.core.SimpleReducer;
import com.jd.matrix.core.annotation.DomainAbility;
import com.jd.matrix.core.base.BaseDomainAbility;
import com.jd.matrix.sdk.base.DomainModel;
import com.jd.sep.paas.core.model.AbilityConstant;
import com.jd.sep.paas.extension.exchange.CancelExchangeExt;
import com.jd.sep.paas.extension.exchange.ExchangeWareParamCheckExt;
import com.jd.sep.paas.extension.exchange.model.CancelExchangeProtocolParam;
import com.jd.sep.paas.extension.exchange.model.CancelExchangeResponse;
import com.jd.sep.paas.extension.exchange.model.ExchangeDomainModel;
import com.jd.sep.paas.extension.exchange.model.ExchangeWareResponse;

@DomainAbility(name = AbilityConstant.ABILITY_CANCEL_EXCHANGE_NAME, parent = AbilityConstant.EXCHANGE_WARE_DOMAIN_CODE)
public class ExchangeCancelAbility extends BaseDomainAbility<ExchangeDomainModel, CancelExchangeExt> {

    public CancelExchangeResponse cancelExchange(CancelExchangeProtocolParam cancelExchangeProtocolParam){
        CancelExchangeExt cancelExchangeExt = this.getExtension(CancelExchangeExt.class
                , cancelExchangeProtocolParam
                , SimpleReducer.firstOf((CancelExchangeResponse r) -> r == null)
        );
        return cancelExchangeExt.cancelExchange(cancelExchangeProtocolParam);
    }

    @Override
    public CancelExchangeExt getDefaultExtension() {
        CancelExchangeExt ext = CancelExchangeExt -> {
            return null;
        };
        return ext;
    }
}
