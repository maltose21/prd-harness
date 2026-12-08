package com.jd.sep.paas.core.exchange.service.impl;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import com.jd.common.util.SequenceUtil;
import com.jd.jsf.gd.error.ClientTimeoutException;
import com.jd.limitbuy.domain.request.limit.StrategyRequest;
import com.jd.limitbuy.domain.response.limit.StrategyResponse;
import com.jd.limitbuy.service.StrategyMetadataService;
import com.jd.sep.domain.config.SepConfig;
import com.jd.sep.domain.constant.Constants;
import com.jd.sep.domain.constant.UmpConstants;
import com.jd.sep.domain.dto.activityWare.ExchangeRestrictionDTO;
import com.jd.sep.domain.dto.area.HouseKeepingValidateAreaDTO;
import com.jd.sep.domain.dto.area.HouseKeepingValidateDTO;
import com.jd.sep.domain.dto.area.PlusRiskInfoResultModelDTO;
import com.jd.sep.domain.enums.*;
import com.jd.sep.domain.po.*;
import com.jd.sep.domain.po.currentorderfloor.UserActionsDto;
import com.jd.sep.domain.po.currentorderfloor.UserTaxDto;
import com.jd.sep.domain.po.currentorderfloor.UserTaxItemDto;
import com.jd.sep.domain.third.AddressDTO;
import com.jd.sep.domain.third.coupon.CouponCheckParam;
import com.jd.sep.domain.third.plus.UserPlusInfo;
import com.jd.sep.domain.third.realname.RealNameVerificationQuery;
import com.jd.sep.domain.util.DataTypeUtil;
import com.jd.sep.paas.core.common.enums.CoreServiceErrorEnum;
import com.jd.sep.paas.core.exchange.ability.*;
import com.jd.sep.paas.core.exchange.service.ExchangeWareStandardService;
import com.jd.sep.paas.core.infras.service.activity.ActivityCounterWareService;
import com.jd.sep.paas.core.infras.service.activity.ActivityService;
import com.jd.sep.paas.core.infras.service.activity.ActivityWareService;
import com.jd.sep.paas.core.infras.service.area.AreaValidateService;
import com.jd.sep.paas.core.infras.service.business.BusinessService;
import com.jd.sep.paas.core.infras.service.exchangUserScope.ExchangeUserScopeService;
import com.jd.sep.paas.core.infras.service.exchange.ExchangeService;
import com.jd.sep.paas.core.infras.service.realname.RealNameVerificationOutService;
import com.jd.sep.paas.core.infras.service.score.ScoreSendServiceInfras;
import com.jd.sep.paas.core.infras.service.third.CouponService;
import com.jd.sep.paas.core.infras.service.third.CarService;
import com.jd.sep.paas.core.infras.service.third.FrequentUsedAddressService;
import com.jd.sep.paas.core.infras.service.third.PinGroupCheckService;
import com.jd.sep.paas.core.infras.service.third.PlusGoVipService;
import com.jd.sep.paas.core.infras.service.ware.JDWareService;
import com.jd.sep.paas.core.infras.utils.ExchangeConvertUtil;
import com.jd.sep.paas.extension.exchange.model.*;
import com.jd.sep.util.cache.JdLifeCacheNoExceptionUtil;
import com.jd.ump.log4j.MDC;
import com.jd.ump.profiler.CallerInfo;
import com.jd.ump.profiler.proxy.Profiler;
import com.jd.xn.api.exception.ApiErrCodeException;
import lombok.extern.slf4j.Slf4j;
import org.apache.commons.collections.CollectionUtils;
import org.apache.commons.lang3.StringUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.*;
import java.util.stream.Collectors;

import static com.jd.sep.domain.enums.ActivityWareFlagBitEnum.REAL_NAME_VERIFICATION;
import static com.jd.sep.domain.enums.ActivityWareFlagBitEnum.isOff;
import static com.jd.sep.domain.enums.CacheEnum.SEP_EXCHANGE_HAS_CONSUMER_SCORE;
import static com.jd.sep.paas.core.common.enums.CoreServiceErrorEnum.ERROR_CODE_INVOKE_SERVICE_EXCEPTION;

@Service
@Slf4j
public class ExchangeWareStandardServiceImpl implements ExchangeWareStandardService {

    @Resource
    private ExchangeReSubmitCheckAbility reSubmitCheckAbility;

    @Resource
    private ExchangeHistoryOrderCheckAbility historyOrderCheckAbility;

    @Resource
    private ExchangeWareParamCheckAbility wareParamCheckAbility;

    @Resource
    private ExchangeBlackUserCheckAbility blackUserCheckAbility;

    @Resource
    private ExchangeParamFillAbility paramFillAbility;

    @Resource
    private ExchangeCheckMixPayAbility checkMixPayAbility;

    @Resource
    private ExchangeCreateOrderAbility createOrderAbility;

    @Resource
    private ExchangePostProcessAbility postProcessAbility;

    @Resource
    private ExchangeRollbackAbility rollbackAbility;

    @Resource
    private ExchangeWrapResponseAbility wrapResponseAbility;

    @Resource
    private ExchangeAddAndCheckExchangeLimitAbility addAndCheckExchangeLimitAbility;

    @Resource
    private ExchangeCheckExchangeLimitAbility checkExchangeLimitAbility;

    @Resource
    private ExchangeSubmitFailExchangeAbility submitFailExchangeAbility;

    @Resource
    private ExchangeSubmitExchangeAbility submitExchangeAbility;

    @Resource
    private BusinessService businessService;

    @Resource
    private ExchangeQueryAndCheckActivityAbility queryAndCheckActivityAbility;

    @Resource
    private ExchangeQueryAndCheckActivityWareAbility queryAndCheckActivityWareAbility;

    @Resource
    private ExchangeQueryAndCheckWareAbility queryAndCheckWareAbility;

    @Resource
    private ExchangeBuildAbility exchangeBuildAbility;

    @Resource
    private ExchangeInsertExchangeOrderAbility exchangeInsertExchangeOrderAbility;

    @Resource
    private ExchangeSubmitExchangeWithProduceTaskAbility submitExchangeWithProduceTaskAbility;

    @Resource
    private ExchangeProduceWareAbility produceWareAbility;

    @Resource
    private ExchangeIsProduceWareAbility isProduceWareAbility;

    @Resource
    private ExchangeConsumeUserScoreAbility consumeUserScoreAbility;

    @Resource
    private ExchangeCheckUserScoreBalanceAbility checkUserScoreBalanceAbility;

    @Resource
    private ExchangeDeductStockAbility deductStockCacheAbility;

    @Autowired
    private ExchangeQueryAndCheckCounterStockAbility queryCounterStockAbility;

    @Autowired
    private ExchangeCheckStockAbility checkStockAbility;

    @Autowired
    private SequenceUtil sequenceUtil;

    @Autowired
    private ScoreSendServiceInfras scoreSendService;

    @Autowired
    private ActivityWareService activityWareService;

    @Autowired
    private ActivityCounterWareService activityCounterWareService;

    @Autowired
    private ExchangeFillExtParamAbility fillExtParamAbility;

    @Autowired
    private ExchangeCheckMemberAbility checkMemberAbility;


    @Autowired
    private ExchangeUserScopeService exchangeUserScopeService;

    @Autowired
    private RealNameVerificationOutService realNameVerificationOutService;

    @Autowired
    private ActivityService activityService;

    @Autowired
    private SepConfig sepConfig;

    @Resource
    private JDWareService wareService;

    @Resource
    private JdLifeCacheNoExceptionUtil jdLifeCacheNoExceptionUtil;

    @Resource
    private PlusGoVipService plusGoVipService;

    @Resource
    private ExchangeService exchangeService;

    @Resource
    private AreaValidateService areaValidateService;

    @Autowired
    private FrequentUsedAddressService frequentUsedAddressService;

    @Resource
    private CouponService couponService;

    @Resource
    private CarService carService;

    @Autowired
    private PinGroupCheckService pinGroupCheckService;

    /**
     * 流程id
     */
    private static Integer FLOWID = 225;
    /**
     * 代表主站
     */
    private static Integer BUID = 301;
    /**
     * 客户端
     */
    private static Integer CLIENT = 999;
    /**
     * 代表限购
     */
    private static String SALE_FLAG = "1";

    @Resource
    private StrategyMetadataService strategyMetadataService;

