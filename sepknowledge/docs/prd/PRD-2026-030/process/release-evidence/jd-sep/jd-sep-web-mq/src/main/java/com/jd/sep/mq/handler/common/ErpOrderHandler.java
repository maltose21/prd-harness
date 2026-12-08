package com.jd.sep.mq.handler.common;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import com.jd.common.util.PaginatedList;
import com.jd.jim.cli.Cluster;
import com.jd.sep.domain.config.SepConfig;
import com.jd.sep.domain.constant.Constants;
import com.jd.sep.domain.constant.UuidConstants;
import com.jd.sep.domain.enums.*;
import com.jd.sep.domain.po.*;
import com.jd.sep.domain.third.chinaMobile.UpateExchange;
import com.jd.sep.paas.core.infras.service.exchangUserScope.ExchangeUserScopeService;
import com.jd.sep.paas.core.infras.service.exchange.CacheStockLimitService;
import com.jd.sep.service.activity.ActivityService;
import com.jd.sep.service.activity.ActivityWareService;
import com.jd.sep.service.exchange.ExchangeService;
import com.jd.sep.service.task.TaskDispatcherService;
import com.jd.sep.service.task.TaskService;
import com.jd.sep.service.third.ChinaMobileService;
import com.jd.sep.service.third.TdeService;
import com.jd.sep.service.third.UserPhoneService;
import com.jd.sep.util.cache.jimdb.CacheClientUtil;
import lombok.extern.slf4j.Slf4j;
import org.apache.commons.collections.CollectionUtils;
import org.apache.commons.lang3.StringUtils;
import org.jetbrains.annotations.NotNull;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

import static com.jd.sep.domain.enums.ActivityWareFlagBitEnum.EXCHANGE_COMPENSATION_AFTER_CANCELLATION;
import static com.jd.sep.domain.enums.ActivityWareFlagBitEnum.isOpen;
import static com.jd.sep.domain.enums.OrderTypeEnum.ERP;

/**
 * 处理 订单完成MQ 订单取消MQ 退款完成MQ 一些公共处理方法
 *
 * @author chenxinfan1
 * @Date 2022/4/21 3:04 下午
 */
@Slf4j
@Service
public class ErpOrderHandler {

    @Autowired
    private ExchangeService exchangeService;

    @Autowired
    private ChinaMobileService chinaMobileService;

    @Autowired
    private TdeService tdeService;

    @Autowired
    private UserPhoneService userPhoneService;

    @Autowired
    private CacheStockLimitService cacheStockLimitService;

    @Autowired
    private ActivityWareService activityWareService;

    @Autowired
    private SepConfig sepConfig;

    @Autowired
    private ActivityService activityService;

    @Autowired
    private ExchangeUserScopeService exchangeUserScopeService;

    @Autowired
    private TaskService taskService;

    @Autowired
    private TaskDispatcherService taskDispatcherService;

    @Autowired
    private Cluster jimClient;

    @Resource
    private CacheClientUtil cacheClientUtil;

    /**
     * 判断订单是否是积分商城渠道
     * sendpay：已分配订单标记 位置：261-262 枚举值：71 代表：兑鸥积分商城
     * 从1开始
     *
     * @param sendPay
     * @return true 表示 属于积分商城
     */
    public Boolean orderBelongToSep(String sendPay) {
        if (StringUtils.isBlank(sendPay)) {
            return false;
        }
        Integer startIndex = 261;
        Integer endIndex = 262;
        if (sendPay.length() < endIndex) {
            return false;
        }
        return "71".equals(sendPay.substring(startIndex - 1, endIndex));
    }

