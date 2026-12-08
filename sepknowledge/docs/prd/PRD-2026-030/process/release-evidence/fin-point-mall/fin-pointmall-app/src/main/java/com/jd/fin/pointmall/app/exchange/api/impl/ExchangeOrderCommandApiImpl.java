package com.jd.fin.pointmall.app.exchange.api.impl;

import com.jd.atp.annotation.AtpRecord;
import com.jd.component.donglog.log.DongLogger;
import com.jd.component.donglog.log.annotation.Logging;
import com.jd.fastjson.JSON;
import com.jd.fin.pointmall.app.common.GuardianExceptionUtil;
import com.jd.fin.pointmall.app.common.JsfProviderTemplate;
import com.jd.fin.pointmall.app.exchange.converter.DeviceInfoConverter;
import com.jd.fin.pointmall.client.ApiRequest;
import com.jd.fin.pointmall.client.ApiResponse;
import com.jd.fin.pointmall.client.exchange.api.ExchangeOrderCommandApi;
import com.jd.fin.pointmall.client.exchange.dto.CancelExchangeApiResult;
import com.jd.fin.pointmall.client.exchange.dto.ExchangeApiResult;
import com.jd.fin.pointmall.client.exchange.param.CacalExchangeApiParam;
import com.jd.fin.pointmall.client.exchange.param.ExchangeApiParam;
import com.jd.fin.pointmall.client.exchange.param.UpdateOrderStatusApiParam;
import com.jd.fin.pointmall.client.exchange.dto.UpdateOrderStatusApiResult;
import com.jd.fin.pointmall.client.utils.SepTokenUtils;
import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderBO;
import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderPayBO;
import com.jd.fin.pointmall.domain.exchange.param.CancelExchangeParam;
import com.jd.fin.pointmall.domain.exchange.param.SubmitExchangeParam;
import com.jd.fin.pointmall.domain.exchange.service.ExchangeOrderDomainService;
import com.jd.fin.pointmall.domain.transaction.service.TransactionOrderService;
import com.jd.fin.pointmall.enums.ResultCodeEnum;
import com.jd.fin.pointmall.enums.ScoreOptStatusEnum;
import com.jd.framework.boot.doc.annotation.Api;
import com.jd.framework.boot.runtime.api.annotation.BootService;
import com.jd.framework.boot.runtime.api.annotation.BootServiceBinding;
import com.jd.guardian.core.annotation.GuardianResource;
import com.jd.tx.common.Result;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.Map;
import java.util.Objects;

@Service
@BootService(bindings = {
        @BootServiceBinding(alias = "${dong.jsf.pointmall.alias}", server = {"server1"}, bindingType = "jsf", filters = {"jsfLogFilter"}),
})
@Api(value = "兑换单服务", description = "查询兑换单信息")
@Logging
@AtpRecord
public class ExchangeOrderCommandApiImpl implements ExchangeOrderCommandApi {

    private DongLogger logger = DongLogger.getLogger(ExchangeOrderCommandApiImpl.class);


    @Resource
    private ExchangeOrderDomainService exchangeOrderDomainService;

    @Resource
    private TransactionOrderService transactionOrderService;

    @Resource
    private JsfProviderTemplate jsfProviderTemplate;

    @GuardianResource(value = "ExchangeOrderCommandApiImpl.submitExchange", blockHandlerClass = GuardianExceptionUtil.class, blockHandler = "submitExchangeException")
    @Override
    @AtpRecord
    public ApiResponse<ExchangeApiResult> submitExchange(ApiRequest<ExchangeApiParam> request) {
        ApiResponse<ExchangeApiResult> submitExchange = new ApiResponse<>();
        try {
            submitExchange = jsfProviderTemplate.service("submitExchange", request, param -> {
                SubmitExchangeParam submitExchangeParam = buildSubmitExchangeParam(request);
                ExchangeOrderBO exchangeOrderBO = exchangeOrderDomainService.submitExchange(submitExchangeParam);
                ExchangeApiResult result = buildSubmitExchangeResult(exchangeOrderBO);
                logger.info("【兑换订单-正常】param={}, result={}",
                        JSON.toJSONString(request), JSON.toJSONString(result));
                return result;
            });
            return submitExchange;
        } catch (Exception ex) {
            logger.error("【系统异常】 兑换异常 param={}", JSON.toJSONString(request));
            submitExchange.setCode(ResultCodeEnum.ERROR_CODE_PROCESS_ERROR.getCode());
            submitExchange.setMessage(ResultCodeEnum.ERROR_CODE_PROCESS_ERROR.getMessage());
            return submitExchange;
        }
    }

