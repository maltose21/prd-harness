package com.jd.sep.service.task.processor.handler;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import com.google.common.base.Preconditions;
import com.jd.sep.common.enums.UserScoreFlowApiOperateTypeEnum;
import com.jd.sep.common.enums.UserScoreFlowApiRfTypeEnum;
import com.jd.sep.domain.config.SepConfig;
import com.jd.sep.domain.enums.*;
import com.jd.sep.domain.i18n.ChineseConstants;
import com.jd.sep.domain.po.Business;
import com.jd.sep.domain.po.BusinessGroup;
import com.jd.sep.domain.po.Exchange;
import com.jd.sep.domain.po.ExchangeQuery;
import com.jd.sep.domain.po.ScoreChannelQuery;
import com.jd.sep.domain.po.Task;
import com.jd.sep.domain.po.TaskProcessResult;
import com.jd.sep.domain.po.score.UserScoreOperateParam;
import com.jd.sep.paas.core.exchange.service.ExchangeRecordService;
import com.jd.sep.paas.extension.exchange.model.ExchangeQueryScoreAccountResponse;
import com.jd.sep.paas.extension.exchange.model.ExchangeRecordParam;
import com.jd.sep.score.api.SepShopScoreChangeService;
import com.jd.sep.score.api.enums.ScoreChangeTypeEnum;
import com.jd.sep.score.api.param.ScoreChangeParam;
import com.jd.sep.score.api.result.ScoreChangeResult;
import com.jd.sep.score.market.api.UserScoreProviderService;
import com.jd.sep.score.market.api.param.userscoreflow.UserScoreFlowAddParamDto;
import com.jd.sep.service.business.BusinessService;
import com.jd.sep.service.businessGroup.BusinessGroupService;
import com.jd.sep.service.exchange.ExchangeService;
import com.jd.sep.service.provider.base.SupplierHolder;
import com.jd.sep.service.scoreChannel.ScoreChannelService;
import com.jd.xn.api.result.ApiResult;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.Objects;
import java.util.UUID;

/**
 * Created by wangxiaodi1 on 2019/11/18.
 */
@Service("scoreRollBackHandler")
public class ScoreRollBackHandler extends AbstractTaskHandler {
    private static final Logger log = LoggerFactory.getLogger(ScoreRollBackHandler.class);
    @Autowired
    ExchangeService exchangeService;

    @Autowired
    SupplierHolder supplierHolder;

    @Autowired
    BusinessService businessService;

    @Autowired
    private BusinessGroupService businessGroupService ;

    @Autowired
    private ScoreChannelService scoreChannelService;

    @Resource
    private UserScoreProviderService userScoreProviderService;

    @Resource
    private SepShopScoreChangeService sepShopScoreChangeService;

    @Resource
    private SepConfig sepConfig;

    @Resource
    private ExchangeRecordService exchangeRecordService;