    /**
     * 处理订单取消消息
     *
     * @param orderMsg
     */
    public void doOrderCancelMsg(OrderMsg orderMsg) {
        log.info("【订单取消消息】req={}", JSONObject.toJSONString(orderMsg));
        Exchange exchange = exchangeService.getByBusinessOrderFromNewEs(orderMsg.getOrderId());
        if (Objects.isNull(exchange)) {
            log.warn("【订单取消消息】兑换单不存在,req={}", JSONObject.toJSONString(orderMsg));
            throw new RuntimeException("exchange not exist");
        }
        //判断新老订单。新订单不处理抛弃
        Long exchangeOrderId = exchange.getId();
        if (Constants.EXCHANGE_ID_LENGTH == String.valueOf(exchangeOrderId).length()) {
            log.warn("【订单取消消息】老服务不需要处理新架构生成的兑换单。兑换单ID={}", exchangeOrderId);
            return;
        }

        if (!Objects.equals(ERP.getCode(), exchange.getOrderType())) {
            log.warn("【订单取消消息】非erp订单,req={}", JSON.toJSONString(exchange));
            throw new RuntimeException("订单类型不匹配, 非erp订单");
        }
        //订单取消完成
        if (Objects.equals(ProduceStatusEnum.HAS_CANNEL.getCode(), exchange.getStatus())) {
            log.warn("【订单取消消息】状态已是已取消，无需操作 req={}", JSONObject.toJSONString(exchange));
            return;
        }
        if (sepConfig.getPlusShopList().contains(exchange.getBusinessType())) {
            if (!sepConfig.isMigrateMqSwitch()) {
                log.warn("【订单取消消息】切量开关已经关闭 req={}", JSONObject.toJSONString(orderMsg));
                return;
            }
//            if (MigrateUtils.compare(sepConfig.getMqMigratePinRatio(), MigrateUtils.trafficSwitching(orderMsg.getUserPin(),sepConfig.getPinWhiteList()))) {
//                log.warn("【订单取消消息】命中切量，不处理,req={}", JSON.toJSONString(orderMsg));
//            }else {
//                log.warn("【订单取消消息】未命中切量，执行老逻辑,req={}", JSON.toJSONString(orderMsg));
//                orderCancelCore(orderMsg, exchange);
//            }
            orderCancelCore(orderMsg, exchange);
        }else {
            log.info("【订单取消消息】非plus店铺,走老逻辑执行处理...req={}", JSON.toJSONString(orderMsg));
            orderCancelCore(orderMsg, exchange);
        }
    }


    /**
     * 处理订单完成消息
     *
     * @param orderMsg
     */
    public void doOrderComplete(OrderMsg orderMsg) {
        log.info("【订单完成消息】入参,req={}", JSONObject.toJSONString(orderMsg));
        Exchange exchange = exchangeService.getByBusinessOrderFromNewEs(orderMsg.getOrderId());
        if (Objects.isNull(exchange)) {
            log.warn("【订单完成消息】兑换单不存在,入参={}", JSONObject.toJSONString(orderMsg));
            throw new RuntimeException("exchange not exist");
        }
        //判断新老订单。新订单不处理抛弃
        Long exchangeOrderId = exchange.getId();
        if (Constants.EXCHANGE_ID_LENGTH == String.valueOf(exchangeOrderId).length()) {
            log.warn("【订单完成消息】老服务不需要处理新架构生成的兑换单。兑换单ID={}", exchangeOrderId);
            return;
        }
        if (!Objects.equals(ERP.getCode(), exchange.getOrderType())) {
            log.warn("【订单完成消息】 非erp订单! exchange:{} ", JSON.toJSONString(exchange));
            throw new RuntimeException("订单类型, 非erp订单");
        }
        if (Objects.equals(ProduceStatusEnum.PRODUCE_SUCCESS.getCode(), exchange.getStatus()) || Objects.equals(ProduceStatusEnum.HAS_CANNEL.getCode(), exchange.getStatus()) ) {
            //订单完成
            log.warn("【订单完成消息】 status is PRODUCE_SUCCESS, no need to update. exchange:{}", JSONObject.toJSONString(exchange));
            return;
        }
        if (sepConfig.getPlusShopList().contains(exchange.getBusinessType())) {
            if (!sepConfig.isMigrateMqSwitch()) {
                log.warn("【订单完成消息】开关已经关闭。req={}", JSONObject.toJSONString(orderMsg));
                return;
            }
//            if (MigrateUtils.compare(sepConfig.getMqMigratePinRatio(), MigrateUtils.trafficSwitching(orderMsg.getUserPin(),sepConfig.getPinWhiteList()))) {
//                log.warn("【订单完成消息】命中切量，不处理,req={}", JSON.toJSONString(orderMsg));
//            }else {
//                log.warn("【订单完成消息】未命中切量，执行老逻辑,req={}", JSON.toJSONString(orderMsg));
//                orderCompleteCore(orderMsg, exchange);
//            }
            orderCompleteCore(orderMsg, exchange);
        }else {
            log.info("【订单完成消息】非plus店铺,走老逻辑执行处理...req={}", JSON.toJSONString(orderMsg));
            orderCompleteCore(orderMsg, exchange);
        }
    }

