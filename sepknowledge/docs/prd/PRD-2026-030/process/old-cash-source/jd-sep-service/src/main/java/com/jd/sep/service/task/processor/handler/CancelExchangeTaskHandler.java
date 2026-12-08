package com.jd.sep.service.task.processor.handler;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import com.google.common.base.Preconditions;
import com.jd.sep.api.common.enums.RollBackTypeEnum;
import com.jd.sep.common.ApplicationContextUtil;
import com.jd.sep.domain.config.SepConfig;
import com.jd.sep.domain.constant.Constants;
import com.jd.sep.domain.constant.UuidConstants;
import com.jd.sep.domain.enums.*;
import com.jd.sep.domain.po.*;
import com.jd.sep.domain.third.jdpay.PayOrderDetail;
import com.jd.sep.domain.third.jdpay.QueryPayTradeParam;
import com.jd.sep.domain.third.jdpay.enums.JdPayTradeStatus;
import com.jd.sep.paas.core.infras.service.exchange.SyncExchangeService;
import com.jd.sep.paas.extension.exchange.model.CancelExchangeParam;
import com.jd.sep.paas.extension.exchange.model.CancelExchangeResponse;
import com.jd.sep.service.activity.ActivityCounterWareService;
import com.jd.sep.service.activity.ActivityService;
import com.jd.sep.service.activity.ActivityWareService;
import com.jd.sep.service.business.BusinessService;
import com.jd.sep.service.businessGroup.BusinessGroupService;
import com.jd.sep.service.exchange.ExchangeService;
import com.jd.sep.service.task.TaskService;
import com.jd.sep.service.third.JdPayService;
import com.jd.sep.util.DateUtil;
import com.jd.ump.profiler.proxy.Profiler;
import com.jd.xn.api.result.ApiResult;
import org.apache.commons.lang3.StringUtils;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.*;

/**
 * 优惠券发券任务
 *
 * @author wangxiaodi1
 * @date 2019/2/14
 */
@Service("cancelExchangeTaskHandler")
public class CancelExchangeTaskHandler extends AbstractTaskHandler {
    private static final Logger logger = LoggerFactory.getLogger(CancelExchangeTaskHandler.class);

    @Resource
    private ExchangeService exchangeService;
    @Resource
    private TaskService taskService;
    @Resource
    private ActivityWareService activityWareService;
    @Resource
    private ActivityService activityService;
    @Resource
    private JdPayService jdPayService;
    @Resource
    private BusinessService businessService;
    @Resource
    private BusinessGroupService businessGroupService;

    @Resource
    private ActivityCounterWareService activityCounterWareService;

    @Resource
    private SepConfig sepConfig;

    /**
     * 明确错误码
     */
    public final static Set<Integer> BUSINESS_ERROR_CODE = new HashSet<>();

    static {
        BUSINESS_ERROR_CODE.add(CancelStatusCauseEnum.CANCEL_FAILED_EXPRESS_BUSINESS_ERROR.getCode());
    }

