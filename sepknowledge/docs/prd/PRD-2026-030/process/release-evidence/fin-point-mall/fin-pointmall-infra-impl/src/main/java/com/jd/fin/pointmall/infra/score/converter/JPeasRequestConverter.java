package com.jd.fin.pointmall.infra.score.converter;

import com.jd.fastjson.JSON;
import com.jd.fin.pointmall.infra.score.param.ScoreBasicParam;
import com.jd.fin.pointmall.infra.score.param.ScoreOperateParam;
import com.jd.fin.pointmall.infra.score.param.ScorePointsParam;
import com.jd.fin.pointmall.infra.score.param.ScoreRollBackParam;
import com.jd.fin.pointmall.utils.MD5Util;
import com.jd.jpos.jingbean.rpc.dto.JPeasRequest;
import org.apache.commons.lang3.StringUtils;

import java.util.HashMap;
import java.util.Map;
import java.util.Objects;


public class JPeasRequestConverter {
    /**
     * 默认租户Key
     */
    private static final String DEFAULT_TENANT_KEY = "default";

    private static final String BUSINESS_TYPE = "businessType";

    /**
     * 处理请求基础数据： businessId  callerId key
     */
    public static JPeasRequest initJPeasRequest(String userPin,ScorePointsParam pointsParam) {
        JPeasRequest jPeasRequest = new JPeasRequest();
        jPeasRequest.setPin(userPin);

        jPeasRequest.setPointsType(pointsParam.getPointsType());
        jPeasRequest.setSite(pointsParam.getSite());
        jPeasRequest.setTenantId(pointsParam.getTenantId());
        jPeasRequest.setCallerId(pointsParam.getCallerId());
        jPeasRequest.setBusinessId(pointsParam.getBusinessId());
        jPeasRequest.setKey(pointsParam.getKey());
        jPeasRequest.setTopBusinessId(pointsParam.getTopBusinessId());
        jPeasRequest.setSecondBusinessId(
                StringUtils.isNotBlank(pointsParam.getRollbackSecondBusinessId()) ?
                        pointsParam.getRollbackSecondBusinessId() : pointsParam.getSecondBusinessId());
        jPeasRequest.setAccountGroup(pointsParam.getAccountGroup());
        jPeasRequest.setOrgId(pointsParam.getOrgId());
        jPeasRequest.setDomain(pointsParam.getDomain());
        jPeasRequest.setUserVisible(pointsParam.getUserVisible());
        jPeasRequest.setSignature(MD5Util.md5Hex(pointsParam.getCallerId()
                + "_" + pointsParam.getBusinessId() + "_" + userPin + "_" + pointsParam.getKey()));
        return jPeasRequest;
    }

    /**
     * 构建积分中台接口-扣减、新增请求入参
     */
    public static JPeasRequest buildOperateJPeasRequest(ScoreOperateParam<ScorePointsParam> param) {
        JPeasRequest jPeasRequest = JPeasRequestConverter.initJPeasRequest(
                param.getScoreBasicParam().getUserPin(), param.getScoreBasicParam().getSupplierParam());

        // 备注
        Map<String, String> map = new HashMap<>();
        map.put("zh_CN", StringUtils.isEmpty(param.getOperateRemark()) ? "兑鸥" : param.getOperateRemark());
        jPeasRequest.setUserVisibleInfo(map);
        jPeasRequest.setMemo(param.getOperateRemark());

        // 交易流水号，唯一标识，长度小于50
        jPeasRequest.setSn(param.getUuid());
        jPeasRequest.setAmount(param.getOperateScore());
        jPeasRequest.setCreateDate(param.getCreateDate());
        // businessbill1 放兑换单编号（exchangeid）、bill2 返 outbusinessid（skuid、券批次号）、extendValue 放 businesstype
        jPeasRequest.setBusinessBill1(param.getBusinessBill1());
        jPeasRequest.setBusinessBill2(param.getBusinessBill2());
        jPeasRequest.setUniformBizInfo(param.getUniformBizInfo());
        Map<String, String> extMap = new HashMap<>();
        ScoreBasicParam<ScorePointsParam> scoreBasicParam = param.getScoreBasicParam();
        // extMap存放businessType
        if (Objects.nonNull(scoreBasicParam)) {
            Integer businessType = scoreBasicParam.getBusinessType();
            extMap.put(BUSINESS_TYPE, String.valueOf(businessType));
            jPeasRequest.setExtendValue(JSON.toJSONString(extMap));
        }
        return jPeasRequest;
    }

    /**
     * 获取租户UMP密钥
     *
     * @param key      密钥
     * @param tenantId 租户ID
     * @return 拼接后的密钥
     */
    public static String getTenantUmpKey(String key, Integer tenantId) {
        String tenantKey = Objects.isNull(tenantId) ? DEFAULT_TENANT_KEY : String.valueOf(tenantId);
        return String.join("_", key, tenantKey);
    }

    /**
     * 构建积分中台-回滚请求入参
     *
     * @return
     */
    public static JPeasRequest buildRollBackJPeasRequest(ScoreRollBackParam<ScorePointsParam> param) {
        JPeasRequest jPeasRequest = JPeasRequestConverter.initJPeasRequest(param.getScoreBasicParam().getUserPin(),
                param.getScoreBasicParam().getSupplierParam());
        Map<String, String> map = new HashMap<String, String>();
        map.put("zh_CN", StringUtils.isEmpty(param.getOperateRemark()) ? "兑鸥" : param.getOperateRemark());
        jPeasRequest.setUserVisibleInfo(map);
        jPeasRequest.setMemo(param.getOperateRemark());

        //交易流水号，唯一标识，长度小于50
        jPeasRequest.setSn(param.getUuid());
        jPeasRequest.setAmount(param.getOldScore());
        jPeasRequest.setCreateDate(param.getCreateDate());
        // businessbill1 放兑换单编号（exchangeid）、bill2 返 outbusinessid（skuid、券批次号）、extmap 放 businesstype
        jPeasRequest.setBusinessBill1(param.getBusinessBill1());
        jPeasRequest.setBusinessBill2(param.getBusinessBill2());
        jPeasRequest.setUniformBizInfo(param.getUniformBizInfo());

        Map<String, String> extMap = new HashMap<>();
        ScoreBasicParam<ScorePointsParam> scoreBasicParam = param.getScoreBasicParam();
        // extMap存放businessType
        if (Objects.nonNull(scoreBasicParam)) {
            Integer businessType = scoreBasicParam.getBusinessType();
            extMap.put(BUSINESS_TYPE, String.valueOf(businessType));
            jPeasRequest.setExtendValue(JSON.toJSONString(extMap));
        }
        return jPeasRequest;
    }
}