    /**
     * 处理pop出货
     *
     * @param orderMsg
     */
    public void doPopOutStorage(OrderMsg orderMsg) {
        log.info("【ERP订单POP出库消息】入参={}", JSONObject.toJSONString(orderMsg));
        Exchange exchange = exchangeService.getByBusinessOrderFromNewEs(orderMsg.getOrderId());
        if (Objects.isNull(exchange)) {
            log.warn("【ERP订单POP出库消息】兑换单不存在,入参={}", JSONObject.toJSONString(orderMsg));
            throw new RuntimeException("exchange not exist");
        }
        //判断新老订单。新订单不处理抛弃
        Long exchangeOrderId = exchange.getId();
        if (Constants.EXCHANGE_ID_LENGTH == String.valueOf(exchangeOrderId).length()) {
            log.warn("【ERP订单POP出库消息】老服务不需要处理新架构生成的兑换单。兑换单ID={}", exchangeOrderId);
            return;
        }
        if (!Objects.equals(ERP.getCode(), exchange.getOrderType())) {
            log.warn("【ERP订单POP出库消息】 非erp订单! exchange:{} ", JSON.toJSONString(exchange));
            throw new RuntimeException("订单类型, 非erp订单");
        }
        if (Objects.equals(ProduceStatusEnum.SHIPPED.getCode(), exchange.getStatus())) {
            //pop出库完成
            log.warn("【ERP订单POP出库消息】status is SHIPPED, no need to update. exchange:{}", JSONObject.toJSONString(exchange));
            return;
        }
        if (!Objects.equals(ProduceStatusEnum.WAIT_PRODUCE.getCode(), exchange.getStatus())) {
            log.warn("【ERP订单POP出库消息】status is failed. Exchange's status is not wait produce, exchange:{}", JSONObject.toJSONString(exchange));
            return;
        }
        if (sepConfig.getPlusShopList().contains(exchange.getBusinessType())) {
            if (!sepConfig.isMigrateMqSwitch()) {
                log.warn("【ERP订单POP出库消息】开关已经关闭。req={}", JSONObject.toJSONString(orderMsg));
                return;
            }
//            if (MigrateUtils.compare(sepConfig.getMqMigratePinRatio(), MigrateUtils.trafficSwitching(orderMsg.getUserPin(),sepConfig.getPinWhiteList()))) {
//                log.warn("【ERP订单POP出库消息】命中切量，不处理,req={}", JSON.toJSONString(orderMsg));
//            }else {
//                log.warn("【ERP订单POP出库消息】未命中切量，执行老逻辑,req={}", JSON.toJSONString(orderMsg));
//                popOutStorageCore(exchange, orderMsg);
//            }
            popOutStorageCore(exchange, orderMsg);
        }else {
            log.info("【ERP订单POP出库消息】非plus店铺,走老逻辑执行处理...req={}", JSON.toJSONString(orderMsg));
            popOutStorageCore(exchange, orderMsg);
        }
    }

