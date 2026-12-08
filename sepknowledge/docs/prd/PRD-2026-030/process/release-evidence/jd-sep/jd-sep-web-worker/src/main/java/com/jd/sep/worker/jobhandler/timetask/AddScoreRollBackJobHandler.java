package com.jd.sep.worker.jobhandler.timetask;

import com.jd.sep.worker.timetask.AddScoreRollBackWorker;
import com.xxl.job.core.biz.model.ReturnT;
import com.xxl.job.core.handler.IJobHandler;
import com.xxl.job.core.handler.annotation.JobHandler;
import com.xxl.job.core.log.XxlJobLogger;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

/**
 * 增加积分回滚任务
 * 秒  分钟  小时  日期   月份  星期  年（年份可留空，通常省略）
 * cron = 37 1/27 * * * ?
 */
@Component
@JobHandler(value="addScoreRollBackJobHandler")
public class AddScoreRollBackJobHandler extends IJobHandler {
    @Autowired
    AddScoreRollBackWorker addScoreRollBackWorker;

    private static Logger logger = LoggerFactory.getLogger(StockReturnJobHandler.class);

    @Override
    public ReturnT<String> execute(String param) throws Exception {
        XxlJobLogger.log("XXL-JOB, AddScoreRollBackWorker.");

        logger.info("xxljob:stockReturnJobHandler start");
        addScoreRollBackWorker.doWorker();
        logger.info("xxljob:stockReturnJobHandler end");

        return SUCCESS;
    }
}
