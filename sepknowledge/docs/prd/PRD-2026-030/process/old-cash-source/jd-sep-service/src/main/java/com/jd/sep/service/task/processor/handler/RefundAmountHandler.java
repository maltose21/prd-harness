package com.jd.sep.service.task.processor.handler;

import com.alibaba.fastjson.JSONObject;
import com.google.common.base.Preconditions;
import com.jd.sep.domain.enums.*;
import com.jd.sep.domain.po.*;
import com.jd.sep.domain.third.jdpay.PayCommonResult;
import com.jd.sep.domain.third.jdpay.QueryPayTradeParam;
import com.jd.sep.domain.third.jdpay.RefundPayOrderParam;
import com.jd.sep.domain.third.jdpay.RefundPayOrderResult;
import com.jd.sep.domain.third.jdpay.enums.JdPayRefundStatus;
import com.jd.sep.domain.third.jdpay.enums.JdPayTradeType;
import com.jd.sep.manager.pay.ExchangePayOrderManager;
import com.jd.sep.service.business.BusinessService;
import com.jd.sep.service.exchange.ExchangeService;
import com.jd.sep.service.pay.ExchangePayOrderService;
import com.jd.sep.service.provider.base.SupplierHolder;
import com.jd.sep.service.third.JdPayService;
import com.jd.sep.util.DateUtil;
import com.jd.xn.api.result.ApiResult;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.Date;
import java.util.Objects;
import java.util.UUID;

/**
 * 退款
 *
 * Created by c.z on 2021/8/2.
 */
@Slf4j
@Service("refundAmountHandler")
public class RefundAmountHandler extends AbstractTaskHandler {

    @Autowired
    ExchangeService exchangeService;

    @Autowired
    SupplierHolder supplierHolder;

    @Autowired
    BusinessService businessService;

    @Autowired
    private JdPayService jdPayService;

    @Autowired
    private ExchangePayOrderManager exchangePayOrderManager;

    @Autowired
    private ExchangePayOrderService exchangePayOrderService;

    @Override
    protected TaskProcessResult doBusiness(Task task) {
        log.info("退款开始,handler:[{}],task:[{}]", getClass().getSimpleName(), task);

        TaskProcessResult taskProcessResult = new TaskProcessResult(TaskProcessResultEnum.FAIL);

        try{

            Exchange exchange = exchangeService.getExchangeById(Integer.parseInt(task.getGroup()),task.getRfId());
            // 检查退款状态
            checkExchangeStatus(exchange, task);

            // 退款处理
            TaskProcessResultEnum taskProcessResultEnum = refundAmount(exchange, task);
            taskProcessResult.setProcessResultStatusEnum(taskProcessResultEnum);

            log.info("退款结束,handler:[{}],task:[{}],result:[{}]", getClass().getSimpleName(), task, taskProcessResultEnum.getName());
            return taskProcessResult;
        }catch (Exception e){
            log.error("退款异常,handler:[{}],task:[{}]", getClass().getSimpleName(), task, e);
        }
        return taskProcessResult;
    }

    @Override
    protected TaskTypeEnum getTaskType() {
        return TaskTypeEnum.REFUND_AMOUNT;
    }

    /**
     * 检查退款状态
     * @param exchange 兑换单信息
     * @param task 任务
     */
    private void checkExchangeStatus(Exchange exchange, Task task){
        // 判断空值
        Preconditions.checkArgument(Objects.nonNull(exchange), "refundAmountHandler.doProcess exchange is null! exchangeId:" + task.getRfId());

        // 判断退款触发状态=WAIT_REFUND(6, "待退款"),FAIL_RETRY_REFUND(9, "退款失败,可重试"),
        boolean checkStateResult = PayStatusEnum.WAIT_REFUND.getCode().equals(exchange.getPayOrderStatus());
        Preconditions.checkState(checkStateResult, "refundAmountHandler exchange payOrderStatus is not allow rollback! exchangeId:" + task.getRfId());
    }

