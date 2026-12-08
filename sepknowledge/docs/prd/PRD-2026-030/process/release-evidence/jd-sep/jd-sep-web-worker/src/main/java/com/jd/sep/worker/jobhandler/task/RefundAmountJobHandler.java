package com.jd.sep.worker.jobhandler.task;

import com.jd.sep.worker.task.RefundAmountWork;
import com.xxl.job.core.biz.model.ReturnT;
import com.xxl.job.core.handler.IJobHandler;
import com.xxl.job.core.handler.annotation.JobHandler;
import com.xxl.job.core.log.XxlJobLogger;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

/**
 * 退款
 *
 * Created by c.z on 2021/8/2.
 */
@Slf4j
@JobHandler(value="refundAmountJobHandler")
@Component
public class RefundAmountJobHandler extends IJobHandler {

    @Autowired
    private RefundAmountWork refundAmountWork;


    @Override
    public ReturnT<String> execute(String param) throws Exception {
        log.info("xxljob:refundAmountJobHandler start");
        XxlJobLogger.log("XXL-JOB, RefundAmountWork.");
        refundAmountWork.doWorker();
        log.info("xxljob:refundAmountJobHandler end");
        return SUCCESS;
    }
}