    @Override
    protected TaskProcessResult doBusiness(Task task) {
        TaskProcessResult taskProcessResult = new TaskProcessResult(TaskProcessResultEnum.FAIL);
        Exchange exchange = exchangeService.getExchangeById(Integer.parseInt(task.getGroup()), task.getRfId());
        Preconditions.checkArgument(Objects.nonNull(exchange), "exchange is null! exchangeId:" + task.getRfId());
        // 只处理取消中的
        Preconditions.checkState(exchange.getStatus().equals(ProduceStatusEnum.CANNEL_PROCESSING.getCode()), "exchange status invalid! exchangeId:" + task.getRfId());
        Integer businessType = exchange.getBusinessType();
        Business business = businessService.getBusinessByType(exchange.getBusinessType());
        Preconditions.checkArgument(Objects.nonNull(business), "business is null! exchangeId:" + task.getRfId());
        exchange.setBusinessGroup(business.getBusinessGroup());

        ActivityWare activityWare = queryActivityWareByExchange(exchange);
        Preconditions.checkArgument(Objects.nonNull(activityWare), "activityWare is null! exchangeId:" + task.getRfId());
        Activity activity = activityService.getActivityByIdAndBusinessType(businessType, exchange.getActivityId());
        Preconditions.checkArgument(Objects.nonNull(activity), "activity is null! exchangeId:" + task.getRfId());

        ActivityCounterWare activityCounterWare = null;
        String writeOffCounterCode = exchange.getWriteOffCounterCode();
        if (StringUtils.isNotBlank(writeOffCounterCode)) {
            activityCounterWare = getActivityCounterWare(businessType, activityWare, writeOffCounterCode);
            logger.info("门店取消核销，activityCounterWare={}", JSON.toJSONString(activityCounterWare));
            Preconditions.checkArgument(Objects.nonNull(activityCounterWare), "activityCounterWare is null! exchangeId:" + task.getRfId());
        }
        ApiResult<CancelExchangeResponse> apiResult = new ApiResult<>();

        boolean isOnlyRollbackPoints = false;
        try {
            JSONObject taskDataJson = JSON.parseObject(task.getTaskData());
            Integer rollbackType = taskDataJson.getInteger(Constants.ROLLBACK_TYPE);
            if (checkRollbackType(rollbackType)) {
                isOnlyRollbackPoints = true;
            }
        } catch (Exception e) {
            logger.error("【取消兑换任务获取taskData中的回滚类型失败】兑换单ID={}", task.getRfId(), e);
        }
        if (isOnlyRollbackPoints) {
            apiResult.setSuccess();
            logger.info("【取消兑换接口任务仅回滚积分，不作废权益】兑换单ID={}", task.getRfId());
        } else {
            // 同步调外部取消接口
            apiResult = cancelExchange(exchange);
            logger.info("【取消兑换接口任务回滚类型为作废权益且回滚积分】兑换单ID={}", task.getRfId());
        }
        // 取消成功
        if (apiResult.isSuccess()) {
            JSONObject jsonObject = JSON.parseObject(task.getTaskData());
            PayOperateSourceEnum operateSourceEnum = PayOperateSourceEnum.valueOf(jsonObject.getInteger(Constants.OPERATE_SOURCE));
            List<Task> taskList = buildRollBackTask(exchange, business, activity, activityWare);
            if (isMixedPay(exchange)) {
                // 更新兑换单及插入任务
                ExchangeQuery exchangeQuery = buildMixedPayCancelExchangeQuery(exchange, operateSourceEnum);
                exchangeService.submitCancelExchange4Mixed(exchangeQuery, taskList);
            } else {
                // 老取消逻辑
                ExchangeQuery exchangeQuery = buildExchangeQueryForSubmitCancel(exchange);
                exchangeService.submitCancelExchange(exchangeQuery, taskList);
            }
            taskProcessResult.setProcessResultStatusEnum(TaskProcessResultEnum.SUCCESS);
        } else if (BUSINESS_ERROR_CODE.contains(apiResult.getErrCode())) {
            Profiler.businessAlarm("sep.cancelExchangeHandler.business.error", String.format("兑换单=%s取消发生业务异常，请处理!", exchange.getId()));
            // 明确错误,记录错误原因
            updateCancelExchangeStatusCause(exchange, apiResult.getErrCode(), apiResult.getData());
            taskProcessResult.setProcessResultStatusEnum(TaskProcessResultEnum.SUCCESS);
        }
        return taskProcessResult;
    }

    private ExchangeQuery buildExchangeQueryForSubmitCancel(Exchange exchange) {
        ExchangeQuery exchangeQuery = new ExchangeQuery();
        exchangeQuery.setId(exchange.getId());
        exchangeQuery.setBusinessType(exchange.getBusinessType());
        exchangeQuery.setOldScoreOptStatus(exchange.getScoreOptStatus());
        exchangeQuery.setScoreOptStatus(ScoreOptStatusEnum.WAIT_ROLL_BACK.getCode());
        if (Objects.nonNull(exchange.getDeliveryMode()) && exchange.getDeliveryMode().equals(DeliveryModeEnum.SELF_MENTION.getCode())) {
            exchangeQuery.setWriteOffStatus(WriteOffStatusEnum.UNABLE_WRITE_OFF.getCode());
        }
        // 无需扣减 立即更新为 已取消
        if (exchange.getScoreOptStatus().equals(ScoreOptStatusEnum.NO_NEED_REDUCE.getCode())) {
            exchangeQuery.setStatus(ProduceStatusEnum.HAS_CANNEL.getCode());
        }
        return exchangeQuery;
    }