    @Override
    protected TaskProcessResult doBusiness(Task task) {
        log.info("scoreRollBackHandler start......{}",JSONObject.toJSONString(task));
        TaskProcessResult taskProcessResult = new TaskProcessResult(TaskProcessResultEnum.FAIL);
        try{
            Exchange exchange = exchangeService.getExchangeById(Integer.parseInt(task.getGroup()),task.getRfId());
            Preconditions.checkArgument(Objects.nonNull(exchange), "scoreRollBackHandler.doProcess exchange is null! exchangeId:" + task.getRfId());
            //如果积分已经回滚，回滚完成
            if(exchange.getScoreOptStatus().equals(ScoreOptStatusEnum.HAS_ROLL_BACK.getCode())){
                taskProcessResult.setProcessResultStatusEnum(TaskProcessResultEnum.SUCCESS);
                return taskProcessResult;
            }
            Preconditions.checkState(exchange.getScoreOptStatus()== ScoreOptStatusEnum.WAIT_ROLL_BACK.getCode(), "scoreRollBackHandler exchange status is not fail! exchangeId:" + task.getRfId());
            Business business = businessService.getBusinessByType(exchange.getBusinessType());

            ScoreChannelQuery scoreChannelQuery = scoreChannelService.getChannelQuery(business.getBusinessType(), business.getBusinessGroup());
            // 业务组
            BusinessGroup businessGroup =businessGroupService.getBusinessGroupByCode(business.getBusinessGroup()) ;

            //从兑换单里获取用户积分账号
            ExchangeRecordParam exchangeRecord = new ExchangeRecordParam();
            BeanUtils.copyProperties(exchange,exchangeRecord);
            String businessIdentity = businessService.getBusinessIdentity(null, exchange.getBusinessType());
            exchangeRecord.setBusinessIdentity(businessIdentity);
            ExchangeQueryScoreAccountResponse scoreAccountFromExchange = exchangeRecordService.getScoreAccountFromExchange(exchangeRecord);
            String scoreAccount = scoreAccountFromExchange.getResult();
            exchange.setScoreAccount(scoreAccount);

            UserScoreOperateParam userScoreOperateParam = new UserScoreOperateParam();
            userScoreOperateParam.setScoreScene(getScoreScene(task));
            exchange.setRemark(getRemark(exchange, task));
            boolean isSuccess = supplierHolder.rollBackScore(exchange, business, task,scoreChannelQuery,businessGroup, userScoreOperateParam);
            if(isSuccess){
                this.updateExchangeScoreToHasRollBack(exchange);
                taskProcessResult.setProcessResultStatusEnum(TaskProcessResultEnum.SUCCESS);
                if (sepConfig.currentRunningVersionSaaS()) {
                    //记录积分流水记录
                    addUserUserScoreFlow(exchange.getId(), exchange.getBusinessType(), exchange.getExchangeScore(), exchange.getUserPin(), exchange.getUserName(), exchange.getUserPhone());
                    addScoreChange(exchange.getId(), exchange.getBusinessType(), exchange.getExchangeScore(), exchange.getUserPin());
                }
            }
        }catch (Exception e){
            log.error("scoreRollBackHandler error:task:{},e:{}", JSONObject.toJSONString(task),e.getMessage()+","+e.getCause(),e);
        }
        return taskProcessResult;
    }

    /**
     * 构造文案
     * @param exchange
     * @param task
     * @return
     */
    private String getRemark(Exchange exchange, Task task) {
        RfTypeEnum rfTypeEnum = RfTypeEnum.valueOf(task.getRfType());
        // 兑换过期-回滚，使用固定文案
        if (rfTypeEnum == RfTypeEnum.EXCHANGE_EXPIRE) {
            return ChineseConstants.PARKING_EXCHANGE_EXPIRE;
        }
        return null;
    }

    private Integer getScoreScene(Task task) {
        RfTypeEnum rfTypeEnum = RfTypeEnum.valueOf(task.getRfType());
        ScoreSceneEnum scoreSceneEnum;
        if (rfTypeEnum == RfTypeEnum.EXCHANGE || rfTypeEnum == RfTypeEnum.EXCHANGE_EXPIRE) {
            scoreSceneEnum = ScoreSceneEnum.EXCHANGE;
        } else {
            scoreSceneEnum = ScoreSceneEnum.DEFAULT;
        }
        return scoreSceneEnum.getCode();
    }

    @Override
    protected TaskTypeEnum getTaskType() {
        return TaskTypeEnum.SCORE_ROLLBACK;
    }