    @Override
    public ExchangeWareResponse doExchangeStandard(ExchangeWareProtocolParam param) throws Exception {
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard 入参:param:[{}]", JSON.toJSONString(param));
        // 1、扩展点：检查重复提交
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkResubmit");
        checkResubmit(param);

        // 获取和检查租户信息
        ExchangeWareContext context = param.getExchangeWareContext();
        context.setBusiness(queryAndCheckBusiness(param));

        // 订单黑名单省份检查
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkBlackProvince");
        checkBlackProvince(param);

        //区域限购校验
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkAreaLimit");
        checkAreaLimit(param);

        // 2、扩展点：检查基本参数，标准版有在此处查询活动信息
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkParam");
        checkParam(param);

        // 只有快递方式有地址，才进行地址校验 依赖活动信息需放在2的后面
        if (Objects.equals(param.getExchangeWareParam().getDeliveryMode(), DeliveryModeEnum.EXPRESS_DELIVERY.getCode())){
            // plus家政验资
            log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkProvince");
            areaValidate(param);
        }

        // 3、扩展点（只有全渠道用）：检查历史兑换单
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkHistoryOrder");
        ExchangeWareResponse exchangeHistoryResponse = checkHistoryOrder(param);
        if (exchangeHistoryResponse != null) {
            return exchangeHistoryResponse;
        }

        // 4、扩展点（只有商羚用）：黑名单用户校验
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkBlackUser");
        checkBlackUser(param);

        // 5、扩展点：获取并检查活动 活动商品的一些属性校验
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard queryAndCheckActivity");
        queryAndCheckActivity(param);

        // 6、扩展点：获取并检查活动商品
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard queryAndCheckActivityWare");
        queryAndCheckActivityWare(param);

        // 7、扩展点：获取并检查商品
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard queryAndCheckWare");
        queryAndCheckWare(param);

        // 特殊商品校验-如引凤商品
        checkSpecialWare(param);

        // 活动商品人群包或黑白名单限制校验
        checkActivityWareExchangeRestriction(param);

        //检查车牌号
        checkCarNo(param);

        // 检查是否是PLUS会员
        checkUserPlus(param);

        //校验优惠券，商品类型==2 且优惠券子类型是其他营销场景才校验
        checkCoupon(param);

        // 检查是否全球购商品，目前不支持全球购商品兑换
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkOverseaPurchase");
        checkOverseaPurchaseAndGetFaxFromCache(param);

        // 查询是否门店兑换
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard isCounterExchange");
        boolean isCounterChange = isCounterExchange(param);
        context.setIsCounterExchange(isCounterChange);

        if (isCounterChange) {
            // 8、扩展点：查询门店库存
            log.info("ExchangeWareStandardServiceImpl.doExchangeStandard queryAndCheckCounterWare");
            queryAndCheckCounterWare(param);
        }

        // 构建库存扣减参数（待提取为扩展点）
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard buildStockDeductParam");
        ExchangeStockDeductParam stockDeductParam = buildStockDeductParam(param);
        context.setStockDeductParam(stockDeductParam);

        // 9、扩展点：检查兑换限制(目前就青绿用)
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkExchangeLimit");
        checkExchangeLimit(param);

        // 补充积分扣减参数
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard fillScoreOptParam");
        fillScoreOptParam(param);

        // 10、扩展点：校验库存
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkStock");
        checkStock(param);

        // 11、利用上面查询和检查的结果来填充参数
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard paramFill");
        paramFill(param);

        // 校验会员信息，依赖上面的一些的param的fill 比如exchangeScore
        // 12、扩展点：校验会员等级和生日
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkMember");
        checkMember(param);

        // 13、扩展点：构建兑换单对象
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard buildExchangeOrder");
        ExchangeDetailParam exchangeDetailParam = buildExchangeOrder(param);
        context.getStockDeductParam().setExchange(exchangeDetailParam);

        // 14、扩展点：校验用户积分是否足够
        // 需要用到兑换单，因此要在兑换单构建之后执行
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkUserScoreBalance");
        checkUserScoreBalance(param);

        // 15、扩展点：是否生产商品(同步兑换商品)（默认为false，目前仅有青绿和plus积分兑换商品返回true）
        context.setProduceWare(isProduceWare(param));

        // 16、混合支付校验
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard checkMixPay");
        checkMixPay(param);

        // 17、扩展点：填充扩展字段(目前只有青绿，全渠道下面的有在用)
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard fillExtParam");
        fillExtParam(param);

        // 实名校验
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard realNameVerification");
        realNameVerification(param);

        // 18、扩展点：插入兑换单
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard insertExchangeOrder");
        insertExchangeOrder(param);
        context.setHasSaveExchange(true);

        try {
            // 19、扩展点：添加并校验兑换限制次数
            log.info("ExchangeWareStandardServiceImpl.doExchangeStandard addAndCheckExchangeLimit");
            addAndCheckExchangeLimit(param);
            context.setHasUserExchanged(true);

            // 20、扩展点：库存扣减缓存
            log.info("ExchangeWareStandardServiceImpl.doExchangeStandard deductStockCache");
            DeductStockCacheResponse deductStockCacheResponse = deductStockCache(param);
            context.getStockDeductParam().setOptStock(deductStockCacheResponse.getOptStock());
            context.setHasConsumeStock(true);

            // 21、扩展点：消费积分
            log.info("ExchangeWareStandardServiceImpl.doExchangeStandard consumeUserScore");
            consumeUserScore(param);
            context.setHasConsumeScore(true);

            // 在这一步之后才扣减积分
            fillHasConsumerScore(context);

            if (context.isProduceWare()) {
                // 22、扩展点：同步生产商品
                log.info("ExchangeWareStandardServiceImpl.doExchangeStandard produceWare");
                ExchangeWareResponse exchangeWareResponse = produceWare(param);
                // 爱康体检是外部直接调用soa接口，所以返回exchangeWareResponse为空，这里需要判断下
                if (Objects.nonNull(exchangeWareResponse)) {
                    context.getStockDeductParam().getExchange().setBusinessOrderId(exchangeWareResponse.getBusinessOrderId());
                }
                // 23、扩展点：提交兑换
                log.info("ExchangeWareStandardServiceImpl.doExchangeStandard submitExchange");
                submitExchange(param);
            } else {
                // 24、扩展点：提交兑换和生产商品任务
                log.info("ExchangeWareStandardServiceImpl.doExchangeStandard submitExchangeWithProduceTask");
                submitExchangeWithProduceTask(param);
            }

        } catch (Exception e) {
            if (isNotExchangeTimeOut(e)) {
                // 25、扩展点：异常回滚（积分 & 库存）
                log.info("ExchangeWareStandardServiceImpl.doExchangeStandard rollback");
                rollback(param, e);
                // 26、扩展点：更新兑换为失败
                log.info("ExchangeWareStandardServiceImpl.doExchangeStandard submitFailExchange");
                submitFailExchange(param);
            } else {
                // 兑换超时处理
                log.info("ExchangeWareStandardServiceImpl.doExchangeStandard exchangeTimeOutProcess");
                exchangeTimeOutProcess(param, e);
            }
            throw e;
        }

        try {
            // 27、扩展点：创建支付单
            log.info("ExchangeWareStandardServiceImpl.doExchangeStandard createPayOrder");
            createPayOrder(param);

            // 87、扩展点：订单后逻辑
            log.info("ExchangeWareStandardServiceImpl.doExchangeStandard postProcess");
            postProcess(param);
        } catch (Exception e) {
            // 如果是超时异常插入超时回滚任务
            if (e instanceof ClientTimeoutException || e.getCause() instanceof ClientTimeoutException){
                // 兑换超时处理
                log.error("ExchangeWareStandardServiceImpl.doExchangeStandard exchangeTimeOutProcess");
                exchangeTimeOutProcess(param, e);
                throw new ApiErrCodeException(ERROR_CODE_INVOKE_SERVICE_EXCEPTION.getCode(),ERROR_CODE_INVOKE_SERVICE_EXCEPTION.getMsg());
            }else {
                if (!context.isProduceWare()) {
                    // 25、只有商品还没有领取兑换是，才需要异常回滚（积分 & 库存）
                    log.error("ExchangeWareStandardServiceImpl.doExchangeStandard rollback");
                    rollback(param, e);
                }
                // 26、扩展点：更新兑换为失败
                log.error("ExchangeWareStandardServiceImpl.doExchangeStandard submitFailExchange");
                submitFailExchange(param);
                throw e;
            }
        }

        // 29、扩展点：结果包装
        ExchangeWareResponse exchangeWareResponse = wrapResponse(param);
        log.info("ExchangeWareStandardServiceImpl.doExchangeStandard 出参:exchangeWareResponse:[{}]", JSON.toJSONString(exchangeWareResponse));
        return exchangeWareResponse;
    }

