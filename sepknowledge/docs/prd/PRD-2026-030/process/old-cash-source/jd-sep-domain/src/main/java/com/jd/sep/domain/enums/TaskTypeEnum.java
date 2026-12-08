package com.jd.sep.domain.enums;

import com.jd.sep.generic.i18n.ISepI18nTranslator;

import java.util.Objects;

/**
 * Describe:任务类型  shaojq  2017年12月27日20:22:49
 * 注意！！！！
 * 构造任务时注意查看任务的扫描规则
 * 任务扫描规则注意查看com.jd.sep.worker.task.AbstractTaskWorker中的注释
 * 每个任务扫描task表的时候并不会对所有业务类型都扫描，过滤规则查看相应子类的filter方法
 */
public enum TaskTypeEnum {
    /**
     * 青龙物流信息订阅
     */
    LOGISTICS_INSERT(1, "青龙物流信息订阅", "logisticsInsertTaskHandler", "logisticsInsertTask" , 4 , 0 ),
    /**
     * 优惠券发券任务
     */
    SEND_COUPON(2, "优惠券发券任务", "sendCouponHandler", "sendCouponTask" , 4 , 0 ),
    /**
     * 库存回滚任务
     */
    STOCK_ROLLBACK(3, "库存回滚任务", "stockRollBackHandler", "stockRollBackTask" , 4 , 0 ),
    /**
     * 下单任务（VOP）
     */
    SUBMIT_VOP_ORDER(4, "下单任务（VOP）", "submitVopOrderHandler", "submitVopOrderTask" , 4 , 0 ),
    /**
     * 处理兑换结果任务
     */
    DEAL_EXCHANGE_RESULT(5, "处理兑换结果任务", "dealExchangeResultHandler", "dealExchangeResultTask" , 4 , 0 ),
    /**
     * 发送兑换结果MQ任务
     */
    SEND_EXCHANGE_RESULT_MQ(6, "发送兑换结果MQ任务", "sendExchangeResultMqHandler", "sendExchangeResultMqTask" , 4 , 0 ),
    /**
     * 清理VOP消息任务
     */
    REMOVE_VOP_MESSAGE(7, "清理VOP消息任务", "removeVopMessageHandler", "removeVopMessageTask" , 4 , 0 ),
    /**
     * 商品下架任务
     */
    OFF_SHELF_WARE(8, "商品下架任务", "wareOffShelfHandler", "wareOffShelfTask" , 4 , 0 ),
    /**
     * 发送邮件任务
     */
    SEND_MAIL(9, "发送邮件任务", "sendMailHandler", "sendMailTask" , 4 , 0 ),
    /**
     * 积分回滚任务
     */
    SCORE_ROLLBACK(10, "积分回滚任务", "scoreRollBackHandler", "scoreRollBackTask" , 4 , 0 ),
    /**
     * 兑换限制缓存回滚
     */
    LIMIT_CACHE_ROLLBACK(11, "兑换限制缓存回滚", "limitCacheRollBackHandler", "limitCacheRollBackTask" , 4 , 0 ),
    /**
     * 京东物流下单任务
     */
    SUBMIT_ECLP_ORDER(12, "京东物流下单任务", "submitEclpOrderHandler", "submitEclpOrderTask" , 4 , 0 ),
    /**
     * 记录用户行为任务
     */
    RECORE_USER_BEHAVIOR(13, "记录用户行为任务", "recordUserBehaviorHandler", "recordUserBehaviorTask" , 3 , 0 ),
    /**
     * 权益中心下单任务
     */
    SUBMIT_RIGHTS_ORDER(14, "权益中心下单任务", "submitRightsOrderHandler", "submitRightsOrderTask" , 4 , 0 ),
    /**
     * 清理权益中心消息任务
     */
    REMOVE_RIGHTS_MESSAGE(15, "清理权益中心消息任务", "removeRightsMessageHandler", "removeRightsMessageTask" , 4 , 0 ),

    /**
     * 退款任务
     */
    REFUND_AMOUNT(16, "退款任务", "refundAmountHandler", "refundAmountTask" , 4 , 0 ),
    /**
     * 撤销支付订单任务
     */
    REVOKE_ORDER_PAY(17, "撤销支付订单任务", "revokeOrderPayHandler", "revokeOrderPayTask" , 4 , 0 ),
    /**
     * 权益虚拟品卡下单任务
     */
    SUBMIT_RIGHTS_VIRTUAL_ORDER(18, "权益虚拟品卡下单任务", "submitRightsVirtualOrderHandler", "submitRightsVirtualOrderTask" , 4 , 0 ),
    /**
     * 中国移动订单同步任务
     */
    CHINA_MOBILE_ORDER(19, "中国移动订单同步任务", "chinaMobileOrderHandler", "chinaMobileOrderTask" , 4 , 0 ),
    /**
     * 活动商品同步缓存任务
     * （因saas版并无18号数据，故将冲突两个18个任务中的saas版18号改为51号）
     */
    ACTIVITY_WARE_SYNC_CACHE(51, "活动商品同步缓存任务", "activityWareSyncCacheHandler", "activitySyncCacheTask" , 4 , 0 ),
    /**
     * 测试任务类型3
     */
    TEST_TASK_TYPE_3(999, "测试任务类型3", "testTaskHandler3", "testTaskName3" , 4 , 0 ),

    /**
     * 探针作业
     */
    TEST_TASK_SPY_TASK(1000, "探针作业", "spyTaskHandler", "spyTaskHandler" , 4 , 0 ),