    private SubmitExchangeParam buildSubmitExchangeParam(ApiRequest<ExchangeApiParam> request) {
        /*汪贝-兑换ERP订单
        {
            "activityId": 988402,
                "activityWareId": 1394606,【重要】
                "addrCode": 138214473,
                "addressDetail": "瀛海地区******",
                "businessType": 119501,
                "cityId": 2810,
                "countyId": 55543,
                "couponAmount": 0,
                "couponIds": [],
                "deliveryMode": 1,
                "deviceInfoDTO": {
                    "eid": "jdd03JL6LZ662QZVCJ4MFBVAKJ55JU7CIWKVUK3LPKDAYFIEYQOBCSUZVWHPQBSSZIOIAVLFUIQEQ5QLHNOGFPHXMUJZKYQAAAAMYRVWIFBQAAAAACTXTILXSMD4SQAX"
                },
                "exchangeWareType": 1,
                "farePrice": 6,
                "jdOrderClient": "m",
                "jdOrderIp": "2408:80e0:41fc:0:1b82:2943:1bb0:3d64",
                "messageCode": "",
                "orderType": 1,
                "phoneNum": "183*******0",
                "provinceId": 1,
                "quantity": 1,
                "remark": "",
                "rightTotalAmount": 6,
                "score": 99,
                "stockType": 1,
                "townId": 0,
                "userAddress": "北京大兴区******",
                "userAgentId": 2,
                "userName": "王明君",
                "userPin": "京东朱长青",
                "userType": 1,
                "uuid": "4ca6f410-073c-1a50-1a5a-2b40a8de0390",
                "wareBusinessId": "100100871104"【skuid】
        }
         */

        /* plus-兑换优惠券
        {
            "activityId": 977501,
                "activityWareId": 1398801,【重要】
                "addrCode": 138539015,
                "addressDetail": "东方名城康郡******",
                "cityId": 1303,
                "countyId": 48714,
                "deliveryMode": 3,【系统发放】
                "deviceInfoDTO": {
                    "eid": "jdd03N74BJ5QUG5V2RYFLI3QNJ42EPZ5KMTAGJV5EQCYYWTW6FT3KH3Q6CTOMU7C464BFXCCDUGZKTP72ONPPQD66HG2TR4AAAAMYQXPZKSQAAAAACT3DRJ7OQ6MIAAX"
                },
                "doNotPerformance": 0,
                "exchangeScore": 2,
                "exchangeWareType": 2,
                "jdOrderIp": "112.49.253.73",
                "orderType": 2,
                "provinceId": 16,
                "quantity": 1,
                "remark": "",
                "sourceCode": "zszicon",
                "stockType": 1,
                "townId": 48751,
                "type": 1,
                "userAddress": "福建福xxx",
                "userIp": "11.103.184.144, 11.3.252.107",
                "userName": "陈xxx",
                "userPhone": "157*******0",
                "userPin": "jd_6465960218e11",
                "userType": 1,
                "uuid": "ad608b26-5455-82d1-c854-8d39fd166209",
                "wareBusinessId": "1033843904"【批次号】
        }
 */
        SubmitExchangeParam param = new SubmitExchangeParam();
        ExchangeApiParam requestParam = request.getParam();
        param.setRequestId(request.getRequestId());
        //对应老项目的protocol中的businessType
        param.setShopId(requestParam.getShopId());
        param.setActivityId(requestParam.getActivityId());
        param.setActivityWareId(requestParam.getActivityWareId());
        param.setUserPin(requestParam.getUserPin());
        param.setProvinceId(requestParam.getProvinceId());
        param.setCityId(requestParam.getCityId());
        param.setCountyId(requestParam.getCountyId());
        param.setTownId(requestParam.getTownId());
        param.setAddressDetail(requestParam.getAddressDetail());
        param.setQuantity(requestParam.getQuantity());
        param.setUserName(requestParam.getUserName());
        param.setUserPhone(requestParam.getUserPhone());
        param.setAddrCode(requestParam.getAddrCode());
        param.setFarePrice(requestParam.getFarePrice());
        param.setCouponAmount(requestParam.getCouponAmount());
        param.setSecretCodePhone(requestParam.getSecretCodePhone());
        param.setOrderType(requestParam.getOrderType());
        param.setSourceCode(requestParam.getSourceCode());
        param.setUserAgentId(requestParam.getUserAgentId());
        param.setType(requestParam.getType());
        param.setWareBusinessId(requestParam.getWareBusinessId());
        param.setCouponIds(requestParam.getCouponIds());
        param.setActivityId(requestParam.getActivityId());
        param.setSkuId(requestParam.getSkuId());
        param.setExchangeWareType(requestParam.getExchangeWareType());
        //设备信息，用于兑换支付券验资
        param.setDeviceInfoDTO(DeviceInfoConverter.convertDeviceInfoDTO(requestParam.getDeviceInfoDTO()));
        param.setRightTotalAmount(requestParam.getRightTotalAmount());
        param.setJdOrderIp(requestParam.getJdOrderIp());
        param.setJdOrderClient(requestParam.getJdOrderClient());
        param.setDeliveryMode(requestParam.getDeliveryMode());
        param.setUserIp(requestParam.getUserIp());
        return param;
    }

