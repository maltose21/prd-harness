package com.jd.fin.pointmall.domain.exchange.saga.cancel.action.impl;

import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderBO;
import com.jd.fin.pointmall.domain.exchange.repository.ExchangeOrderRepository;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.CancelExchangeContext;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.CancelExchangeContextWrapper;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.action.RollbackUserPointAction;
import com.jd.fin.pointmall.domain.exchange.saga.submit.action.impl.DeductUserPointActionImpl;
import com.jd.fin.pointmall.domain.point.service.PointService;
import com.jd.fin.pointmall.domain.point.service.converter.PointBOConverter;
import com.jd.fin.pointmall.infra.common.GatewayResult;
import com.jd.fin.pointmall.infra.score.dataobject.PointBO;
import com.jd.fin.pointmall.infra.score.dataobject.RollbackDeductPointResult;
import com.jd.tx.common.domain.BusinessContext;
import org.springframework.stereotype.Component;

import javax.annotation.Resource;

@Component
public class RollbackUserPointActionImpl implements RollbackUserPointAction {
    private final DongLogger log = DongLogger.getLogger(DeductUserPointActionImpl.class);


    @Resource
    private PointService pointService;

    @Resource
    private ExchangeOrderRepository exchangeOrderRepository;

    @Override
    public boolean action(BusinessContext businessContext) {
        CancelExchangeContextWrapper businessContextWrapper = new CancelExchangeContextWrapper(businessContext);
        CancelExchangeContext cancelExchangeContext = businessContextWrapper.getCancelExchangeContext();
        ExchangeOrderBO exchangeOrderBO = cancelExchangeContext.getExchangeOrderBO();
        log.info("【取消兑换】订单id={} 正向-回滚扣减积分-准备执行", exchangeOrderBO.getId());
        try {
            if (exchangeOrderBO.isSkipCancelExchange()) {
                log.info("【取消兑换】订单id={} 正向-回滚扣减积分-幂等成功", exchangeOrderBO.getId());
                return true;
            }
            PointBO pointBO = PointBOConverter.buildScorePointsBO(exchangeOrderBO);
            pointBO.setOperateRemark(String.format("取消兑换-%s", pointBO.getSkuShowName()));
            GatewayResult<RollbackDeductPointResult> gatewayResult = pointService.rollbackDeductPointFromCancel(pointBO);
            cancelExchangeContext.setRollbackDeductPointGatewayResult(gatewayResult);
            if (gatewayResult.isSuccess()) {
                log.info("【取消兑换】订单id={} 正向-回滚扣减积分-成功", exchangeOrderBO.getId());
                return true;
            } else {
                cancelExchangeContext.setError(gatewayResult.getCode(), gatewayResult.getMessage());
                log.info("【取消兑换】订单id={} 正向-回滚扣减积分-失败", exchangeOrderBO.getId());
                return false;
            }
        } catch (Exception e) {
            log.error("【取消兑换】订单id={} 正向-回滚扣减积分-异常", exchangeOrderBO.getId(), e);
            return false;
        }
    }

    @Override
    public boolean compensate(BusinessContext businessContext) {
        return true;
    }
}
