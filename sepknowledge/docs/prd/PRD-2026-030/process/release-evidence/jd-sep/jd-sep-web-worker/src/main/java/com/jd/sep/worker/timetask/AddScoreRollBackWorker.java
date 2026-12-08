package com.jd.sep.worker.timetask;

import com.jd.sep.domain.config.SepConfig;
import com.jd.sep.domain.constant.Constants;
import com.jd.sep.domain.constant.UmpConstants;
import com.jd.sep.domain.enums.ProduceStatusEnum;
import com.jd.sep.domain.po.Business;
import com.jd.sep.domain.po.Exchange;
import com.jd.sep.domain.po.ExchangeListQuery;
import com.jd.sep.service.activity.ActivityWareService;
import com.jd.sep.service.exchange.ExchangeService;
import com.jd.sep.service.ware.WareService;
import com.jd.sep.worker.timetask.base.AbstractAutoWork;
import org.joda.time.DateTime;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.util.CollectionUtils;

import java.util.List;

/**
 * Created by wangxiaodi1 on 2018/6/18.
 */
@Service
public class AddScoreRollBackWorker extends AbstractAutoWork {

    @Autowired
    ExchangeService exchangeService;

    @Autowired
    ActivityWareService activityWareService;

    @Autowired
    WareService wareService;

    @Autowired(required = false)
    SepConfig sepConfig;


    public void doWorker() {
        super.doAutoWorker();
    }

    /**
     * 增加积分回滚任务
     *
     * @param business
     */
    @Override
    protected void doBusiness(Business business) {
        //1 按条件查询兑换商品（特定时间之前[ducc配置]  积分扣减状态为待扣减的&&兑换状态为兑换中，
        //2 插入兑换积分回滚任务，将兑换记录改为积分扣减状态为待会滚，兑换状态为兑换失败
        ExchangeListQuery query = new ExchangeListQuery();
        Long id = 0L;

        query.setBusinessType(1);
        query.setPageSize(Constants.MAX_RETURN_PAGE_SIZE);
        query.setOrderBy(1); //按ID升序排
        query.setId(id);
        //设置延时时间
        Integer delayMinutes = sepConfig.getAddScoreRollBackWorkerTimeDelayMinutes();
        DateTime dateTime = new DateTime();
        query.setExchangeTo(dateTime.minusMinutes(delayMinutes).toDate());
        //修改完状态会变，始终查第一页就可以
        List<Exchange> list = exchangeService.queryExchangesForScoreRollBack(query);
        do {
            if (!CollectionUtils.isEmpty(list)) {
                for (Exchange exchange : list) {
                    exchangeService.scoreToWaitRollBack(exchange, ProduceStatusEnum.PRODUCE_FAILED);
                    id = exchange.getId();
                }
                query.setId(id);
                list = exchangeService.queryExchangesForScoreRollBack(query);
            }
        }
        while (list.size() == query.getPageSize());
    }

    @Override
    protected String getClazzName() {
        return getClass().getName();
    }

    @Override
    protected String getUmpKey() {
        return UmpConstants.JD_SEP_WORKER_STOCK_RETURN;
    }
}