    /**
     * 构建混合支付兑换单查询对象
     *
     * @param exchange
     * @param operateSourceEnum
     * @return
     */
    private ExchangeQuery buildMixedPayCancelExchangeQuery(Exchange exchange, PayOperateSourceEnum operateSourceEnum) {
        ExchangeQuery exchangeQuery = new ExchangeQuery();
        exchangeQuery.setId(exchange.getId());
        exchangeQuery.setBusinessType(exchange.getBusinessType());
        exchangeQuery.setOldScoreOptStatus(exchange.getScoreOptStatus());
        if (Objects.nonNull(exchange.getDeliveryMode()) && exchange.getDeliveryMode().equals(DeliveryModeEnum.SELF_MENTION.getCode())) {
            exchangeQuery.setWriteOffStatus(WriteOffStatusEnum.UNABLE_WRITE_OFF.getCode());
        }
        if (exchange.getScoreOptStatus().equals(ScoreOptStatusEnum.NO_NEED_REDUCE.getCode())) {
            exchangeQuery.setScoreOptStatus(ScoreOptStatusEnum.HAS_ROLL_BACK.getCode());
        } else {
            exchangeQuery.setScoreOptStatus(ScoreOptStatusEnum.WAIT_ROLL_BACK.getCode());
        }
        if (Objects.equals(PayOperateSourceEnum.SYSTEM, operateSourceEnum)) {
            exchangeQuery.setPayOrderStatus(PayStatusEnum.WAIT_REVOKE.getCode());
            exchangeQuery.setOldPayOrderStatus(PayStatusEnum.WAIT_PAY.getCode());
        } else if (Objects.equals(PayOperateSourceEnum.SHOP, operateSourceEnum)) {
            exchangeQuery.setPayOrderStatus(PayStatusEnum.WAIT_REFUND.getCode());
            exchangeQuery.setOldPayOrderStatus(exchange.getPayOrderStatus());
        } else {
            // 默认是C端用户取消
            exchangeQuery.setPayOrderStatus(PayStatusEnum.WAIT_REFUND.getCode());
            exchangeQuery.setOldPayOrderStatus(exchange.getPayOrderStatus());
        }
        return exchangeQuery;
    }

    /**
     * 取消指定的交换操作。
     *
     * @param exchange 要取消的交换对象。
     * @return 取消操作的结果。
     */
    private ApiResult<CancelExchangeResponse> cancelExchange(Exchange exchange) {
        String beanName = SyncExchangeWareMethodEnum.getBeanNameByType(exchange.getExchangeWareType());
        if (beanName != null) {
            SyncExchangeService service = ApplicationContextUtil.getSpringBeanById(beanName);
            CancelExchangeParam param = new CancelExchangeParam();
            param.setExchangeId(exchange.getId());
            param.setBusinessType(exchange.getBusinessType());
            param.setUserPin(exchange.getUserPin());
            param.setUuid(exchange.getUuid());
            param.setBusinessOrderId(exchange.getBusinessOrderId());
            param.setWareBusinessId(exchange.getWareBusinessId());
            param.setWareId(exchange.getWareId());
            ApiResult<CancelExchangeResponse> responseApiResult = service.cancelExchangeWare(param);
            if (logger.isInfoEnabled()) {
                logger.info("CancelExchangeTaskHandler.cancelExchange.request:{},response={}", JSON.toJSONString(exchange), JSON.toJSONString(responseApiResult));
            }
            return responseApiResult;
        }
        // 没有逆向接口的。返回成功
        ApiResult<CancelExchangeResponse> result = new ApiResult<>();
        result.setSuccess();
        return result;
    }

    private ActivityCounterWare getActivityCounterWare(Integer businessType, ActivityWare activityWare, String writeOffCounterCode) {
        ActivityCounterWare activityCounterWare;
        ActivityCounterWareQuery activityCounterWareQuery = new ActivityCounterWareQuery();
        activityCounterWareQuery.setBusinessType(businessType);
        activityCounterWareQuery.setActivityWareId(activityWare.getId());
        activityCounterWareQuery.setBusinessCounterCode(writeOffCounterCode);
        List<ActivityCounterWare> activityCounterWares = activityCounterWareService.getActivityCounterWareByConditionNoPage(activityCounterWareQuery);
        activityCounterWare = activityCounterWares.get(0);
        return activityCounterWare;
    }