    /**
     * 处理自营出库
     */
    public void doSelfMarketOutStorage(OrderMsg orderMsg) {
        Exchange exchange = exchangeService.getByBusinessOrderFromNewEs(orderMsg.getOrderId());
        if (Objects.isNull(exchange)) {
            log.info("【自营订单出库消息】兑换单不存在,入参={}", orderMsg.getOrderId());
            throw new RuntimeException("exchange not exist");
        }
        //判断新老订单。新订单不处理抛弃
        Long exchangeOrderId = exchange.getId();
        if (Constants.EXCHANGE_ID_LENGTH == String.valueOf(exchangeOrderId).length()) {
            log.warn("【自营订单出库消息】老服务不需要处理新架构生成的兑换单。兑换单ID={}", exchangeOrderId);
            return;
        }
        if (!Objects.equals(ERP.getCode(), exchange.getOrderType())) {
            log.warn("【自营订单出库消息】 非erp订单! exchange:{} ", JSON.toJSONString(exchange));
            throw new RuntimeException("订单类型, 非erp订单");
        }
        if (Objects.equals(ProduceStatusEnum.SHIPPED.getCode(), exchange.getStatus())) {
            // 自营出库完成
            log.info("【自营订单出库消息】状态已发货 兑换单ID={}", exchange.getId());
            return;
        }
        if (!Objects.equals(ProduceStatusEnum.WAIT_PRODUCE.getCode(), exchange.getStatus())) {
            log.warn("【自营订单出库消息】非兑换中无法进行更新状态, 兑换单ID={}", exchange.getId());
            return;
        }
        if (sepConfig.getPlusShopList().contains(exchange.getBusinessType())) {
            if (!sepConfig.isMigrateMqSwitch()) {
                log.warn("【自营订单出库消息】开关已经关闭。req={}", JSONObject.toJSONString(orderMsg));
                return;
            }
//            if (MigrateUtils.compare(sepConfig.getMqMigratePinRatio(), MigrateUtils.trafficSwitching(orderMsg.getUserPin(),sepConfig.getPinWhiteList()))) {
//                log.warn("【自营订单出库消息】命中切量，不处理,req={}", JSON.toJSONString(orderMsg));
//            }else {
//                log.warn("【自营订单出库消息】未命中切量，执行老逻辑,req={}", JSON.toJSONString(orderMsg));
//                selfMarketOutStorageCore(exchange, ProduceStatusEnum.SHIPPED.getCode());
//            }
            selfMarketOutStorageCore(exchange, ProduceStatusEnum.SHIPPED.getCode());
        }else {
            log.info("【自营订单出库消息】非plus店铺,走老逻辑执行处理...req={}", JSON.toJSONString(orderMsg));
            selfMarketOutStorageCore(exchange, ProduceStatusEnum.SHIPPED.getCode());
        }
    }

    /**
     * 处理退款完成消息
     *
     * @param orderMsg
     */
    public void doOrderRefund(OrderMsg orderMsg) {
        log.info("【退款完成消息】入参={}", JSONObject.toJSONString(orderMsg));
        Exchange exchange = exchangeService.getByBusinessOrderFromNewEs(orderMsg.getOrderId());
        if (Objects.isNull(exchange)) {
            log.warn("【退款完成消息】兑换单不存在,入参={}", JSONObject.toJSONString(orderMsg));
            throw new RuntimeException("exchange not exist");
        }
        //判断新老订单。新订单不处理抛弃
        Long exchangeOrderId = exchange.getId();
        if (Constants.EXCHANGE_ID_LENGTH == String.valueOf(exchangeOrderId).length()) {
            log.warn("【退款完成消息】老服务不需要处理新架构生成的兑换单。兑换单ID={}", exchangeOrderId);
            return;
        }
        if (!Objects.equals(ERP.getCode(), exchange.getOrderType())) {
            log.warn("【退款完成消息】 非erp订单! exchange:{} ", JSON.toJSONString(exchange));
            throw new RuntimeException("订单类型, 非erp订单");
        }
        if (Objects.equals(ProduceStatusEnum.HAS_CANNEL.getCode(), exchange.getStatus())) {
            //订单取消和退款库完成
            log.warn("【退款完成消息】状态已经是已取消，无需处理;exchange={} ", JSONObject.toJSONString(exchange));
            return;
        }
        if (sepConfig.getPlusShopList().contains(exchange.getBusinessType())) {
            if (!sepConfig.isMigrateMqSwitch()) {
                log.warn("【退款完成消息】切量开关已经关闭 req={}", JSONObject.toJSONString(orderMsg));
                return;
            }
//            if (MigrateUtils.compare(sepConfig.getMqMigratePinRatio(), MigrateUtils.trafficSwitching(orderMsg.getUserPin(),sepConfig.getPinWhiteList()))) {
//                log.warn("【退款完成消息】命中切量，不处理,req={}", JSON.toJSONString(orderMsg));
//            }else {
//                log.warn("【退款完成消息】未命中切量，执行老逻辑,req={}", JSON.toJSONString(orderMsg));
//                orderRefundCore(orderMsg, exchange);
//            }
            orderRefundCore(orderMsg, exchange);
        }else {
            log.info("【退款完成消息】非plus店铺,走老逻辑执行处理...req={}", JSON.toJSONString(orderMsg));
            orderRefundCore(orderMsg, exchange);
        }
    }

