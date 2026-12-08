package com.jd.sep.manager.exchange.impl;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import com.jd.common.util.SequenceUtil;
import com.jd.sep.api.common.enums.SepApiResponseEnum;
import com.jd.sep.dao.*;
import com.jd.sep.domain.config.SepConfig;
import com.jd.sep.domain.constant.Constants;
import com.jd.sep.domain.constant.UmpConstants;
import com.jd.sep.domain.enums.*;
import com.jd.sep.domain.po.*;
import com.jd.sep.domain.third.jdpay.enums.JdPayTradeType;
import com.jd.sep.manager.exchange.ExchangeManager;
import com.jd.sep.manager.flow.ActivityWareStockFlowManager;
import com.jd.sep.manager.pay.ExchangePayOrderManager;
import com.jd.sep.manager.pay.ExchangePayTradeManager;
import com.jd.sep.manager.pay.ExchangeUserTradeFlowManager;
import com.jd.sep.manager.task.TaskManager;
import com.jd.sep.manager.ware.ManagerRouter;
import com.jd.sep.paas.core.infras.cache.StockCache;
import com.jd.sep.paas.core.infras.service.exchangUserScope.ExchangeUserScopeService;
import com.jd.sep.util.DateUtil;
import com.jd.ump.profiler.proxy.Profiler;
import com.jd.xn.api.exception.ApiErrCodeException;
import org.apache.commons.collections.CollectionUtils;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

import javax.annotation.Resource;
import java.util.Date;
import java.util.List;
import java.util.Objects;

/**
 * Created by wangxiaodi1 on 2018/6/18.
 */
@Component
public class ExchangeManagerImpl implements ExchangeManager{

    public static final Logger log = LoggerFactory.getLogger(ExchangeManagerImpl.class);

    @Resource(name = "exchangeMapperWrapper")
    private ExchangeMapperWrapper exchangeMapper;

    @Autowired
    private ActivityWareMapper activityWareMapper;

    @Autowired
    private ActivityMapper activityMapper;

    @Autowired
    private TaskManager taskManager;

    @Autowired
    private ManagerRouter managerRouter;

    @Autowired
    private ExchangeCouponMapper exchangeCouponMapper;

    @Autowired
    private ExchangePayOrderMapper exchangePayOrderMapper;

    @Autowired
    private ExchangeUserTradeFlowManager exchangeUserTradeFlowManager;

    @Autowired
    private ExchangePayOrderManager exchangePayOrderManager;

    @Autowired
    private ExchangePayTradeManager exchangePayTradeManager;

    @Autowired
    private SequenceUtil sequenceUtil;

    @Autowired
    private ActivityCounterWareMapper activityCounterWareManager;

    @Autowired
    private ExchangeUserScopeService exchangeUserScopeService;

    @Resource
    private SepConfig sepConfig;

    @Resource
    private StockCache stockCache;

    @Resource
    private ActivityWareStockFlowMapper activityWareStockFlowMapper;
    @Autowired
    private ActivityWareStockFlowManager activityWareStockFlowManager;

    @Transactional(rollbackFor = Exception.class)
    @Override
    public void submitAddExchange(Exchange exchange, Task task, ExchangeWareCoupon exchangeWareCoupon) {
        String errorMsg = "ExchangeManagerImpl method:submitAddExchange ";
        if(exchangeMapper.insertExchange(exchange)!=1) {
            log.error(errorMsg + "insertExchange fail! exchange:"+ JSONObject.toJSONString(exchange));
            throw new RuntimeException(errorMsg + "insertExchange fail! exchange:"+ JSONObject.toJSONString(exchange));
        }
        /**修改库存*/
        updateStock(exchange, exchange.getQuantity(),errorMsg, true);
        /**插入券的快照信息*/
        addWareInfo(exchange, exchangeWareCoupon, errorMsg);
        /**如果有生产任务需要插入生产任务*/
        addProduceTask(exchange, task, errorMsg);
    }

    @Transactional(rollbackFor = Exception.class)
    @Override
    public void submitExchange(Exchange exchange, Task task, ExchangeWareCoupon exchangeWareCoupon, ExchangeUserScopeQuery exchangeUserScopeQuery) {
        String errorMsg = "ExchangeManagerImpl method:submitAddExchange ";

        /**修改库存*/
        updateStock(exchange, exchange.getQuantity(),errorMsg, true);
        /**更新用户兑换限制*/
        updateExchangeUserScope(exchangeUserScopeQuery, errorMsg);
        /**插入券的快照信息*/
        addWareInfo(exchange, exchangeWareCoupon, errorMsg);
        /**如果有生产任务需要插入生产任务*/
        addProduceTask(exchange, task, errorMsg);
    }