    public ActivityWare queryActivityWareByExchange(Exchange exchange) {
        ActivityWareQuery activityWareQuery = new ActivityWareQuery();
        activityWareQuery.setBusinessType(exchange.getBusinessType());
        //activityWareQuery.setWareBusinessId(exchange.getWareBusinessId());
        activityWareQuery.setWareId(exchange.getWareId());
        activityWareQuery.setActivityId(exchange.getActivityId());
        //ActivityWare activityWare = activityWareService.getByActivityIdAndBusinessId(activityWareQuery);
        ActivityWare activityWare = activityWareService.getByActivityIdAndWareId(activityWareQuery);
        return activityWare;
    }

    private boolean isMixedPay(Exchange exchange) {
        return PayTypeEnum.SCORE_AND_MONEY.getCode().equals(exchange.getPayType());
    }

    private Optional<JdPayTradeStatus> queryJdPayTradeStatus(Exchange exchange) {
        if (isMixedPay(exchange)) {
            QueryPayTradeParam param = new QueryPayTradeParam();
            param.setBusinessType(exchange.getBusinessType());
            param.setTradeNum(exchange.getPayMerchantOrderId());
            ApiResult<PayOrderDetail> apiResult = jdPayService.queryPayTrade(param);
            if (apiResult.isSuccess() && Objects.nonNull(apiResult.getData()) && Objects.nonNull(apiResult.getData().getStatus())) {
                return Optional.of(apiResult.getData().getStatus());
            } else {
                logger.error("订单取消，查询收银台当前支付状态为空! exchange: {}, result: {}", JSON.toJSONString(exchange), JSON.toJSONString(apiResult));
                return Optional.empty();
            }
        } else {
            return Optional.empty();
        }
    }

