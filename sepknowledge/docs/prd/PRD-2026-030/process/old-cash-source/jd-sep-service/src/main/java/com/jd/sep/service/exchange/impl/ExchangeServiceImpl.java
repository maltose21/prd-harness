package com.jd.sep.service.exchange.impl;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import com.google.common.cache.Cache;
import com.google.common.cache.CacheBuilder;
import com.jd.common.util.PaginatedList;
import com.jd.common.util.SequenceUtil;
import com.jd.common.util.StringUtils;
import com.jd.common.util.base.PaginatedArrayList;
import com.jd.coupon.idempotent.uuid.UUIDCreator;
import com.jd.sep.dao.*;
import com.jd.sep.domain.config.SepConfig;
import com.jd.sep.domain.constant.Constants;
import com.jd.sep.domain.constant.UuidConstants;
import com.jd.sep.domain.enums.*;
import com.jd.sep.domain.mqEntity.JdGreenOrder;
import com.jd.sep.domain.mqEntity.UserBehavior;
import com.jd.sep.domain.po.*;
import com.jd.sep.domain.po.standingbook.ExchangeBillSheet;
import com.jd.sep.domain.po.standingbook.ExchangeStandingBook;
import com.jd.sep.domain.po.standingbook.ExchangeStandingBookQuery;
import com.jd.sep.domain.third.jdpay.enums.JdPayTradeType;
import com.jd.sep.es.service.ExchangeEsService;
import com.jd.sep.manager.exchange.ExchangeManager;
import com.jd.sep.manager.exchange.impl.ExchangeMapperWrapper;
import com.jd.sep.manager.standingbook.ExchangeBillSheetManager;
import com.jd.sep.manager.task.TaskManager;
import com.jd.sep.manager.ware.ManagerRouter;
import com.jd.sep.paas.core.infras.service.exchangUserScope.ExchangeUserScopeService;
import com.jd.sep.paas.core.infras.service.third.PlusGoVipService;
import com.jd.sep.paas.extension.activity.model.ExtResponseEnum;
import com.jd.sep.service.activity.ActivityCounterWareService;
import com.jd.sep.service.activity.ActivityService;
import com.jd.sep.service.activity.ActivityWareService;
import com.jd.sep.service.business.BusinessService;
import com.jd.sep.service.businessGroup.BusinessGroupService;
import com.jd.sep.service.event.OffShelfService;
import com.jd.sep.service.exchange.ExchangeResultService;
import com.jd.sep.service.exchange.ExchangeService;
import com.jd.sep.service.pay.ExchangePayOrderService;
import com.jd.sep.service.pay.ExchangePayTradeService;
import com.jd.sep.service.task.TaskDispatcherService;
import com.jd.sep.service.task.TaskService;
import com.jd.sep.service.third.ThirdCarrierService;
import com.jd.sep.service.userCenter.UserBehaviorService;
import com.jd.sep.service.userCenter.UserOrderProducer;
import com.jd.sep.service.util.ProduceCollectionService;
import com.jd.sep.service.util.ThreadPoolUtilService;
import com.jd.sep.service.ware.Router;
import com.jd.sep.service.ware.WareCouponService;
import com.jd.sep.util.DateUtil;
import com.jd.sep.util.DbTableUtil;
import com.jd.xn.api.exception.ApiErrCodeException;
import org.apache.commons.collections.CollectionUtils;
import org.jetbrains.annotations.NotNull;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import javax.annotation.Resource;
import java.util.*;
import java.util.concurrent.TimeUnit;
import java.util.stream.Collectors;

import static com.jd.sep.domain.constant.UuidConstants.CLEAR_VOP_MSG_FORMAT;
import static com.jd.sep.domain.enums.ActivityWareFlagBitEnum.EXCHANGE_CANCEL_NOT_ROLLBACK_STOCK;
import static com.jd.sep.domain.enums.ProduceStatusEnum.PRODUCE_FAILED;
import static com.jd.sep.domain.enums.ProduceStatusEnum.PRODUCE_SUCCESS;

/**
 * Created by quhailong on 2018/6/14.
 */
@Service
public class ExchangeServiceImpl implements ExchangeService {
    private  final static Logger log = LoggerFactory.getLogger(ExchangeServiceImpl.class);
    private static String SYSTEM = "SYSTEM";

    @Resource(name = "exchangeMapperWrapper")
    private ExchangeMapperWrapper exchangeMapper;

    @Autowired
    ExchangeManager exchangeManager;

    @Autowired
    TaskService taskService;

    @Autowired
    ProduceCollectionService produceCollectionService;

    @Autowired
    TaskDispatcherService taskDispatcherService;

    @Autowired
    LogisticsRecordMapper logisticsRecordMapper;

    @Autowired
    BusinessService businessService;

    @Autowired
    BusinessGroupService businessGroupService;

    @Autowired
    WareCouponService wareCouponService;

    @Autowired
    ActivityService activityService;

    @Autowired
    ActivityWareService activityWareService;

    @Autowired
    private SequenceUtil sequenceUtil;

    private static String JD_DELIVERY = "京东快递";

    @Autowired
    ThirdCarrierService thirdCarrierService;

    @Autowired
    private ExchangeAddressHistoryMapper exchangeAddressHistoryMapper;
    @Resource
    private UserOrderProducer userOrderProducer;
    @Autowired
    private UserBehaviorService userBehaviorService;

    @Autowired
    private ExchangePayOrderService exchangePayOrderService;

    @Autowired
    private ExchangePayTradeService exchangePayTradeService;
    @Autowired
    private WareCommonMapper wareCommonMapper;
    @Autowired
    private CategoryMapper categoryMapper;

    @Autowired
    private KeyMappingMapper keyMappingMapper;
    @Autowired
    private ExchangeCouponMapper exchangeCouponMapper;
    @Autowired
    private ActivityMapper activityMapper;
    @Autowired
    private ActivityWareMapper activityWareMapper;
    @Autowired
    private SepScoreSendMapper sepScoreSendMapper;
    @Autowired
    private ManagerRouter managerRouter;

    @Autowired
    private SepConfig sepConfig;

    @Autowired
    Router router;

    private String cacheKey = "jd.green.category.%s";

    @Autowired
    private ExchangeBillSheetManager exchangeBillSheetManager;

    @Autowired
    private ThreadPoolUtilService threadPoolUtilService;

    @Autowired
    private ExchangeEsService exchangeEsService;

    @Autowired
    private TaskManager taskManager;

    @Autowired
    private ActivityCounterWareService activityCounterWareService;

    @Autowired
    private ExchangeUserScopeService exchangeUserScopeService;

    @Resource
    private PlusGoVipService plusGoVipService;

    private static final Integer QUERY_LIST_PAGE_SIZE=200;

    /**
     * 按条件查询兑换记录（分页）
     *
     * @param query
     * @return
     */
    @Override
    public PaginatedList<Exchange> queryExchangesForPageByQuery(ExchangeListQuery query) {
        PaginatedList<Exchange> exchangeList = null;

        log.info("queryExchangesForPageByQuery from switch={} !",sepConfig.getExchangeOrderFromEsSwitch());

        if (sepConfig.getExchangeOrderFromEsSwitch()) {
            log.info("queryExchangesForPageByQuery from es !");
            exchangeList = exchangeEsService.queryList(query);

            if (CollectionUtils.isNotEmpty(exchangeList)) {
                for (Exchange exchange : exchangeList) {
                    fillPayInfo(exchange);
                }
            }

            return exchangeList;
        }

        exchangeList = new PaginatedArrayList<>(query.getPageNum(), query.getPageSize());
        List<Exchange> exchanges = exchangeMapper.getExchangeListByQuery(query);

        //混合支付时 需要查询对应支付订单信息和支付流水信息
        if (CollectionUtils.isNotEmpty(exchanges)) {
            for (Exchange exchange : exchanges) {
                fillPayInfo(exchange);
            }
        }
        exchangeList.setTotalItem(exchangeMapper.getRowsByQuery(query));
        exchangeList.addAll(exchanges);
        return exchangeList;
    }

    @Override
    public List<Exchange> queryExchangesNoPageByQuery(ExchangeListQuery exchangeQuery) {
        return exchangeMapper.queryExchangesNoPageByQuery(exchangeQuery);
    }

    @Override
    public List<Integer> queryExchangesNoPageBusinessTypeQuery(ExchangeListQuery exchangeQuery) {
        return exchangeMapper.queryExchangesNoPageBusinessTypeQuery(exchangeQuery);
    }