    /**
     * 处理对账完成消息
     */
    public void doOrderReconciliation(OrderMsg orderMsg) {
        log.info("【对账消息】req={}", JSONObject.toJSONString(orderMsg));
        Exchange exchange = exchangeService.getByBusinessOrderFromNewEs(orderMsg.getOrderId());
        if (Objects.isNull(exchange)) {
            log.warn("【对账消息】兑换单不存在,入参={}", JSONObject.toJSONString(orderMsg));
            throw new RuntimeException("exchange not exist");
        }
        //判断新老订单。新订单不处理抛弃
        Long exchangeOrderId = exchange.getId();
        if (Constants.EXCHANGE_ID_LENGTH == String.valueOf(exchangeOrderId).length()) {
            log.warn("【对账消息】老服务不需要处理新架构生成的兑换单。兑换单ID={}", exchangeOrderId);
            return;
        }
        if (!Objects.equals(ERP.getCode(), exchange.getOrderType())) {
            log.warn("【对账消息】 非erp订单! exchange:{} ", JSON.toJSONString(exchange));
            throw new RuntimeException("订单类型, 非erp订单");
        }
        if (Objects.equals(ProduceStatusEnum.WAIT_PRODUCE.getCode(), exchange.getStatus())
                || Objects.equals(ProduceStatusEnum.HAS_CANNEL.getCode(), exchange.getStatus())
                || Objects.equals(ProduceStatusEnum.SHIPPED.getCode(), exchange.getStatus())
                || Objects.equals(ProduceStatusEnum.PRODUCE_SUCCESS.getCode(), exchange.getStatus())) {
            // 订单取消和退款库完成
            log.warn("【对账消息】无需处理 status={},兑换单={}", exchange.getStatus(), JSONObject.toJSONString(exchange));
            return;
        }
        if (!Objects.equals(ProduceStatusEnum.WAIT_PAY.getCode(), exchange.getStatus())) {
            // 如果是0元单会跳过待支付状态，直接跳过
            Activity activity = activityService.getActivityByIdWithCache(exchange.getBusinessType(), exchange.getActivityId());
            if (ZeroOrderEnum.zeroOrderActivity(activity.getActivityType(), activity.getZeroOrder())) {
                log.warn("【对账消息】0元单不处理待支付状态的订单;兑换单={}", JSONObject.toJSONString(exchange));
                return;
            }
            log.warn("【对账消息】状态只能是待支付中;兑换单={}", JSONObject.toJSONString(exchange));
            throw new RuntimeException("对账成功mq更新兑换单状态失败，兑换单状态不为待支付或兑换中");
        }

        if (sepConfig.getPlusShopList().contains(exchange.getBusinessType())) {
            if (!sepConfig.isMigrateMqSwitch()) {
                log.warn("【对账消息】开关已经关闭。req={}", JSONObject.toJSONString(orderMsg));
                return;
            }
//            if (MigrateUtils.compare(sepConfig.getMqMigratePinRatio(), MigrateUtils.trafficSwitching(orderMsg.getUserPin(),sepConfig.getPinWhiteList()))) {
//                log.warn("【对账消息】命中切量，不处理,req={}", JSON.toJSONString(orderMsg));
//            }else {
//                log.warn("【对账消息】未命中切量，执行老逻辑,req={}", JSON.toJSONString(orderMsg));
//                updateExchange(exchange, ProduceStatusEnum.WAIT_PRODUCE.getCode());
//            }
            updateExchange(exchange, ProduceStatusEnum.WAIT_PRODUCE.getCode());
        }else {
            log.info("【对账消息】非plus店铺,走老逻辑执行处理...req={}", JSON.toJSONString(orderMsg));
            updateExchange(exchange, ProduceStatusEnum.WAIT_PRODUCE.getCode());
        }


    }

