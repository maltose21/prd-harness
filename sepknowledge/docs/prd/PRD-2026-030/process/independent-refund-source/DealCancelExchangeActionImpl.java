package com.jd.fin.pointmall.domain.exchange.saga.cancel.action.impl;

import com.alibaba.fastjson.JSON;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderBO;
import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderOperateBO;
import com.jd.fin.pointmall.domain.exchange.param.CancelExchangeParam;
import com.jd.fin.pointmall.domain.exchange.repository.ExchangeOrderRepository;
import com.jd.fin.pointmall.domain.exchange.saga.SagaUtils;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.CancelExchangeContext;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.CancelExchangeContextWrapper;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.action.DealCancelExchangeAction;
import com.jd.fin.pointmall.enums.ExchangeOperateTypeEnum;
import com.jd.fin.pointmall.enums.OperateStatusEnum;
import com.jd.fin.pointmall.enums.ResultCodeEnum;
import com.jd.fin.pointmall.enums.YnEnum;
import com.jd.fin.pointmall.infra.dongdal.PointmallSequence;
import com.jd.tx.common.domain.BusinessContext;
import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Component;

import javax.annotation.Resource;
import java.util.*;

@Component
public class DealCancelExchangeActionImpl implements DealCancelExchangeAction {

    private static final DongLogger logger = DongLogger.getLogger(DealCancelExchangeActionImpl.class);

    @Resource
    private PointmallSequence pointmallSequence;

    @Resource
    private ExchangeOrderRepository exchangeOrderRepository;

    @Override
    public boolean action(BusinessContext businessContext) {
        //插入一个取消的operate表并放入上下文，2 主表变成取消中
        CancelExchangeContext context = new CancelExchangeContextWrapper(businessContext).getCancelExchangeContext();
        ExchangeOrderBO exchangeOrderBO = context.getExchangeOrderBO();
        CancelExchangeParam cancelExchangeParam =context.getCancelExchangeParam();
        logger.info("【取消兑换】订单id={} 正向-更新兑换单为取消中-准备执行", exchangeOrderBO.getId());
        try {
            //构建取消操作对象
            ExchangeOrderOperateBO cancelExchangeOperateBO = buildCancelExchangeOperateBO(exchangeOrderBO,cancelExchangeParam);
            exchangeOrderBO.getExchangeOperateList().add(cancelExchangeOperateBO);
            exchangeOrderRepository.updateExchangeOrderCanceling(exchangeOrderBO);
            logger.info("【取消兑换】订单id={} 正向-更新兑换单为取消中-成功", exchangeOrderBO.getId());
            return true;
        } catch (Exception e) {
            context.setError(ResultCodeEnum.ERROR_CODE_CANCEL_EXCHANGE_FAIL);
            logger.error("【取消兑换】订单id={} 正向-更新兑换单为取消中-异常", exchangeOrderBO.getId(), e);
            return false;
        }
    }


    @Override
    public boolean compensate(BusinessContext businessContext) {
        //更新取消兑换操作记录失败 主表变为兑换成功
        CancelExchangeContextWrapper contextWrapper = new CancelExchangeContextWrapper(businessContext);
        CancelExchangeContext context = contextWrapper.getCancelExchangeContext();
        ExchangeOrderBO exchangeOrderBO = context.getExchangeOrderBO();
        logger.info("【取消兑换】订单id={} 逆向-更新兑换单为取消中-准备执行", exchangeOrderBO.getId());
        CancelExchangeParam cancelExchangeParam = context.getCancelExchangeParam();
        ExchangeOrderOperateBO operateBO = exchangeOrderBO.
                queryExchangeOrderOperateByOperateTypeAndStatus(ExchangeOperateTypeEnum.CANCEL_EXCHANGE_ORDER, OperateStatusEnum.EXECUTING);
        if (Objects.nonNull(operateBO)) {
            operateBO.setErrorCode(context.getErrorCode());
            operateBO.setErrorDesc(context.getErrorMsg());
        }
        try {
            String exchangeOrderId = exchangeOrderRepository.updateExchangeOrderCancelingFailed(exchangeOrderBO, cancelExchangeParam);
            if (StringUtils.isEmpty(exchangeOrderId)) {
                //应对正向超时场景
                return SagaUtils.isAllowedEmptyRollback(businessContext);
            }
            logger.info("【取消兑换】订单id={} 逆向-更新兑换单为兑换成功-成功", exchangeOrderBO.getId());
            return true;
        } catch (Exception e) {
            contextWrapper.getCancelExchangeContext().setError(ResultCodeEnum.ERROR_CODE_CANCEL_EXCHANGE_COMPENSATE_FAIL);
            logger.error("【取消兑换】订单id={} 逆向-更新兑换单为兑换成功-异常", exchangeOrderBO.getId(), e);
            return false;
        }
    }


    private ExchangeOrderOperateBO buildCancelExchangeOperateBO(ExchangeOrderBO exchangeOrderBO,CancelExchangeParam cancelExchangeParam) {
        ExchangeOrderOperateBO cancelExchangeOperateBO=new ExchangeOrderOperateBO();
        Date date = new Date();
        cancelExchangeOperateBO.setId(pointmallSequence.getExchangeOrderOperateSequence(exchangeOrderBO.getUserPin()));
        cancelExchangeOperateBO.setExchangeOrderId(exchangeOrderBO.getId());
        cancelExchangeOperateBO.setUserPin(exchangeOrderBO.getUserPin());
        cancelExchangeOperateBO.setShopId(exchangeOrderBO.getShopId());
        cancelExchangeOperateBO.setRequestId(cancelExchangeParam.getRequestId());
        cancelExchangeOperateBO.setOperateType(ExchangeOperateTypeEnum.CANCEL_EXCHANGE_ORDER);
        cancelExchangeOperateBO.setOperateTime(date);
        cancelExchangeOperateBO.setOperateUser(exchangeOrderBO.getUserPin());
        cancelExchangeOperateBO.setOperateParam(JSON.toJSONString(cancelExchangeParam));
        cancelExchangeOperateBO.setOperateResult(OperateStatusEnum.EXECUTING.getCodeStr());
        cancelExchangeOperateBO.setErrorCode(ResultCodeEnum.SUCCESS.getCode());
        cancelExchangeOperateBO.setErrorDesc(ResultCodeEnum.SUCCESS.getMessage());
        cancelExchangeOperateBO.setStatus(OperateStatusEnum.EXECUTING);
        cancelExchangeOperateBO.setYn(YnEnum.VALID);
        cancelExchangeOperateBO.setCreated(date);
        cancelExchangeOperateBO.setCreatedBy(exchangeOrderBO.getUserPin());
        cancelExchangeOperateBO.setModified(date);
        cancelExchangeOperateBO.setModifiedBy(exchangeOrderBO.getUserPin());
        return cancelExchangeOperateBO;
    }
}
