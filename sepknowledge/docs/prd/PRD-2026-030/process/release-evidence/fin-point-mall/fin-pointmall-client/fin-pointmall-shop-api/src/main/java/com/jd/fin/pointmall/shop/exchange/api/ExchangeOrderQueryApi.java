package com.jd.fin.pointmall.shop.exchange.api;

import com.jd.fin.pointmall.shop.ApiRequest;
import com.jd.fin.pointmall.shop.ApiResponse;
import com.jd.fin.pointmall.shop.Protocol;
import com.jd.fin.pointmall.shop.exchange.dto.ExchangeDto;
import com.jd.fin.pointmall.shop.exchange.dto.QueryExchangeOrderDetailApiParam;
import com.jd.fin.pointmall.shop.exchange.dto.QueryExchangeOrderListApiParam;
import com.jd.fin.pointmall.shop.exchange.dto.QueryExchangeOrderListApiResult;

public interface ExchangeOrderQueryApi {

    /**
     * shop端 查询兑换单列表（带水平越权校验）
     *
     * @param request 查询兑换单列表的入参
     * @return 查询兑换单列表的结果
     */
    ApiResponse<QueryExchangeOrderListApiResult> queryExchangeOrderList(Protocol protocol, ApiRequest<QueryExchangeOrderListApiParam> request);

    /**
     * shop端 查询兑换单详情（带水平越权校验）
     *
     * @param request 查询兑换单详情的入参
     * @return 查询兑换单列表的结果
     */
    ApiResponse<ExchangeDto> queryExchangeOrderDetail(Protocol protocol, ApiRequest<QueryExchangeOrderDetailApiParam> request);

    /**
     * shop端 滚动查询兑换单列表（带水平越权校验）
     *
     * @param request 查询兑换单列表的入参
     * @return 查询兑换单列表的结果
     */
    ApiResponse<QueryExchangeOrderListApiResult> scrollQueryExchangeOrderList(Protocol protocol, ApiRequest<QueryExchangeOrderListApiParam> request);


    /**
     * shop端 深分页查询兑换单列表（带水平越权校验）
     *
     * @param request 查询兑换单列表的入参
     * @return 查询兑换单列表的结果
     */
    ApiResponse<QueryExchangeOrderListApiResult> searchAfterQueryExchangeOrderPage(Protocol protocol, ApiRequest<QueryExchangeOrderListApiParam> request);


}
