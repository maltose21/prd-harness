package com.jd.sep.soa.util;

import com.jd.sep.domain.constant.Constants;
import com.jd.sep.paas.extension.exchange.model.CancelExchangeParam;

import java.util.Objects;

/**
 * 转发到新积分商城的转发逻辑
 */
public class ForwardUtil {


    /**
     * 检验兑换单ID长度是16 则进行转发，反之不转发
     */
    public static boolean checkForwardConditionByExchangeOrderId(CancelExchangeParam param, Integer businessType) {
        if (Objects.isNull(param) || Objects.isNull(param.getExchangeId())){
            return false;
        }
        return checkForwardConditionByExchangeOrderId(param.getExchangeId());
    }

    public static boolean checkForwardConditionByExchangeOrderId(Long exchangeId) {
        if (Constants.EXCHANGE_ID_LENGTH == String.valueOf(exchangeId).length()){
            return true;
        }
        return false;
    }


}
