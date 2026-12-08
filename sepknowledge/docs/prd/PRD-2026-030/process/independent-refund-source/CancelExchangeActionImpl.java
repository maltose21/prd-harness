package com.jd.fin.pointmall.domain.exchange.saga.cancel.action.impl;

import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderBO;
import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderLogBO;
import com.jd.fin.pointmall.domain.exchange.repository.ExchangeOrderRepository;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.CancelExchangeContext;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.CancelExchangeContextWrapper;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.action.CancelExchangeAction;
import com.jd.fin.pointmall.domain.exchange.service.ExchangeOrderLogService;
import com.jd.fin.pointmall.enums.ResultCodeEnum;
import com.jd.tx.common.domain.BusinessContext;
import org.springframework.stereotype.Component;

import javax.annotation.Resource;
import java.util.List;

@Component
public class CancelExchangeActionImpl implements CancelExchangeAction {

    private static final DongLogger logger = DongLogger.getLogger(CancelExchangeActionImpl.class);

    @Resource
    private ExchangeOrderRepository exchangeOrderRepository;

    @Resource
    private ExchangeOrderLogService exchangeOrderLogService;

    @Override
    public boolean action(BusinessContext businessContext) {
        //1、兑换置为已取消，2、更新operate表结果，3、记录积分出入参、4记录作废券出入参, 5记录退库log
        CancelExchangeContext context = new CancelExchangeContextWrapper(businessContext).getCancelExchangeContext();
        ExchangeOrderBO exchangeOrderBO = context.getExchangeOrderBO();
        String cancelRequestId = context.getCancelExchangeParam().getRequestId();
        try {
            if (exchangeOrderBO.isSkipCancelExchange()) {
                logger.info("【取消兑换】订单id={} 正向-更新为已取消-幂等成功", exchangeOrderBO.getId());
                return true;
            }
            //构建退库、积分回滚、废券日志对象
            List<ExchangeOrderLogBO> cancelExchangeLogList = exchangeOrderLogService.buildCancelExchangeLogs(context);
            exchangeOrderBO.setExchangeOrderLogList(cancelExchangeLogList);

            exchangeOrderRepository.updateCancelExchangeSuccess(exchangeOrderBO,cancelRequestId);
            logger.info("【取消兑换】订单id={} 正向-更新为已取消-成功", exchangeOrderBO.getId());
            return true;
        } catch (Exception e) {
            context.setError(ResultCodeEnum.ERROR_CODE_CANCEL_EXCHANGE_FAIL);
            logger.error("【取消兑换】订单id={} 正向-更新为已取消-异常", exchangeOrderBO.getId(), e);
            return false;
        }
    }

    @Override
    public boolean compensate(BusinessContext businessContext) {
        return true;
    }
}
