package com.jd.sep.worker.task;

import com.jd.sep.domain.enums.TaskTypeEnum;
import org.springframework.stereotype.Service;

@Service
public class ExchangeUserScopeScoreRollBackWorker extends AbstractTaskWorker {


    @Override
    public void doWorker() {
        try {
            super.doWorker();
        } catch (Throwable e) {
            log.error("ExchangeUserScopeScoreRollBackWorker doWorker error.", e);
        }
    }

    /**
     * @see com.jd.sep.service.task.processor.handler.ExchangeUserScopeScoreRollbackHandler
     * @return TaskTypeEnum
     */
    @Override
    protected TaskTypeEnum getTaskType() {
        return TaskTypeEnum.EXCHANGE_USER_SCOPE_SCORE_ROLLBACK;
    }

    @Override
    protected String getClazzName() {
        return ExchangeUserScopeScoreRollBackWorker.class.getName();
    }
}