    private void fillPayInfo(Exchange exchange) {
        //混合支付时 需要查询对应支付订单信息和支付流水信息
        if (Objects.nonNull(exchange) && PayTypeEnum.SCORE_AND_MONEY.getCode().equals(exchange.getPayType())) {
            ExchangePayOrderQuery exchangePayOrderQuery = new ExchangePayOrderQuery();
            exchangePayOrderQuery.setExchangeId(exchange.getId());
            List<ExchangePayOrder> payOrders = exchangePayOrderService.getExchangePayOrderList(exchangePayOrderQuery);
            if (CollectionUtils.isNotEmpty(payOrders)) {
                ExchangePayOrder payOrder = payOrders.get(0);
                exchange.setPayChannel(payOrder.getPayChannel());
                exchange.setPayAmount(payOrder.getPayAmount());
                exchange.setPayOrderId(payOrder.getChannelOrderId());
                exchange.setPayMerchantOrderId(payOrder.getOtradeNum());
                exchange.setPayCreatedDate(payOrder.getCreated());
                exchange.setPayExpireDate(payOrder.getPayExpireTime());
                exchange.setPayOrderStatus(payOrder.getPayOrderStatus());
                exchange.setPayOrderDate(DateUtil.stringToDate(payOrder.getTradeTime(), DateUtil.DEFAULT_DATE_FORMATE));
                exchange.setPayReturnUrl(payOrder.getErpOrderPayUrl());
            } else {
                //查询金额
                ActivityWareQuery query = new ActivityWareQuery();
                query.setActivityId(exchange.getActivityId());
                query.setWareId(exchange.getWareId());
                ActivityWare activityWare = activityWareService.getByActivityIdAndWareId(query);
                if (Objects.nonNull(activityWare)) {
                    exchange.setPayAmount(activityWare.getPayAmount());
                }
            }

            ExchangePayTradeQuery exchangePayTradeQuery = new ExchangePayTradeQuery();
            exchangePayTradeQuery.setExchangeId(exchange.getId());
            exchangePayTradeQuery.setTradeStatus(JdPayTradeType.CONSUME.getCode());
            List<ExchangePayTrade> payTrades = exchangePayTradeService.getExchangePayTradeList(exchangePayTradeQuery);
            if (CollectionUtils.isNotEmpty(payTrades)) {
                ExchangePayTrade payTrade = payTrades.get(0);
                exchange.setPayReturnUrl(payTrade.getPayUrl());
            }
        }
    }


    @Override
    public Exchange getExchangeById(Integer businessType, Long id) {
        Exchange exchange = exchangeMapper.getExchangeById(businessType, id);
        fillPayInfo(exchange);
        return exchange;
    }

    @Override
    public Exchange getExchangeByIdSync(Integer businessType, Long id) {
        Exchange exchange = exchangeMapper.getExchangeByIdSync(businessType, id);
        fillPayInfo(exchange);
        return exchange;
    }

    @Override
    public Exchange getExchangeBybusinessOrderId(String businessOrderId) {
        Exchange exchange = exchangeMapper.getExchangeBybusinessOrderId(businessOrderId);
        fillPayInfo(exchange);
        return exchange;
    }

    @Override
    public Exchange getExchangeByUuid(Integer businessType, String uuid) {
        Exchange exchange = exchangeMapper.getExchangeByUuid(businessType, uuid);
        fillPayInfo(exchange);
        return exchange;
    }

    @Override
    public Exchange getExchangeByErpOrderId(Integer businessType, Long erpOrderId) {
        return exchangeMapper.getExchangeByErpOrderId(businessType, erpOrderId);
    }

    @Override
    public boolean insertExchangeOnly(Exchange exchange) {
        try {
            int i = exchangeMapper.insertExchange(exchange);
            return i == 1;
        } catch (Exception e) {
            log.error("ExchangeServiceImpl insertExchangeOnly error!exchange:{}", JSONObject.toJSONString(exchange), e);
            return false;
        }

    }

    @Override
    @Transactional(rollbackFor = Exception.class)
    public boolean insertExchangeSync(Exchange exchange, KeyMapping keyMapping) {
        if (exchangeMapper.insertExchange(exchange) != 1) {
            String errMsg = String.format("ExchangeServiceImpl insertExchangeSync error!exchange:%", JSONObject.toJSONString(exchange));
            log.error(errMsg);
            throw new RuntimeException(errMsg);
        }
        if (keyMappingMapper.addKeyMapping(keyMapping) != 1) {
            String errMsg = String.format("ExchangeServiceImpl insertExchangeSync error!KeyMapping:%", JSONObject.toJSONString(keyMapping));
            log.error(errMsg);
            throw new RuntimeException(errMsg);
        }
        return true;
    }


    @Override
    public int updateStatusAndLogistics(ExchangeQuery query) {
        List<TaskQuery> taskQueryList = new ArrayList<>();
        int count = 0;
        if (query.getOldStatus().equals(PRODUCE_SUCCESS.getCode())) { //如果之前是已发货的
            TaskQuery taskQuery = new TaskQuery();
            taskQuery.setShardingId(query.getBusinessType().toString());
            taskQuery.setRfId(query.getId());
            count = taskService.queryTasksCountByQuery(taskQuery);
            /**构造需要改成完成的集合*/
            buildWaitTaskQueryList(query, taskQueryList);
        }

        Task task = taskService.buildInsertTask(query.getBusinessType(), UuidConstants.EXCHANGE + query.getId() + Constants.UNDER_LINE + count,
                query.getId(), TaskTypeEnum.LOGISTICS_INSERT.getType(), RfTypeEnum.EXCHANGE.getCode(), count + "");

        return exchangeManager.updateStatusAndLogistics(query, taskQueryList, task);
    }


    private void buildWaitTaskQueryList(ExchangeQuery exchangeQuery, List<TaskQuery> taskQueryList) {
        TaskQuery unfinishedQuery = new TaskQuery();
        unfinishedQuery.setShardingId(exchangeQuery.getBusinessType().toString());
        unfinishedQuery.setRfId(exchangeQuery.getId());
        unfinishedQuery.setStatus(TaskStatusEnum.WAIT.getCode());
        List<Task> taskList = taskService.getTaskListNoPage(unfinishedQuery);
        taskList.forEach(task -> taskQueryList.add(buildTaskQuery(task)));
    }

    private TaskQuery buildTaskQuery(Task task) {
        TaskQuery query = new TaskQuery();
        query.setId(task.getId());
        query.setShardingId(task.getShardingId());
        //前置状态
        query.setOldStatus(task.getStatus());
        //更新状态
        query.setStatus(TaskStatusEnum.SUCCESS.getCode());
        query.setModifiedBy("system");
        return query;
    }


    @Override
    public int getRowsByQuery(ExchangeListQuery exchangeQuery) {
        return exchangeMapper.getRowsByQuery(exchangeQuery);
    }

    @Override
    public boolean updateExchange(ExchangeQuery exchangeQuery) {
        return exchangeMapper.updateExchange(exchangeQuery) == 1;
    }

