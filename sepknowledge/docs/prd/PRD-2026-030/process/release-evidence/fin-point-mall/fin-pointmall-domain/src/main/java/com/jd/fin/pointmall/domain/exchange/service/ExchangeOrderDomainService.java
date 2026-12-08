package com.jd.fin.pointmall.domain.exchange.service;

import com.jd.component.donglog.log.DongLogger;
import com.jd.coupon.idempotent.uuid.UUIDCreator;
import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderBO;
import com.jd.fin.pointmall.domain.exchange.checkhandler.cancel.AbstractCancelExchangeCheckHandler;
import com.jd.fin.pointmall.domain.exchange.checkhandler.cancel.CancelExchangeOrderCheckChainFactory;
import com.jd.fin.pointmall.domain.exchange.checkhandler.submit.AbstractExchangeOrderCheckHandler;
import com.jd.fin.pointmall.domain.exchange.checkhandler.submit.ExchangeOrderCheckChainFactory;
import com.jd.fin.pointmall.domain.exchange.checkhandler.submit.SubmitCheckContext;
import com.jd.fin.pointmall.domain.exchange.param.CancelExchangeParam;
import com.jd.fin.pointmall.domain.exchange.param.SubmitExchangeParam;
import com.jd.fin.pointmall.domain.exchange.repository.ExchangeOrderPayRepository;
import com.jd.fin.pointmall.domain.exchange.saga.SagaStateMachineFactory;
import com.jd.fin.pointmall.domain.exchange.saga.SagaTxEnum;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.CancelExchangeContext;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.CancelExchangeContextWrapper;
import com.jd.fin.pointmall.domain.exchange.saga.submit.SubmitExchangeContext;
import com.jd.fin.pointmall.domain.exchange.saga.submit.SubmitSagaContextHelper;
import com.jd.fin.pointmall.domain.third.jdpay.PayPlatformService;
import com.jd.fin.pointmall.enums.ExchangeWareTypeEnum;
import com.jd.fin.pointmall.enums.ResultCodeEnum;
import com.jd.fin.pointmall.exception.BizExceptionFactory;
import com.jd.fin.pointmall.infra.dongdal.PointmallSequence;
import com.jd.tx.common.Result;
import com.jd.tx.saga.machine.StateMachine;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.HashMap;
import java.util.Map;

@Service
public class ExchangeOrderDomainService {

    private DongLogger logger = DongLogger.getLogger(ExchangeOrderDomainService.class);

    @Resource
    private ExchangeOrderCheckChainFactory exchangeOrderCheckChainFactory;

    @Resource
    private CancelExchangeOrderCheckChainFactory cancelExchangeOrderCheckChainFactory;

    @Resource
    private SagaStateMachineFactory sagaStateMachineFactory;

    @Resource
    private PointmallSequence pointmallSequence;

    @Resource
    private PayPlatformService payPlatformService;
    @Resource
    private ExchangeOrderPayRepository exchangeOrderPayRepository;