    /**
     * 兑换商品--无需操作积分--新增--混合支付
     *
     * @param exchange
     * @param exchangeWareCoupon
     */
    @Transactional(rollbackFor = Exception.class)
    @Override
    public void submitAddExchangeByMixed(Exchange exchange, ExchangeWareCoupon exchangeWareCoupon) {
        String errorMsg = "ExchangeManagerImpl method:submitAddExchange ";
        if(exchangeMapper.insertExchange(exchange)!=1) {
            log.error(errorMsg + "insertExchange fail! exchange:"+ JSONObject.toJSONString(exchange));
            throw new RuntimeException(errorMsg + "insertExchange fail! exchange:"+ JSONObject.toJSONString(exchange));
        }
        /**修改库存*/
        updateStock(exchange, exchange.getQuantity(),errorMsg, true);
        /**插入券的快照信息*/
        addWareInfo(exchange, exchangeWareCoupon, errorMsg);
    }

    /**
     * 兑换商品--无需操作积分--新增-混合支付 （新）不插入兑换单
     *
     * @param exchange
     * @param exchangeWareCoupon
     * @param exchangeUserScopeQuery
     */
    @Transactional(rollbackFor = Exception.class)
    @Override
    public void submitExchangeByMixed(Exchange exchange, ExchangeWareCoupon exchangeWareCoupon, ExchangeUserScopeQuery exchangeUserScopeQuery) {
        String errorMsg = "ExchangeManagerImpl method:submitAddExchange ";

        /**修改库存*/
        updateStock(exchange, exchange.getQuantity(),errorMsg, true);
        /**更新用户兑换限制*/
        updateExchangeUserScope(exchangeUserScopeQuery, errorMsg);
        /**插入券的快照信息*/
        addWareInfo(exchange, exchangeWareCoupon, errorMsg);
    }