    private void updateExchange(Exchange exchange, Integer targetStatus) {
        ExchangeQuery exchangeQuery = new ExchangeQuery();
        exchangeQuery.setId(exchange.getId());
        exchangeQuery.setBusinessType(exchange.getBusinessType());
        exchangeQuery.setOldStatus(exchange.getStatus());
        exchangeQuery.setStatus(targetStatus);
        if (!exchangeService.updateExchange(exchangeQuery)) {
            log.error("ErpOrderHandler.updateExchangeStatus is error.req={}", JSON.toJSONString(exchangeQuery));
            throw new RuntimeException("exchangeService.updateExchange is error");
        }
    }

    private void updateChinaMobileStatus(Exchange exchange, OrderMsg orderMsg, ChinaMobileOrderStatusEnum target, String prefix) {
        String phone = tdeService.decrypt(orderMsg.getPhoneENC());
        if (StringUtils.isBlank(phone)) {
            //解密失败 则查询电话号码
            phone = userPhoneService.getUserPhone(exchange.getBusinessType(), exchange.getUserPin());
            if (StringUtils.isBlank(phone)) {
                log.error("userPhoneService.getUserPhone result is null. businessType:{} userPin:{}", exchange.getBusinessType(), exchange.getUserPin());
                throw new RuntimeException("userPhoneService.getUserPhone result is null");
            }
        }
        UpateExchange upateExchange = new UpateExchange();
        upateExchange.setOrderId(exchange.getId() + "");
        upateExchange.setMobile(phone);
        upateExchange.setSubOrderStatus(target.getName());
        upateExchange.setJdorderId(orderMsg.getOrderId());
        upateExchange.setShipCompany(orderMsg.getLogisticsName());
        upateExchange.setShipNo(orderMsg.getLoginNo());
        chinaMobileService.createAndExecuteTask(upateExchange, exchange.getBusinessType(), prefix);
    }