    public ExchangeOrderBO submitExchange(SubmitExchangeParam submitExchangeParam) {
        // 1、初始化上下文
        SubmitCheckContext checkContext = new SubmitCheckContext();
        checkContext.setSubmitExchangeParam(submitExchangeParam);

        // 2、前置校验
        AbstractExchangeOrderCheckHandler checkHandler = exchangeOrderCheckChainFactory.getChain();
        checkHandler.check(checkContext);
        if (checkContext.isError()) {
            if (ResultCodeEnum.REPEAT_REQUEST.getCode().equals(checkContext.getErrorCode())) {
                logger.warn("【幂等请求】【{}】, checkContext:【{}】", submitExchangeParam.getRequestId(), checkContext);
                return checkContext.getExchangeOrderBO();
            } else {
                logger.error("【兑换校验异常】【{}】, checkContext:【{}】", submitExchangeParam.getRequestId(), checkContext);
                throw BizExceptionFactory.build(checkContext.getErrorCode(), checkContext.getErrorMsg());
            }
        }

        SubmitExchangeContext exchangeContext = new SubmitExchangeContext();
        // 3、构建提交上下文。TODO 待简化，提取到单独方法内 zhuchangqing5
        // - 要求精简，该上下文需要保存到数据库，否则可能会比较大。
        // - 要求尽量在此创建关键信息，否则Saga任务重试时，可能获取当前节点创建的内容。
        String exchangeOrderId = pointmallSequence.getExchangeOrderSequence(submitExchangeParam.getUserPin());
        exchangeContext.setExchangeOrderId(exchangeOrderId);
        // 缓存中的UserTaxBO有效期时间较短，SubmitCheckContext又不持久化，所以将UserTaxBO放到SubmitExchangeContext上进行持久化，方便Saga Action使用
        exchangeContext.setUserTaxBO(checkContext.getUserTaxBO());
        exchangeContext.setSubmitExchangeParam(submitExchangeParam);
        exchangeContext.setExchangeOrderCacheKeyMap(checkContext.getExchangeOrderCacheKeyMap());
        if (ExchangeWareTypeEnum.isCoupon(submitExchangeParam.getExchangeWareType())) {
            // 需要使用优惠券的UUID.createor生成，否则，优惠券测无法保证幂等。
            exchangeContext.setCouponRequestId(UUIDCreator.create());
        }

        // 4、提交兑换单
        Map<String, Object> submitSagaContext = SubmitSagaContextHelper.builder()
                .submitCheckContext(checkContext)
                .submitExchangeContext(exchangeContext)
                .build();
        StateMachine submitStateMachine = sagaStateMachineFactory.getSubmitExchangeInstance();
        String txId = SagaTxEnum.SUBMIT_EXCHANGE.getTxId(exchangeOrderId, System.currentTimeMillis());
        Result submitResult = submitStateMachine.execute(exchangeOrderId, txId, submitSagaContext, 10);
        if (!submitResult.isSuccess() || exchangeContext.isError()) {
            logger.error("【兑换单提交失败】【{}】, context:【{}】", submitExchangeParam.getRequestId(), exchangeContext);
            if (exchangeContext.getErrorCode() == null) {
                exchangeContext.setError(ResultCodeEnum.ERROR_CODE_SUBMIT_SUCCESS_EXCHANGE_IS_ERROR);
            }
            //自定义监控错误码进行自动下架商品操作
            dontMonitorWareAutoDown(submitExchangeParam, exchangeContext, exchangeOrderId);
            throw BizExceptionFactory.build(exchangeContext.getErrorCode(), exchangeContext.getErrorMsg());
        }

        // 5、后置处理
        // ERP订单，需要生成支付链接。如果生成异常，返回特定错误码，提示用户到兑换单详情重新发起支付即可，不必因为没有生成支付链接而使兑换单失败。
        String payReturnUrl = payPlatformService.getPayReturnUrl(exchangeContext.getSubmitExchangeParam(), exchangeContext.getExchangeOrderBO(), checkContext.getActivity());
        exchangeContext.getExchangeOrderBO().getExchangePay().setPayReturnUrl(payReturnUrl); // 无法返回特定错误码，兑换单已成功，若返回错误码，则无法返回兑换单id

        // 6、返回结果
        return exchangeContext.getExchangeOrderBO();
    }



    public Result cancelExchange(CancelExchangeParam cancelExchangeParam) {
        // 1、初始化上下文
        CancelExchangeContext context = new CancelExchangeContext();
        context.setCancelExchangeParam(cancelExchangeParam);

        // 2、前置校验
        AbstractCancelExchangeCheckHandler checkHandler = cancelExchangeOrderCheckChainFactory.getChain();
        checkHandler.check(context);
        if (context.isError()) {
            logger.error("【校验异常】【{}】, context:【{}】", cancelExchangeParam.getExchangeOrderId(), context);
            throw BizExceptionFactory.build(context.getErrorCode(), context.getErrorMsg());
        }

        String exchangeOrderId = context.getExchangeOrderBO().getId();

        // 3、取消兑换单
        Map<String, Object> sagaContext = new HashMap<>();
        sagaContext.put(CancelExchangeContextWrapper.CANCEL_EXCHANGE_CONTEXT, context);
        String txId = SagaTxEnum.CANCEL_EXCHANGE.getTxId(exchangeOrderId, System.currentTimeMillis());
        StateMachine stateMachine = sagaStateMachineFactory.getCancelExchangeInstance();
        Result updateResult = stateMachine.execute(exchangeOrderId, txId, sagaContext, 10);
        if (!updateResult.isSuccess() || context.isError()) {
            logger.error("【取消订单失败Saga】【{}】, context:【{}】", cancelExchangeParam.getExchangeOrderId(), context);
            throw BizExceptionFactory.build(context.getErrorCode(), context.getErrorMsg());
        }

        // 4、返回结果
        return updateResult;
    }


    private void dontMonitorWareAutoDown(SubmitExchangeParam submitExchangeParam, SubmitExchangeContext exchangeContext, String exchangeOrderId) {
        try {
            //关键词顺序为 错误码、店铺ID、wareId、exchangeWareType、userPin、wareBusinessId
            String format = "自动下架参数|%S|%S|%S|%S|%S|%S";
            ExchangeOrderBO exchangeOrderBO = exchangeContext.getExchangeOrderBO();
            logger.error(String.format(format, exchangeContext.getErrorCode(),exchangeOrderBO.getShopId(),exchangeOrderBO.getWareId(), submitExchangeParam.getExchangeWareType(),
                    exchangeOrderBO.getUserPin(), submitExchangeParam.getWareBusinessId()));
        } catch (Exception e) {
            logger.error("【自动下架商品异常】 exchangeId={}", exchangeOrderId,e);
        }
    }

}
