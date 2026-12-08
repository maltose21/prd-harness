package com.jd.fin.pointmall.infra.score.impl;

import com.alibaba.fastjson.JSONObject;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fastjson.JSON;
import com.jd.fin.pointmall.constants.UmpConstant;
import com.jd.fin.pointmall.enums.ResultCodeEnum;
import com.jd.fin.pointmall.exception.BizExceptionFactory;
import com.jd.fin.pointmall.infra.common.GatewayResult;
import com.jd.fin.pointmall.infra.ducc.gateway.PointsConfigGateway;
import com.jd.fin.pointmall.infra.score.converter.JPeasRequestConverter;
import com.jd.fin.pointmall.infra.score.converter.PointConfigBuilder;
import com.jd.fin.pointmall.infra.score.converter.ScoreParamConverter;
import com.jd.fin.pointmall.infra.score.dataobject.DeductPointResult;
import com.jd.fin.pointmall.infra.score.dataobject.PointBO;
import com.jd.fin.pointmall.infra.score.dataobject.RollbackDeductPointResult;
import com.jd.fin.pointmall.infra.score.enums.OperationTypeEnum;
import com.jd.fin.pointmall.infra.score.enums.ScoreParamBuilderEnum;
import com.jd.fin.pointmall.infra.score.gateway.PointGateway;
import com.jd.fin.pointmall.infra.score.handler.PointsBeanFactory;
import com.jd.fin.pointmall.infra.score.param.ScoreBasicParam;
import com.jd.fin.pointmall.infra.score.param.ScoreOperateParam;
import com.jd.fin.pointmall.infra.score.param.ScorePointsParam;
import com.jd.fin.pointmall.infra.score.param.ScoreRollBackParam;
import com.jd.jpos.jingbean.rpc.dto.JPeasRequest;
import com.jd.jpos.jingbean.rpc.en.JingBeanResultCode;
import com.jd.jpos.jingbean.rpc.jsf.JingBeanJsfFacade;
import com.jd.jpos.jingbean.rpc.vo.Result;
import com.jd.ump.profiler.CallerInfo;
import com.jd.ump.profiler.proxy.Profiler;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;

import javax.annotation.Resource;
import java.util.Date;
import java.util.Objects;


@Service
public class PointGatewayImpl implements PointGateway {

    private final DongLogger log = DongLogger.getLogger(PointGatewayImpl.class);

    @Resource
    private PointsConfigGateway pointsConfigGateway;

    @Resource
    private PointsBeanFactory pointsBeanFactory;

    @Resource
    private JingBeanJsfFacade unifyJingBeanJsfFacade;

    private static final String SUCCESS_CODE = "0000";