    /**
     * 退款
     * @param exchange 对的信息
     * @param task 任务
     * @return TaskProcessResultEnum
     */
    private TaskProcessResultEnum refundAmount(Exchange exchange, Task task){
        ExchangePayOrder payOrder = exchangePayOrderService.getExchangePayOrderByExchangeId(exchange.getId());
        RefundPayOrderParam refundPayOrderParam = buildParam(payOrder);
        ApiResult<RefundPayOrderResult> result = jdPayService.refundPayOrder(refundPayOrderParam);
        RefundPayOrderResult payOrderResult = result.getData();
        // 订单返回状态码：0-处理中；1-成功；2-失败，最终状态，不用重试；3-失败，需要原单号发起重试。
        JdPayRefundStatus refundStatus = payOrderResult.getStatus();
        TaskProcessResultEnum taskProcessResultEnum;

        if(!result.isSuccess()){

            // 退款失败，接口请求失败;不做支付订单状态修改
            taskProcessResultEnum = TaskProcessResultEnum.FAIL;
            log.error("退款失败,原因:[接口请求失败],handler:[{}],task:[{}],result:[{}]", getClass().getSimpleName(), task, result);
        }else if(refundStatus == null){

            // 退款失败，状态码=null；退款服务调用异常，需使用此次的交易流水号（tradeNum）重新发起退款申请;不做支付订单状态修改
            taskProcessResultEnum = TaskProcessResultEnum.FAIL;
            log.error("退款失败,原因:[状态码=null-退款服务调用异常],handler:[{}],task:[{}],result:[{}]", getClass().getSimpleName(), task, result);
        }else if(JdPayRefundStatus.SUCCESS.equals(refundStatus)){

            // 退款成功，状态码=1；退款成功，若退款到银行卡，具体到账时间以银行为准。
            updatePayOrderStatus(payOrder, exchange, refundPayOrderParam, payOrderResult, PayStatusEnum.ALREADY_REFUND);
            taskProcessResultEnum = TaskProcessResultEnum.SUCCESS;
            log.info("退款成功,原因:[状态码=1-退款成功，若退款到银行卡，具体到账时间以银行为准],handler:[{}],task:[{}],result:[{}]", getClass().getSimpleName(), task, result);
        }else if(JdPayRefundStatus.FAIL.equals(refundStatus)){

            // 退款失败，状态码=3；需要原单号发起重试;不做支付订单状态修改
            taskProcessResultEnum = TaskProcessResultEnum.FAIL;
            log.error("退款失败,原因:[状态码=3-失败,需要原单号发起重试],handler:[{}],task:[{}],result:[{}]", getClass().getSimpleName(), task, result);
        }else if(JdPayRefundStatus.PROCESSING.equals(refundStatus)){

            // 退款失败，状态码=0；退款处理中
            // 1、需调用退款查询服务，若查询结果为无此退款交易，则需要原交易流水号再次发起重试。
            // 2、若查询结果为处理中，则需要定时查询最终退款结果，或者等待退款异步回调。
            dealProcessing(payOrder, exchange, refundPayOrderParam, payOrderResult);
            taskProcessResultEnum = TaskProcessResultEnum.FAIL;
            log.error("退款失败,原因:[状态码=0-失败,退款处理中],handler:[{}],task:[{}],result:[{}]", getClass().getSimpleName(), task, result);
        }else if(JdPayRefundStatus.FAIL_AND_RETRY.equals(refundStatus)){

            // 退款失败，状态=2；为了资金安全需要人工介入分析，若要再次发起退款，需换新的交易流水号进行退款申请，或者到企业站退款
            updatePayOrderStatus(payOrder, exchange, refundPayOrderParam, payOrderResult, PayStatusEnum.FAIL_REFUND);
            taskProcessResultEnum = TaskProcessResultEnum.FAIL;
            log.error("退款失败,原因:[状态码=2-失败,为了资金安全需要人工介入分析],handler:[{}],task:[{}],result:[{}]", getClass().getSimpleName(), task, result);
        }else {

            // 退款失败;不做支付订单状态修改
            taskProcessResultEnum = TaskProcessResultEnum.FAIL;
            log.error("退款失败,原因:[未知],handler:[{}],task:[{}],result:[{}]", getClass().getSimpleName(), task, result);
        }

        return taskProcessResultEnum;
    }