    @Override
    public void dealProduceResult(ExchangeQuery query, Exchange exchange, Integer producer) {
        log.info("ExchangeServiceImpl.dealProduceResult-query:{}", JSON.toJSONString(query));
        if (!(query.getStatus() == PRODUCE_SUCCESS.getCode() || query.getStatus() == PRODUCE_FAILED.getCode())) {
            throw new RuntimeException("ExchangeServiceImpl dealProduceResult error!status is not final!" + JSONObject.toJSONString(query));
        }
        List<Task> tasks = new ArrayList<>();
        Business business = businessService.getBusinessByType(query.getBusinessType());
        boolean isOptScore = SwitchStatusEnum.isOpen(business.getScoreOptFlag()); //是否需要扣减积分

        // 格式化StatusCauseCode
        query.setStatusCauseCode(formatStatusCauseCode(query, producer));
        //如果兑换失败
        if (PRODUCE_FAILED.getCode() == query.getStatus()) {
            //  插入库存回滚任务
            tasks.add(taskService.buildInsertTask(query.getBusinessType(), UuidConstants.STOCKROLLBACK + query.getId(),
                    query.getId(), TaskTypeEnum.STOCK_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), null));
            //  发券无库存失败，插入下架任务
            tasks.addAll(buildOffShelfTask(query));

            //  发券失败，更新兑换记录外部错误原因码code 和错误描述desc
            updateExchangeStatusCause(query);
            query.setStatusCauseCode(null); // 避免后面覆盖更新updateExchangeStatusCause的逻辑
            query.setStatusCauseDesc(null);

            ActivityWareQuery activityWareQuery = buildActivityWareQuery(query);
            //ActivityWare activityWare = activityWareService.getByActivityIdAndBusinessId(activityWareQuery);
            ActivityWare activityWare = activityWareService.getByActivityIdAndWareId(activityWareQuery);
            if (ActivityWareLimitTypeEnum.isNeedLimit(activityWare.getLimitType())) {
                //  兑换限制回滚
                if(ActivityWareLimitTypeEnum.isCounterLimit(activityWare.getLimitType())){
                    log.info("counter ={},activityWareId={} wareLimit need rollback",exchange.getWriteOffCounterCode()
                            ,activityWare.getId());
                }
                tasks.add(taskService.buildInsertTask(query.getBusinessType(), UuidConstants.LIMITCACHE_ROLLBACK + query.getId(),
                        query.getId(), TaskTypeEnum.LIMIT_CACHE_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), null));
            }
            // 如果需要积分回滚，插入积分回滚任务 更改兑换记录的积分扣减状态为待回滚
            //taskdata在crm的积分回滚中用到了
            // OptSameUuid:0 扣减积分和回滚积分不需要使用同一个uuid，1 扣减积分和回滚积分需要使用同一个uuid
            if (isOptScore) {
                String uuid = null;
                BusinessGroup businessGroup = businessGroupService.getBusinessGroupByCode(business.getBusinessGroup());

                if (businessGroup != null && businessGroup.getChannelId() != -1 && businessGroup.getOptSameUuid() == 1) {
                    uuid = exchange.getUuid();
                } else {
                    uuid = UUID.randomUUID().toString();
                }
                tasks.add(taskService.buildInsertTask(query.getBusinessType(), UuidConstants.SCORE_ROLLBACK + query.getId(),
                        query.getId(), TaskTypeEnum.SCORE_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), uuid));
                //构造兑换记录的积分扣减状态
                query.setOldScoreOptStatus(query.getScoreOptStatus());
                query.setScoreOptStatus(ScoreOptStatusEnum.WAIT_ROLL_BACK.getCode());
            }
            //通过ducc配置统一管理用户中心功能。true代表开启，false代表关闭。
            if (sepConfig.isEnableUserCenter()) {
                //用户取消订单，发送mq给用户中心，更新用户下单数据
                userOrderProducer.sendMessage(exchange, UserBebaviorTypeEnum.ORDER_FAIL.getCode());
                if (sepConfig.currentRunningVersionSaaS()) {
                    // 记录用户行为，原来是发送mq，现在去mq改为task形式
                    recordUserBehavior(exchange);
                }
            }
        } else {
            // 1 构建Exchange 及个性化的Task处理 只需要更新为兑换成功的兑换业务类型可以不做处理
            ExchangeResultService exchangeResultService = produceCollectionService.getExchangeResultService(query.getExchangeWareType());
            if (Objects.nonNull(exchangeResultService)) {
                exchangeResultService.dealExchangeSuccess(query, tasks);
            }
        }
        exchangeManager.dealProduceResult(query, tasks);
        if (sepConfig.currentRunningVersionSaaS()) {
            //记录兑换计费单信息，计费单扣减新增积分详细信息
            threadPoolUtilService.sumbit(()-> addExchangeBillSheet(query.getBusinessType(), query.getId()));
        }
        // 测试环境立即执行任务
        if (sepConfig.isDevelopmentEnvironment()) {
            tasks.forEach(task -> taskDispatcherService.dispatchTask(task));
        }
    }

    @NotNull
    private static String formatStatusCauseCode(ExchangeQuery query, Integer producer) {
        // 格式化statusCauseCode为 returnCode:producer:statusCauseCode，比如：999:2:201、200:2:200
        String statusCauseCode;
        if (Objects.nonNull(query.getResultCode())) {
            if (StringUtils.isBlank(query.getStatusCauseCode())) { // 兼容老逻辑
                statusCauseCode = query.getResultCode().toString();
            } else {
                statusCauseCode = query.getResultCode() +
                        ":" + Objects.toString(producer, "") +
                        ":" + Objects.toString(query.getStatusCauseCode(), "");
            }
        } else {
            statusCauseCode = ":" + Objects.toString(producer, "") +
                    ":" + Objects.toString(query.getStatusCauseCode(), "");
        }
        return statusCauseCode;
    }

    /**
     * 记录兑换计费单信息，计费单扣减新增积分详细信息
     * @param businessType
     * @param exchangeId
     */
    private void addExchangeBillSheet (Integer businessType, Long exchangeId) {
        ExchangeStandingBookQuery exchangeStandingBookQuery = new ExchangeStandingBookQuery();
        exchangeStandingBookQuery.setBusinessType(businessType);
        exchangeStandingBookQuery.setExchangeId(exchangeId);

        List<ExchangeStandingBook> exchangeStandingBooks = this.exchangeMapper.getExchangeStandingBook(exchangeStandingBookQuery);
        if (CollectionUtils.isNotEmpty(exchangeStandingBooks)) {
            //记录兑换计费单信息
            ExchangeBillSheet exchangeBillSheet = null;
            Integer id = null;
            for (ExchangeStandingBook standingBook : exchangeStandingBooks) {
                exchangeBillSheet = buildExchangeBillSheet(standingBook);

                id = exchangeBillSheetManager.addExchangeBillSheet(exchangeBillSheet);

                // TODO: 2021/11/30 查询积分中台获取积分扣减明细，并记录到计费单扣减新增积分详细信息
                if (id > 0) {

                }
            }
        }
    }

    private ExchangeBillSheet buildExchangeBillSheet (ExchangeStandingBook standingBook) {
        ExchangeBillSheet exchangeBillSheet = new ExchangeBillSheet();
        exchangeBillSheet.setExchangeId(standingBook.getExchangeId());
        exchangeBillSheet.setBusinessPartnerId(standingBook.getBusinessPartnerId());
        exchangeBillSheet.setBusinessPartnerName(standingBook.getBusinessPartnerName());
        exchangeBillSheet.setBusinessType(standingBook.getBusinessType());
        exchangeBillSheet.setUpperBusinessType(standingBook.getUpperBusinessType());
        exchangeBillSheet.setExchangeStatus(standingBook.getStatus());
        exchangeBillSheet.setScore(standingBook.getExchangeScore());
        exchangeBillSheet.setScoreCnRate(standingBook.getScoreCnRate());
        exchangeBillSheet.setWareBusinessId(standingBook.getWareBusinessId());
        exchangeBillSheet.setWareShowName(standingBook.getWareShowName());
        exchangeBillSheet.setWareSourceBusinessType(standingBook.getWareSourceBusinessType());
        exchangeBillSheet.setWareSource(standingBook.getWareSource());
        exchangeBillSheet.setWareSourceName(standingBook.getWareSourceName());
        exchangeBillSheet.setSalePrice(standingBook.getSalePrice());
        exchangeBillSheet.setUserPin(standingBook.getUserPin());
        exchangeBillSheet.setUserName(standingBook.getUserName());
        exchangeBillSheet.setUserPhone(standingBook.getUserPhone());
        exchangeBillSheet.setExchangeCreateTime(standingBook.getCreateOrderTime());
        exchangeBillSheet.setExchangeFinishTime(standingBook.getFinishOrderTime());
        exchangeBillSheet.setCreatedBy(SYSTEM);
        exchangeBillSheet.setModifiedBy(SYSTEM);
        return exchangeBillSheet;
    }

    private void recordUserBehavior(Exchange exchange) {
        try{
            //userOrderProducer.sendMessage(exchange,UserBebaviorTypeEnum.ORDER_FAIL.getCode());
            //用户取消订单，发送mq给用户中心根据用户下单数据
            // 去mq,改为任务形式记录用户行为
            UserBehavior userBehavior = new UserBehavior();
            userBehavior.setMessageType(UserBebaviorTypeEnum.ORDER_FAIL.getCode());
            userBehavior.setBusinessType(exchange.getBusinessType());
            userBehavior.setUserType(exchange.getUserType());
            userBehavior.setUserPin(exchange.getUserPin());
            userBehaviorService.recordUserBehaviorTask(userBehavior);
        }catch (Exception e){
            // 这里处理完异常不再往上抛，仅记录一下用户行为若异常也不影响外面流程
            log.error("取消订单时记录用户行为异常：", e);
        }
    }

    private List<Task> buildOffShelfTask(ExchangeQuery query) {
        List<Task> tasks = new ArrayList<>();
        if(Objects.nonNull(query.getResultCode()) && (
                ProduceStatusCauseEnum.PRODUCE_FAILED_NO_STOCK_CODE.getCode() == query.getResultCode() ||
                        ProduceStatusCauseEnum.PRODUCE_SELLING_FAILED_ACTIVITY_END_CODE.getCode() == query.getResultCode()||
                        ProduceStatusCauseEnum.PRODUCE_SELLING_FAILED_FINISHED_CODE.getCode() == query.getResultCode()) ){
            OffShelfService offShelfService = produceCollectionService.getOffShelfServiceMap(query.getExchangeWareType());
            if (Objects.nonNull(offShelfService)) {
                return offShelfService.buildOffShelfWareTask(query);
            }
        }
        return tasks;
    }

    /**
     * 更新兑换记录的错误原因
     */
    private void updateExchangeStatusCause(ExchangeQuery query) {
        ExchangeQuery exchangeQuery = new ExchangeQuery();
        exchangeQuery.setId(query.getId());
        exchangeQuery.setStatusCauseDesc(query.getStatusCauseDesc());
        exchangeQuery.setStatusCauseCode(query.getStatusCauseCode());

        // returnCode为空，则直接保存参数中的statusCauseCode
        if (Objects.isNull(query.getResultCode())) {
            if (StringUtils.isNotBlank(query.getStatusCauseDesc()) || StringUtils.isNotBlank(query.getStatusCauseCode())) {
                exchangeMapper.updateExchange(exchangeQuery);
            }
            return;
        }

        // 以下是老逻辑，主要是更改描述信息
        Integer resultCode = query.getResultCode();
        exchangeQuery.setStatusCauseCode(query.getStatusCauseCode());
        int result = 0;
        //商品库存不足状态
        if (ProduceStatusCauseEnum.PRODUCE_FAILED_NO_STOCK_CODE.getCode() == resultCode) {
            String statusCauseDesc = ProduceStatusCauseEnum.PRODUCE_FAILED_NO_STOCK_CODE.getStatusCauseDesc(
                    ProduceStatusCauseEnum.PRODUCE_FAILED_NO_STOCK_CODE,
                    ExchangeWareTypeEnum.COUPON,
                    CouponCategoryEnum.STORE_COUPUN
            );
            if (StringUtils.isNotBlank(statusCauseDesc)) {
                exchangeQuery.setStatusCauseDesc(statusCauseDesc);
                result = exchangeMapper.updateExchange(exchangeQuery);
            }
        }

        // 积理优惠券批次已过期
        if (ProduceStatusCauseEnum.PRODUCE_JILI_FAILED_ACTIVITY_END_CODE.getCode() == resultCode) {
            String statusCauseDesc = ProduceStatusCauseEnum.PRODUCE_JILI_FAILED_ACTIVITY_END_CODE.getStatusCauseDesc(
                    ProduceStatusCauseEnum.PRODUCE_JILI_FAILED_ACTIVITY_END_CODE,
                    ExchangeWareTypeEnum.COUPON,
                    CouponCategoryEnum.JILI_COUPON
            );
            if (StringUtils.isNotBlank(statusCauseDesc)) {
                exchangeQuery.setStatusCauseDesc(statusCauseDesc);
                result = exchangeMapper.updateExchange(exchangeQuery);
            }
        }

        // 积理优惠券批次余量不足
        if (ProduceStatusCauseEnum.PRODUCE_JILI_FAILED_NO_STOCK_CODE.getCode() == resultCode) {
            String statusCauseDesc = ProduceStatusCauseEnum.PRODUCE_JILI_FAILED_NO_STOCK_CODE.getStatusCauseDesc(
                    ProduceStatusCauseEnum.PRODUCE_JILI_FAILED_NO_STOCK_CODE,
                    ExchangeWareTypeEnum.COUPON,
                    CouponCategoryEnum.JILI_COUPON
            );
            if (StringUtils.isNotBlank(statusCauseDesc)) {
                exchangeQuery.setStatusCauseDesc(statusCauseDesc);
                result = exchangeMapper.updateExchange(exchangeQuery);
            }
        }

        // 停车券库存不足
        if (ProduceStatusCauseEnum.PRODUCE_PARKING_FAILED_NO_STOCK_CODE.getCode() == resultCode) {
            String statusCauseDesc = ProduceStatusCauseEnum.PRODUCE_PARKING_FAILED_NO_STOCK_CODE.getStatusCauseDesc(
                    ProduceStatusCauseEnum.PRODUCE_PARKING_FAILED_NO_STOCK_CODE,
                    ExchangeWareTypeEnum.COUPON,
                    CouponCategoryEnum.PARKING_COUPON
            );
            if (StringUtils.isNotBlank(statusCauseDesc)) {
                exchangeQuery.setStatusCauseDesc(statusCauseDesc);
                result = exchangeMapper.updateExchange(exchangeQuery);
            }
        }

        // 兜底更新
        if (result < 1) {
            exchangeMapper.updateExchange(exchangeQuery);
        }
    }

    private ActivityWareQuery buildActivityWareQuery(ExchangeQuery query) {
        ActivityWareQuery activityWareQuery = new ActivityWareQuery();
        activityWareQuery.setActivityId(query.getActivityId());
        //activityWareQuery.setWareBusinessId(query.getWareBusinessId());
        activityWareQuery.setWareId(query.getWareId());
        activityWareQuery.setBusinessType(query.getBusinessType());
        return activityWareQuery;
    }

    /**
     * 根据交易状态和业务组类型，执行相应的分数回滚操作。
     * @param exchange 交易信息
     * @param produceStatusEnum 交易状态枚举
     */
    @Override
    public void scoreToWaitRollBack(Exchange exchange, ProduceStatusEnum produceStatusEnum) {
        List<Task> tasks = new ArrayList<>();
        ExchangeQuery query = new ExchangeQuery();

        Business business = businessService.getBusinessByType(exchange.getBusinessType());
        BusinessGroup businessGroup = businessGroupService.getBusinessGroupByCode(business.getBusinessGroup());

        // 如果是plus业务组走plus业务组回滚特殊逻辑，否则走老逻辑
        if (sepConfig.isPlusBusinessGroupValidity(business.getBusinessGroup())) {
            // plus查询是否有效期中断
            boolean plusValidity = plusGoVipService.plusValidity(exchange.getUserPin(),exchange.getCreated());
            log.info("ExchangeServiceImpl.scoreToWaitRollBack plusValidity:{},exchange:{}",plusValidity,JSON.toJSONString(exchange));
            if (!plusValidity) {
                // plus业务组且有效期中断无需回滚积分
                scoreRollBackPlusStopValidity(exchange, produceStatusEnum, query);
                return;
            }
        }
        // 非plus业务组或者有效期未中断则回滚积分
        scoreToWaitRollBackNotPlus(exchange, produceStatusEnum, query, businessGroup, tasks);
    }

    /**
     * 回滚积分并停止有效性，处理兑换结果。
     * @param exchange 兑换信息对象。
     * @param produceStatusEnum 生产状态枚举值。
     * @param query 查询对象。
     */
    private void scoreRollBackPlusStopValidity(Exchange exchange, ProduceStatusEnum produceStatusEnum, ExchangeQuery query) {
        log.info("ExchangeServiceImpl.scoreRollBackPlusStopValidity exchange:{}",JSON.toJSONString(exchange));
        query.setId(exchange.getId());
        query.setBusinessType(exchange.getBusinessType());
        //兑换状态改为兑换失败
        query.setOldStatus(exchange.getStatus());
        query.setStatus(produceStatusEnum.getCode());
        // 积分操作状态修改为无需回滚 （plus特殊逻辑）
        query.setScoreOptStatus(ScoreOptStatusEnum.NO_NEED_ROLL_BACK.getCode());

        exchangeManager.dealProduceResultNotInsertTask(query);
    }

    /**
     * 将兑换状态改为兑换失败，并构造积分回滚任务。
     * @param exchange 兑换信息对象
     * @param produceStatusEnum 生产状态枚举
     * @param query 查询对象
     * @param businessGroup 业务组对象
     * @param tasks 任务列表
     */
    private void scoreToWaitRollBackNotPlus(Exchange exchange, ProduceStatusEnum produceStatusEnum, ExchangeQuery query,
        BusinessGroup businessGroup, List<Task> tasks) {
        log.info("ExchangeServiceImpl.scoreToWaitRollBackNotPlus exchange:{}",JSON.toJSONString(exchange));
        query.setId(exchange.getId());
        query.setBusinessType(exchange.getBusinessType());
        //兑换状态改为兑换失败
        query.setOldStatus(exchange.getStatus());
        query.setStatus(produceStatusEnum.getCode());
        //        query.setOldScoreOptStatus(exchange.getScoreOptStatus());
        query.setScoreOptStatus(ScoreOptStatusEnum.WAIT_ROLL_BACK.getCode());
        //2 构造积分回滚任务
        //taskdata在crm的积分回滚中用到了
        String uuid = null;

        // OptSameUuid:0 扣减积分和回滚积分不需要使用同一个uuid，1 扣减积分和回滚积分需要使用同一个uuid
        if (businessGroup != null && businessGroup.getChannelId() != -1 && businessGroup.getOptSameUuid() == 1) {
            //对接crm 扣减积分和回滚积分需要使用同一个uuid
            uuid = exchange.getUuid();
        } else {
            uuid = UUID.randomUUID().toString();
        }
        Task task =
            taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.SCORE_ROLLBACK + exchange.getId(),
                exchange.getId(), TaskTypeEnum.SCORE_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), uuid);
        tasks.add(task);

        exchangeManager.dealProduceResult(query, tasks);
        // 插入成功之后立即触发一次执行任务
        taskDispatcherService.dispatchTask(task);
    }

    @Override
    public void scoreToWaitRollBackForGreenPlan(Exchange exchange, Integer scoreOptStatus) {
        List<Task> tasks = new ArrayList<>();
        ExchangeQuery query = new ExchangeQuery();
        query.setId(exchange.getId());
        query.setBusinessType(exchange.getBusinessType());
        //兑换状态改为兑换失败
        query.setStatus(PRODUCE_FAILED.getCode());
        query.setFeatures(exchange.getFeatures());
        if(ScoreOptStatusEnum.WAIT_ROLL_BACK.getCode() == scoreOptStatus){
            query.setScoreOptStatus(scoreOptStatus);
            //2 构造积分回滚任务
            //taskdata在crm的积分回滚中用到了
            String uuid = null;
            Business business = businessService.getBusinessByType(query.getBusinessType());
            BusinessGroup businessGroup = businessGroupService.getBusinessGroupByCode(business.getBusinessGroup());
            // OptSameUuid:0 扣减积分和回滚积分不需要使用同一个uuid，1 扣减积分和回滚积分需要使用同一个uuid
            if (businessGroup != null && businessGroup.getChannelId() != -1 && businessGroup.getOptSameUuid() == 1) {
                //对接crm 扣减积分和回滚积分需要使用同一个uuid
                uuid = exchange.getUuid();
            } else {
                uuid = UUID.randomUUID().toString();
            }
            tasks.add(taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.SCORE_ROLLBACK + exchange.getId(),
                    exchange.getId(), TaskTypeEnum.SCORE_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), uuid));
        }else {
            query.setScoreOptStatus(scoreOptStatus);
        }
        exchangeManager.dealProduceResult(query, tasks);
    }


    @Override
    public void rollBackStock(Exchange exchange) {
        ActivityWareQuery activityWareQuery = new ActivityWareQuery();
        activityWareQuery.setBusinessType(exchange.getBusinessType());
        //activityWareQuery.setWareBusinessId(exchange.getWareBusinessId());
        activityWareQuery.setWareId(exchange.getWareId());
        activityWareQuery.setActivityId(exchange.getActivityId());
        //ActivityWare activityWare = activityWareService.getByActivityIdAndBusinessId(activityWareQuery);
        ActivityWare activityWare = activityWareService.getByActivityIdAndWareId(activityWareQuery);
        //判断是否需要更新商品表的预占库存。
        boolean needUpdatePreStock = activityWare.getReturnStatus() == ReturnStatusEnum.NOT_RETURN.getCode();
        String writeOffCounterCode = exchange.getWriteOffCounterCode();
        //不为空说明是门店版活动
        if(StringUtils.isNotBlank(writeOffCounterCode)) {
            Long activityWareId = activityWare.getId();
            ActivityCounterWare activityCounterWare = activityCounterWareService.getActivityCounterWareWithCache(exchange.getBusinessType(),
                    activityWareId, writeOffCounterCode);
            if (activityCounterWare == null) {
                log.error("查询不到门店活动商品，businessType={},activityWareId ={},writeOffCounterCode={}", exchange.getBusinessType(),
                        activityWareId, writeOffCounterCode);
                throw new RuntimeException("查询不到门店活动商品");
            }
            log.info("门店版活动商品回滚库存,writeOffCounterCode={},activityWareId={}",writeOffCounterCode,activityCounterWare.getId());
            exchange.setActivityCounterWareId(activityCounterWare.getId());
        }
        boolean isExchangeCancel = exchange.getStatus()== ProduceStatusEnum.CANNEL_PROCESSING.getCode() || exchange.getStatus()== ProduceStatusEnum.HAS_CANNEL.getCode();
        if (isExchangeCancel && ActivityWareFlagBitEnum.isOpen(activityWare.getCtlFlag(), EXCHANGE_CANCEL_NOT_ROLLBACK_STOCK)) {
            log.warn("【取消兑换】订单id={} 正向-回滚库存-活动商品启用取消不退回库存，uuid:[{}]", exchange.getId(), exchange.getUuid());
            return;
        }

        exchangeManager.rollBackStock(exchange, needUpdatePreStock);
    }


    @Override
    public PaginatedList<Exchange> queryExchangesForScoreRollBack(ExchangeListQuery query) {
        PaginatedList<Exchange> exchangeList = new PaginatedArrayList<>(query.getPageNum(), query.getPageSize());
        exchangeList.addAll(exchangeMapper.getExchangeForScoreRollBack(query));
        return exchangeList;
    }

    /**
     * 需要操作积分的时候提交兑换--修改兑换记录
     *
     * @param exchange
     * @param exchangeUserScopeQuery
     */
    @Override
    public void submitUpdateExchange(Exchange exchange, ExchangeUserScopeQuery exchangeUserScopeQuery) {
        Task task = getProduceTask(exchange);
        //如果是券的话，需要券信息
        ExchangeWareCoupon exchangeWareCoupon = getExchangeWareCoupon(exchange);
        ExchangeQuery exchangeQuery = buildExchangeQuery(exchange);

        log.info("submitUpdateExchange#task={}", JSONObject.toJSONString(task));
        exchangeManager.submitUpdateExchange(exchange, exchangeQuery, task, exchangeWareCoupon, exchangeUserScopeQuery);
        //任务立即执行
        if (Objects.nonNull(task)) {
            taskDispatcherService.dispatchTask(task);
        }
    }

