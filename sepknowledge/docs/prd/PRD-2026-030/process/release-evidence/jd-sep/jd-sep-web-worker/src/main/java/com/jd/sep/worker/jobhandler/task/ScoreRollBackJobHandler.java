package com.jd.sep.worker.jobhandler.task;

import com.jd.sep.worker.task.ScoreRollBackWorker;
import com.xxl.job.core.biz.model.ReturnT;
import com.xxl.job.core.handler.IJobHandler;
import com.xxl.job.core.handler.annotation.JobHandler;
import com.xxl.job.core.log.XxlJobLogger;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

@JobHandler(value="scoreRollBackJobHandler")
@Component
public class ScoreRollBackJobHandler extends IJobHandler {

    @Autowired
    ScoreRollBackWorker scoreRollBackWorker;


    private static Logger logger = LoggerFactory.getLogger(ScoreRollBackJobHandler.class);

    @Override
    public ReturnT<String> execute(String param) throws Exception {
        logger.info("xxljob:scoreRollBackJobHandler start");
        XxlJobLogger.log("XXL-JOB, ScoreRollBackWorker.");
        scoreRollBackWorker.doWorker();
        logger.info("xxljob:scoreRollBackJobHandler end");
        return SUCCESS;
    }
}
