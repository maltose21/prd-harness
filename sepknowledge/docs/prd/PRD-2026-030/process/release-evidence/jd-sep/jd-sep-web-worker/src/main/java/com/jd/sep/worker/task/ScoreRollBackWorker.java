package com.jd.sep.worker.task;

import com.jd.sep.domain.enums.SwitchStatusEnum;
import com.jd.sep.domain.enums.TaskTypeEnum;
import com.jd.sep.domain.po.Business;
import org.springframework.stereotype.Service;

/**
 * Created by wangxiaodi1 on 2019/4/18.
 */
@Service
public class ScoreRollBackWorker extends AbstractTaskWorker {


    @Override
    public void doWorker() {
        super.doWorker();
    }

    /**
     * @see com.jd.sep.service.task.processor.handler.ScoreRollBackHandler
     * @return TaskTypeEnum
     */
    @Override
    protected TaskTypeEnum getTaskType() {
        return TaskTypeEnum.SCORE_ROLLBACK;
    }

    @Override
    protected String getClazzName() {
        return ScoreRollBackWorker.class.getName();
    }

    /**
     * 过滤出在sep做积分扣减的业务类型（在fsep扣减的不需要扫描）
     * @return
     */
    @Override
    protected boolean filter(Business business){
        if (SwitchStatusEnum.isOpen(business.getScoreOptFlag())){
            return true;
        }else {
            return false;
        }
    }
}
