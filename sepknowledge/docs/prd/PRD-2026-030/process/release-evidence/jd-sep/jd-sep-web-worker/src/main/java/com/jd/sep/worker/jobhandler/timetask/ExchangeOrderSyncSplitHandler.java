package com.jd.sep.worker.jobhandler.timetask;

import com.alibaba.fastjson.JSON;
import com.jd.sep.dao.ExchangeMapper;
import com.jd.sep.dao.ExchangeSplitMapper;
import com.jd.sep.domain.po.Exchange;
import com.jd.sep.domain.po.ExchangeListQuery;
import com.jd.sep.domain.po.ExchangeQuery;
import com.jd.sep.es.service.ExchangeEsService;
import com.jd.sep.util.DateUtil;
import com.jd.sep.util.DbTableUtil;
import com.xxl.job.core.biz.model.ReturnT;
import com.xxl.job.core.handler.IJobHandler;
import com.xxl.job.core.handler.annotation.JobHandler;
import com.xxl.job.core.log.XxlJobLogger;
import lombok.extern.slf4j.Slf4j;
import org.apache.commons.collections.CollectionUtils;
import org.apache.commons.lang3.StringUtils;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import javax.annotation.Resource;
import java.util.Date;
import java.util.List;

/**
 * 兑换单同步到分表
 *
 * @author yangyanping
 * @date 2022-06-30
 */
@Slf4j
@Component
@JobHandler(value="exchangeOrderSyncSplitHandler")
public class ExchangeOrderSyncSplitHandler extends IJobHandler {

    private static final int PAGE_SIZE = 10;

    @Resource(name = "exchangeMapper")
    private ExchangeMapper exchangeMapper;

    @Resource
    private ExchangeSplitMapper exchangeSplitMapper;

    @Autowired
    private ExchangeEsService exchangeEsService;

    @Override
    public ReturnT<String> execute(String param) throws Exception {
        XxlJobLogger.log("XXL-JOB, exchangeOrderSyncSplitHandler.");
        log.info("xxljob:exchangeOrderSyncSplitHandler start");
        this.syncSplit(param);
        log.info("xxljob:exchangeOrderSyncSplitHandler end");

        return SUCCESS;
    }

    private void syncSplit(String param) {
        ExchangeListQuery exchangeQuery = new ExchangeListQuery();
        exchangeQuery.setOrderBy(2);
        exchangeQuery.setPageSize(PAGE_SIZE);
        if (StringUtils.isNotBlank(param)) {
            Date startDate = DateUtil.getStrToDate("yyyy-MM-dd", param);
            exchangeQuery.setExchangeFrom(startDate);
            exchangeQuery.setCreatedFrom(startDate);
        }

        for (int pageIndex = 1; ; pageIndex++) {

            exchangeQuery.setPageNum(pageIndex);

            List<Exchange> list = exchangeMapper.getExchangeListByQuery(exchangeQuery);
            log.info("xxljob:exchangeOrderSyncSplitHandler pageIndex: {}, list.size: {}", pageIndex, list.size());

            for (Exchange exchange : list) {

                String tableIndex = DbTableUtil.hash(exchange.getId());
                exchange.setTableIndex(tableIndex);

                Exchange splitExchange = exchangeSplitMapper.getExchangeById(exchange.getId(), tableIndex);

                if (splitExchange == null) {
                    int rowCount = exchangeSplitMapper.insertExchangeTables(exchange);
                    if (rowCount != 1) {
                        log.info("insertExchangeTables id={}, rowCount={},tableIndex={}", exchange.getId(), rowCount, tableIndex);
                        throw new RuntimeException("syncSplit#insertExchangeTables error");
                    }
                    log.info("write db exchange={}", JSON.toJSONString(exchange));
                } else {
                    ExchangeQuery exchangeUpdate = new ExchangeQuery();
                    BeanUtils.copyProperties(exchange, exchangeUpdate);
                    exchangeUpdate.setId(exchange.getId());
                    exchangeUpdate.setTableIndex(tableIndex);
                    exchangeUpdate.setModified(exchange.getModified());

                    int rowCount = exchangeSplitMapper.updateExchange(exchangeUpdate);

                    if (rowCount != 1) {
                        log.info("updateExchange id={}, rowCount={},tableIndex={}", exchange.getId(), rowCount, tableIndex);
                        throw new RuntimeException("syncSplit#updateExchange error");
                    }
                    log.info("update db exchange={}", JSON.toJSONString(exchange));
                }

                // 写ES
                log.info("write es exchange={}", JSON.toJSONString(exchange));
                exchangeEsService.saveOrUpdate(exchange);
            }

            if (CollectionUtils.isEmpty(list) || list.size() < PAGE_SIZE) {
                log.info("list is empty or list.size< pagesize list.size: {}", list.size());
                break;
            }

            try {
                Thread.sleep(2);
            } catch (Exception ex) {
                log.error("ExchangeOrderSyncSplitHandler.sleep", ex);
            }
//
//            if (pageIndex >= 1) {
//                log.info("syncSplit.break");
//                break;
//            }
        }
    }
}
