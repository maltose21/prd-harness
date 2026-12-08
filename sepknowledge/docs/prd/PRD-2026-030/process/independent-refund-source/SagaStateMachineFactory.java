package com.jd.fin.pointmall.domain.exchange.saga;

import com.jd.fin.pointmall.domain.exchange.saga.cancel.action.*;
import com.jd.fin.pointmall.domain.exchange.saga.cancel.action.RollbackUserPointAction;
import com.jd.fin.pointmall.domain.exchange.saga.submit.action.*;
import com.jd.fin.pointmall.domain.exchange.saga.syncstock.action.UpdateLogStatusBatchAction;
import com.jd.fin.pointmall.domain.exchange.saga.syncstock.action.UpdateLogStatusToProcessingAction;
import com.jd.fin.pointmall.domain.exchange.saga.syncstock.action.UpdateStockDBAction;
import com.jd.fin.pointmall.domain.exchange.saga.syncstock.action.UpdateWareAndActivityStockCacheAction;
import com.jd.tx.common.saga.constants.FailStrategy;
import com.jd.tx.saga.builder.SagaBuilder;
import com.jd.tx.saga.machine.StateMachine;
import lombok.Getter;
import org.springframework.beans.factory.InitializingBean;
import org.springframework.context.annotation.DependsOn;
import org.springframework.stereotype.Component;

import javax.annotation.Resource;

/**
 * SAGA状态机工厂
 */
@Component
@DependsOn("businessActivityControl")
public class SagaStateMachineFactory implements InitializingBean {

    /**
     * 提交兑换实例
     */
    @Getter
    private StateMachine submitExchangeInstance;

    /**
     * 取消兑换实例
     */
    @Getter
    private StateMachine cancelExchangeInstance;

    /**
     * 库存同步实例
     */
    @Getter
    private StateMachine syncStockSagaInstance;

    // 库存同步Saga Action
    @Resource
    private UpdateStockDBAction updateStockDBAction;
    @Resource
    private UpdateWareAndActivityStockCacheAction updateStockCacheAction;
    @Resource
    private UpdateLogStatusToProcessingAction updateLogStatusToProcessingAction;
    @Resource
    private UpdateLogStatusBatchAction updateLogStatusBatchAction;

    // 提交兑换Action
    @Resource
    private CreateExchangeOrderAction createExchangeOrderAction;

    @Resource
    private DeductActivityWareStockCacheAction deductActivityWareStockCacheAction;

    @Resource
    private DeductUserLimitCountCacheAction deductUserLimitCountCacheAction;

    @Resource
    private DeductUserPointAction deductUserPointAction;

    @Resource
    private AddPromotionTokenUserAction addPromotionTokenUserAction;

    @Resource
    private SendRightsAction sendRightsAction;

    @Resource
    private DeletePromotionTokenUserAction deletePromotionTokenUserAction;

    @Resource
    private UpdateExchangeResultAction updateExchangeResultAction;

    // 取消兑换Action
    @Resource
    private CancelRightsAction cancelRightsAction;

    @Resource
    private DealCancelExchangeAction dealCancelExchangeAction;

    @Resource
    private RollbackUserPointAction rollbackUserPointAction;

    @Resource
    private RollbackUserLimitCountCacheAction rollbackUserLimitCountCacheAction;

    @Resource
    private RollbackStockCacheAction rollbackStockCacheAction;

    @Resource
    private CancelExchangeAction cancelExchangeAction;

    @Override
    public void afterPropertiesSet() {
        // 构建提交兑换状态机实例
        buildSubmitStateMachine();

        // 构建取消兑换状态机实例
        buildCancelStateMachine();

        // 构建同步库存状态机实例
        buildSyncStateMachine();
    }

    private void buildSubmitStateMachine() {
        this.submitExchangeInstance = new SagaBuilder().name(SagaTxEnum.SUBMIT_EXCHANGE.getName())
                // - 创建兑换单
                .start(createExchangeOrderAction)
                // - 扣减库存（缓存）
                .next(deductActivityWareStockCacheAction)
                // - 扣减用户限购次数（缓存）
                .next(deductUserLimitCountCacheAction)
                // - 扣减用户积分
                .next(deductUserPointAction)
                // - 添加用户促销token
                .next(addPromotionTokenUserAction)
                // - 发送权益
                .next(sendRightsAction)
                // - 删除用户促销token
                .next(deletePromotionTokenUserAction)
                // - 更新兑换结果
                .next(updateExchangeResultAction, FailStrategy.Retry)
                .strategy(FailStrategy.CompensateAsync)
                .retryStrategyCount(0)
                .failStrategyMaxCount(1)
                .build();
    }

    private void buildCancelStateMachine() {
        this.cancelExchangeInstance = new SagaBuilder().name(SagaTxEnum.CANCEL_EXCHANGE.getName())
                // - 更新兑换单为取消中
                .start(dealCancelExchangeAction)
                // - 取消权益
                .next(cancelRightsAction, FailStrategy.Retry)
                // - 回滚用户积分
                .next(rollbackUserPointAction, FailStrategy.Retry)
                // - 回滚用户限购次数（缓存）
                .next(rollbackUserLimitCountCacheAction, FailStrategy.Retry)
                // - 回滚库存（缓存）
                .next(rollbackStockCacheAction, FailStrategy.Retry)
                // - 更新兑换单为已取消
                .next(cancelExchangeAction, FailStrategy.Retry)
                .strategy(FailStrategy.CompensateAsync)
                .retryStrategyCount(0)
                .failStrategyMaxCount(1)
                .build();
    }

    private void buildSyncStateMachine() {
        this.syncStockSagaInstance = new SagaBuilder().name(SagaTxEnum.SYNC_STOCK.getName())
                // 新增的start步骤：将日志状态更新为处理中，失败策略为CompensateAsync
                .start(updateLogStatusToProcessingAction, FailStrategy.CompensateAsync)
                // 原先的start变成next：更新库存缓存
                .next(updateStockCacheAction)
                // 更新数据库库存
                .next(updateStockDBAction)
                // 批量更新日志状态为已处理
                .next(updateLogStatusBatchAction)
                .strategy(FailStrategy.Retry)
                .retryStrategyCount(0)
                .build();
    }
}
