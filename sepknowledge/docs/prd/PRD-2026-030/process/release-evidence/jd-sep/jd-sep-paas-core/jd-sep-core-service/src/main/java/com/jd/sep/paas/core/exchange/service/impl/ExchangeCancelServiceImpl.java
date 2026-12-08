package com.jd.sep.paas.core.exchange.service.impl;

import com.jd.sep.paas.core.exchange.ability.ExchangeCancelAbility;
import com.jd.sep.paas.core.exchange.service.ExchangeCancelService;
import com.jd.sep.paas.extension.exchange.model.CancelExchangeProtocolParam;
import com.jd.sep.paas.extension.exchange.model.CancelExchangeResponse;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;

@Service
public class ExchangeCancelServiceImpl implements ExchangeCancelService {

    @Resource
    private ExchangeCancelAbility exchangeCancelAbility;

    @Override
    public CancelExchangeResponse cancelExchange(CancelExchangeProtocolParam cancelExchangeProtocolParam) {
        return exchangeCancelAbility.cancelExchange(cancelExchangeProtocolParam);
    }
}
