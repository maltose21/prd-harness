package com.jd.fin.pointmall.client.exchange.api;

import com.jd.fin.pointmall.client.ApiRequest;
import com.jd.fin.pointmall.client.ApiResponse;
import com.jd.fin.pointmall.client.exchange.dto.QueryExchangeOrderApiResult;
import com.jd.fin.pointmall.client.exchange.dto.QueryExchangeOrderListApiResult;
import com.jd.fin.pointmall.client.exchange.dto.QueryPayUrlApiResult;
import com.jd.fin.pointmall.client.exchange.param.QueryExchangeOrderApiParam;
import com.jd.fin.pointmall.client.exchange.param.QueryExchangeOrderListApiParam;
import com.jd.fin.pointmall.client.exchange.param.QueryExchangePayUrlApiParam;

public interface ExchangeOrderQueryApi {


    /**
     * 查询兑换单列表
     * @param request 查询兑换单列表的入参
     * @return 查询兑换单列表的结果
     */
    ApiResponse<QueryExchangeOrderListApiResult> queryExchangeOrderList(ApiRequest<QueryExchangeOrderListApiParam> request);


    /**
     * 查询兑换单
     * @param request 查询兑换单的入参
     * @return 查询兑换单的结果
     */
    ApiResponse<QueryExchangeOrderApiResult> queryExchangeOrderDetail(ApiRequest<QueryExchangeOrderApiParam> request);


    ApiResponse<QueryPayUrlApiResult> queryExchangePayUrl(ApiRequest<QueryExchangePayUrlApiParam> request);

}