    private ExchangeApiResult buildSubmitExchangeResult(ExchangeOrderBO exchangeOrderBO) {
        ExchangeApiResult exchangeApiResult = new ExchangeApiResult();
        //将exchangeOrderBO转换为exchangeApiResult
        ExchangeOrderPayBO orderPay = exchangeOrderBO.getExchangePay();
        if (orderPay != null) {
            exchangeApiResult.setHasConsumeScore(orderPay.getPointStatus() == ScoreOptStatusEnum.HasReduced);
        }
        exchangeApiResult.setExchangeId(exchangeOrderBO.getOldExchangeId());
        exchangeApiResult.setPayReturnUrl(exchangeOrderBO.getExchangePay().getPayReturnUrl());
        exchangeApiResult.setRealNameVerificationReturnUrl(exchangeOrderBO.getRealNameVerificationReturnUrl());
        return exchangeApiResult;
    }

    @Override
    @AtpRecord
    public ApiResponse<CancelExchangeApiResult> cancelExchange(ApiRequest<CacalExchangeApiParam> request) {
        ApiResponse<CancelExchangeApiResult> apiResponse = new ApiResponse<>();
        try {
            apiResponse = jsfProviderTemplate.service("cancelExchange", request, param -> {
                CancelExchangeParam cancelExchangeParam = buildCancelExchangeParam(request);
                Result domainResult = exchangeOrderDomainService.cancelExchange(cancelExchangeParam);
                CancelExchangeApiResult result = buildCancelExchangeResult(domainResult);
                logger.info("【取消订单-正常】param={}, result={}",
                        JSON.toJSONString(request), JSON.toJSONString(result));
                return result;
            });
            return apiResponse;
        } catch (Exception ex) {
            logger.info("【取消订单-异常】param={}", JSON.toJSONString(request));
            apiResponse.setCode(ResultCodeEnum.ERROR_CODE_PROCESS_ERROR.getCode());
            apiResponse.setMessage(ResultCodeEnum.ERROR_CODE_PROCESS_ERROR.getMessage());
            return apiResponse;
        }
    }

    private CancelExchangeApiResult buildCancelExchangeResult(Result result) {
        CancelExchangeApiResult cancelExchangeApiResult = new CancelExchangeApiResult();
        if (result.isSuccess()) {
            cancelExchangeApiResult.setResult(true);
        } else {
            cancelExchangeApiResult.setResult(false);
        }
        cancelExchangeApiResult.setMessage(result.getMsg());
        return cancelExchangeApiResult;
    }

    private CancelExchangeParam buildCancelExchangeParam(ApiRequest<CacalExchangeApiParam> request) {
        CancelExchangeParam cancelExchangeParam = buildCancelExchangeParam(request.getParam());
        cancelExchangeParam.setRequestId(request.getRequestId());
        return cancelExchangeParam;
    }

    private CancelExchangeParam buildCancelExchangeParam(CacalExchangeApiParam param) {
        CancelExchangeParam cancelExchangeParam = new CancelExchangeParam();
        if (Objects.isNull(param)) {
            return cancelExchangeParam;
        }
        cancelExchangeParam.setUserPin(param.getUserPin());
        cancelExchangeParam.setOldExchangeOrderId(param.getOldExchangeId());
        cancelExchangeParam.setExchangeOrderId(param.getExchangeId());
        cancelExchangeParam.setShopId(param.getShopId());
        cancelExchangeParam.setRollbackType(param.getRollbackType());
        return cancelExchangeParam;
    }

