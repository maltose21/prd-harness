package com.jd.sep.worker.task;

import com.jd.sep.domain.enums.TaskTypeEnum;
import com.jd.sep.domain.po.Business;
import com.jd.sep.domain.po.BusinessPay;
import com.jd.sep.service.business.BusinessPayService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

/**
 * 退款任务
 *
 * Created by c.z on 2021/8/2.
 */
@Service
public class RefundAmountWork extends AbstractTaskWorker {

    @Override
    public void doWorker() {
        super.doWorker();
    }

    /**
     * @see com.jd.sep.service.task.processor.handler.RefundAmountHandler
     * @return com.jd.sep.domain.enums.TaskTypeEnum#REFUND_AMOUNT
     */
    @Override
    protected TaskTypeEnum getTaskType() {
        return TaskTypeEnum.REFUND_AMOUNT;
    }

    @Override
    protected String getClazzName() {
        return RefundAmountWork.class.getName();
    }

}
