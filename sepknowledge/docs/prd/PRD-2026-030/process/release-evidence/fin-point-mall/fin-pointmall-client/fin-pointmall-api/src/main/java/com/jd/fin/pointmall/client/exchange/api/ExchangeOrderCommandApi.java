package com.jd.fin.pointmall.client.exchange.api;

import com.jd.fin.pointmall.client.ApiRequest;
import com.jd.fin.pointmall.client.ApiResponse;
import com.jd.fin.pointmall.client.exchange.dto.CancelExchangeApiResult;
import com.jd.fin.pointmall.client.exchange.dto.ExchangeApiResult;
import com.jd.fin.pointmall.client.exchange.param.CacalExchangeApiParam;
import com.jd.fin.pointmall.client.exchange.param.ExchangeApiParam;
import com.jd.fin.pointmall.client.exchange.param.UpdateOrderStatusApiParam;
import com.jd.fin.pointmall.client.exchange.dto.UpdateOrderStatusApiResult;

import java.util.Map;

public interface ExchangeOrderCommandApi {

    /**
     * 兑换
     * @param request 兑换的入参
     * @return 兑换结果
     */
    ApiResponse<ExchangeApiResult> submitExchange(ApiRequest<ExchangeApiParam> request);

    /**
     * 取消兑换
     * @param request 取消兑换的入参
     * @return 取消兑换的结果
     */
    ApiResponse<CancelExchangeApiResult> cancelExchange(ApiRequest<CacalExchangeApiParam> request);

    /**
     * 更新订单状态
     * @param request 更新订单状态的入参
     * @return 更新订单状态的结果
     */
    ApiResponse<UpdateOrderStatusApiResult> updateOrderStatus(ApiRequest<UpdateOrderStatusApiParam> request);

    /**
     * 获取加密Token（用于压测）
     * @param params 包含pin、activityWareId和publicKey的请求
     * @return 加密后的token
     */
    ApiResponse<String> generateTestToken(Map<String, String> params);
}