    /**
     * 处理退款失败，状态码=0
     * @param exchange 兑换信息
     * @param refundPayOrderParam 退款参数
     */
    private void dealProcessing(ExchangePayOrder payOrder, Exchange exchange, RefundPayOrderParam refundPayOrderParam, RefundPayOrderResult payOrderResult){
        QueryPayTradeParam queryPayTradeParam = new QueryPayTradeParam();

        queryPayTradeParam.setBusinessType(refundPayOrderParam.getBusinessType());
        queryPayTradeParam.setTradeNum(refundPayOrderParam.getTradeNum());
        queryPayTradeParam.setOTradeNum(refundPayOrderParam.getOTradeNum());

        ApiResult<RefundPayOrderResult> queryResult = jdPayService.queryRefundTrade(queryPayTradeParam);
        if(!queryResult.isSuccess() || queryResult.getData().getStatus() == null){
            // 查询交易查询接口(退款)结果失败;不做支付订单状态修改
            return;
        }else if(queryResult.getData().getStatus().equals(JdPayRefundStatus.SUCCESS)){
            // 查询交易查询接口(退款)结果成功
            updatePayOrderStatus(payOrder, exchange, refundPayOrderParam, payOrderResult, PayStatusEnum.ALREADY_REFUND);
        }else if(queryResult.getData().getStatus().equals(JdPayRefundStatus.PROCESSING)){
            // 查询交易查询接口(退款)结果是处理中，需要定时查询最终退款结果，或者等待退款异步回调
            updatePayOrderStatus(payOrder, exchange, refundPayOrderParam, payOrderResult, PayStatusEnum.FAIL_REFUND);
        }else {
            // 未知状态吗
            return;
        }

        log.debug("退款失败处理退款失败,状态码=0,handler:[{}],exchange:[{}],refundPayOrderParam:[{}],queryResult:[{}]"
                , getClass().getSimpleName(), JSONObject.toJSONString(exchange), JSONObject.toJSONString(refundPayOrderParam), JSONObject.toJSONString(queryResult));
    }

    /**
     * 更新兑换单支付状态
     * @param exchange 兑换单信息
     * @param refundPayOrderParam RefundPayOrderParam
     */
    private void updatePayOrderStatus(ExchangePayOrder payOrder, Exchange exchange, RefundPayOrderParam refundPayOrderParam, RefundPayOrderResult payOrderResult, PayStatusEnum payStatusEnum){
        PayCommonResult payCommonResult = new PayCommonResult();
        payCommonResult.setTradeNum(refundPayOrderParam.getTradeNum());
        payCommonResult.setOtradeNum(refundPayOrderParam.getOTradeNum());
        payCommonResult.setAmount(payCommonResult.getAmount());
        payCommonResult.setTradeTime(refundPayOrderParam.getTradeTime());
        payCommonResult.setParamRemark(refundPayOrderParam.getNote());
        payCommonResult.setResultRemark(payOrderResult.getNote());
        try {
            exchangePayOrderManager.updatePayOrderStatus(payCommonResult, payOrder, exchange, JdPayTradeType.REFUND, payStatusEnum, PayOperateSourceEnum.SYSTEM, null);
        }catch (Throwable throwable){
            log.error("更新兑换单支付状态" , throwable);
            throw throwable;
        }
    }

    /**
     * 构建退款订单参数
     * @param payOrder 支付订单
     * @return RefundPayOrderParam
     */
    private RefundPayOrderParam buildParam(ExchangePayOrder payOrder){
        RefundPayOrderParam param = new RefundPayOrderParam();
        param.setBusinessType(payOrder.getBusinessType());
        param.setTradeNum(UUID.randomUUID().toString().replaceAll("-","")); //交易流水号
        param.setOTradeNum(payOrder.getOtradeNum());
        param.setAmount(payOrder.getPayAmount());
        param.setTradeTime(DateUtil.date2String(new Date()));
        return param;
    }
}