    private void checkCoupon(ExchangeWareProtocolParam param) {
        // 获取业务组信息
        Business business = (Business) param.getExchangeWareContext().getBusiness();
        // 只有在ducc配置的业务组中才走优惠券校验，否则直接返回
        if (!sepConfig.isCheckCouponBusinessGroup(business.getBusinessGroup())) {
            log.info("【优惠券验资】功能降级，降级业务组：{}",business.getBusinessGroup());
            return;
        }
        
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.coupon.check", UmpConstants.JD_SEP_SOA, false, true);
        try {
            couponService.validateCoupon(buildCouponCheckParam(param));
        } catch (ApiErrCodeException e) {
            log.error("【优惠券验资】: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("【优惠券验资未知异常】: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }
    /**  商品类型==优惠券，且子类型为其他营销券**/
    private static CouponCheckParam buildCouponCheckParam(ExchangeWareProtocolParam param) {
        CouponCheckParam couponCheckParam = new CouponCheckParam();
        Object ware = param.getExchangeWareContext().getWare();
        if (Objects.nonNull(ware) && ware instanceof WareCoupon) {
            WareCoupon wareCoupon = (WareCoupon) ware;
            couponCheckParam.setActivityId(String.valueOf(wareCoupon.getId()));
            couponCheckParam.setActivityKey(wareCoupon.getActivityKey());
            couponCheckParam.setActivityStartTime(wareCoupon.getActivityStartTime());
            couponCheckParam.setActivityEndTime(wareCoupon.getActivityEndTime());
            couponCheckParam.setCouponCategory(wareCoupon.getCouponCategory());
        }
        couponCheckParam.setExchangeWareType(param.getExchangeWareParam().getExchangeWareType());
        couponCheckParam.setUserPin(param.getExchangeWareParam().getUserPin());
        couponCheckParam.setWareBusinessId(param.getExchangeWareParam().getWareBusinessId());
        couponCheckParam.setBusinessType(param.getBusinessType());
        return couponCheckParam;
    }

    private void checkCarNo(ExchangeWareProtocolParam param) {
        List<String> warIdList = sepConfig.getCheckCarNoWarIdList();
        if (org.apache.commons.collections4.CollectionUtils.isEmpty(warIdList)) {
            return;
        }
        if (!warIdList.contains(param.getExchangeWareParam().getWareBusinessId())) {
            return;
        }
        boolean existCarNo = carService.queryExistCarNo(param.getExchangeWareParam().getUserPin());
        if (!existCarNo){
            throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CHECK_CARD_NO.getCode(), SepApiResponseEnum.ERROR_CHECK_CARD_NO.getMsg());
        }
    }

    /**
     * 检查活动商品人群包或黑白名单兑换限制。
     *
     * @param param 兑换参数对象。
     */
    private void checkActivityWareExchangeRestriction(ExchangeWareProtocolParam param) {
        ActivityWare activityWare = (ActivityWare) param.getExchangeWareContext().getActivityWareInCurrBusinessType();
        // 是否开启兑换限制
        if (isOff(activityWare.getCtlFlag(), ActivityWareFlagBitEnum.EXCHANGE_RESTRICTION) || !sepConfig.isCheckPinGroupSwitch()) {
            return;
        }
        // 获取配置信息
        ExchangeRestrictionDTO exchangeRestrictionDTO = ActivityWareExtInfoEnum.checkAndGetExchangeRestrictionDTO(activityWare.getExtInfo());
        if (Objects.isNull(exchangeRestrictionDTO)) {
            log.error("配置信息缺失，activityWare={}", JSON.toJSONString(activityWare));
            throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_PROCESS_ERROR.getCode(), SepApiResponseEnum.ERROR_CODE_PROCESS_ERROR.getMsg());
        }
        ExchangeRestrictionTypeEnum restrictionTypeEnum = ExchangeRestrictionTypeEnum.findByCode(exchangeRestrictionDTO.getExchangeRestrictionType());
        // 人群包限制
        if (restrictionTypeEnum == ExchangeRestrictionTypeEnum.CROWD_PACKAGE) {
            List<String> crowdPackageIds = Arrays.stream(exchangeRestrictionDTO.getCrowdPackageIds().split(",")).collect(Collectors.toList());
            String errorMsg = StringUtils.join(new String[]{exchangeRestrictionDTO.getNonExchangeTitle(), exchangeRestrictionDTO.getNonExchangeDesc()}, Constants.ERROR_MSG_SPILT_FLAG);
            Boolean isExist = pinGroupCheckService.checkPinGroup(param.getExchangeWareParam().getUserPin(), crowdPackageIds);
            if (Objects.isNull(isExist)) {
                log.error("调用人群包校验接口失败，pin={},crowdPackageIds={}", param.getExchangeWareParam().getUserPin(), crowdPackageIds);
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_EXCHANGE_RESTRICTION_CHECK_FAIL.getCode(), errorMsg);
            }
            ExchangeCrowdPolicyTypeEnum crowdPolicyTypeEnum = ExchangeCrowdPolicyTypeEnum.findByCode(exchangeRestrictionDTO.getCrowdPolicyType());
            // 仅人群包可兑换
            if (crowdPolicyTypeEnum == ExchangeCrowdPolicyTypeEnum.ENABLE && !isExist) {
                log.error("仅人群包可兑换，pin={},crowdPackageIds={}", param.getExchangeWareParam().getUserPin(), crowdPackageIds);
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_EXCHANGE_RESTRICTION_CHECK_FAIL.getCode(), errorMsg);
            }
            // 人群包用户不可兑换
            if (crowdPolicyTypeEnum == ExchangeCrowdPolicyTypeEnum.DISABLE && isExist) {
                log.error("人群包用户不可兑换，pin={},crowdPackageIds={}", param.getExchangeWareParam().getUserPin(), crowdPackageIds);
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_EXCHANGE_RESTRICTION_CHECK_FAIL.getCode(), errorMsg);
            }
        }
    }

    /**
     * 填充是否有消费者评分的缓存信息。
     * @param context ExchangeWareContext 对象，包含了交易详情参数。
     */
    private void fillHasConsumerScore(ExchangeWareContext context) {
        ExchangeDetailParam exchange = context.getStockDeductParam().getExchange();

        if (Objects.nonNull(exchange)) {
            // 是否扣减设置该key为1 如果
            jdLifeCacheNoExceptionUtil.setEx(SEP_EXCHANGE_HAS_CONSUMER_SCORE.format(exchange.getUuid()),SEP_EXCHANGE_HAS_CONSUMER_SCORE.getExp(),"1");
        }
    }

    /**
     * PLUS会员检查
     * @param param
     */
    private void checkUserPlus(ExchangeWareProtocolParam param) {
        Business business = (Business) param.getExchangeWareContext().getBusiness();
        // plus业务组和店铺会员业务组，需要查询是否为plus,店铺会员用于运费传参时判断
        if (!sepConfig.isPlusBusinessGroup(business.getBusinessGroup()) && !sepConfig.isHuiYuanBusinessGroup(business.getBusinessGroup())) {
            return;
        }
        String userPin = param.getExchangeWareParam().getUserPin();
        UserPlusInfo userPlusInfo = plusGoVipService.queryUserPlusInfo(userPin);
        boolean isPlus = UserPlusInfo.isPlus(userPlusInfo);
        // 存入上下文
        param.getExchangeWareContext().setPlusUser(isPlus);
        if (sepConfig.isPlusBusinessGroup(business.getBusinessGroup()) && !isPlus) {
            log.error("检查用户是否PLUS会员：user is not plus, userPin: {}, userPlusInfo: {}", userPin, JSON.toJSONString(userPlusInfo));
            throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_USER_PLUS_CHECK_FAIL.getCode(),
                    SepApiResponseEnum.ERROR_CODE_USER_PLUS_CHECK_FAIL.getMsg());
        }
    }

    /**
     * 检查是否支持海外购，从缓存获取费用
     */
    private void checkOverseaPurchaseAndGetFaxFromCache(ExchangeWareProtocolParam param) {
        ExchangeWareContext exchangeWareContext = param.getExchangeWareContext();
        Business business = (Business) exchangeWareContext.getBusiness();
        ActivityWare activityWare = (ActivityWare) exchangeWareContext.getActivityWareInCurrBusinessType();
        Activity activity = (Activity) exchangeWareContext.getActivity();
        ExchangeWareParam exchangeWareParam = param.getExchangeWareParam();

        if (ExchangeWareTypeEnum.isSku(activityWare.getExchangeWareType()) && OrderTypeEnum.isSupportErpOrder(activity.getActivityOrderType())) {
            // 查询是否是海外购商品
            String isOverseaPurchaseStr = wareService.queryOverseaPurchase(Long.parseLong(activityWare.getWareBusinessId()));
            boolean isOverseaPurchase = wareService.isOverseaPurchase(isOverseaPurchaseStr);
            exchangeWareContext.setOverseaPurchase(isOverseaPurchase);

            // 不是全球购商品，直接返回
            if (!isOverseaPurchase) {
                return;
            }


            // 判断是否支持全球购
            if (!sepConfig.isSupportOverseaPurchaseExchange()) {
                Profiler.businessAlarm(UmpConstants.JD_SEP_SOA_OVERSEA_PURCHASE_NOT_SUPPORT_ALARM, System.currentTimeMillis(),
                        String.format("不支持海外购报警。businessType:%s, pin:%s, wareBusinessId:%s", business.getBusinessType(), exchangeWareParam.getUserPin(), activityWare.getWareBusinessId()));
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_SUBMIT_NOT_SUPPORT_OVERSEA_PURCHASE.getCode(),SepApiResponseEnum.ERROR_CODE_SUBMIT_NOT_SUPPORT_OVERSEA_PURCHASE.getMsg());
            }

            String key = CacheEnum.SEP_BALANCE_HOME_USER_ACTIONS
                    .format(exchangeWareParam.getActivityWareId(), exchangeWareParam.getUserPin(), exchangeWareParam.getAddrCode().toString());
            // 直接从缓存获取已展示给用户的税费，不必再查询。也不必再对税费的准确性进行校验，因为已经添加到支付总金额上，如果税费空，通下会重新查询税费，起到校验作用，所以税费也不需要再单独传税费给通下。
            String dtoString =  jdLifeCacheNoExceptionUtil.get(key);
            log.info("CheckErpOrder OverseaPurchase tax, cache key: {}, value: {}, skuId: {}", key, dtoString, exchangeWareParam.getWareBusinessId());
            UserActionsDto userActionsDto = JSON.parseObject(dtoString, UserActionsDto.class);

            BigDecimal taxAmountCache = null;
            List<UserTaxItemDto> taxItemList = null;
            if (Objects.nonNull(userActionsDto) && Objects.nonNull(userActionsDto.getUserTaxDto())) {
                taxAmountCache = userActionsDto.getUserTaxDto().getTotalTaxFee();
                taxItemList = userActionsDto.getUserTaxDto().getTaxItemList();
            }

            if (Objects.isNull(taxAmountCache) || Objects.isNull(taxItemList)) {
                log.error("checkErpOrderParam 税费校验失败，tax is null, exchangeWareParam: {}, userActionsDto: {}", JSON.toJSONString(exchangeWareParam), JSON.toJSONString(userActionsDto));
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_FARE_PRICE_CHECK_FAIL.getCode(),
                        SepApiResponseEnum.ERROR_CODE_FARE_PRICE_CHECK_FAIL.getMsg());
            }

            // 活动商品支付金额
            BigDecimal payAmount = new BigDecimal(activityWare.getPayAmount()).divide(new BigDecimal(100), 2, RoundingMode.HALF_UP);
            // 包税税费
            BigDecimal includeTotalTax = userActionsDto.getUserTaxDto().getIncludeTaxFee();
            // 运费
            BigDecimal freightFee = exchangeWareParam.getFarePrice();
            // 优惠券金额
            BigDecimal couponAmount = Optional.ofNullable(exchangeWareParam.getCouponAmount()).orElse(BigDecimal.ZERO);
            // 运费大于0，并且包税也大于0
            if (includeTotalTax.compareTo(BigDecimal.ZERO)> 0 && freightFee.compareTo(BigDecimal.ZERO) > 0) {
                BigDecimal payAmountNoCoupon = payAmount.subtract(couponAmount);
                if (includeTotalTax.compareTo(payAmountNoCoupon) >= 0) {
                    log.error("不包邮时，（商品的支付金额 - 运费) < 包税税费，会出现用户没有支付运费的税费的情况。通下会卡单，所以提前拦截。includeTotalTax:{}, facePrice:{}, taxBeforeAmountNoFreight:{}, exchangeWare:{}",
                            includeTotalTax, freightFee, payAmountNoCoupon, JSON.toJSONString(exchangeWareParam));
                    throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_ERP_ORDER_PAY_AMOUNT_LESS_INCLUDE_TAX.getCode(),
                            SepApiResponseEnum.ERROR_CODE_ERP_ORDER_PAY_AMOUNT_LESS_INCLUDE_TAX.getMsg());
                }
            }

            exchangeWareParam.setTaxAmount(taxAmountCache);
            exchangeWareContext.setUserTaxParam(buildUserTaxParam(userActionsDto.getUserTaxDto()));
        }
    }

    private UserTaxParam buildUserTaxParam(UserTaxDto userTaxDto) {
        List<UserTaxItemParam> userTaxItemParams = new ArrayList<>();
        if (CollectionUtils.isNotEmpty(userTaxDto.getTaxItemList())) {
            for (UserTaxItemDto taxItemDto : userTaxDto.getTaxItemList()) {
                UserTaxItemParam userTaxItemParam = new UserTaxItemParam();
                userTaxItemParam.setTaxType(taxItemDto.getTaxType());
                userTaxItemParam.setTaxAmount(taxItemDto.getTaxAmount());
                userTaxItemParams.add(userTaxItemParam);
            }
        }

        UserTaxParam userTaxParam = new UserTaxParam();
        userTaxParam.setTotalTax(userTaxDto.getTotalTaxFee());
        userTaxParam.setIncludeTotalTax(userTaxDto.getIncludeTaxFee());
        userTaxParam.setTaxItemList(userTaxItemParams);
        return userTaxParam;
    }

    /**
     * 实名校验
     * @param param
     */
    private void realNameVerification(ExchangeWareProtocolParam param) {
        ActivityWare activityWare = (ActivityWare) param.getExchangeWareContext().getActivityWare();
        Business business = (Business) param.getExchangeWareContext().getBusiness();
        // 只有茅台 且 开启了实名校验才会校验实名
        if (!sepConfig.isSupportErpOrderAndNotPopCrmBusinessGroup(business.getBusinessGroup()) || isOff(activityWare.getCtlFlag(), REAL_NAME_VERIFICATION)) {
            return;
        }
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.realNameVerification", UmpConstants.JD_SEP_SOA, false, true);
        try {
            RealNameVerificationQuery realNameVerificationQuery = new RealNameVerificationQuery(param.getBusinessType(), param.getExchangeWareParam().getUserPin(), param.getExchangeWareParam().getUserIp());
            Boolean result = realNameVerificationOutService.verify(realNameVerificationQuery);
            if (!result) {
                log.error("realNameVerification. verify realNameVerificationQuery: {}, result: {}", JSON.toJSONString(realNameVerificationQuery), false);
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_REAL_NAME_VERIFICATION_ERROR.getCode(),SepApiResponseEnum.ERROR_REAL_NAME_VERIFICATION_ERROR.getMsg());
            }
        } catch (ApiErrCodeException e) {
            log.error("queryAndCheckCounterWare failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("queryAndCheckCounterWare failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 填充是否扣减积分参数
     * @param param
     */
    private void fillScoreOptParam(ExchangeWareProtocolParam param) {
        Business business = (Business) param.getExchangeWareContext().getBusiness();
        ExchangeStockDeductParam stockDeductParam = param.getExchangeWareContext().getStockDeductParam();
        ExchangeUserScope exchangeUserScope = (ExchangeUserScope) param.getExchangeWareContext().getExchangeUserScope();

        // 是否需要扣减积分
        boolean isOptScore = SwitchStatusEnum.isOpen(business.getScoreOptFlag());
        stockDeductParam.setOptScore(isOptScore);

        // 营销活动需要根据用户资格来判断是否扣减积分
        if (stockDeductParam.isMarketActivity()) {
            stockDeductParam.setOptScore(SwitchStatusEnum.isOpen(exchangeUserScope.getNeedOptScore()));
        }
    }

    private void checkMember(ExchangeWareProtocolParam param) {
        //校验会员等级
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.checkMember", UmpConstants.JD_SEP_SOA, false, true);
        try {
            checkMemberAbility.checkMember(param);
        } catch (ApiErrCodeException e) {
            log.error("checkMember failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("checkMember failed ExchangeWareProtocolParam: {}, exception:", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 订单兑换超时处理
     * @param param
     * @param e
     */
    private void exchangeTimeOutProcess(ExchangeWareProtocolParam param, Exception e) {
        CallerInfo infoUmp = Profiler.registerInfo(UmpConstants.JD_SEP_SOA_EXCHANGE_TIMEOUT_ALARM, UmpConstants.JD_SEP_SOA, false, true);

        try {
            ExchangeDetailParam exchangeDetailParam = param.getExchangeWareContext().getStockDeductParam().getExchange();
            Exchange exchange = ExchangeConvertUtil.convertTo(exchangeDetailParam);
            try {
                log.error("{}不退积分 sepApiResponseEnum:{}}", exchange.getId(), e);
                //记录操作拖欠用户积分表，用于处理颁发商品接口超时
                SepScoreSend sepScoreSend = insertScoreSend(exchange);
                log.error("sepScoreSend:{}", JSON.toJSONString(sepScoreSend));
            } catch (Exception ex) {
                // insertScoreSend表使用sequenceUtil生成主键id有大量重复问题，由于该表只做记录因此可忽略，避免阻塞插入超时重试任务
                log.error("{}记录操作拖欠用户积分表出现异常不影响后续插入超时任务:{}}", exchange.getId(), e);
            }

            Integer scoreOptStatus = ScoreOptStatusEnum.HAS_REDUCED.getCode();
            exchangeDetailParam.setScoreOptStatus(scoreOptStatus);

            // 超时的时候也更新积分为已经扣减方便后面回滚积分
            ExchangeQuery exchangeQuery = new ExchangeQuery();
            exchangeQuery.setId(exchangeDetailParam.getId());
            exchangeQuery.setScoreOptStatus(exchangeDetailParam.getScoreOptStatus());
            exchangeService.updateExchange(exchangeQuery);
            // 插入兑换单超时处理任务
            exchangeService.insertExchangeTimeoutTask(exchange);
        } catch (Exception ex) {
            Profiler.functionError(infoUmp);
            throw new RuntimeException(ex);
        } finally {
            MDC.remove(Constants.INVOKE_NO);
            Profiler.registerInfoEnd(infoUmp);
        }
    }

    /**
     * 记录“拖欠用户积分表”，后续人工处理
     * @param exchange
     */
    private SepScoreSend insertScoreSend(Exchange exchange){
        SepScoreSend sepScoreSend = new SepScoreSend();
        sepScoreSend.setId(sequenceUtil.get(SequenceKeyEnum.SEP_SCORE_SEND.getKey()));
        sepScoreSend.setUserPin(exchange.getUserPin());
        sepScoreSend.setStatus(1);
        sepScoreSend.setExchangeScore(exchange.getExchangeScore());
        sepScoreSend.setBusinessType(exchange.getBusinessType());
        sepScoreSend.setYn(1);
        Date date = new Date();
        sepScoreSend.setCreated(date);
        sepScoreSend.setModified(date);
        String createdBy = "SystemA";
        try {
            if (com.jd.common.util.StringUtils.isNotEmpty(exchange.getId().toString())) {
                createdBy = exchange.getId().toString();
            }
        } catch (Exception ex) {
            log.error("约定的报文不完整！");
        }
        sepScoreSend.setCreatedBy(createdBy);
        sepScoreSend.setModifiedBy("system");
        scoreSendService.addScoreSend(sepScoreSend);
        return sepScoreSend;
    }

    /**
     * 校验兑换限制
     * @param param
     */
    private void checkExchangeLimit(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.checkExchangeLimit", UmpConstants.JD_SEP_SOA, false, true);
        try {
            checkExchangeLimitAbility.checkExchangeLimit(param);
        } catch (ApiErrCodeException e) {
            log.error("checkExchangeLimit failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("checkExchangeLimit failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 校验库存
     * @param param
     */
    private void checkStock(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.checkStock", UmpConstants.JD_SEP_SOA, false, true);
        try {
            checkStockAbility.checkStock(param);
        } catch (ApiErrCodeException e) {
            log.error("checkStock failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("checkStock failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 查询并校验门店活动商品
     * @param param
     */
    private void queryAndCheckCounterWare(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.queryAndCheckCounterStock", UmpConstants.JD_SEP_SOA, false, true);
        try {
            queryCounterStockAbility.queryAndCheckCounterWare(param);
        } catch (ApiErrCodeException e) {
            log.error("queryAndCheckCounterWare failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("queryAndCheckCounterWare failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 提交兑换失败
     * @param param
     */
    private void submitFailExchange(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.submitFailExchange", UmpConstants.JD_SEP_SOA, false, true);
        try {
            submitFailExchangeAbility.submitFailExchange(param);
        } catch (ApiErrCodeException e) {
            log.error("submitFailExchange failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("submitFailExchange failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 判断是否是兑换超时
     * @param e
     * @return
     */
    private boolean isNotExchangeTimeOut(Exception e) {
        if (e instanceof ApiErrCodeException){
            ApiErrCodeException originException = (ApiErrCodeException) e;
            return !ERROR_CODE_INVOKE_SERVICE_EXCEPTION.getCode().equals(originException.getErrCode());
        }
        return true;
    }

    /**
     * 提交兑换
     * @param param
     */
    private void submitExchange(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.submitExchange", UmpConstants.JD_SEP_SOA, false, true);
        try {
            submitExchangeAbility.submitExchange(param);
        } catch (ApiErrCodeException e) {
            log.error("submitExchange failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("submitExchange failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 同步兑换商品
     * @param param
     */
    private ExchangeWareResponse produceWare(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.produceWare", UmpConstants.JD_SEP_SOA, false, true);
        try {
            return produceWareAbility.produceWare(param);
        } catch (ApiErrCodeException e) {
            log.error("produceWare failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("produceWare failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 是否生产商品(同步兑换)
     * @param param
     * @return
     */
    private boolean isProduceWare(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.isProduceWare", UmpConstants.JD_SEP_SOA, false, true);
        try {
            return isProduceWareAbility.isProduceWare(param);
        } catch (ApiErrCodeException e) {
            log.error("isProduceWare failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("isProduceWare failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 扣减用户积分
     * @param param
     */
    private void consumeUserScore(ExchangeWareProtocolParam param) throws InterruptedException {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.consumeUserScore", UmpConstants.JD_SEP_SOA, false, true);
        try {
            consumeUserScoreAbility.consumeUserScore(param);
        } catch (ApiErrCodeException e) {
            log.error("consumeUserScore failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("consumeUserScore failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 添加并校验兑换限制
     * @param param
     */
    private void addAndCheckExchangeLimit(ExchangeWareProtocolParam param) {
        log.info("ExchangeWareStandardServiceImpl.addAndCheckExchangeLimit 入参:param:[{}]", JSON.toJSONString(param));
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.addAndCheckExchangeLimit", UmpConstants.JD_SEP_SOA, false, true);
        try {
            log.info("ExchangeWareStandardServiceImpl.addAndCheckExchangeLimit addAndCheckExchangeLimit param:[{}]", JSON.toJSONString(param));
            addAndCheckExchangeLimitAbility.addAndCheckExchangeLimit(param);
            log.info("ExchangeWareStandardServiceImpl.addAndCheckExchangeLimit addAndCheckExchangeLimit success!");
        } catch (ApiErrCodeException e) {
            log.error("addAndCheckExchangeLimit failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("addAndCheckExchangeLimit failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 插入兑换单
     * @param param
     */
    private void insertExchangeOrder(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.insertExchangeOrder", UmpConstants.JD_SEP_SOA, false, true);
        try {
            exchangeInsertExchangeOrderAbility.insertExchangeOrder(param);
        } catch (ApiErrCodeException e) {
            log.error("insertExchangeOrder failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("insertExchangeOrder failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 构建兑换单对象
     * @param param
     * @return
     */
    private ExchangeDetailParam buildExchangeOrder(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.buildExchangeOrder", UmpConstants.JD_SEP_SOA, false, true);
        try {
            return exchangeBuildAbility.buildExchangeOrder(param);
        } catch (ApiErrCodeException e) {
            log.error("buildExchangeOrder failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("buildExchangeOrder failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 是否是门店兑换
     * @param param
     * @return
     */
    private boolean isCounterExchange(ExchangeWareProtocolParam param) {
        ExchangeWareParam exchangeWareParam = param.getExchangeWareParam();
        Activity activity = (Activity) param.getExchangeWareContext().getActivity();
        log.info("method:isCounterExchange 活动类型:{}, 邮寄方式:{} 1-快递 2-自提", activity.getActivityType(), exchangeWareParam.getDeliveryMode());

        // 如果是伊藤业务组则仅校验是否为自提
//        Integer businessGroup = businessService.getBusinessGroupByBusinessType(activity.getBusinessType());
//        if (DeliveryModeEnum.selfMontion(exchangeWareParam.getDeliveryMode()) && businessGroup.equals(2025)) {
//            return true;
//        }

        if(ActivityTypeEnum.isCounterActivity(activity.getActivityType()) && DeliveryModeEnum.selfMontion(exchangeWareParam.getDeliveryMode())){
            if(Objects.isNull(exchangeWareParam.getWriteOffCounterCode())){
                log.error("门店版活动 并且 是自提的情况下 必须传核销门店CODE,param is {}", JSON.toJSONString(exchangeWareParam));
                throw new ApiErrCodeException(CoreServiceErrorEnum.ERROR_CODE_PARAM_ERROR.getCode(),CoreServiceErrorEnum.ERROR_CODE_PARAM_ERROR.getMsg());
            }
            return true;
        }
        return false;
    }

    /**
     * 查询并校验活动商品
     * @param param
     */
    private void queryAndCheckActivityWare(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.queryAndCheckActivityWare", UmpConstants.JD_SEP_SOA, false, true);
        try {
            queryAndCheckActivityWareAbility.queryAndCheckActivityWare(param);
        } catch (ApiErrCodeException e) {
            log.error("queryAndCheckActivityWare failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("queryAndCheckActivityWare failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }

    }

    /**
     * 查询并校验租户信息
     * @param param
     * @return
     */
    private Business queryAndCheckBusiness(ExchangeWareProtocolParam param) {
        Integer businessType = param.getExchangeProtocolParam().getBusinessType();
        Business business = businessService.getBusinessByType(businessType);

        if (Objects.isNull(business)) {
            throw new ApiErrCodeException(CoreServiceErrorEnum.ERROR_CODE_BUSINESS_DO_NOT_EXIST.getCode(), CoreServiceErrorEnum.ERROR_CODE_BUSINESS_DO_NOT_EXIST.getMsg());
        }
        return business;
    }

    /**
     * 检查重复提交
     * @param param
     */
    private void checkResubmit(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.checkResubmit", UmpConstants.JD_SEP_SOA, false, true);
        try {
            //重复提单校验
            reSubmitCheckAbility.resubmitCheck(param);
        } catch (ApiErrCodeException e) {
            log.error("checkResubmit failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("checkResubmit failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 构建库存扣减参数
     * @param param
     * @return
     */
    private ExchangeStockDeductParam buildStockDeductParam(ExchangeWareProtocolParam param) {
        log.info("ExchangeWareServiceImpl.buildStockDeductParam param: {}", JSON.toJSONString(param));
        ActivityWare activityWare = (ActivityWare) param.getExchangeWareContext().getActivityWare();
        Activity activity = (Activity) param.getExchangeWareContext().getActivity();
        ExchangeWareParam exchangeWareParam = param.getExchangeWareParam();
        Business business = (Business) param.getExchangeWareContext().getBusiness();
        ActivityCounterWare activityCounterWare = (ActivityCounterWare) param.getExchangeWareContext().getActivityCounterWare();
        Object obj = param.getExchangeWareContext().getIsCounterExchange();
        Boolean isCounterExchange = obj instanceof Boolean ? (Boolean) obj : Boolean.FALSE;
        log.info("门店兑换--{}",isCounterExchange);
        //活动兑换限制 由于新逻辑增加了两种门店级别的限制，在活动商品上，所以只需要判断活动商品商品上的限制就行了
        boolean needLimit = ActivityWareLimitTypeEnum.isNeedLimit(activityWare.getLimitType());
        ExchangeStockDeductParam stockDeductParam = new ExchangeStockDeductParam();
        //活动商品的兑换限制的缓存key --- 这个是七鲜用的，不用管
        //活动商品兑换限制--类似每日库存
        boolean activityWareNeedLimit = activityWare.getWareLimitType() != null && StockLimitTypeEnum.isNeedLimit(activityWare.getWareLimitType());

        log.info("needLimit={},activityWareNeedLimit={}", needLimit, activityWareNeedLimit);
        stockDeductParam.setMarketActivity(ActivityTypeEnum.isMarketActivity(activity.getActivityType()));

        setLimitKey(activityWare, exchangeWareParam, activityCounterWare, needLimit, stockDeductParam, activityWareNeedLimit, activity);

        return stockDeductParam;
    }

    /**
     * 设置限制兑换key
     *
     * @param activityWare
     * @param exchangeWareParam
     * @param activityCounterWare
     * @param needLimit
     * @param stockDeductParam
     * @param activityWareNeedLimit
     * @param activity
     */
    private void setLimitKey(ActivityWare activityWare, ExchangeWareParam exchangeWareParam, ActivityCounterWare activityCounterWare, boolean needLimit, ExchangeStockDeductParam stockDeductParam, boolean activityWareNeedLimit, Activity activity) {
        if (needLimit) {
            boolean isCounterLimit = ActivityWareLimitTypeEnum.isCounterLimit(activityWare.getLimitType());
            String limitCacheKey;
            //非门店限制走原先逻辑
            if (!isCounterLimit) {
                limitCacheKey = activityWareService.getActivityLimitKey(activityWare, exchangeWareParam.getUserPin());
                stockDeductParam.setLimitCacheKey(limitCacheKey);
            } else {
                limitCacheKey = activityCounterWareService.getActivityCounterLimitKey(activityCounterWare, exchangeWareParam.getUserPin());
                log.info("门店版====limitCacheKey={}",limitCacheKey);
                stockDeductParam.setLimitCacheKey(limitCacheKey);
            }
        }

        //活动商品的兑换限制的缓存key --- 这个是七鲜用的，不用管
        if (activityWareNeedLimit) {
            //对于商品活动限制：目前只有，无限制和每天限制，则只考虑每天限制情况
            String activityWareLimitCacheKey = activityWareService.getActivityWareLimitKey(activityWare);
            stockDeductParam.setActivityWareLimitCacheKey(activityWareLimitCacheKey);
        }

        // 营销活动
        if (ActivityTypeEnum.isMarketActivity(activity.getActivityType())) {
            // 次数缓存
            String exchangeUserScopeCountCacheKey = exchangeUserScopeService.getExchangeUserScopeCountLimitKey(activity.getBusinessType(), activityWare.getId(), exchangeWareParam.getUserPin(), exchangeWareParam.getExchangeTicket());
            stockDeductParam.setExchangeUserScopeCountCacheKey(exchangeUserScopeCountCacheKey);
            // json对象缓存
            String exchangeUserScopeCountInfoKey = exchangeUserScopeService.getExchangeUserScopeInfoLimitKey(activity.getBusinessType(), activityWare.getId(), exchangeWareParam.getUserPin(), exchangeWareParam.getExchangeTicket());
            stockDeductParam.setExchangeUserScopeInfoCacheKey(exchangeUserScopeCountInfoKey);
        }

        //活动兑换限制缓存key
        String activityLimitCacheKey = activityService.getActivityLimitKey(activity, exchangeWareParam.getUserPin());
        stockDeductParam.setActivityLimitCacheKey(activityLimitCacheKey);
        log.info("活动兑换限制缓存key，requestId:{}, activityLimitCacheKey:{}", exchangeWareParam.getUuid(), stockDeductParam.getActivityLimitCacheKey());
    }

    /**
     * 包装结果
     * @param param
     * @return
     */
    private ExchangeWareResponse wrapResponse(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.wrapResponse", UmpConstants.JD_SEP_SOA, false, true);
        try {
            return wrapResponseAbility.wrapResponse(param, param.getExchangeWareContext().getStockDeductParam());
        } catch (ApiErrCodeException e) {
            log.error("wrapResponse failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("wrapResponse failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 回滚
     * @param param
     * @param e
     * @throws Exception
     */
    private void rollback(ExchangeWareProtocolParam param, Exception e) throws Exception {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.rollback", UmpConstants.JD_SEP_SOA, false, true);
        try {
            rollbackAbility.rollback(param, param.getExchangeWareContext().getStockDeductParam(), e);
        } catch (ApiErrCodeException ex) {
            log.error("rollback failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), ex);
            throw e;
        } catch (Exception ex) {
            log.error("rollback failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), ex);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 订单后处理逻辑
     * @param param
     */
    private void postProcess(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.postProcess", UmpConstants.JD_SEP_SOA, false, true);
        try {
            postProcessAbility.postProcess(param, param.getExchangeWareContext().getStockDeductParam());
        } catch (ApiErrCodeException e) {
            log.error("postProcess failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("postProcess failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 创建支付订单
     * @param param
     */
    private void createPayOrder(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.createOrder", UmpConstants.JD_SEP_SOA, false, true);
        try {
            createOrderAbility.createOrder(param, param.getExchangeWareContext().getStockDeductParam());
        } catch (ApiErrCodeException e) {
            log.error("createPayOrder failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            //自定义监控录制错误码和相关参数用于自动下架商品
            wareAutoDownDongMonitorLogOut(param,e);
            throw e;
        } catch (Exception e) {
            log.error("createPayOrder failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    private void wareAutoDownDongMonitorLogOut(ExchangeWareProtocolParam param,ApiErrCodeException e) {
       try{
           //订单下单失败场景 打印错误码 DongMonitor自定义监控统计日志
           Exchange exchange = ExchangeConvertUtil.convertTo(param.getExchangeWareContext().getStockDeductParam().getExchange());
           //关键词顺序为 错误码、店铺ID、wareId、exchangeWareType、userPin、wareBusinessId
           String format = "自动下架参数|%S|%S|%S|%S|%S|%S";
           log.error(String.format(format,e.getErrCode(),exchange.getBusinessType(),exchange.getWareId(),exchange.getExchangeWareType(),exchange.getUserPin(),exchange.getWareBusinessId()));
       }catch (Exception exception){
           log.error("自动下架异常exception={}",e.getMessage(),exception);
       }
    }

    /**
     * 提交兑换，异步任务发商品
     * @param param
     */
    private void submitExchangeWithProduceTask(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.submitExchangeWithProduceTask", UmpConstants.JD_SEP_SOA, false, true);
        try {
            submitExchangeWithProduceTaskAbility.submitExchangeWithProduceTask(param);
        } catch (ApiErrCodeException e) {
            log.error("submitExchangeWithProduceTask failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("submitExchangeWithProduceTask failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 校验用户积分
     * @param param
     */
    private void checkUserScoreBalance(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.checkUserScoreBalance", UmpConstants.JD_SEP_SOA, false, true);
        try {
            checkUserScoreBalanceAbility.checkUserScoreBalance(param);
        } catch (ApiErrCodeException e) {
            log.error("checkUserScoreBalance failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("checkUserScoreBalance failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 填充扩展参数
     * @param param
     */
    private void fillExtParam(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.fillExtParam", UmpConstants.JD_SEP_SOA, false, true);
        try {
            fillExtParamAbility.fillExtParam(param);
        } catch (ApiErrCodeException e) {
            log.error("fillExtParam failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("fillExtParam failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 扣减库存缓存
     * @param param
     * @return
     */
    private DeductStockCacheResponse deductStockCache(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.deductStockCache", UmpConstants.JD_SEP_SOA, false, true);
        try {
            return deductStockCacheAbility.deductStockCache(param);
        } catch (ApiErrCodeException e) {
            log.error("deductStockCache failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("deductStockCache failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 查询并校验活动
     * @param param
     */
    private void queryAndCheckActivity(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.queryAndCheckActivity", UmpConstants.JD_SEP_SOA, false, true);
        try {
            queryAndCheckActivityAbility.queryAndCheckActivity(param);
        } catch (ApiErrCodeException e) {
            log.error("queryAndCheckActivity failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("queryAndCheckActivity failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }

    }

    /**
     * 查询并校验商品
     * @param param
     */
    private void queryAndCheckWare(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.queryAndCheckWare", UmpConstants.JD_SEP_SOA, false, true);
        try {
            queryAndCheckWareAbility.queryAndCheckWare(param);
        } catch (ApiErrCodeException e) {
            log.error("queryAndCheckActivity failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("queryAndCheckWare failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 填充参数
     * @param param
     */
    private void paramFill(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.paramFill", UmpConstants.JD_SEP_SOA, false, true);
        try {
            paramFillAbility.paramFill(param);
        } catch (ApiErrCodeException e) {
            log.error("paramFill failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("paramFill failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 订单黑名单省份检查
     * @param param
     */
    private void checkBlackProvince(ExchangeWareProtocolParam param) {
        // 检查功能降级
        if (sepConfig.isDegradeErpBlackProvince()) {
            return;
        }

        if (Objects.isNull(param) || Objects.isNull(param.getExchangeWareParam())) {
            return;
        }

        if (Objects.equals(param.getExchangeWareParam().getOrderType(), OrderTypeEnum.ERP.getCode())) {
            // ERP 订单的检查
            Integer provinceId = param.getExchangeWareParam().getProvinceId();

            if(sepConfig.isErpOrderBlackProvinceIdList(provinceId)) {
                log.warn("Check ERP order address failed, the province not been served for now, provinceId: {}, ", provinceId);
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_ERP_ORDER_PROVINCE_BLOCKED.getCode(),
                        SepApiResponseEnum.ERROR_CODE_ERP_ORDER_PROVINCE_BLOCKED.getMsg());
            }
        }

        // 其他订单的检查在这里扩展
    }

    /**
     * 黑名单校验
     * @param param
     */
    private void checkBlackUser(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.blackUserCheck", UmpConstants.JD_SEP_SOA, false, true);
        try {
            blackUserCheckAbility.blackUserCheck(param);
        } catch (ApiErrCodeException e) {
            log.error("checkBlackUser failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("checkBlackUser failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 校验参数
     * @param param
     */
    private void checkParam(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.paramCheck", UmpConstants.JD_SEP_SOA, false, true);
        try {
            wareParamCheckAbility.paramCheck(param);
        } catch (ApiErrCodeException e) {
            log.error("checkParam failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("checkParam failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 校验是否限购
     * @param param
     */
    private void checkAreaLimit(ExchangeWareProtocolParam param) {
        boolean isErpOrder = OrderTypeEnum.isErpOrder(param.getExchangeWareParam().getOrderType());
        if (!isErpOrder || !sepConfig.getAreaLimitCheckSwitch()) {
            log.info("【区域限购校验】功能降级，开关关闭，跳过校验");
            return;
        }
        StrategyRequest request = new StrategyRequest();
        ExchangeWareParam exchangeWareParam = param.getExchangeWareParam();
        request.setSkuId(exchangeWareParam.getWareBusinessId());
        request.setPin(exchangeWareParam.getUserPin());
        request.setProvinceId(exchangeWareParam.getProvinceId());
        request.setCityId(exchangeWareParam.getCityId());
        request.setCountyId(exchangeWareParam.getCountyId());
        request.setTownId(exchangeWareParam.getTownId());
        request.setClient(CLIENT);
        request.setFlowId(FLOWID);
        request.setBuId(BUID);
        log.info("checkAreaLimit request:{}", JSON.toJSONString(request));
        try {
            StrategyResponse strategyResponse = strategyMetadataService.getStrategy(request);
            log.info("区域限售接口返回:{}", JSONObject.toJSONString(strategyResponse));
            boolean resultFlag = strategyResponse.isResultFlag();
            if(resultFlag){
                String noSaleFlag = strategyResponse.getResultExt().get("noSaleFlag");
                if(StringUtils.isNotEmpty(noSaleFlag) && SALE_FLAG.equals(noSaleFlag)){
                    log.error("区域限购校验失败, 用户不可购买该商品. pin:{}, skuId:{}, address:{}-{}-{}-{}",
                            exchangeWareParam.getUserPin(),
                            exchangeWareParam.getSkuId(),
                            exchangeWareParam.getProvinceId(),
                            exchangeWareParam.getCityId(),
                            exchangeWareParam.getCountyId(),
                            exchangeWareParam.getTownId());
                    throw new ApiErrCodeException(
                            SepApiResponseEnum.ERROR_CODE_AREA_NOT_SUPPORT.getCode(),
                            SepApiResponseEnum.ERROR_CODE_AREA_NOT_SUPPORT.getMsg()
                    );
                }
            }else {
                log.warn("区域限购接口调用失败, 入参:{}", JSONObject.toJSONString(request));
            }
        } catch (ApiErrCodeException e) {
            log.error("checkAreaLimit failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("checkAreaLimit failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
        }
    }

    /**
     * 历史兑换单校验
     */
    private ExchangeWareResponse checkHistoryOrder(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.historyOrderCheck", UmpConstants.JD_SEP_SOA, false, true);
        try {
            return historyOrderCheckAbility.historyOrderCheck(param);
        }  catch (ApiErrCodeException e) {
            log.error("checkHistoryOrder failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("checkHistoryOrder failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    /**
     * 混合支付校验
     */
    private void checkMixPay(ExchangeWareProtocolParam param) {
        CallerInfo callerInfo = Profiler.registerInfo("jd-sep.exchange.paas.checkMixPay", UmpConstants.JD_SEP_SOA, false, true);
        try {
            checkMixPayAbility.checkMixPay(param);
        } catch (ApiErrCodeException e) {
            log.error("checkMixPay failed ExchangeWareProtocolParam: {}, ApiErrCodeException: ", JSON.toJSONString(param), e);
            throw e;
        } catch (Exception e) {
            log.error("checkMixPay failed ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
            Profiler.functionError(callerInfo);
            throw e;
        } finally {
            Profiler.registerInfoEnd(callerInfo);
        }
    }

    private void areaValidate(ExchangeWareProtocolParam param) {
        ExchangeWareParam exchangeWareParam = param.getExchangeWareParam();
        ExchangeWareContext exchangeWareContext = param.getExchangeWareContext();
        Integer businessType = param.getBusinessType();
        HouseKeepingValidateAreaDTO houseKeepingValidateAreaDTO = buildHouseKeepingValidateAreaDTO(exchangeWareParam, businessType);
        PlusRiskInfoResultModelDTO<HouseKeepingValidateDTO> plusRiskInfoResult = areaValidateService.houseKeepingAreaValidate(houseKeepingValidateAreaDTO);

        AddressDTO addressDTO = null;
        try {
            addressDTO = getAddressDTO(exchangeWareParam);
        } catch (Exception e) {
            log.error("getAddressDTO failed, ExchangeWareProtocolParam: {}, exception: ", JSON.toJSONString(param), e);
        }

        // 校验入参地址信息与数据库地址信息的一致性
        if (Objects.nonNull(addressDTO)) {
            boolean addressInconsistent = false;
            
            // 如果是空地址场景，直接标记为地址不一致
            if (Boolean.TRUE.equals(addressDTO.isEmptyAddress())) {
                addressInconsistent = true;
            } else {
                // 检查用户姓名
                if (Objects.nonNull(exchangeWareParam.getUserName()) &&
                    !StringUtils.equals(addressDTO.getName(), exchangeWareParam.getUserName())) {
                    addressInconsistent = true;
                }
                
                // 检查手机号
                if (Objects.nonNull(exchangeWareParam.getUserPhone()) &&
                    !StringUtils.equals(addressDTO.getMobile(), exchangeWareParam.getUserPhone())) {
                    addressInconsistent = true;
                }
                
                // 检查详细地址
                if (Objects.nonNull(exchangeWareParam.getAddressDetail()) &&
                    !StringUtils.equals(addressDTO.getAddressDetail(), exchangeWareParam.getAddressDetail())) {
                    addressInconsistent = true;
                }
                
                // 检查四级地址
                if (Objects.nonNull(exchangeWareParam.getProvinceId()) &&
                    !Objects.equals(addressDTO.getProvinceId(),
                            Objects.nonNull(exchangeWareParam.getProvinceId()) ? Long.valueOf(exchangeWareParam.getProvinceId()) : null)) {
                    addressInconsistent = true;
                }
                if (Objects.nonNull(exchangeWareParam.getCityId()) &&
                    !Objects.equals(addressDTO.getCityId(),
                            Objects.nonNull(exchangeWareParam.getCityId()) ? Long.valueOf(exchangeWareParam.getCityId()) : null)) {
                    addressInconsistent = true;
                }
                if (Objects.nonNull(exchangeWareParam.getCountyId()) &&
                    !Objects.equals(addressDTO.getCountyId(),
                            Objects.nonNull(exchangeWareParam.getCountyId()) ? Long.valueOf(exchangeWareParam.getCountyId()) : null)) {
                    addressInconsistent = true;
                }
                if (Objects.nonNull(exchangeWareParam.getTownId()) &&
                    !Objects.equals(addressDTO.getTownId(),
                             Objects.nonNull(exchangeWareParam.getTownId()) ? Long.valueOf(exchangeWareParam.getTownId()) : null)) {
                    addressInconsistent = true;
                }
            }
            
            // 如果地址信息不一致，抛出异常
            if (addressInconsistent) {
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_EXCHANGE_ADDRESS_UNUSUAL.getCode(), SepApiResponseEnum.ERROR_EXCHANGE_ADDRESS_UNUSUAL.getMsg());
            }
        }

        // 只有接口响应成功且校验未通过才返回错误码，否则放过
        if (plusRiskInfoResult != null && plusRiskInfoResult.getSuccess() && plusRiskInfoResult.getData() != null && !plusRiskInfoResult.getData().getCheckResult()) {
            log.warn("ExchangeWareHandler调用家政接口响应成功但校验未通过, 返回结果:{}", JSONObject.toJSONString(plusRiskInfoResult));
            Integer checkUseType = plusRiskInfoResult.getData().getCheckUseType();
            String errMsg = "";
            if (sepConfig.isValidateAreaFailMsgMap(checkUseType)) {
                errMsg = sepConfig.getValidateAreaFailMsg(checkUseType);
            }
            if (Objects.nonNull(checkUseType) && checkUseType.equals(ExchangeAreaValidateEnum.JINGHAIROAD.getCode())) {
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_EXCHANGE_ADDRESS_UNUSUAL.getCode(), StringUtils.isBlank(errMsg) ? SepApiResponseEnum.ERROR_EXCHANGE_ADDRESS_UNUSUAL.getMsg() : errMsg);
            }
            if (Objects.nonNull(checkUseType) && checkUseType.equals(ExchangeAreaValidateEnum.PLUS_WHITE_LIST.getCode())) {
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_NO_RECENT_REAL_ORDER.getCode(), StringUtils.isBlank(errMsg) ? SepApiResponseEnum.ERROR_NO_RECENT_REAL_ORDER.getMsg() : errMsg);
            }
        }
        Activity activity = (Activity) exchangeWareContext.getActivity();
        Integer activityOrderType = activity.getActivityOrderType();
        // ERP订单需要进行库存校验
        if (Objects.equals(activityOrderType,OrderTypeEnum.ERP.getCode())) {
            // 区域库存校验
            boolean hasStock = areaValidateService.hasAreaStock(houseKeepingValidateAreaDTO);
            if (!hasStock) {
                log.warn("ExchangeWareHandler区域库存接口校验未通过, 入参:{}", JSONObject.toJSONString(houseKeepingValidateAreaDTO));
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_AREA_STOCK_NOT_SUPPORT.getCode(), SepApiResponseEnum.ERROR_CODE_AREA_STOCK_NOT_SUPPORT.getMsg());
            }
        }
    }

    /**
     * 根据用户Pin和地址编码获取对应的地址信息。
     * @param exchangeWareParam 交易参数对象，包含用户Pin和地址编码。
     * @return 对应的地址信息DTO。
     */
    private AddressDTO getAddressDTO(ExchangeWareParam exchangeWareParam) {
        AddressDTO addressDTO = frequentUsedAddressService.queryAddressInfoByIdWithEmptyCheck(exchangeWareParam.getUserPin(),
            exchangeWareParam.getAddrCode());
        
        // 如果是空地址场景，直接返回，不进行fillAreaName操作
        if (addressDTO != null && Boolean.TRUE.equals(addressDTO.isEmptyAddress())) {
            return addressDTO;
        }
        
        List<AddressDTO> addressList = new ArrayList<>(2);
        addressList.add(addressDTO);
        frequentUsedAddressService.fillAreaName(addressList);
        addressDTO = addressList.get(0);
        return addressDTO;
    }

    private HouseKeepingValidateAreaDTO buildHouseKeepingValidateAreaDTO(ExchangeWareParam param, Integer businessType){
        if (param == null) {
            throw new IllegalArgumentException("param is null");
        }
        HouseKeepingValidateAreaDTO houseKeepingValidateAreaDTO = new HouseKeepingValidateAreaDTO();
        houseKeepingValidateAreaDTO.setPin(param.getUserPin());
        houseKeepingValidateAreaDTO.setBusinessType(businessType);
        houseKeepingValidateAreaDTO.setSkuId(DataTypeUtil.stringToLongSafe(param.getWareBusinessId()));
        houseKeepingValidateAreaDTO.setProvinceId(DataTypeUtil.integerToLongSafe(param.getProvinceId()));
        houseKeepingValidateAreaDTO.setCityId(DataTypeUtil.integerToLongSafe(param.getCityId()));
        houseKeepingValidateAreaDTO.setCountyId(DataTypeUtil.integerToLongSafe(param.getCountyId()));
        houseKeepingValidateAreaDTO.setTownId(DataTypeUtil.integerToLongSafe(param.getTownId()));
        return houseKeepingValidateAreaDTO;
    }

    /**
     * 检查特殊商品是否可以兑换。
     *
     * @param param ExchangeWareProtocolParam 对象，包含了兑换商品的上下文信息。
     */
    private <T extends WareBase> void checkSpecialWare(ExchangeWareProtocolParam param) {
        T ware = (T) param.getExchangeWareContext().getWare();
        // 检查是否开启引凤商品校验降级开关
        if (Objects.isNull(ware) || sepConfig.isSpecialWareCheckDegrade()) {
            return;
        }
        // 引凤商品-京东pop商品情况下，再额外判断商品标busiModel=1(品牌商家自营)
        if (Objects.equals(ware.getExchangeWareType(), ExchangeWareTypeEnum.SKU.getCode())
                && Objects.equals(ware.getType(), WareTypeEnum.POP.getCode())) {
            String busiModel = wareService.queryBusiModel(Long.parseLong(ware.getWareBusinessId()));
            if (Objects.equals("1", busiModel)) {
                log.error("引凤商品不允许兑换，skuId={}", ware.getWareBusinessId());
                throw new ApiErrCodeException(SepApiResponseEnum.ERROR_CODE_SPECIAL_WARE_CHECK_ERROR.getCode(), SepApiResponseEnum.ERROR_CODE_SPECIAL_WARE_CHECK_ERROR.getMsg());
            }
        }
    }

}