    /**
     * 改兑换订单积分操作为回滚完成
     * @param exchange Exchange
     */
    private void updateExchangeScoreToHasRollBack(Exchange exchange) {
        ExchangeQuery query = new ExchangeQuery();
        query.setId(exchange.getId());
        query.setBusinessType(exchange.getBusinessType());
        query.setOldScoreOptStatus(ScoreOptStatusEnum.WAIT_ROLL_BACK.getCode());
        query.setScoreOptStatus(ScoreOptStatusEnum.HAS_ROLL_BACK.getCode());
        //如果状态为取消中，则需要改为已取消
        if (exchange.getStatus() == ProduceStatusEnum.CANNEL_PROCESSING.getCode()
                && PayTypeEnum.SCORE.getCode().equals(exchange.getPayType())){
            query.setOldStatus(ProduceStatusEnum.CANNEL_PROCESSING.getCode());
            query.setStatus(ProduceStatusEnum.HAS_CANNEL.getCode());
        }
        query.setFeatures(exchange.getFeatures());
        exchangeService.updateExchange(query);
    }

    /**
     * 记录用户积分流水信息
     * @param exchangeId
     * @param businessType
     * @param score
     * @param userPin
     * @param userName
     * @param userPhone
     */
    private void addUserUserScoreFlow(Long exchangeId, Integer businessType, Integer score, String userPin, String userName, String userPhone){
        UserScoreFlowAddParamDto addParamDto = new UserScoreFlowAddParamDto();
        addParamDto.setBusinessType(businessType);
        addParamDto.setOperateType(UserScoreFlowApiOperateTypeEnum.USER_SCORE_FLOW_OPERATE_ROLLBACK.getCode());
        addParamDto.setRfId(exchangeId);
        addParamDto.setRfType(UserScoreFlowApiRfTypeEnum.USER_SCORE_FLOW_RF_TYPE_ORDER_EXCHANGE.getCode());
        addParamDto.setScore(score);
        addParamDto.setUserPhone(userPhone);
        addParamDto.setUserPin(userPin);
        addParamDto.setUserName(userName);
        addParamDto.setRemark("积分回滚["+exchangeId+"]");

        try {
            com.jd.sep.common.result.ApiResult<Boolean> result = userScoreProviderService.addUserScoreFlow(addParamDto);
            if (!result.isSuccess()) {
                log.error("ScoreRollBackHandler#addUserUserScoreFlow-新增用户积分流水消费记录失败-param:{}，result:{}", JSON.toJSONString(addParamDto), JSON.toJSONString(result));
            }
        } catch (Exception ex){
            log.error("ScoreRollBackHandler#addUserUserScoreFlow-error-param:{}", JSON.toJSONString(addParamDto), ex);
        }

    }

    /**
     * 记录积分变更记录（积分体系【se_score_change】）
     * @param exchangeId
     * @param businessType
     * @param score
     * @param userPin
     */
    private void addScoreChange (Long exchangeId, Integer businessType, Integer score, String userPin) {
        ScoreChangeParam changeParam = new ScoreChangeParam();
        changeParam.setUuid(UUID.randomUUID().toString().replace("-", ""));
        changeParam.setBusinessType(businessType);
        changeParam.setUserPin(userPin);
        changeParam.setOperatePin(userPin);
        //积分消费回滚
        changeParam.setChangeType(ScoreChangeTypeEnum.CONSUME_ROLLBACK.getCode());
        changeParam.setChangeReason("商品兑换单回滚[" + exchangeId + "]");
        changeParam.setDeliverScore(score.longValue());

        com.jd.sep.score.api.param.protocol.Protocol protocol = new com.jd.sep.score.api.param.protocol.Protocol();
        protocol.setBusinessType(businessType);

        try {
            ApiResult<ScoreChangeResult> apiResult = sepShopScoreChangeService.saveScoreChange(protocol, changeParam);
            log.info("ScoreRollBackHandler#addScoreChange-新增积分变更记录-param:{}，result:{}", JSON.toJSONString(changeParam), JSON.toJSONString(apiResult));
            if (!apiResult.isSuccess()) {
                log.error("ScoreRollBackHandler#addScoreChange-新增积分变更记录失败-param:{}，result:{}", JSON.toJSONString(changeParam), JSON.toJSONString(apiResult));
            }
        } catch (Exception ex){
            log.error("ScoreRollBackHandler#addScoreChange-error-param:{}", JSON.toJSONString(changeParam), ex);
        }
    }

}