    @Override
    public ApiResponse<UpdateOrderStatusApiResult> updateOrderStatus(ApiRequest<UpdateOrderStatusApiParam> request) {
        ApiResponse<UpdateOrderStatusApiResult> apiResponse = new ApiResponse<>();
        
        try {
            logger.info("【更新订单状态-开始】param={}", JSON.toJSONString(request));
            
            // 参数校验
            UpdateOrderStatusApiParam param = request.getParam();
            if (param == null || param.getOrderNo() == null || param.getOrderNo().trim().isEmpty()) {
                apiResponse.setCode(ResultCodeEnum.ERROR_CODE_PARAM_ERROR.getCode());
                apiResponse.setMessage("订单号不能为空");
                return apiResponse;
            }
            
            // 设置默认值
            String transactionState = param.getTransactionState();
            String exchangeOrderStatus = param.getExchangeOrderStatus();
            if (transactionState == null || transactionState.trim().isEmpty()) {
                transactionState = "S";
            }
            if (exchangeOrderStatus == null || exchangeOrderStatus.trim().isEmpty()) {
                exchangeOrderStatus = "PRODUCE_SUCCESS";
            }
            
            // 调用服务更新状态
            boolean updateResult = transactionOrderService.updateOrderStatus(
                param.getOrderNo(), transactionState, exchangeOrderStatus);
            
            // 构建返回结果
            UpdateOrderStatusApiResult result;
            if (updateResult) {
                result = UpdateOrderStatusApiResult.success(param.getOrderNo());
                apiResponse.setCode(ResultCodeEnum.SUCCESS.getCode());
                apiResponse.setMessage("更新成功");
            } else {
                result = UpdateOrderStatusApiResult.failure(param.getOrderNo(), "更新失败，请检查订单号是否存在");
                apiResponse.setCode(ResultCodeEnum.ERROR_CODE_PROCESS_ERROR.getCode());
                apiResponse.setMessage("更新失败");
            }
            
            apiResponse.setData(result);
            
            logger.info("【更新订单状态-正常】param={}, result={}", 
                       JSON.toJSONString(request), JSON.toJSONString(result));
            
            return apiResponse;
            
        } catch (Exception ex) {
            logger.error("【更新订单状态-异常】param={}, error={}", 
                        JSON.toJSONString(request), ex.getMessage(), ex);
            
            UpdateOrderStatusApiResult result = UpdateOrderStatusApiResult.failure(
                request.getParam() != null ? request.getParam().getOrderNo() : "unknown", 
                "系统异常：" + ex.getMessage());
            
            apiResponse.setCode(ResultCodeEnum.ERROR_CODE_PROCESS_ERROR.getCode());
            apiResponse.setMessage("系统异常");
            apiResponse.setData(result);
            
            return apiResponse;
        }
    }

    /**
     * 获取加密Token（用于压测）
     * @param params 包含pin、activityWareId和publicKey的参数
     * @return 加密后的token
     */
    @Override
    public ApiResponse<String> generateTestToken(Map<String, String> params) {
        ApiResponse<String> response = new ApiResponse<>();

        try {
            logger.info("【生成测试Token-开始】params={}", JSON.toJSONString(params));

            if (params == null) {
                response.setCode(ResultCodeEnum.ERROR_CODE_PARAM_ERROR.getCode());
                response.setMessage("请求参数不能为空");
                return response;
            }

            String pin = params.get("pin");
            String activityWareId = params.get("activityWareId");
            String publicKey = params.get("publicKey");

            if (pin == null || pin.trim().isEmpty()) {
                response.setCode(ResultCodeEnum.ERROR_CODE_PARAM_ERROR.getCode());
                response.setMessage("pin不能为空");
                return response;
            }

            if (activityWareId == null || activityWareId.trim().isEmpty()) {
                response.setCode(ResultCodeEnum.ERROR_CODE_PARAM_ERROR.getCode());
                response.setMessage("activityWareId不能为空");
                return response;
            }

            if (publicKey == null || publicKey.trim().isEmpty()) {
                response.setCode(ResultCodeEnum.ERROR_CODE_PARAM_ERROR.getCode());
                response.setMessage("publicKey不能为空");
                return response;
            }

            String token = SepTokenUtils.getToken(pin, activityWareId, publicKey);

            response.setCode(ResultCodeEnum.SUCCESS.getCode());
            response.setMessage("生成成功");
            response.setData(token);

            logger.info("【生成测试Token-成功】pin={}, activityWareId={}, token={}",
                    pin, activityWareId, token);

            return response;

        } catch (IllegalArgumentException e) {
            logger.error("【生成测试Token-参数错误】params={}, error={}",
                    JSON.toJSONString(params), e.getMessage());

            response.setCode(ResultCodeEnum.ERROR_CODE_PARAM_ERROR.getCode());
            response.setMessage(e.getMessage());
            return response;

        } catch (Exception ex) {
            logger.error("【生成测试Token-系统异常】params={}, error={}",
                    JSON.toJSONString(params), ex.getMessage(), ex);

            response.setCode(ResultCodeEnum.ERROR_CODE_PROCESS_ERROR.getCode());
            response.setMessage("系统异常：" + ex.getMessage());
            return response;
        }
    }
}