//    /**
//     * 需要操作积分的时候提交兑换--修改兑换记录
//     *
//     * @param exchange
//     */
//    @Override
//    public void submitUpdateExchangeForJdGreen(Exchange exchange, ExchangeQuery exchangeQuery) {
//        ExchangeWareCoupon exchangeWareCoupon = getExchangeWareCoupon(exchange);
//        exchangeManager.submitUpdateExchange(exchange, exchangeQuery, null, exchangeWareCoupon, null);
//    }

    /**
     * 混合支付-收到支付成功回调通知后的操作
     * 1）修改支付单状态
     * 2）插入生产任务
     */
    @Override
    public void updateExchangeAfterNotice(Exchange exchange, ExchangeQuery exchangeQuery) {
        Task task = getProduceTask(exchange);
        exchangeManager.updateExchangeAfterNotice(exchange, exchangeQuery, task);
        //任务立即执行
        if (Objects.nonNull(task)) {
            taskDispatcherService.dispatchTask(task);
        }
    }

    /**
     * 退款通知，更新兑换单&插流水
     *
     * @param exchange 兑换单
     * @param query    兑换单信息
     * @return boolean
     */
    @Override
    public boolean updateExchangeAfterRefundNotice(Exchange exchange, ExchangeQuery query) {
        return exchangeManager.updateExchangeAfterRefundNotice(exchange, query);
    }


    /**
     * 提交修改兑换记录-混合支付
     *
     * @param exchange
     * @param exchangeUserScopeQuery
     */
    @Override
    public void submitUpdateExchangeByMixed(Exchange exchange, ExchangeUserScopeQuery exchangeUserScopeQuery) {
        //如果是券的话，需要券信息
        ExchangeWareCoupon exchangeWareCoupon = getExchangeWareCoupon(exchange);
        ExchangeQuery exchangeQuery = buildExchangeQuery(exchange);
        exchangeManager.submitUpdateExchangeByMixed(exchange, exchangeQuery, exchangeWareCoupon, exchangeUserScopeQuery);

    }

    /**
     * 更新兑换单信息-混合支付
     *
     * @param exchange
     */
    @Override
    public void updateExchangeByMixed(ExchangeQuery exchange) {
        exchangeManager.updateExchangeByMixed(exchange);
    }

    @Override
    public void updateExchangeByMixedWhenFail(ExchangeQuery exchange) {
        exchangeManager.updateExchangeByMixedWhenFail(exchange);
    }

    /**
     * 需要操作积分的时候提交兑换--新增兑换记录
     *
     * @param exchange
     */
    @Override
    public void submitAddExchange(Exchange exchange) {
        Task task = getProduceTask(exchange);
        //如果是券的话，需要券信息
        ExchangeWareCoupon exchangeWareCoupon = getExchangeWareCoupon(exchange);
        exchangeManager.submitAddExchange(exchange, task, exchangeWareCoupon);
        //任务立即执行
        if (Objects.nonNull(task)) {
            taskDispatcherService.dispatchTask(task);
        }
    }

    /**
     * 不需要操作积分的时候提交兑换--（新）不插入兑换单
     *
     * @param exchange
     * @param exchangeUserScopeQuery
     */
    @Override
    public void submitExchange(Exchange exchange, ExchangeUserScopeQuery exchangeUserScopeQuery) {
        Task task = getProduceTask(exchange);
        //如果是券的话，需要券信息
        ExchangeWareCoupon exchangeWareCoupon = getExchangeWareCoupon(exchange);
        exchangeManager.submitExchange(exchange, task, exchangeWareCoupon, exchangeUserScopeQuery);
        //任务立即执行
        if (Objects.nonNull(task)) {
            taskDispatcherService.dispatchTask(task);
        }
    }

    /**
     * 兑换商品--无需操作积分--新增-混合支付
     *
     * @param exchange
     */
    @Override
    public void submitAddExchangeByMixed(Exchange exchange) {
        //如果是券的话，需要券信息
        ExchangeWareCoupon exchangeWareCoupon = getExchangeWareCoupon(exchange);
        exchangeManager.submitAddExchangeByMixed(exchange, exchangeWareCoupon);
    }

    /**
     * 兑换商品--无需操作积分--新增-混合支付 （新）不插入兑换单
     *
     * @param exchange
     * @param exchangeUserScopeQuery
     */
    @Override
    public void submitExchangeByMixed(Exchange exchange, ExchangeUserScopeQuery exchangeUserScopeQuery) {
        //如果是券的话，需要券信息
        ExchangeWareCoupon exchangeWareCoupon = getExchangeWareCoupon(exchange);
        exchangeManager.submitExchangeByMixed(exchange, exchangeWareCoupon, exchangeUserScopeQuery);
    }

    @Override
    public boolean updateUserReceiveInfo(ExchangeQuery exchangeQuery) {
        return exchangeMapper.updateUserReceiveInfo(exchangeQuery) == 1;
    }

    /**
     * 用户修改收货地址
     */
    @Transactional(rollbackFor = Exception.class)
    @Override
    public int updateExchangeReceiveAddress(ExchangeQuery exchangeQuery, ExchangeAddressHistory exchangeAddressHistory) {
        exchangeAddressHistoryMapper.addExchangeAddressHistory(exchangeAddressHistory);
        int effectRows = exchangeMapper.updateUserReceiveInfo(exchangeQuery);
        return effectRows;
    }

    @Override
    public boolean updateEclpSubmitStatus(EclpSubmitStatusEnum oldStatus, EclpSubmitStatusEnum newStatus, Integer businessType, List<Long> idList) {
        return exchangeMapper.updateEclpSubmitStatus(oldStatus.getCode(), newStatus.getCode(), businessType, idList) == idList.size();
    }

    @Override
    public boolean unlockAndInsertLogistics(Integer businessType, List<Exchange> exchangeList, String operaPin, String logisticsOrderNum) {
        Map<String, String> thirdCarrier_v_k = thirdCarrierService.getThirdCarrier_V_K();
        if (thirdCarrier_v_k.isEmpty()) {
            log.error("thirdCarrier_v_k error");
            throw new RuntimeException("get thirdCarrier_v_k error");
        }
        List<Task> taskList = new ArrayList<>();
        ExchangeQuery query = new ExchangeQuery();
        query.setIdList(exchangeList.stream().map(Exchange::getId).collect(Collectors.toList()));
        query.setBusinessType(businessType);
        query.setModifiedBy(operaPin);
        query.setLogisticsCompanyCode(thirdCarrier_v_k.get(JD_DELIVERY));
        query.setLogisticsCompanyName(JD_DELIVERY);
        query.setLogisticsOrderNum(logisticsOrderNum);
        query.setStatus(ProduceStatusEnum.PRODUCE_SUCCESS.getCode());
        query.setOldStatus(ProduceStatusEnum.WAIT_PRODUCE.getCode());
        query.setEclpSubmitStatus(EclpSubmitStatusEnum.UN_LOCK.getCode());
        exchangeList.forEach(exchange -> {
            //构造物流订阅任务，构造参数参考com.jd.sep.service.exchange.impl.ExchangeServiceImpl.updateStatusAndLogistics
            taskList.add(taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.EXCHANGE + exchange.getId() + Constants.UNDER_LINE + 0,
                    exchange.getId(), TaskTypeEnum.LOGISTICS_INSERT.getType(), RfTypeEnum.EXCHANGE.getCode(), 0 + ""));
        });

        return exchangeManager.unlockAndInsertLogistics(businessType, query, taskList);
    }

    /**
     * 提交取消兑换单
     * @param exchangeQuery
     * @param taskList
     */
    @Override
    public void submitCancelExchange(ExchangeQuery exchangeQuery, List<Task> taskList) {
        exchangeManager.submitCancelExchange(exchangeQuery, taskList, false);
        //任务立即执行
        for (Task task : taskList) {
            taskDispatcherService.dispatchTask(task);
        }
    }

    /**
     * 提交取消混合支付兑换单
     * @param exchangeQuery
     * @param taskList
     */
    @Override
    public void submitCancelExchange4Mixed(ExchangeQuery exchangeQuery, List<Task> taskList) {
        exchangeManager.submitCancelExchange(exchangeQuery, taskList, true);
        //任务立即执行
        for (Task task : taskList) {
            taskDispatcherService.dispatchTask(task);
        }
    }

    /**
     * 查询T-1日的数据
     *
     * @param startDate 开始时间
     * @param endDate   结束时间
     * @param pageNum   页码
     * @param pageSize  每页容量
     * @return 兑换单列表
     */
    @Override
    public PaginatedList<Exchange> queryExchangesByDay(Date startDate, Date endDate, Integer pageNum, Integer pageSize) {
        Integer startRow = (pageNum - 1) * pageSize;
        PaginatedList<Exchange> exchangePaginatedList = new PaginatedArrayList<>(pageNum, pageSize);
        List<Exchange> exchangeList = exchangeMapper.queryExchangesByDay(startDate, endDate, startRow, pageSize);
        exchangePaginatedList.addAll(exchangeList);
        return exchangePaginatedList;
    }

    @Override
    public boolean updateExchangeSync(ExchangeQuery exchangeQuery) {
        return exchangeMapper.updateExchangeSync(exchangeQuery) == 1;
    }

    /**
     * 混合支付插入回滚库存
     *
     * @param exchange               兑换单
     * @param exchangeUserScopeQuery
     */
    @Override
    public void rollBackStockMixPay(Exchange exchange, ExchangeUserScopeQuery exchangeUserScopeQuery) {
        if (Objects.nonNull(exchangeUserScopeQuery)) {
            log.info("回滚用户兑换资格限制: exchangeUserScopeQuery: {}", JSON.toJSONString(exchangeUserScopeQuery));
            exchangeUserScopeService.rollbackExchangeUserScopeWithTask(exchangeUserScopeQuery);
        }
        log.info("混合支付插入回滚库存,exchange:[{}]", JSONObject.toJSONString(exchange));
        Task task = taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.STOCKROLLBACK + exchange.getId(),
                exchange.getId(), TaskTypeEnum.STOCK_ROLLBACK.getType(), RfTypeEnum.EXCHANGE.getCode(), null);
        List<Task> taskList = new ArrayList<>();
        taskList.add(task);
        taskService.batchInsert(taskList);
        taskDispatcherService.dispatchTask(task);
    }

    private ExchangeWareCoupon getExchangeWareCoupon(Exchange exchange) {
        ExchangeWareCoupon exchangeWareCoupon = null;
        if (ExchangeWareTypeEnum.isCoupon(exchange.getExchangeWareType())) {
            exchangeWareCoupon = buildExchangeWareCoupon(exchange);
        }
        return exchangeWareCoupon;
    }

    private Task getProduceTask(Exchange exchange) {
        JSONObject object = new JSONObject();
        object.put(Constants.CLIENT_USER_IP, exchange.getUserIp());//客户端用户IP
        object.put(Constants.EX_CHANGE_UUID, UUIDCreator.create());//兑换记录的uuid
        //增加兑换记录，插入生产任务
        ExchangeWareTypeEnum exchangeWareType = ExchangeWareTypeEnum.valueOf(exchange.getExchangeWareType());
        if (Objects.nonNull(exchangeWareType.getTaskType())) {
            return taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.PRODUCE + exchange.getId(),
                    exchange.getId(), exchangeWareType.getTaskType().getType(), RfTypeEnum.EXCHANGE.getCode(), object.toJSONString());
        }
        return null;
    }

    private ExchangeQuery buildExchangeQuery(Exchange exchange) {
        ExchangeQuery exchangeQuery = new ExchangeQuery();
        exchangeQuery.setId(exchange.getId());
        exchangeQuery.setBusinessType(exchange.getBusinessType());
        exchangeQuery.setOldScoreOptStatus(exchange.getScoreOptStatus());
        exchangeQuery.setScoreOptStatus(ScoreOptStatusEnum.HAS_REDUCED.getCode());
        return exchangeQuery;
    }


    private ExchangeWareCoupon buildExchangeWareCoupon(Exchange exchange) {
        ExchangeWareCoupon exchangeWareCoupon = new ExchangeWareCoupon();
        //WareCouponQuery couponQuery = new WareCouponQuery();
        //couponQuery.setBusinessType(exchange.getBusinessType());
        //couponQuery.setWareBusinessId(exchange.getWareBusinessId());
        //BeanUtils.copyProperties(wareCouponService.getByBusinessId(couponQuery),exchangeWareCoupon);
        WareCoupon wareCoupon = wareCouponService.getWareById(exchange.getWareId());
        BeanUtils.copyProperties(wareCoupon, exchangeWareCoupon);

        exchangeWareCoupon.setExchangeId(exchange.getId());
        exchangeWareCoupon.setId(sequenceUtil.get(SequenceKeyEnum.SE_EXCHANGE_WARE_COUPON.getKey()));
        return exchangeWareCoupon;
    }

    /**
     * 更新兑换单信息-混合支付
     *
     * @param exchangePayOrder
     */
    @Override
    public void updateJdErpOrder(ExchangePayOrder exchangePayOrder) {
        exchangeManager.updateJdErpOrder(exchangePayOrder);
    }

    /**
     * 插入兑换记录
     */
    @Override
    @Transactional(rollbackFor = Exception.class)
    public void addExchangeSync(JdGreenOrder jdGreenOrder) {
        Integer jdGreenOrderType = jdGreenOrder.getJdGreenOrderMsgType();
        Exchange exchange = buildCategory(jdGreenOrder.getExchange());
        //订单落库
        ExchangeTables exchangeTables = buildExchangeTables(exchange);
        log.info("addSuccessExchangeSync param:[{}]", JSONObject.toJSONString(exchangeTables));
//        if (exchangeMapper.insertExchangeTables(exchangeTables) != 1) {
//            throw new RuntimeException("insertExchange fail! exchange:{}" + JSONObject.toJSONString(exchange));
//        }

        if (jdGreenOrderType.equals(JdGreenOrderEnum.FINISH.getCode())) {
            //1、兑换成功，修改库存数量
            updateStock(exchange, exchange.getQuantity(), "", true);
            //券快照落库
            ExchangeWareCoupon exchangeWareCoupon = getExchangeWareCoupon(exchange);

            /*
            if (Objects.isNull(exchangeWareCoupon)) {
                //无须插入券快照
                return;
            }*/

            if (Objects.nonNull(exchangeWareCoupon)) {
                if (exchangeCouponMapper.addExchangeCoupon(exchangeWareCoupon) != 1) {
                    throw new RuntimeException("addExchangeCoupon fail! exchange:{}" + JSONObject.toJSONString(exchange));
                }
            }
        } else if (jdGreenOrderType.equals(JdGreenOrderEnum.FAIL_NO_NEED_BACK_SCORE.getCode())) {
            //2、兑换失败，未欠积分，无须操作
        } else if (jdGreenOrderType.equals(JdGreenOrderEnum.FAIL_NEED_BACK_SCORE.getCode())) {
            //3、兑换失败，拖欠积分，欠账落库
            sepScoreSendMapper.insertSepScoreSend(buildSepScoreSend(jdGreenOrder));
        }

        this.addEsExchange(exchange);
    }

    /**
     * 写ES
     */
    @Override
    public void addEsExchange(Exchange exchange) {
        if (exchange.getId() == null || exchange.getId().longValue() < 1L) {
            throw new RuntimeException("write exchange es id=" + exchange.getId());
        }

        exchangeEsService.saveOrUpdate(exchange);
    }

    /**
     * 查询兑换记录--根据核销码
     */
    @Override
    public Exchange getExchangeByWriteOffCode(Integer businessType, String writeOffCode) {
        return null;
    }

    /**
     * 更新核销时间
     */
    @Override
    @Transactional(rollbackFor = Exception.class)
    public void updateExchangeWriteOff(ExchangeQuery exchangeQuery) {
        log.info("updateExchangeWriteOff#exchangeQuery={}", JSON.toJSONString(exchangeQuery));

        if(exchangeMapper.updateExchangeWriteOff(exchangeQuery) != 1){
            log.info("updateExchangeWriteOff fail #exchangeQuery={}", JSON.toJSONString(exchangeQuery));
            throw new RuntimeException("updateExchangeWriteOff fail");
        }
    }

    /**
     * 更新核销状态为已过期/无法核销
     */
    @Override
    public void updateExchangeWriteOffStatus(Activity activity) {
        Long activityId = activity.getId();
        log.info("updateExchangeWriteOff#updateExchangeWriteOffStatus.activityId={}", activityId);
        //新逻辑 根据活动配置，根据店铺配置 核销过期处理方式
        Integer businessType = activity.getBusinessType();
        Business business = businessService.getBusinessByType(businessType);
        // 伊藤子店归还礼品库存
        if (business.getUpperBusinessType()!=null && business.getUpperBusinessType() != -1){
            returnGiftStock(activity.getId(),activity.getBusinessType());
        }
        //如果是 核销过期走兑换失败积分回滚
        if(WriteOffExpireDealTypeEnum.EXCHANGE_FAILED_WITH_REFUND.getCode().equals(business.getWriteOffExpireDealType())) {
            //查出来所有的过期的兑换单
            log.info("核销过期走兑换失败-积分回滚，走任务，activity={}",JSON.toJSONString(activity));
            // 查询活动对应的兑换中&积分已扣减状态的订单
            // 兑换中-待核销 --> 兑换失败-无法核销
            ExchangeListQuery exchangeQuery = new ExchangeListQuery();
            exchangeQuery.setActivityId(activityId);
            exchangeQuery.setScoreOptStatus(ScoreOptStatusEnum.HAS_REDUCED.getCode());
            exchangeQuery.setWriteOffStatus(WriteOffStatusEnum.WAIT_WRITE_OFF.getCode());
            exchangeQuery.setDeliveryMode(DeliveryModeEnum.SELF_MENTION.getCode());
            exchangeQuery.setStatus(ProduceStatusEnum.WAIT_PRODUCE.getCode());
            exchangeQuery.setPageSize(QUERY_LIST_PAGE_SIZE);
            List<Exchange> exchangeList = new ArrayList<>();
            do {
                try {
                    // 查询兑换中--待核销的兑换单列表
                    exchangeList = exchangeMapper.getExchangeListByQuery(exchangeQuery);
                    log.warn("query exchangeList with page ,size is {}", exchangeList.size());
                    // 由于后面走兑换失败任务的话不会修改核销态
                    // 所以这里需要注意把兑换失败的核销状态设置为-无法核销
                    for (Exchange exchange : exchangeList){
                        exchangeMapper.updateExchangeWriteExpiredByOnlyWriteOffStatus(exchange.getId(),exchange.getBusinessType());
                        persistExchangeResultTask(exchange, PRODUCE_FAILED,-1);
                    }
                    // 继续查第一页，因为有状态已经更新了
                    exchangeList = exchangeMapper.getExchangeListByQuery(exchangeQuery);
                } catch (Exception ex) {
                    log.error("updateExchangeWriteExpiredByOnlyWriteOffStatus error,activity{}", JSON.toJSONString(activity),ex);
                    throw new RuntimeException("updateExchangeWriteExpiredByOnlyWriteOffStatus error");
                }
            } while (!exchangeList.isEmpty());
        } else {
            // 走正常兑换成功，核销过期，伊藤逻辑改掉，去掉状态8，注意，这里的修改会影响伊藤，伊藤需要做适配
            // 查询活动对应的兑换中、兑换失败、兑换取消状态的订单
            // 兑换中-待核销 --> 兑换成功-已过期
            ExchangeListQuery exchangeQuery = new ExchangeListQuery();
            exchangeQuery.setActivityId(activityId);
            exchangeQuery.setWriteOffStatus(WriteOffStatusEnum.WAIT_WRITE_OFF.getCode());
            exchangeQuery.setDeliveryMode(DeliveryModeEnum.SELF_MENTION.getCode());
            List<Integer> statusList = new ArrayList<>();
            statusList.add(ProduceStatusEnum.WAIT_PRODUCE.getCode());
            statusList.add(ProduceStatusEnum.PRODUCE_FAILED.getCode());
            statusList.add(ProduceStatusEnum.HAS_ROLL_BACK.getCode());
            statusList.add(ProduceStatusEnum.CANNEL_PROCESSING.getCode());
            statusList.add(ProduceStatusEnum.HAS_CANNEL.getCode());
            exchangeQuery.setStatusList(statusList);
            exchangeQuery.setPageSize(QUERY_LIST_PAGE_SIZE);
            List<Exchange> exchangeList = new ArrayList<>();
            do {
                try {
                    // 查询兑换中、兑换失败、兑换失败已回滚、取消中、已取消--待核销的兑换单列表
                    exchangeList = exchangeMapper.getExchangeListByQuery(exchangeQuery);
                    log.warn("updateExchangeWriteExpired.query exchangeList with page ,size is {}", exchangeList.size());
                    //由于后面走兑换失败任务的话不会修改核销态，所以这里需要先把兑换单的核销态更新为 核销过期
                    for (Exchange exchange : exchangeList){
                        // 只有订单状态是兑换中的订单需要修改订单状态为兑换成功-已过期
                        Integer status = null;
                        if (ProduceStatusEnum.WAIT_PRODUCE.getCode() == exchange.getStatus()){
                            status = PRODUCE_SUCCESS.getCode();
                        }
                        exchangeMapper.updateExchangeWriteExpired(exchange.getId(),exchange.getBusinessType(),status);
                    }
                    // 继续查第一页，因为有状态已经更新了
                    exchangeList = exchangeMapper.getExchangeListByQuery(exchangeQuery);
                } catch (Exception ex){
                    log.error("updateExchangeWriteExpired error,activity{}",JSON.toJSONString(activity),ex);
                    throw new RuntimeException("updateExchangeWriteExpired error");
                }
            }while (!exchangeList.isEmpty());
        }
    }

    /**
     * 归还礼品库存
     * @param activityId
     * @param businessType
     */
    private void returnGiftStock(Long activityId, Integer businessType) {
        // 查询活动下的所有活动商品
        List<ActivityWare> activityWareList = activityWareService.getActivityWaresByActivityId(businessType, activityId);
        for (ActivityWare activityWare:activityWareList){
            if (ExchangeWareTypeEnum.GIFT.getCode() == activityWare.getExchangeWareType()){
                // 查询活动商品的核销数量
                ExchangeListQuery exchangeListQuery = new ExchangeListQuery();
                exchangeListQuery.setExchangeWareType(activityWare.getExchangeWareType());
                exchangeListQuery.setWareBusinessId(activityWare.getWareBusinessId());
                exchangeListQuery.setStatus(PRODUCE_SUCCESS.getCode());
                exchangeListQuery.setWriteOffStatus(WriteOffStatusEnum.ON_WRITE_OFF.getCode());
                exchangeListQuery.setDeliveryMode(DeliveryModeEnum.SELF_MENTION.getCode());
                exchangeListQuery.setActivityId(activityId);
                exchangeListQuery.setBusinessType(businessType);
                long writeOffNum = exchangeMapper.count(exchangeListQuery);
                log.error("returnGiftStock exchangeListQuery={},writeOffNum={}"+ JSONObject.toJSONString(exchangeListQuery),writeOffNum);

                // 调礼品接口归还库存
                ActivityWareQuery activityWareQuery = new ActivityWareQuery();
                activityWareQuery.setBusinessType(businessType);
                activityWareQuery.setAlreadyExchangeQty((int)writeOffNum);
                activityWareQuery.setActivityId(activityId);
                activityWareQuery.setWareBusinessId(activityWare.getWareBusinessId());
                log.error("returnGiftStock activityWareQuery:"+ JSONObject.toJSONString(activityWareQuery));
                activityWareService.returnGiftStock(activityWareQuery);
            }
        }
    }

    /**
     *
     * @param exchange
     * @param produceFailed
     * @param errCode
     */
    private void persistExchangeResultTask(Exchange exchange, ProduceStatusEnum produceFailed,int errCode) {
        log.info("set exchange with id={} to fail",exchange.getId());
        JSONObject object = new JSONObject();
        //
        object.put(Constants.PRODUCE_RESULT, produceFailed.getCode());//生产状态（成功或失败）
        object.put(Constants.PRODUCE_RESULT_CAUSE,errCode);//生产返回码（成功码：200、明确失败码如：999204）
        Task task = taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.DEALEXERESULT + exchange.getId(),
                exchange.getId(), TaskTypeEnum.DEAL_EXCHANGE_RESULT.getType(), RfTypeEnum.EXCHANGE.getCode(), object.toJSONString());
        taskManager.persistWaitTask(task);
        //如果是测试环境，走ducc的开关，让任务立刻执行
        if (sepConfig.isDevelopmentEnvironment() && sepConfig.isGetOutInterfaceDataFromDucc()) {
            if (Objects.nonNull(task)) {
                taskDispatcherService.dispatchTask(task);
            }
        }
    }


    @Transactional
    @Override
    public void deleteExchanges(List<Exchange> exchanges) {
        if (CollectionUtils.isEmpty(exchanges)){
            return;
        }

        for (Exchange exchange : exchanges){
            ExchangeQuery exchangeQuery = new ExchangeQuery();
            exchangeQuery.setUserPin(exchange.getUserPin());
            exchangeQuery.setId(exchange.getId());
            exchangeQuery.setBusinessType(exchange.getBusinessType());
            exchangeQuery.setModified(new Date());
            exchangeQuery.setModifiedBy(exchange.getUserPin());
            try {
                exchangeMapper.deleteExchange(exchangeQuery);
            }catch (Exception e){
                log.error("logoutUser#deleteExchange error!exchange={}", com.alibaba.fastjson.JSON.toJSONString(exchangeQuery),e);
                throw new RuntimeException("logoutUser#deleteExchange error!");
            }
        }
    }

    @Override
    @Transactional(rollbackFor=Exception.class)
    public boolean writeOffExchange4Counter(ExchangeQuery exchange, Long activityWareId, String businessCounterCode) {
        boolean result = this.updateExchange(exchange);
        if(result){
            int affectNum = activityCounterWareService.updateWriteOffNum(activityWareId,businessCounterCode,1,
                    exchange.getModifiedBy());
            if(affectNum!=1){
                log.error("未找到需要更新的活动门店商品记录或者找到多条，activityWareId={},businessCounterId={}",activityWareId,
                        businessCounterCode);
                throw new ApiErrCodeException(ExtResponseEnum.ERROR_CODE_NO_RECORDS.getCode(), ExtResponseEnum.ERROR_CODE_NO_RECORDS.getMsg());
            }
        }
        return result;
    }

    @Override
    public long count(ExchangeListQuery query) {
        return exchangeMapper.count(query);
    }

    /**
     * 补充类目信息
     *
     * @param exchange
     * @return
     */
    @Override
    public Exchange buildCategory(Exchange exchange) {
        String cacheKey = getCacheKey(exchange.getWareId());
        String value = CategoryCache.get(cacheKey);
        if (StringUtils.isEmpty(value)) {
            WareCommon ware = wareCommonMapper.selectById(exchange.getWareId());
            Category category = categoryMapper.getCategoryByBusinessTypeAndId(exchange.getBusinessType(), ware.getCategoryId());
            CategoryCache.put(cacheKey, category.getId() + "," + category.getName());
            exchange.setCategoryId(category.getId());
            exchange.setCategoryName(category.getName());
        } else {
            exchange.setCategoryId(Long.valueOf(value.split(",")[0]));
            exchange.setCategoryName(value.split(",")[1]);
        }
        return exchange;
    }

    /**
     * 构建订单分表对象
     *
     * @param exchange
     * @return
     */
    private ExchangeTables buildExchangeTables(Exchange exchange) {
        ExchangeTables exchangeTables = new ExchangeTables();
        BeanUtils.copyProperties(exchange, exchangeTables);
        // 表范围[se_exchange_0001,se_exchange_0200]
        //String tableIndex = DbTableUtil.getTableIndex(exchange.getUserPin(), Constants.EXCHANGE_TABLE_COUNT);

        String tableIndex = DbTableUtil.hash(exchange.getId(), Constants.EXCHANGE_TABLE_COUNT);
        log.info("exchange order tableIndex={}", tableIndex);

        exchangeTables.setTableIndex(tableIndex);
        return exchangeTables;
    }

    private String getCacheKey(Long categoryId) {
        return String.format(cacheKey, categoryId.toString());
    }

    private static class CategoryCache {
        private static Cache<String, String> cacheCallable = CacheBuilder
                .newBuilder()
                .expireAfterWrite(2, TimeUnit.HOURS)
                .maximumSize(10000)
                .recordStats()
                .build();

        public static String get(String key) {
            try {
                return cacheCallable.getIfPresent(key);
            } catch (Exception e) {
                log.warn(" get key error ", e);
                return null;
            }
        }

        public static void put(String key, String value) {
            cacheCallable.put(key, value);
        }
    }

    private void updateStock(Exchange exchange, Integer quantity, String errorMsg, Boolean needUpdatePreStock) {
        //todo 考虑是否需要加分布式锁，避免并发高时，数据库乐观锁更新失败
        try {
            /** 如果是活动兑换，活动商品表中已兑换数量+quantity */
            if (activityWareMapper.updateActivityWareQty(getActivityWareQuery(exchange, quantity)) != 1) {
                log.error(errorMsg + "updateActivityWareQty fail! exchange:" + JSONObject.toJSONString(exchange));
                throw new RuntimeException(errorMsg + "updateWareQutity fail! exchange:" + JSONObject.toJSONString(exchange));
            }
            /** 更新活动表该活动已兑换商品数量 */
            if (activityMapper.updateActivityExchangeQty(exchange.getBusinessType(), exchange.getActivityId(), quantity) != 1) {
                log.error(errorMsg + "updateActivityExchangeQty fail! exchange:" + JSONObject.toJSONString(exchange));
                throw new RuntimeException(errorMsg + "updateActivityExchangeQty fail! exchange:" + JSONObject.toJSONString(exchange));
            }
            /** 更改商品库存 */
            if (!managerRouter.updateQty(buildWareQuery(exchange.getBusinessType(), exchange.getWareId(),
                    quantity, exchange.getType(), exchange.getExchangeWareType(), needUpdatePreStock))) {
                log.error(errorMsg + "updateWareStock fail! exchange={},curBusinessType={}", JSONObject.toJSONString(exchange), exchange.getBusinessType());
                throw new RuntimeException(errorMsg + "updateWareQutity fail! exchange" + JSONObject.toJSONString(exchange));
            }
        } catch (Exception ex) {
            //todo 青绿计划对库存准确性不敏感，故暂不因扣库存原因抛异常，抛出的话，可能阻塞消息消费。
        }
    }

    private SepScoreSend buildSepScoreSend(JdGreenOrder jdGreenOrder) {
        SepScoreSend sepScoreSend = new SepScoreSend();
        sepScoreSend.setId(sequenceUtil.get(SequenceKeyEnum.SEP_SCORE_SEND.getKey()));
        sepScoreSend.setUserPin(jdGreenOrder.getUserPin());
        sepScoreSend.setStatus(1);
        sepScoreSend.setExchangeScore(jdGreenOrder.getScore());
        sepScoreSend.setBusinessType(jdGreenOrder.getBusinessType());
        sepScoreSend.setYn(1);
        Date date = new Date();
        sepScoreSend.setCreated(date);
        sepScoreSend.setModified(date);
        String createdBy = "SystemA";
        try {
            if (StringUtils.isNotEmpty(jdGreenOrder.getExchange().getId().toString())) {
                createdBy = jdGreenOrder.getExchange().getId().toString();
            }
        } catch (Exception ex) {
            log.error("约定的报文不完整！");
        }
        sepScoreSend.setCreatedBy(createdBy);
        sepScoreSend.setModifiedBy("system");
        return sepScoreSend;
    }

    private ActivityWareQuery getActivityWareQuery(Exchange exchange, Integer quantity) {
        ActivityWareQuery query = new ActivityWareQuery();
        query.setBusinessType(exchange.getBusinessType());
        query.setActivityId(exchange.getActivityId());
        query.setExchangeWareType(exchange.getExchangeWareType());
        query.setWareBusinessId(exchange.getWareBusinessId());
        query.setQuantity(quantity);
        return query;
    }

    private <Q extends WareBaseQuery> Q buildWareQuery(Integer businessType, Long wareId, Integer quantity, Integer type, Integer exchangeWareType, Boolean needUpdatePreStock) {
        Q query = (Q) managerRouter.newQueryInstance(exchangeWareType);
        query.setBusinessType(businessType);
        query.setId(wareId);
        query.setExchangeType(type);
        query.setQuantity(quantity);
        query.setNeedUpdatePreStock(needUpdatePreStock);
        return query;
    }


    @Override
    public void submitUpdateExchangeForSync(Exchange exchange, ExchangeQuery exchangeQuery) {
        ExchangeWareCoupon exchangeWareCoupon = getExchangeWareCoupon(exchange);
        exchangeManager.submitUpdateExchange(exchange, exchangeQuery, null, exchangeWareCoupon, null);

    }

    /**
     * 插入兑换单超时处理任务
     * @param exchange 兑换单信息
     */
    @Override
    public void insertExchangeTimeoutTask(Exchange exchange) {
        List<Task> tasks = new ArrayList<>();
        // 插入兑换单超时处理任务
        Task task = taskService.buildInsertTask(exchange.getBusinessType(), UuidConstants.format(CLEAR_VOP_MSG_FORMAT,UuidConstants.EXCHANGE_TIMEOUT,exchange.getUuid()), exchange.getId(), TaskTypeEnum.EXCHANGE_TIMEOUT.getType(), RfTypeEnum.EXCHANGE.getCode(),null);
        tasks.add(task);
        taskService.batchInsert(tasks);
        taskDispatcherService.dispatchTask(task);
    }

    /**
     * 根据交易ID获取交易信息并填充支付信息。
     * @param exchangeId 交易ID
     * @return 交易信息对象
     */
    @Override
    public Exchange getExchangeByPriId(Long exchangeId) {
        Exchange exchange = exchangeMapper.getExchangeByPriId(exchangeId);
        fillPayInfo(exchange);
        return exchange;
    }

    /**
     * 根据外部业务订单号查询兑换详情
     * 用新ES查询兑换单-新ES等于同fin-points-mall链接的ES
     *
     * @param businessOrderId 兑换单ID
     */
    @Override
    public Exchange getByBusinessOrderFromNewEs(String businessOrderId) {
        log.info("ExchangeServiceImpl#getByBusinessOrderFromNewEs,req=businessOrderId:{}", businessOrderId);
        if (StringUtils.isBlank(businessOrderId)) {
            return null;
        }
        Exchange exchangeByBusinessOrderIdFromNewEs = exchangeMapper.getExchangeByBusinessOrderIdFromNewEs(businessOrderId);
        log.info("getByBusinessOrderFromNewEs={}", JSON.toJSONString(exchangeByBusinessOrderIdFromNewEs));
        return exchangeByBusinessOrderIdFromNewEs;
    }
}
