package com.jd.sep.worker.jobhandler.task;

import com.jd.sep.worker.task.ExchangeUserScopeScoreRollBackWorker;
import com.xxl.job.core.biz.model.ReturnT;
import com.xxl.job.core.handler.IJobHandler;
import com.xxl.job.core.handler.annotation.JobHandler;
import com.xxl.job.core.log.XxlJobLogger;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

@JobHandler(value="exchangeUserScopeScoreRollBackJobHandler")
@Component
public class ExchangeUserScopeScoreRollBackJobHandler extends IJobHandler {

    @Autowired
    private ExchangeUserScopeScoreRollBackWorker exchangeUserScopeScoreRollBackWorker;


    private static Logger logger = LoggerFactory.getLogger(ExchangeUserScopeScoreRollBackJobHandler.class);

    @Override
    public ReturnT<String> execute(String param) throws Exception {
        logger.info("xxljob:ExchangeUserScopeScoreRollBackJobHandler start");
        XxlJobLogger.log("XXL-JOB, ExchangeUserScopeScoreRollBackJobHandler.");
        exchangeUserScopeScoreRollBackWorker.doWorker();
        logger.info("xxljob:ExchangeUserScopeScoreRollBackJobHandler end");
        return SUCCESS;
    }
}