    @Override
    public GatewayResult<DeductPointResult> deductPoint(PointBO pointBO) {
        String supplier = ScoreParamBuilderEnum.POINTS.getSupplier();
        String jsfConfig = pointsConfigGateway.queryPointJSFConfigDefault(pointBO.getShopId());
        if (!StringUtils.hasText(jsfConfig)) {
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_PARAM_ERROR);
        }
        ScorePointsParam supplierParam = PointConfigBuilder.buildScorePointsParam(jsfConfig);
        ScoreBasicParam<ScorePointsParam> basicParam =
                ScoreParamConverter.buildScoreBasicParam(pointBO, supplierParam, supplier);
        ScoreOperateParam<ScorePointsParam> param =
                ScoreParamConverter.buildScoreOperateParam(pointBO, OperationTypeEnum.SUBTRACT.getCode());
        param.setScoreBasicParam(basicParam);
        param.setUniformBizInfo(PointConfigBuilder.buildUniformBizInfo(supplierParam));
        return this.execDeductPoint(param);
    }

    @Override
    public GatewayResult<RollbackDeductPointResult> rollbackDeductPoint(PointBO pointBO) {
        String supplier = ScoreParamBuilderEnum.POINTS.getSupplier();
        String jsfConfig = pointsConfigGateway.queryPointJSFConfigDefault(pointBO.getShopId());
        if (!StringUtils.hasText(jsfConfig)) {
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_PARAM_ERROR);
        }
        ScorePointsParam supplierParam = PointConfigBuilder.buildScorePointsParam(jsfConfig);
        ScoreBasicParam<ScorePointsParam> basicParam =
                ScoreParamConverter.buildScoreBasicParam(pointBO, supplierParam, supplier);
        ScoreRollBackParam<ScorePointsParam> param =
                ScoreParamConverter.buildScoreRollBackParam(pointBO, OperationTypeEnum.SUBTRACT.getCode());
        param.setScoreBasicParam(basicParam);
        param.setUniformBizInfo(PointConfigBuilder.buildUniformBizInfo(supplierParam));
        return this.execRollbackDeductPoint(param);
    }

    private GatewayResult<DeductPointResult> execDeductPoint(ScoreOperateParam<ScorePointsParam> param) {
        GatewayResult<DeductPointResult> result = new GatewayResult<>();
        JPeasRequest jPeasRequest = JPeasRequestConverter.buildOperateJPeasRequest(param);
        result.setSuccess(false);
        result.setRequestId(param.getUuid());
        result.setOperationParam(JSON.toJSONString(jPeasRequest));
        CallerInfo callerInfo = Profiler.registerInfo(
                UmpConstant.JBEAN_CONSUME_BEANS, UmpConstant.APP_NAME, false, true);
        CallerInfo callerInfoTenant = Profiler.registerInfo(
                JPeasRequestConverter.getTenantUmpKey(UmpConstant.JBEAN_CONSUME_BEANS, jPeasRequest.getTenantId()),
                UmpConstant.APP_NAME, false, true);
        Result<String> rpcResult;
        try {
            DeductPointResult deductPointResult = new DeductPointResult();
            deductPointResult.setDeductTime(new Date());
            // gateway操作结果的放置
            result.setOperateTime(new Date());
            log.info("PointGatewayImpl.execConsumeScore jPeasRequest: {}", JSON.toJSONString(jPeasRequest));
            JingBeanJsfFacade jjingBeanJsfFacade = this.getJingBeanJsfFacade(param.getScoreBasicParam());
            rpcResult = jjingBeanJsfFacade.consumeBeans(jPeasRequest);
            result.setOperationResult(JSON.toJSONString(rpcResult));
            result.setCode(rpcResult.getCode());
            result.setMessage(rpcResult.getMsg());
            result.setSuccess(this.isRPCResultSuccess(rpcResult));
            deductPointResult.setDeductFinishedTime(new Date());
            result.setData(deductPointResult);
            log.info("PointGatewayImpl.execConsumeScore result: {}", rpcResult);
        } catch (Exception e) {
            log.error("call jingBeanJsfFacade.consumeBeans error,param is {}", JSON.toJSONString(jPeasRequest), e);
            Profiler.functionError(callerInfo);
            Profiler.functionError(callerInfoTenant);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
            Profiler.registerInfoEnd(callerInfoTenant);
        }
        return result;
    }

    private GatewayResult<RollbackDeductPointResult> execRollbackDeductPoint(ScoreRollBackParam<ScorePointsParam> param) {
        GatewayResult<RollbackDeductPointResult> result = new GatewayResult<>();
        log.info("PointGatewayImpl.rollBackScore-param: {}", param);
        JPeasRequest jPeasRequest = JPeasRequestConverter.buildRollBackJPeasRequest(param);
        jPeasRequest.setAmount(param.getOldScore());
        result.setSuccess(false);
        result.setRequestId(param.getUuid());
        result.setOperateTime(new Date());
        // 操作参数
        result.setOperationParam(JSON.toJSONString(jPeasRequest));
        log.info("PointGatewayImpl call getJingBeanJsfFacade.rollbackeBeans jPeasRequest: {}", jPeasRequest);
        Result<String> rpcResult;
        CallerInfo callerInfo = Profiler.registerInfo(
                UmpConstant.JBEAN_ROLLBACK_BEANS, UmpConstant.APP_NAME, false, true);
        CallerInfo callerInfoTenant = Profiler.registerInfo(
                JPeasRequestConverter.getTenantUmpKey(UmpConstant.JBEAN_ROLLBACK_BEANS, jPeasRequest.getTenantId()),
                UmpConstant.APP_NAME, false, true);
        try {
            rpcResult = this.getJingBeanJsfFacade(param.getScoreBasicParam()).rollbackeBeans(jPeasRequest);
            // 操作结果
            result.setOperationResult(JSON.toJSONString(rpcResult));
            result.setCode(rpcResult.getCode());
            result.setMessage(rpcResult.getMsg());
            result.setSuccess(this.isRPCResultSuccess(rpcResult));
        } catch (Exception e) {
            log.error("PointGatewayImpl call jingBeanJsfFacade.rollbackeBeans error,param is {}", jPeasRequest, e);
            Profiler.functionError(callerInfo);
            Profiler.functionError(callerInfoTenant);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
            Profiler.registerInfoEnd(callerInfoTenant);
        }
        log.info("PointGatewayImpl call getJingBeanJsfFacade.rollbackeBeans result: {}", rpcResult);
        return result;
    }

    private JingBeanJsfFacade getJingBeanJsfFacade(ScoreBasicParam<ScorePointsParam> param) {
        ScorePointsParam scorePointsParam = param.getSupplierParam();
        return pointsBeanFactory.buildJingBeanJsfFacade(
                scorePointsParam.getPointsType(), scorePointsParam.getSite(),
                scorePointsParam.getTenantId(), param.getBusinessGroup()
        );
    }

    private JingBeanJsfFacade getJingBeanJsfFacade(ScorePointsParam supplierParam,Integer bizType) {
        return pointsBeanFactory.buildJingBeanJsfFacade(
                supplierParam.getPointsType(), supplierParam.getSite(),
                supplierParam.getTenantId(), bizType
        );
    }

    @Override
    public int getUserPointBalance(String shopId, String pin,Integer bizType) {
        String jsfConfig = pointsConfigGateway.queryPointJSFConfigDefault(Integer.valueOf(shopId));
        if (!StringUtils.hasText(jsfConfig)) {
            throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_PARAM_ERROR);
        }
        ScorePointsParam supplierParam = PointConfigBuilder.buildScorePointsParam(jsfConfig);
        log.info("PointGatewayImpl getUserPointBalance for {}", pin);
        JPeasRequest jPeasRequest = JPeasRequestConverter.initJPeasRequest(pin, supplierParam);
        log.info("PointGatewayImpl call jingBeanJsfFacade.balanceBeans param = {}", JSONObject.toJSONString(jPeasRequest));
        try {
            JingBeanJsfFacade jingBeanJsfFacade = getJingBeanJsfFacade(supplierParam, bizType);
            Result<Integer> result = jingBeanJsfFacade.balanceBeans(jPeasRequest);
            log.info("PointGatewayImpl call jingBeanJsfFacade.balanceBeans result = {}", JSONObject.toJSONString(result));
            if (isRPCResultError(result)) {
                throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_QUERY_USER_SCORE);
            }
            log.info("【查询青绿积分结果】{} Method:getUserPointBalance point:{}", getClass().getName(), result.getData());
            return result.getData();
        } catch (Exception e) {
            log.error("PointGatewayImpl call jingBeanJsfFacade.balanceBeans error,param is {}", jPeasRequest, e);
            throw e;
        }
    }

    private boolean isRPCResultError(Result<?> result) {
        return Objects.isNull(result.getData())
                || !(JingBeanResultCode.SUCCESS.getCode().equals(result.getCode())
                || JingBeanResultCode.REPEAT.getCode().equals(result.getCode())
                || JingBeanResultCode.RESPONSE_CODE_ROLLED_BACK_TRANSACTION.getCode().equals(result.getCode())
        );
    }
    private boolean isRPCResultSuccess(Result<?> result) {
        return !isRPCResultError(result);
    }
}