    /**
     * 更新用户兑换资格
     * @param exchangeUserScopeQuery
     * @param errorMsg
     */
    private void updateExchangeUserScope(ExchangeUserScopeQuery exchangeUserScopeQuery, String errorMsg) {
        if (Objects.nonNull(exchangeUserScopeQuery)) {
            try {
                log.info("【京东内单:{}】更新用户兑换资格: exchangeUserScopeQuery: {}", exchangeUserScopeQuery.getExchangeId(), JSON.toJSONString(exchangeUserScopeQuery));
                Integer scopeUpdateResult = exchangeUserScopeService.updateExchangeUserScope(exchangeUserScopeQuery);
                if (!Objects.equals(scopeUpdateResult, 1)) {
                    log.error("ExchangeManagerImpl method:updateExchangeUserScope updateExchangeUserScopeWithOldStatus fail! exchangeUserScopeQuery: {}", JSONObject.toJSONString(exchangeUserScopeQuery));
                    throw new RuntimeException(errorMsg + "updateExchangeUserScope fail! exchangeUserScopeQuery:"+ JSONObject.toJSONString(exchangeUserScopeQuery));
                }
            } catch (Exception e) {
                Profiler.businessAlarm(UmpConstants.JD_SEP_SOA_EXCHANGE_USER_SCOPE_DB_FAIL, System.currentTimeMillis(), "扣减用户兑换资格失败，落库失败");
                log.error("用户扣减兑换资格落库失败，exchangeUserScopeQuery: {}", JSONObject.toJSONString(exchangeUserScopeQuery), e);
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_NOT_ELIGIBLE_FOR_EXCHANGE.getCode(), SepApiResponseEnum.ERROR_CODE_NOT_ELIGIBLE_FOR_EXCHANGE.getMsg());

            }
        }
    }

    @Transactional(rollbackFor = Exception.class)
    @Override
    public void submitUpdateExchange(Exchange exchange, ExchangeQuery query, Task task, ExchangeWareCoupon exchangeWareCoupon, ExchangeUserScopeQuery exchangeUserScopeQuery) {
        String errorMsg = "ExchangeManagerImpl method:submitUpdateExchange ";
        if(exchangeMapper.updateExchange(query)!=1) {
            log.error(errorMsg + "need opt score, updateExchange fail! ExchangeQuery:"+ JSONObject.toJSONString(query));
            throw new RuntimeException(errorMsg + "need opt score,updateExchange fail! ExchangeQuery:"+ JSONObject.toJSONString(query));
        }
        /**修改库存*/
        updateStock(exchange, exchange.getQuantity(),errorMsg, true);
        /**更新用户兑换限制*/
        updateExchangeUserScope(exchangeUserScopeQuery, errorMsg);
        /**插入券的快照信息*/
        addWareInfo(exchange, exchangeWareCoupon, errorMsg);
        /**如果有生产任务需要插入生产任务*/
        addProduceTask(exchange, task, errorMsg);
    }

    @Transactional
    @Override
    public void updateExchangeAfterNotice(Exchange exchange,ExchangeQuery query, Task task) {
        String errorMsg = "ExchangeManagerImpl method:submitUpdateExchange ";
        if (exchangeMapper.updateExchange(query) != 1) {
            log.error(errorMsg + "need opt score, updateExchange fail! ExchangeQuery:" + JSONObject.toJSONString(query));
            throw new RuntimeException(errorMsg + "need opt score,updateExchange fail! ExchangeQuery:" + JSONObject.toJSONString(query));
        }

        ExchangePayOrderQuery payOrderQuery = new ExchangePayOrderQuery();
        payOrderQuery.setExchangeId(query.getId());
        payOrderQuery.setBusinessType(query.getBusinessType());
        payOrderQuery.setPayOrderStatus(query.getPayOrderStatus());
        payOrderQuery.setOldPayOrderStatus(query.getOldPayOrderStatus());
        payOrderQuery.setTradeTime(query.getTradeTime());
        payOrderQuery.setFinishTime(new Date());
        payOrderQuery.setModified(new Date());
        if (exchangePayOrderMapper.updatePayOrderStatus(payOrderQuery) != 1) {
            log.error("ExchangeManagerImpl method:updateExchangeAfterNotice updatePayOrderStatus fail! exchange:" + JSONObject.toJSONString(payOrderQuery));
            throw new RuntimeException("ExchangeManagerImpl method:updateExchangeAfterNotice updatePayOrderStatus fail! exchange:" + JSONObject.toJSONString(payOrderQuery));
        }

        /**如果有生产任务需要插入生产任务*/
        addProduceTask(exchange, task, errorMsg);
        //插入流水
        if (!exchangeUserTradeFlowManager.savePayFlow(exchange, PayNotifyTypeEnum.CONSUME)) {
            log.error(errorMsg + "支付回调通知 savePayFlow fail! ExchangeQuery:" + JSONObject.toJSONString(query));
            throw new RuntimeException(errorMsg + "支付回调通知 savePayFlow fail! ExchangeQuery:" + JSONObject.toJSONString(query));
        }
    }

    /**
     * 退款通知，更新兑换单&插流水
     * @param exchange 兑换单
     * @param query 兑换单信息
     * @return boolean
     */
    @Transactional
    @Override
    public boolean updateExchangeAfterRefundNotice(Exchange exchange, ExchangeQuery query) {
        String errorMsg = "ExchangeManagerImpl method:updateExchangeAfterRefundNotice ";
        if (exchangeMapper.updateExchange(query) != 1 || !exchangeUserTradeFlowManager.savePayFlow(exchange, PayNotifyTypeEnum.REFUND)) {
            log.error(errorMsg + "退款通知，更新兑换单&插流水 updateExchangeAfterRefundNotice fail! ExchangeQuery:" + JSONObject.toJSONString(query));
            throw new RuntimeException(errorMsg + "退款通知，更新兑换单&插流水 updateExchangeAfterRefundNotice fail! ExchangeQuery:" + JSONObject.toJSONString(query));
        }

        ExchangePayOrderQuery payOrderQuery = new ExchangePayOrderQuery();
        payOrderQuery.setExchangeId(query.getId());
        payOrderQuery.setBusinessType(query.getBusinessType());
        payOrderQuery.setPayOrderStatus(query.getPayOrderStatus());
        payOrderQuery.setOldPayOrderStatus(query.getOldPayOrderStatus());
        payOrderQuery.setModified(new Date());
        if (exchangePayOrderMapper.updatePayOrderStatus(payOrderQuery) != 1) {
            log.error("ExchangeManagerImpl method:updateExchangeAfterRefundNotice updatePayOrderStatus fail! exchange:" + JSONObject.toJSONString(payOrderQuery));
            throw new RuntimeException("ExchangeManagerImpl method:updateExchangeAfterRefundNotice updatePayOrderStatus fail! exchange:" + JSONObject.toJSONString(payOrderQuery));
        }

        return true;
    }



    /**
     * 兑换商品--需操作积分--修改兑换记录-混合支付
     *
     * @param exchange
     * @param exchangeQuery
     * @param exchangeWareCoupon
     * @param exchangeUserScopeQuery
     */
    @Transactional(rollbackFor = Exception.class)
    @Override
    public void submitUpdateExchangeByMixed(Exchange exchange, ExchangeQuery exchangeQuery, ExchangeWareCoupon exchangeWareCoupon, ExchangeUserScopeQuery exchangeUserScopeQuery) {
        String errorMsg = "ExchangeManagerImpl method:submitUpdateExchangeByMixed ";
        if(exchangeMapper.updateExchange(exchangeQuery)!=1) {
            log.error(errorMsg + "need opt score, updateExchange fail! ExchangeQuery:"+ JSONObject.toJSONString(exchangeQuery));
            throw new RuntimeException(errorMsg + "need opt score,updateExchange fail! ExchangeQuery:"+ JSONObject.toJSONString(exchangeQuery));
        }

        /**修改库存*/
        updateStock(exchange, exchange.getQuantity(),errorMsg, true);
        /**更新用户兑换限制*/
        updateExchangeUserScope(exchangeUserScopeQuery, errorMsg);
        /**插入券的快照信息*/
        addWareInfo(exchange, exchangeWareCoupon, errorMsg);

        exchange.setScoreOptStatus(exchangeQuery.getScoreOptStatus());
    }

    /**
     * 更新兑换单信息-混合支付
     * @param query
     */
    @Transactional(rollbackFor = Exception.class)
    @Override
    public void updateExchangeByMixed(ExchangeQuery query) {
        //记录交易订单号
        ExchangeQuery exchangeQuery = new ExchangeQuery();
        exchangeQuery.setId(query.getId());
        exchangeQuery.setPayMerchantOrderId(query.getPayMerchantOrderId());
        exchangeQuery.setBusinessType(query.getBusinessType());
        if (exchangeMapper.updateExchange(exchangeQuery) != 1) {
            log.error("ExchangeManagerImpl method:updateExchangeByMixed, updateExchange fail! ExchangeQuery:{}", JSONObject.toJSONString(query));
            throw new RuntimeException("ExchangeManagerImpl method:updateExchangeByMixed, updateExchange fail! ExchangeQuery:" + JSONObject.toJSONString(query));
        }

        //记录支付订单信息
        if (!exchangePayOrderManager.savePayOrder(query)) {
            log.error("ExchangeManagerImpl method:updateExchangeByMixed, savePayOrder fail! ExchangeQuery:{}", JSONObject.toJSONString(query));
            throw new RuntimeException("ExchangeManagerImpl method:updateExchangeByMixed, savePayOrder fail! ExchangeQuery:" + JSONObject.toJSONString(query));
        }

        //记录支付交易信息
        if (!exchangePayTradeManager.savePayTrade(query, JdPayTradeType.CONSUME, PayOperateSourceEnum.USER)) {
            log.error("ExchangeManagerImpl method:updateExchangeByMixed, savePayTrade fail! ExchangeQuery:{}", JSONObject.toJSONString(query));
            throw new RuntimeException("ExchangeManagerImpl method:updateExchangeByMixed, savePayTrade fail! ExchangeQuery:" + JSONObject.toJSONString(query));
        }
    }

    @Override
    @Transactional(rollbackFor = Exception.class)
    public void updateExchangeByMixedWhenFail(ExchangeQuery query) {
        //记录交易订单号
        ExchangeQuery exchangeQuery = new ExchangeQuery();
        exchangeQuery.setId(query.getId());
        exchangeQuery.setPayMerchantOrderId(query.getPayMerchantOrderId());
        exchangeQuery.setBusinessType(query.getBusinessType());
        if (exchangeMapper.updateExchange(exchangeQuery) != 1) {
            log.error("ExchangeManagerImpl method:updateExchangeByMixed, updateExchange fail! ExchangeQuery:{}", JSONObject.toJSONString(query));
            throw new RuntimeException("ExchangeManagerImpl method:updateExchangeByMixedWhenFail, updateExchange fail! ExchangeQuery:" + JSONObject.toJSONString(query));
        }

        //记录支付订单信息
        if (!exchangePayOrderManager.saveFailPayOrder(query)) {
            log.error("ExchangeManagerImpl method:updateExchangeByMixed, savePayOrder fail! ExchangeQuery:{}", JSONObject.toJSONString(query));
            throw new RuntimeException("ExchangeManagerImpl method:updateExchangeByMixedWhenFail, savePayOrder fail! ExchangeQuery:" + JSONObject.toJSONString(query));
        }

    }

    /**
     * 新增生产任务
     * @param exchange
     * @param task
     * @param errorMsg
     */
    private void addProduceTask(Exchange exchange, Task task, String errorMsg) {
        if (Objects.nonNull(task)) {
            log.info("addProduceTask#task={}", JSONObject.toJSONString(task));
            if (taskManager.persistWaitTask(task) != 1) {
                log.error(errorMsg + "insertTask fail! exchange:" + JSONObject.toJSONString(exchange));
                throw new RuntimeException(errorMsg + "insertTask fail! exchange:" + JSONObject.toJSONString(exchange));
            }
        }
    }

    /**
     * 新增券的快照信息
     * @param exchange
     * @param exchangeWareCoupon
     * @param errorMsg
     */
    private void addWareInfo(Exchange exchange, ExchangeWareCoupon exchangeWareCoupon, String errorMsg) {
        if(Objects.nonNull(exchangeWareCoupon)){
            if(exchangeCouponMapper.addExchangeCoupon(exchangeWareCoupon)!=1){
                log.error(errorMsg + "addExchangeCoupon fail! exchange:"+ JSONObject.toJSONString(exchange));
                throw new RuntimeException(errorMsg + "addExchangeCoupon fail! exchange:"+ JSONObject.toJSONString(exchange));
            }
        }
    }

    /**
     * 更改活动商品和商品库存
     * @param exchange
     * @param quantity
     * @param errorMsg
     */
    private void updateStock(Exchange exchange,Integer quantity, String errorMsg, Boolean needUpdatePreStock) {
        Integer curBusinessType = exchange.getBusinessType();
        boolean isEnableOptimization = sepConfig.isEnableCacheConfigOptimization(curBusinessType);
        boolean result;
        if (isEnableOptimization) {
            Long activityWareId = activityWareMapper.queryActivityWareIdByQuery(getActivityWareQuery(exchange, quantity));
            result = sepConfig.isUseCacheStock(curBusinessType, activityWareId);
        } else {
            result = sepConfig.isUseCacheStockOld(curBusinessType, exchange.getWareId());
        }
        if (result) {
            if (sepConfig.isOpenStockCache()) {
                if (quantity > 0) {
                    stockCache.exchange(exchange, errorMsg, needUpdatePreStock);
                } else {
                    stockCache.exchangeRollback(exchange, errorMsg, needUpdatePreStock);
                }
                return;
            } else {
                try {
                    if (quantity > 0) {
                        stockCache.exchange(exchange, errorMsg, needUpdatePreStock);
                    } else {
                        stockCache.exchangeRollback(exchange, errorMsg, needUpdatePreStock);
                    }
                    log.info("updateStock#stockCache.exchange success! quantity: {}, exchange:{}", quantity, JSONObject.toJSONString(exchange));
                } catch (Throwable e) {
                    log.error("updateStock#stockCache.exchange fail! quantity: {}, exchange:{}", quantity, JSONObject.toJSONString(exchange), e);
                }

            }
        }

        /** 如果是活动商品兑换，更改活动商品库存 ,如果是门店活动自提的话 需要同时修改门店活动商品库存*/
        if(exchange.getType().equals(ExchangeTypeEnum.ACTIVITY.getType())) {

            //活动功能改造：扣总店库存,
            // 新版改造 如果是父库存的话 只更新父活动相关内容，子库存的不再进行更新 2022-12-28
            Integer stockType = exchange.getStockType();
            if (ActivityWareStockTypeEnum.PARENT_STOCK.getCode().equals(stockType) &&
                    exchange.getUpperBusinessType() != null && !exchange.getUpperBusinessType().equals(-1)) {
                //更新总店活动商品
                if(activityWareMapper.updateActivityWareQty(getParentActivityWareQuery(exchange,quantity)) != 1){
                    log.error(errorMsg + "updateActivityWareQty fail! exchange:"+ JSONObject.toJSONString(exchange));
                    throw new RuntimeException(errorMsg + "updateWareQutity fail! exchange:"+ JSONObject.toJSONString(exchange));
                }
                //更新总店活动已扣库存
                if (activityMapper.updateActivityExchangeQty(exchange.getUpperBusinessType(),exchange.getParentActivityId(),quantity) != 1){
                    log.error(errorMsg + "updateActivityExchangeQty fail! exchange:"+JSONObject.toJSONString(exchange));
                    throw new RuntimeException(errorMsg + "updateActivityExchangeQty fail! exchange:"+ JSONObject.toJSONString(exchange));
                }
                curBusinessType = exchange.getUpperBusinessType();
            }else{
                /** 如果是活动兑换，活动商品表中已兑换数量+quantity */
                if(activityWareMapper.updateActivityWareQty(getActivityWareQuery(exchange,quantity)) != 1){
                    log.error(errorMsg + "updateActivityWareQty fail! exchange:"+ JSONObject.toJSONString(exchange));
                    throw new RuntimeException(errorMsg + "updateWareQutity fail! exchange:"+ JSONObject.toJSONString(exchange));
                }
                /** 更新活动表该活动已兑换商品数量 */
                if (activityMapper.updateActivityExchangeQty(exchange.getBusinessType(),exchange.getActivityId(),quantity) != 1){
                    log.error(errorMsg + "updateActivityExchangeQty fail! exchange:"+JSONObject.toJSONString(exchange));
                    throw new RuntimeException(errorMsg + "updateActivityExchangeQty fail! exchange:"+ JSONObject.toJSONString(exchange));
                }
            }

            //更新门店商品库存
            if(exchange.getWriteOffCounterCode()!=null){
                if(exchange.getActivityCounterWareId()!=null){
                    if(activityCounterWareManager.updateActivityCounterWareQty(this.getActivityCounterWareQuery(exchange,quantity))!=1){
                        log.error(errorMsg + "updateActivityCounterWareQty fail! exchange:"+ JSONObject.toJSONString(exchange));
                        throw new RuntimeException(errorMsg + "updateActivityCounterWareQty fail! exchange:"+ JSONObject.toJSONString(exchange));
                    }
                }else{
                    throw new RuntimeException("门店版活动但是参数没有设置activityCounterWareId");
                }
            }
        }

        /** 更改商品库存 */
        if(! managerRouter.updateQty(buildWareQuery(curBusinessType,exchange.getWareId(),quantity,exchange.getType(),exchange.getExchangeWareType(), needUpdatePreStock)) ){
           log.error(errorMsg + "updateWareStock fail! exchange={},curBusinessType={}",JSONObject.toJSONString(exchange), curBusinessType);
           throw new RuntimeException(errorMsg + "updateWareQutity fail! exchange"+ JSONObject.toJSONString(exchange));
       }
    }

    @Transactional
    @Override
    public void dealProduceResult(ExchangeQuery exchangeQuery, List<Task> taskList) {
        String errorMsg = "ExchangeManagerImpl method:dealProduceResult ";
        /** 修改兑换记录信息*/
        if(exchangeMapper.updateExchange(exchangeQuery) != 1){
            log.error(errorMsg + "updateExchange fail! exchange:"+ JSONObject.toJSONString(exchangeQuery));
            throw new RuntimeException(errorMsg + "updateExchange fail! exchange:"+ JSONObject.toJSONString(exchangeQuery));
        }
        for (Task task:taskList){
            /**插入相应任务**/
            if(taskManager.persistWaitTask(task) != 1){
                log.error(errorMsg + "insertTask fail! exchangeQuery:{};Task:{}",JSONObject.toJSONString(exchangeQuery),JSONObject.toJSONString(task));
                throw new RuntimeException(errorMsg + "insertTask fail! exchangeQuery:"+ JSONObject.toJSONString(exchangeQuery));
            }
        }
    }

    @Override
    public void dealProduceResultNotInsertTask(ExchangeQuery exchangeQuery) {
        String errorMsg = "ExchangeManagerImpl method:dealProduceResult ";
        /** 修改兑换记录信息*/
        if(exchangeMapper.updateExchange(exchangeQuery) != 1){
            log.error(errorMsg + "updateExchange fail! exchange:"+ JSONObject.toJSONString(exchangeQuery));
            throw new RuntimeException(errorMsg + "updateExchange fail! exchange:"+ JSONObject.toJSONString(exchangeQuery));
        }
    }

    @Transactional
    @Override
    public void rollBackStock(Exchange exchange, Boolean needUpdatePreStock) {
        String errorMsg = "ExchangeManagerImpl method:rollBackStock ";
        updateStock(exchange,0-exchange.getQuantity(),errorMsg, needUpdatePreStock);
        //兑换失败时才需要修改兑换状态，取消兑换时通过积分回滚的任务进行修改
        if (exchange.getStatus()== ProduceStatusEnum.PRODUCE_FAILED.getCode()){
            exchangeMapper.updateExchange(buildExchangeQuery(exchange));
        }
    }

    @Transactional
    @Override
    public void submitCancelExchange(ExchangeQuery exchangeQuery, List<Task> tasks, boolean isMixedPay) {
        if (exchangeMapper.updateExchange(exchangeQuery) != 1) {
            log.error("ExchangeManagerImpl method:submitCancelExchange updateExchange fail! exchange:" + JSONObject.toJSONString(exchangeQuery));
            throw new RuntimeException("ExchangeManagerImpl method:submitCancelExchange updateExchange fail! exchange:" + JSONObject.toJSONString(exchangeQuery));
        }

        if (isMixedPay) {
            ExchangePayOrderQuery payOrderQuery = new ExchangePayOrderQuery();
            payOrderQuery.setExchangeId(exchangeQuery.getId());
            payOrderQuery.setBusinessType(exchangeQuery.getBusinessType());
            payOrderQuery.setPayOrderStatus(exchangeQuery.getPayOrderStatus());
            payOrderQuery.setOldPayOrderStatus(exchangeQuery.getOldPayOrderStatus());
            if (exchangePayOrderMapper.updatePayOrderStatus(payOrderQuery) != 1) {
                log.error("ExchangeManagerImpl method:submitCancelExchange updatePayOrderStatus fail! exchange:" + JSONObject.toJSONString(payOrderQuery));
                throw new RuntimeException("ExchangeManagerImpl method:submitCancelExchange updatePayOrderStatus fail! exchange:" + JSONObject.toJSONString(payOrderQuery));
            }
        }
        for (Task task : tasks) {
            /**插入相应任务**/
            if (taskManager.persistWaitTask(task) != 1) {
                log.error("ExchangeManagerImpl method:submitCancelExchange insertTask fail! exchangeQuery:{};Task:{}", JSONObject.toJSONString(exchangeQuery), JSONObject.toJSONString(task));
                throw new RuntimeException("ExchangeManagerImpl method:submitCancelExchange insertTask fail! exchangeQuery:" + JSONObject.toJSONString(exchangeQuery));
            }
        }
    }

    @Transactional
    @Override
    public boolean unlockAndInsertLogistics(Integer businessType, ExchangeQuery query, List<Task> taskList) {
        for (Task task:taskList){
            /**插入相应任务**/
            if(taskManager.persistWaitTask(task) != 1){
                log.error("ExchangeManagerImpl method:unlockAndInsertLogistics insertTask fail! Task:{}",JSONObject.toJSONString(task));
                throw new RuntimeException("ExchangeManagerImpl method:unlockAndInsertLogistics insertTask fail! Task:"+JSONObject.toJSONString(task));
            }
        }
        int count = exchangeMapper.updateStatusAndLogistics(query);
        if(count != query.getIdList().size()){
            log.error("ExchangeManagerImpl method:unlockAndInsertLogistics fail! exchangeQuery:"+ JSONObject.toJSONString(query));
            throw new RuntimeException("ExchangeManagerImpl method:unlockAndInsertLogistics  fail! exchangeQuery:"+ JSONObject.toJSONString(query));
        }

        return true;
    }

    private ExchangeQuery buildExchangeQuery(Exchange exchange) {
        ExchangeQuery exchangeQuery = new ExchangeQuery();
        exchangeQuery.setId(exchange.getId());
        exchangeQuery.setBusinessType(exchange.getBusinessType());
        exchangeQuery.setOldStatus(ProduceStatusEnum.PRODUCE_FAILED.getCode());
        exchangeQuery.setStatus(ProduceStatusEnum.HAS_ROLL_BACK.getCode());
        return exchangeQuery;
    }


    private <Q extends WareBaseQuery> Q buildWareQuery(Integer businessType, Long wareId, Integer quantity, Integer type,Integer exchangeWareType, Boolean needUpdatePreStock) {
        Q query = (Q)managerRouter.newQueryInstance(exchangeWareType);
        query.setBusinessType(businessType);
        query.setId(wareId);
        query.setExchangeType(type);
        query.setQuantity(quantity);
        query.setNeedUpdatePreStock(needUpdatePreStock);
        return query;
    }

    @Transactional
    @Override
    public int updateStatusAndLogistics(ExchangeQuery query, List<TaskQuery> taskQueriyList,Task task) {
        int count = exchangeMapper.updateStatusAndLogistics(query);
        if(count != 1){
            log.error("ExchangeManagerImpl method:updateStatusAndLogistics  fail! exchangeQuery:"+ JSONObject.toJSONString(query));
            throw new RuntimeException("ExchangeManagerImpl method:updateStatusAndLogistics  fail! exchangeQuery:"+ JSONObject.toJSONString(query));
        }
        /**如果第三方承运商为“其他”，不用插入订阅任务*/
        if(Constants.OTHER_THIRD_COMPANY.equals(Long.parseLong(query.getLogisticsCompanyCode())) ){
            return count;
        }
        /**如果之前有任务，把等待执行的任务改为完成*/
        if(CollectionUtils.isNotEmpty(taskQueriyList)){
            for (TaskQuery taskQuery:taskQueriyList) {
                if(taskManager.updateTaskSuccess(taskQuery) != 1){
                    log.error("ExchangeManagerImpl method:updateTaskSuccess fail! exchangeQuery:{},TaskQuery:{}",JSONObject.toJSONString(query),JSONObject.toJSONString(taskQuery));
                    throw new RuntimeException("ExchangeManagerImpl method:updateTaskSuccess fail! exchangeQuery:"+ JSONObject.toJSONString(query));
                }
            }
        }
        /**如果第三方承运商不为“其他”，插入订阅任务*/
        if(taskManager.persistWaitTask(task) != 1){
            log.error("ExchangeManagerImpl method:persistWaitTask  fail! exchangeQuery:"+ JSONObject.toJSONString(query));
            throw new RuntimeException("ExchangeManagerImpl method:persistWaitTask  fail! exchangeQuery:"+ JSONObject.toJSONString(query));
        }
        return count;
    }


    /**
     * businessType,activityId,quantity,exchangeWareType,wareBusinessId 必填
     * @param exchange
     * @return
     */
    private ActivityWareQuery getActivityWareQuery(Exchange exchange,Integer quantity) {
        ActivityWareQuery query = new ActivityWareQuery();
        query.setBusinessType(exchange.getBusinessType());
        query.setActivityId(exchange.getActivityId());
        query.setExchangeWareType(exchange.getExchangeWareType());
        query.setWareBusinessId(exchange.getWareBusinessId());
        query.setQuantity(quantity);
        return query;
    }

    private ActivityCounterWareQuery getActivityCounterWareQuery(Exchange exchange,Integer quantity) {
        ActivityCounterWareQuery query = new ActivityCounterWareQuery();
        query.setBusinessType(exchange.getBusinessType());
        query.setId(exchange.getActivityCounterWareId());
        query.setQuantity(quantity);
        query.setModifiedBy("system");
        return query;
    }

    private ActivityWareQuery getParentActivityWareQuery(Exchange exchange,Integer quantity){
        ActivityWareQuery query = new ActivityWareQuery();
        query.setBusinessType(exchange.getUpperBusinessType());
        query.setActivityId(exchange.getParentActivityId());
        query.setExchangeWareType(exchange.getExchangeWareType());
        query.setWareBusinessId(exchange.getWareBusinessId());
        query.setQuantity(quantity);
        return query;
    }

    /**
     * 更新京东内单支付结果
     * @param exchangePayOrder
     */
    @Transactional(rollbackFor = Exception.class)
    @Override
    public void updateJdErpOrder(ExchangePayOrder exchangePayOrder) {
        //记录交易订单号
        ExchangeQuery exchangeQuery = new ExchangeQuery();
        exchangeQuery.setId(exchangePayOrder.getExchangeId());
        exchangeQuery.setBusinessOrderId(exchangePayOrder.getChannelOrderId());
        exchangeQuery.setBusinessType(exchangePayOrder.getBusinessType());
        // 如果是0元单跳过待支付 变成兑换中
        if (exchangePayOrder.isZeroOrderSupport()) {
            exchangeQuery.setStatus(ProduceStatusEnum.WAIT_PRODUCE.getCode());
        }
        if (exchangeMapper.updateExchange(exchangeQuery) != 1) {
            log.error("ExchangeManagerImpl method:updateExchangeByMixed, updateExchange fail! ExchangeQuery:{}", JSONObject.toJSONString(exchangePayOrder));
            throw new RuntimeException("ExchangeManagerImpl method:updateExchangeByMixed, updateExchange fail! ExchangeQuery:" + JSONObject.toJSONString(exchangePayOrder));
        }

        //记录支付订单信息
        ExchangePayOrder exchangePayOrder1 = buildExchangePayOrder(exchangePayOrder);
        if (exchangePayOrderMapper.addExchangePayOrder(exchangePayOrder1) < 1) {
            log.error("ExchangeManagerImpl method:updateExchangeByMixed, savePayOrder fail! ExchangeQuery:{}", JSONObject.toJSONString(exchangePayOrder));
            throw new RuntimeException("ExchangeManagerImpl method:updateExchangeByMixed, savePayOrder fail! ExchangeQuery:" + JSONObject.toJSONString(exchangePayOrder));
        }
    }

    private ExchangePayOrder buildExchangePayOrder(ExchangePayOrder exchangePayOrder) {
        exchangePayOrder.setId(sequenceUtil.get(SequenceKeyEnum.SEP_EXCHANGE_PAY_ORDER.getKey()));
        exchangePayOrder.setBusinessType(exchangePayOrder.getBusinessType());
        exchangePayOrder.setExchangeId(exchangePayOrder.getExchangeId());
        exchangePayOrder.setChannelOrderId(exchangePayOrder.getChannelOrderId());
        exchangePayOrder.setPayChannel(PayChannelEnum.UNKNOWN.getCode());
        exchangePayOrder.setPayOrderStatus(PayStatusEnum.UNKNOWN.getCode());
        exchangePayOrder.setPayAmount(exchangePayOrder.getPayAmount());
        exchangePayOrder.setTradeTime(DateUtil.date2String(new Date()));
        exchangePayOrder.setPayExpireTime(new Date());
        exchangePayOrder.setErpOrderPayUrl(exchangePayOrder.getErpOrderPayUrl());
        exchangePayOrder.setCreatedBy("system");
        exchangePayOrder.setModifiedBy("system");
        return exchangePayOrder;
    }


}