    public List<Task> buildRollBackTask(Exchange exchange, Business business, Activity activity, ActivityWare activityWare) {
        logger.info("CancelExchangeServiceImpl.buildRollBackTask 入参:exchange:[{}], activity:[{}], activityWare:[{}]",
                JSON.toJSONString(exchange), JSON.toJSONString(activity), JSON.toJSONString(activityWare));
        List<Task> taskList = new ArrayList<>();

        // 1. 积分回滚任务：如果是已扣减，则增加回滚任务，如果是“无需扣减”，则不需要
        if (ScoreOptStatusEnum.hasConsumerScore(exchange.getScoreOptStatus())) {
            logger.info("buildRollBackTask 积分回滚任务 start");
            //taskdata在crm的积分回滚中用到了
            String uuid = null;
            BusinessGroup businessGroup = businessGroupService.getBusinessGroupByCode(business.getBusinessGroup());
            //OptSameUuid:0 扣减积分和回滚积分不需要使用同一个uuid，1 扣减积分和回滚积分需要使用同一个uuid
            if (businessGroup != null && businessGroup.getChannelId() != -1 && businessGroup.getOptSameUuid() == 1) {
                //对接crm 扣减积分和回滚积分需要使用同一个uuid
                uuid = exchange.getUuid();
            } else {
                uuid = UUID.randomUUID().toString();
            }
            taskList.add(taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.SCORE_ROLLBACK + exchange.getId(),
                    exchange.getId(), TaskTypeEnum.SCORE_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), uuid));
            logger.info("buildRollBackTask 积分回滚任务 end");
        }

        // 2. 库存回滚任务
        logger.info("buildRollBackTask 库存回滚任务 start");
        taskList.add(taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.STOCKROLLBACK + exchange.getId(),
                exchange.getId(), TaskTypeEnum.STOCK_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), null));
        logger.info("buildRollBackTask 库存回滚任务 end");

        boolean isExchangeSameDay = DateUtil.isSameDay(exchange.getCreated(), new Date());
        // 3. 回滚兑换限制: (限制类型为活动期间)  或者  (限制类型为每天 且 取消时间与兑换时间是同一天) 则需要回滚兑换限制。
        // 门店版的限制也是这样
        logger.info("活动兑换限制回滚 activity:[{}], activityWare:[{}]", JSON.toJSONString(activity), JSON.toJSONString(activityWare));
        if (activityWare.getLimitType().equals(ActivityWareLimitTypeEnum.LIMIT_PER_PIN_ACTIVITY.getCode())
                || activityWare.getLimitType().equals(ActivityWareLimitTypeEnum.LIMIT_PER_PIN_ACTIVITY_COUNTER.getCode())
                || (activityWare.getLimitType().equals(ActivityWareLimitTypeEnum.LIMIT_PER_PIN_DAY.getCode()) && isExchangeSameDay)
                || (activityWare.getLimitType().equals(ActivityWareLimitTypeEnum.LIMIT_PER_PIN_DAY_COUNTER.getCode()) && isExchangeSameDay)
                || Objects.equals(activityWare.getLimitType(), ActivityLimitTypeEnum.LIMIT_PER_PIN_MONTH.getCode())
                || Objects.equals(activityWare.getLimitType(), ActivityLimitTypeEnum.LIMIT_PER_PIN_YEAR.getCode())
                || (Objects.equals(activity.getActivityLimitType(), ActivityLimitTypeEnum.LIMIT_PER_PIN_DAY.getCode()) && isExchangeSameDay)
                || Objects.equals(activity.getActivityLimitType(), ActivityLimitTypeEnum.LIMIT_PER_PIN_ACTIVITY.getCode())
                || Objects.equals(activity.getActivityLimitType(), ActivityLimitTypeEnum.BIND_MAIN_ACTIVITY_LIMIT.getCode())
                || Objects.equals(activity.getActivityLimitType(), ActivityLimitTypeEnum.LIMIT_PER_PIN_MONTH.getCode())
                || Objects.equals(activity.getActivityLimitType(), ActivityLimitTypeEnum.LIMIT_PER_PIN_YEAR.getCode())
        ) {
            logger.info("buildRollBackTask 兑换限制回滚任务 start");
            logger.info("buildRollBackTask 活动商品限制类型:{} 活动限制类型:{}", activityWare.getLimitType(), activity.getActivityLimitType());
            taskList.add(taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.LIMITCACHE_ROLLBACK + exchange.getId(),
                    exchange.getId(), TaskTypeEnum.LIMIT_CACHE_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), null));
            logger.info("buildRollBackTask 兑换限制回滚任务 end");
        }


        return taskList;
    }


    public List<Task> buildRollBackTaskWithoutStock(Exchange exchange, Business business, Activity activity, ActivityWare activityWare) {
        logger.info("CancelExchangeServiceImpl.buildRollBackTask 入参:exchange:[{}], activity:[{}], activityWare:[{}]",
                JSON.toJSONString(exchange), JSON.toJSONString(activity), JSON.toJSONString(activityWare));
        List<Task> taskList = new ArrayList<>();

        // 1. 积分回滚任务：如果是已扣减，则增加回滚任务，如果是“无需扣减”，则不需要
        if (ScoreOptStatusEnum.hasConsumerScore(exchange.getScoreOptStatus())) {
            logger.info("buildRollBackTask 积分回滚任务 start");
            //taskdata在crm的积分回滚中用到了
            String uuid = null;
            BusinessGroup businessGroup = businessGroupService.getBusinessGroupByCode(business.getBusinessGroup());
            //OptSameUuid:0 扣减积分和回滚积分不需要使用同一个uuid，1 扣减积分和回滚积分需要使用同一个uuid
            if (businessGroup != null && businessGroup.getChannelId() != -1 && businessGroup.getOptSameUuid() == 1) {
                //对接crm 扣减积分和回滚积分需要使用同一个uuid
                uuid = exchange.getUuid();
            } else {
                uuid = UUID.randomUUID().toString();
            }
            taskList.add(taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.SCORE_ROLLBACK + exchange.getId(),
                    exchange.getId(), TaskTypeEnum.SCORE_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), uuid));
            logger.info("buildRollBackTask 积分回滚任务 end");
        }

        boolean isExchangeSameDay = DateUtil.isSameDay(exchange.getCreated(), new Date());
        // 3. 回滚兑换限制: (限制类型为活动期间)  或者  (限制类型为每天 且 取消时间与兑换时间是同一天) 则需要回滚兑换限制。
        // 门店版的限制也是这样
        logger.info("活动兑换限制回滚 activity:[{}], activityWare:[{}]", JSON.toJSONString(activity), JSON.toJSONString(activityWare));
        if (activityWare.getLimitType().equals(ActivityWareLimitTypeEnum.LIMIT_PER_PIN_ACTIVITY.getCode())
                || activityWare.getLimitType().equals(ActivityWareLimitTypeEnum.LIMIT_PER_PIN_ACTIVITY_COUNTER.getCode())
                || (activityWare.getLimitType().equals(ActivityWareLimitTypeEnum.LIMIT_PER_PIN_DAY.getCode()) && isExchangeSameDay)
                || (activityWare.getLimitType().equals(ActivityWareLimitTypeEnum.LIMIT_PER_PIN_DAY_COUNTER.getCode()) && isExchangeSameDay)
                || Objects.equals(activityWare.getLimitType(), ActivityWareLimitTypeEnum.LIMIT_PER_PIN_MONTH.getCode())
                || Objects.equals(activityWare.getLimitType(), ActivityWareLimitTypeEnum.LIMIT_PER_PIN_YEAR.getCode())
                || (Objects.equals(activity.getActivityLimitType(), ActivityLimitTypeEnum.LIMIT_PER_PIN_DAY.getCode()) && isExchangeSameDay)
                || Objects.equals(activity.getActivityLimitType(), ActivityLimitTypeEnum.LIMIT_PER_PIN_ACTIVITY.getCode())
                || Objects.equals(activity.getActivityLimitType(), ActivityLimitTypeEnum.BIND_MAIN_ACTIVITY_LIMIT.getCode())
                || Objects.equals(activity.getActivityLimitType(), ActivityLimitTypeEnum.LIMIT_PER_PIN_MONTH.getCode())
                || Objects.equals(activity.getActivityLimitType(), ActivityLimitTypeEnum.LIMIT_PER_PIN_YEAR.getCode())
        ) {
            logger.info("buildRollBackTask 兑换限制回滚任务 start");
            logger.info("buildRollBackTask 活动商品限制类型:{} 活动限制类型:{}", activityWare.getLimitType(), activity.getActivityLimitType());
            taskList.add(taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.LIMITCACHE_ROLLBACK + exchange.getId(),
                    exchange.getId(), TaskTypeEnum.LIMIT_CACHE_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), null));
            logger.info("buildRollBackTask 兑换限制回滚任务 end");
        }


        return taskList;
    }

    /**
     * 更新取消交易状态原因码和描述。
     *
     * @param exchange  交易对象。
     * @param errorCode 错误码。
     * @param response  取消交易响应对象。
     */
    private void updateCancelExchangeStatusCause(Exchange exchange, Integer errorCode, CancelExchangeResponse response) {
        ExchangeQuery exchangeQuery = new ExchangeQuery();
        exchangeQuery.setId(exchange.getId());
        // 格式 C:wareType:sourceCode
        StringBuilder statusCauseCode = new StringBuilder("C:");
        statusCauseCode.append(exchange.getExchangeWareType())
                .append(":")
                .append(Objects.isNull(response) ? "-1" : response.getCode());
        exchangeQuery.setStatusCauseCode(statusCauseCode.toString());
        CancelStatusCauseEnum cancelStatusCauseEnum = CancelStatusCauseEnum.getStatusByCode(errorCode);
        if (Objects.nonNull(cancelStatusCauseEnum)) {
            exchangeQuery.setStatusCauseDesc(cancelStatusCauseEnum.getOutDesc());
        }
        exchangeService.updateExchange(exchangeQuery);
    }


    @Override
    protected TaskTypeEnum getTaskType() {
        return TaskTypeEnum.CANCEL_EXCHANGE;
    }


    /**
     * 配置ducc中满足条件的店铺下的商品类型才可以
     *
     * @return true 可进行仅回滚积分操作  false 按原逻辑继续执行
     */
    private boolean checkRollbackType(Integer rollbackType) {
       return RollBackTypeEnum.ONLY_ROLLBACK_BEANS.getCode().equals(rollbackType);
    }
}