    /**
     * 凭证码发放任务(调VSC)
     */
    VSC_SEND_TASK(20,"发放凭证码任务","vscSendHandler","vscSendTask",4,0),

    PREPAY_CARD_SEND_TASK(21,"发放预付卡任务","prepayCardSendHandler","prepayCardSendTask",4,0),
    /**
     * 京豆发豆任务
     */
    SEND_JING_BEAN(22, "京豆发豆任务", "sendJingBeanHandler", "sendJingBeanTask" , 4 , 0 ),
    /**
     * 活动下发子店任务
     */
    ACTIVITY_ISSUED_CHILDREN(23, "活动下发子店任务任务", "activityIssuedChildrenTaskHandler", "activityIssuedChildrenTask" , 4 , 0 ),

    /**
     * 用户兑换资格回滚
     */
    EXCHANGE_USER_SCOPE_ROLLBACK(24, "用户兑换资格回滚", "exchangeUserScopeRollbackHandler", "exchangeUserScopeRollbackTask" , 4 , 0 ),

    /**
     * 用户兑换资格积分回滚
     */
    EXCHANGE_USER_SCOPE_SCORE_ROLLBACK(25, "用户兑换资格积分回滚", "exchangeUserScopeScoreRollbackHandler", "exchangeUserScopeScoreRollbackTask" , 4 , 0 ),

    /**
     * 超市卡红包
     */
    SEND_HONGBAO(26, "发超市卡红包任务", "sendHongBaoHandler", "sendHongBaoTask" , 4 , 0 ),
    /**
     * 寄快递
     */
    SEND_EXPRESS_RIGHT(27, "发放寄快递权益任务", "sendExpressRightHandler", "sendExpressRightTask" , 4 , 0 ),
    /**
     * 发放读书权益
     */
    SEND_READ_BOOK_RIGHT(28, "发放读书权益任务", "sendReadBookRightHandler", "sendReadBookRightTask" , 4 , 0 ),
    /**
     * 发放问诊权益
     */
    SEND_ASK_DOCTOR_RIGHT(29, "发放问诊权益任务", "sendAskDoctorRightHandler", "sendAskDoctorRightTask" , 4 , 0 ),
    /**
     * 发放爱康体检权益
     */
    SEND_HEALTH_CHECK_RIGHT(30, "发放爱康体检权益任务", "sendHealthCheckRightHandler", "sendHealthCheckRightTask" , 4 , 0 ),
    /**
     * 取消兑换单
     */
    CANCEL_EXCHANGE(31, "取消兑换单", "cancelExchangeTaskHandler", "cancelExchangeTask" , 4 , 0 ),

    /**
     * 提交兑换超时处理
     */
    EXCHANGE_TIMEOUT(32,"兑换单超时处理","exchangeTimeoutTaskHandler","exchangeTimeoutTask",4,0),

    /**
     * 定时插入库存
     */
    INVENTORY_WORKER(33,"定时插入库存","activityWareInventoryJobHandler","inventoryJobTask",4,0),
    /**
     * 文件上传处理任务
     */
    FILE_UPLOAD(34,"文件上传处理任务","fileUploadTaskHandler","fileUploadTask",4,0)
    ;

    private int type;
    private String desc;
    //具体任务的BeanId
    private String handlerBeanId;
    private String taskName;
    private Integer failCount ;
    //任务创建时间与当前时间距离(分钟)，有些任务超时指定时间才能执行；xn包本地化之后该参数未使用
    private Integer initDelayMinutes;

    /**
     * Instantiates a new Task type enum.
     *
     * @param type             the type
     * @param desc             the desc
     * @param handlerBeanId    the handlerBeanId
     * @param taskName         the task name
     * @param failCount        the fail count
     * @param initDelayMinutes the init delay minutes
     */
    TaskTypeEnum(int type, String desc, String handlerBeanId, String taskName, Integer failCount, Integer initDelayMinutes) {
        this.desc = desc;
        this.handlerBeanId = handlerBeanId;
        this.type = type;
        this.taskName = taskName;
        this.failCount = failCount;
        this.initDelayMinutes = initDelayMinutes;
    }

    private ISepI18nTranslator translator;

    private void setTranslator(ISepI18nTranslator translator){
        this.translator = translator;
    }

    /**
     * Gets desc.
     *
     * @return the desc
     */
    public String getDesc() {
        if (Objects.isNull(translator)){
            return desc;
        }
        String result = translator.translate(this.getClass(), this.name().concat(".").concat("desc"));
        return null == result ? desc :result;
    }

    /**
     * Gets fail count.
     *
     * @return the fail count
     */
    public Integer getFailCount() {
        return failCount;
    }

    /**
     * Gets handler bean id.
     *
     * @return the handler bean id
     */
    public String getHandlerBeanId() {
        return handlerBeanId;
    }

    /**
     * Gets init delay minutes.
     *
     * @return the init delay minutes
     */
    public Integer getInitDelayMinutes() {
        return initDelayMinutes;
    }

    /**
     * Gets task name.
     *
     * @return the task name
     */
    public String getTaskName() {
        return taskName;
    }

    /**
     * Gets type.
     *
     * @return the type
     */
    public int getType() {
        return type;
    }

    /**
     * Value of task type enum.
     *
     * @param type the type
     * @return the task type enum
     */
    public static TaskTypeEnum valueOf(int type) {
        for (TaskTypeEnum enm : TaskTypeEnum.values()) {
            if (enm.getType() == type) {
                return enm;
            }
        }
        return null;
    }
}
