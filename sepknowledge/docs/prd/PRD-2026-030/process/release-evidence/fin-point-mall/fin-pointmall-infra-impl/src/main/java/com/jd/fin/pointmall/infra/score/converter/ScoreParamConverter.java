package com.jd.fin.pointmall.infra.score.converter;

import com.alibaba.fastjson.JSON;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.infra.score.dataobject.PointBO;
import com.jd.fin.pointmall.infra.score.param.ScoreBasicParam;
import com.jd.fin.pointmall.infra.score.param.ScoreOperateParam;
import com.jd.fin.pointmall.infra.score.param.ScorePointsParam;
import com.jd.fin.pointmall.infra.score.param.ScoreRollBackParam;

import java.util.Date;
import java.util.Objects;

public class ScoreParamConverter {
    private final static DongLogger log = DongLogger.getLogger(ScoreParamConverter.class);

    public final static String EXCHANGE_ID = "exchangeId_";


    public static ScoreBasicParam<ScorePointsParam> buildScoreBasicParam(PointBO pointBO,
                                                                         ScorePointsParam supplierParam,
                                                                         String supplier) {
        ScoreBasicParam<ScorePointsParam> basicParam = new ScoreBasicParam<>();
        basicParam.setBusinessType(pointBO.getShopId());
        basicParam.setBusinessGroup(pointBO.getBizType());
        basicParam.setUserPin(pointBO.getUserPin());
        basicParam.setSupplierParam(supplierParam);
        basicParam.setSupplierName(supplier);
        log.info("ScoreParamConverter.buildScoreBasicParam call basicParam:{}", com.alibaba.fastjson.JSON.toJSONString(basicParam));
        return basicParam;
    }

    public static ScoreOperateParam<ScorePointsParam> buildScoreOperateParam(PointBO pointBO,
                                                                             Integer operateType) {
        ScoreOperateParam<ScorePointsParam> param = new ScoreOperateParam<>();
        param.setUuid(pointBO.getRequestId());
        param.setOperateType(operateType);
//      扣减积分数量
        Integer operateScore = pointBO.getPointPay();
        param.setOperateScore(operateScore);
//      兑换流水描述
        param.setOperateRemark(pointBO.getOperateRemark());
        param.setCreateDate(new Date());
        String exchangeOrderId = pointBO.getExchangeOrderId();
        if (Objects.nonNull(exchangeOrderId)) {
            param.setBusinessBill1(EXCHANGE_ID + exchangeOrderId);
        }
//        todo 下单扩展字段
//        else if(Objects.nonNull(exchange.getExtMap())
//                && Objects.nonNull(exchange.getExtMap().get(ExchangeExtMapEnum.SCORE_PLAN_ID.getKey()))) {
//            // businessbill1 放积分计划id（scorePlanId)
//            param.setBusinessBill1(SCORE_PLAN_ID + exchange.getExtMap().get(ExchangeExtMapEnum.SCORE_PLAN_ID.getKey()));
//        }
        param.setBusinessBill2(pointBO.getSkuId());
        log.info("ScoreParamConverter.buildScoreOperateParam param:{}", com.alibaba.fastjson.JSON.toJSONString(param));
        return param;
    }

    /**
     * 构建积分适配服务入参-回滚 --新版接口
     */
    public static ScoreRollBackParam<ScorePointsParam> buildScoreRollBackParam(PointBO pointBO,
                                                                               Integer operateType) {
        ScoreRollBackParam<ScorePointsParam> param = new ScoreRollBackParam<>();
        param.setUuid(pointBO.getRequestId());
        param.setOperateType(operateType);
//      扣减积分数量
        Integer operateScore = pointBO.getPointPay();
        param.setOperateScore(operateScore);
        param.setRollBackUuid(pointBO.getRequestId());
//      商品兑换积分
        param.setOldScore(pointBO.getPointNumber());
        param.setOperateRemark(pointBO.getOperateRemark());
        param.setCreateDate(new Date());
//        todo 下单扩展字段
//        if(Objects.nonNull(exchange.getId())) {
//            param.setBusinessBill1(EXCHANGE_ID + exchange.getId());
//        }else if(Objects.nonNull(exchange.getExtMap()) && Objects.nonNull(exchange.getExtMap().get(ExchangeExtMapEnum.SCORE_PLAN_ID.getKey()))) {
//            // businessbill1 放积分计划id（scorePlanId)
//            param.setBusinessBill1(SCORE_PLAN_ID + exchange.getExtMap().get(ExchangeExtMapEnum.SCORE_PLAN_ID.getKey()));
//        }
        param.setBusinessBill2(pointBO.getSkuId());
        log.info("ScoreParamConverter.buildScoreRollBackParam param:{}", JSON.toJSONString(param));
        return param;
    }
}