    public void rollbackCacheAndStock(Exchange exchange) {
        ActivityWareQuery activityWareQuery = new ActivityWareQuery();
        activityWareQuery.setBusinessType(exchange.getBusinessType());
        activityWareQuery.setActivityId(exchange.getActivityId());
        activityWareQuery.setExchangeWareType(exchange.getExchangeWareType());
        activityWareQuery.setWareBusinessId(exchange.getWareBusinessId());
        ActivityWare activityWare = activityWareService.getByActivityIdAndBusinessIdWithCache(activityWareQuery);
        Activity activity = activityService.getActivityById(exchange.getBusinessType(), exchange.getActivityId());

        // 回滚活动商品兑换限制
        String activityLimitKey = activityWareService.getActivityLimitKey(activityWare, exchange.getUserPin());
        if (StringUtils.isNotBlank(activityLimitKey)) {
            log.info("ErpOrderHandler.rollbackCacheAndStock call rollBackLimitCache activityLimitKey:{}", activityLimitKey);
            activityWareService.rollBackLimitCache(activityLimitKey, exchange.getUuid());
        }

        // 回滚活动兑换限制
        Task roballLimitTask =
                taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.LIMITCACHE_ROLLBACK + exchange.getId(),
                        exchange.getId(), TaskTypeEnum.LIMIT_CACHE_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), null);
        List<Task> tasks = new ArrayList<>();
        tasks.add(roballLimitTask);
        taskService.batchInsert(tasks);
        // 插入成功之后立即触发一次执行任务
        taskDispatcherService.dispatchTask(roballLimitTask);
        //回滚库存缓存
        cacheStockLimitService.rollbackStock(exchange, activityWare, null, 3);

        ExchangeUserScopeQuery exchangeUserScopeQuery = null;
        // 回滚用户兑换资格
        if (ActivityTypeEnum.isMarketActivity(activity.getActivityType())) {
            ExchangeUserScopeQuery exchangeUserScopeQueryForQuery = new ExchangeUserScopeQuery();
            exchangeUserScopeQueryForQuery.setBusinessType(exchange.getBusinessType());
            exchangeUserScopeQueryForQuery.setActivityId(exchange.getActivityId());
            exchangeUserScopeQueryForQuery.setActivityWareId(activityWare.getId());
            exchangeUserScopeQueryForQuery.setExchangeId(exchange.getId());
            exchangeUserScopeQueryForQuery.setUserPin(exchange.getUserPin());
            PaginatedList<ExchangeUserScope> exchangeUserScopeList = exchangeUserScopeService.getExchangeUserScopeByCondition(exchangeUserScopeQueryForQuery);
            if (CollectionUtils.isEmpty(exchangeUserScopeList) || exchangeUserScopeList.size() > 1) {
                log.error("营销活动未查询到用户兑换资格记录或记录大于1: exchangeUserScopeQueryForQuery: {}", JSON.toJSONString(exchangeUserScopeQueryForQuery));
                throw new RuntimeException("营销活动未查询到用户兑换资格记录");
            }
            ExchangeUserScope exchangeUserScope = exchangeUserScopeList.get(0);
            log.info("【订单：{}】rollbackCacheAndStock 营销活动 用户兑换资格: exchangeUserScope: {}", exchange.getId(), JSON.toJSONString(exchangeUserScope));
            // 用户兑换资格补偿 是 ： 改状态为可兑换， 否：该状态为兑换已取消
            ExchangeUserScopeStatusEnum targetExchangeUserScopeStatusEnum = isOpen(activityWare.getCtlFlag(), EXCHANGE_COMPENSATION_AFTER_CANCELLATION) ? ExchangeUserScopeStatusEnum.EXCHANGEABLE : ExchangeUserScopeStatusEnum.EXCHANGE_CANCELED;
            exchangeUserScopeQuery = buildExchangeUserScopeQuery(exchange, activityWare, exchangeUserScope, targetExchangeUserScopeStatusEnum);
        }
        log.info("【订单：{}】回滚库存以及回滚用户兑换资格 exchange: {}, exchangeUserScopeQuery: {}", exchange.getId(), JSON.toJSONString(exchange), JSON.toJSONString(exchangeUserScopeQuery));
        exchangeService.rollBackStockMixPay(exchange, exchangeUserScopeQuery);

    }

    @NotNull
    private ExchangeUserScopeQuery buildExchangeUserScopeQuery(Exchange exchange, ActivityWare activityWare, ExchangeUserScope exchangeUserScope, ExchangeUserScopeStatusEnum targetExchangeUserScopeStatusEnum) {
        ExchangeUserScopeQuery exchangeUserScopeQuery = new ExchangeUserScopeQuery();
        exchangeUserScopeQuery.setActivityWareId(activityWare.getId());
        exchangeUserScopeQuery.setActivityId(activityWare.getActivityId());
        exchangeUserScopeQuery.setUserPin(exchange.getUserPin());
        exchangeUserScopeQuery.setBusinessType(exchange.getBusinessType());
        exchangeUserScopeQuery.setTicket(exchangeUserScope.getTicket());
        exchangeUserScopeQuery.setExchangeId(exchange.getId());
        exchangeUserScopeQuery.setEndTime(exchangeUserScope.getEndTime());
        exchangeUserScopeQuery.setStatus(targetExchangeUserScopeStatusEnum.getCode());
        exchangeUserScopeQuery.setOldStatus(ExchangeUserScopeStatusEnum.EXCHANGED.getCode());
        exchangeUserScopeQuery.setModifiedBy(Constants.SYSTEM);
        return exchangeUserScopeQuery;
    }

    private void popOutStorageCore(Exchange exchange, OrderMsg orderMsg) {
        updateExchange(exchange, ProduceStatusEnum.SHIPPED.getCode());
        //创建中国移动任务
        // 006 表示出货
        if (sepConfig.isChinaMobileBusinessType(exchange.getBusinessType())) {
            updateChinaMobileStatus(exchange, orderMsg, ChinaMobileOrderStatusEnum.DELIVERED, UuidConstants.ORDER_STOCKOUT_FULL);
        }
    }

    private void orderCancelCore(OrderMsg orderMsg, Exchange exchange) {
        if (sepConfig.isChinaMobileBusinessType(exchange.getBusinessType())) {
            log.info("中国移动 doOrderCancelMsg 回滚积分，exchange: {}", JSON.toJSONString(exchange));
            updateExchange(exchange, ProduceStatusEnum.HAS_CANNEL.getCode());
            updateChinaMobileStatus(exchange, orderMsg, ChinaMobileOrderStatusEnum.WITHDRAW, UuidConstants.ORDER_CANCEL);
        } else if (Objects.equals(exchange.getScoreOptStatus(), ScoreOptStatusEnum.HAS_REDUCED.getCode())) {
            log.info("doOrderCancelMsg 回滚积分，exchange: {}", JSON.toJSONString(exchange));
            exchangeService.scoreToWaitRollBack(exchange, ProduceStatusEnum.HAS_CANNEL);
        } else if (Objects.equals(exchange.getScoreOptStatus(), ScoreOptStatusEnum.NO_NEED_REDUCE.getCode())) {
            // 不回滚积分 需要修改订单状态
            log.info("doOrderRefund 不回滚积分 需要修改订单状态，exchange: {}", JSON.toJSONString(exchange));
            updateExchange(exchange, ProduceStatusEnum.HAS_CANNEL.getCode());
        }
        //回滚兑换限制缓存，库存缓存以及数据库中的缓存
        rollbackCacheAndStock(exchange);
    }

    private void orderCompleteCore(OrderMsg orderMsg, Exchange exchange) {
        updateExchange(exchange, ProduceStatusEnum.PRODUCE_SUCCESS.getCode());
        if (sepConfig.isChinaMobileBusinessType(exchange.getBusinessType())) {
            updateChinaMobileStatus(exchange, orderMsg, ChinaMobileOrderStatusEnum.FINISH, UuidConstants.ORDER_COMPLETE);
        }
    }

    private void selfMarketOutStorageCore(Exchange exchange, Integer produceStatus) {
        updateExchange(exchange, produceStatus);
    }

    private void orderRefundCore(OrderMsg orderMsg, Exchange exchange) {
        if (sepConfig.isChinaMobileBusinessType(exchange.getBusinessType())) {
            updateExchange(exchange, ProduceStatusEnum.HAS_CANNEL.getCode());
            updateChinaMobileStatus(exchange, orderMsg, ChinaMobileOrderStatusEnum.WITHDRAW, UuidConstants.ORDER_REFUND);
        } else if (Objects.equals(exchange.getScoreOptStatus(), ScoreOptStatusEnum.HAS_REDUCED.getCode())) {
            log.info("doOrderRefund 回滚积分，exchange: {}", JSON.toJSONString(exchange));
            exchangeService.scoreToWaitRollBack(exchange, ProduceStatusEnum.HAS_CANNEL);
        } else if (Objects.equals(exchange.getScoreOptStatus(), ScoreOptStatusEnum.NO_NEED_REDUCE.getCode())) {
            // 不回滚积分 需要修改订单状态
            log.info("doOrderRefund 不回滚积分 需要修改订单状态，exchange: {}", JSON.toJSONString(exchange));
            updateExchange(exchange, ProduceStatusEnum.HAS_CANNEL.getCode());
        }
        //回滚兑换限制缓存，库存缓存以及数据库中的缓存
        rollbackCacheAndStock(exchange);
    }


}
