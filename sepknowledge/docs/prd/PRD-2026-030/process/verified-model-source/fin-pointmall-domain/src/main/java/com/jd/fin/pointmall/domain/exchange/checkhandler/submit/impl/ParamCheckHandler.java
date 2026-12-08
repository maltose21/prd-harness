package com.jd.fin.pointmall.domain.exchange.checkhandler.submit.impl;

import com.alibaba.fastjson.JSON;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.domain.exchange.checkhandler.submit.SubmitCheckContext;
import com.jd.fin.pointmall.domain.exchange.saga.submit.SubmitExchangeContext;
import com.jd.fin.pointmall.domain.exchange.checkhandler.submit.AbstractExchangeOrderCheckHandler;
import com.jd.fin.pointmall.domain.exchange.checkhandler.submit.step.CheckStep;
import com.jd.fin.pointmall.domain.exchange.checkhandler.submit.step.StepType;
import com.jd.fin.pointmall.domain.exchange.param.SubmitExchangeParam;
import com.jd.fin.pointmall.enums.DeliveryModeEnum;
import com.jd.fin.pointmall.enums.ExchangeWareTypeEnum;
import com.jd.fin.pointmall.enums.OrderTypeEnum;
import com.jd.fin.pointmall.enums.ResultCodeEnum;
import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Component;

import java.util.Arrays;
import java.util.Objects;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

/**
 * 基础入参校验
 *
 * @author 胡未
 */
@CheckStep(StepType.PARAM_CHECK)
@Component
public class ParamCheckHandler extends AbstractExchangeOrderCheckHandler {

    private static final DongLogger log = DongLogger.getLogger(ParamCheckHandler.class);

    /**
     * 老代码check都是抛出异常 返回不同的状态码。
     */
    @Override
    public boolean doCheck(SubmitCheckContext context) {
        //此处只做业务无关的基础入参非空等校验。不查库不做核对性校验
        //参考示例入参：com.jd.fin.pointmall.app.exchange.api.impl.ExchangeOrderCommandApiImpl.buildSubmitExchangeParam

        if (Objects.isNull(context) || Objects.isNull(context.getSubmitExchangeParam())) {
            log.error("【参数异常】入参不能为空，context=【{}】", JSON.toJSONString(context));
            context.setError(ResultCodeEnum.PARAM_ERROR);
            return false;
        }
        //校验兑换参数
        SubmitExchangeParam submitExchangeParam = context.getSubmitExchangeParam();
        //唯一请求标识
        if (StringUtils.isBlank(submitExchangeParam.getRequestId())) {
            log.error("ParamCheckHandler#doCheck uuid invalid param. req=={} ", JSON.toJSONString(context));
            context.setError(ResultCodeEnum.PARAM_ERROR);
            return false;
        }
        //shopId对应老项目的protocol中的businessType
        if (StringUtils.isBlank(submitExchangeParam.getShopId())) {
            log.error("【参数异常】shopId(老项目的protocol中的businessType) 不能为空，context=【{}】", JSON.toJSONString(context));
            context.setError(ResultCodeEnum.PARAM_ERROR);
            return false;
        }
        //用户pin
        if (StringUtils.isBlank(submitExchangeParam.getUserPin())) {
            log.error("【参数异常】userPin 不能为空，context=【{}】", JSON.toJSONString(context));
            context.setError(ResultCodeEnum.PARAM_ERROR);
            return false;
        }
        //活动id
        if (Objects.isNull(submitExchangeParam.getActivityId())) {
            log.error("【参数异常】activityId 不能为空，context=【{}】", JSON.toJSONString(context));
            context.setError(ResultCodeEnum.PARAM_ERROR);
            return false;
        }
        //活动商品id
        if (Objects.isNull(submitExchangeParam.getActivityWareId())) {
            log.error("【参数异常】activityWareId 不能为空，context=【{}】", JSON.toJSONString(context));
            context.setError(ResultCodeEnum.PARAM_ERROR);
            return false;
        }
        //skuId/批次号不能为空
        if (StringUtils.isBlank(submitExchangeParam.getWareBusinessId())) {
            log.error("【参数异常】wareBusinessId 不能为空，context=【{}】", JSON.toJSONString(context));
            context.setError(ResultCodeEnum.PARAM_ERROR);
            return false;
        }
        if (Objects.isNull(submitExchangeParam.getQuantity()) || submitExchangeParam.getQuantity() != 1) {
            log.error("【参数异常】quantity 只能为1，context=【{}】", JSON.toJSONString(context));
            context.setError(ResultCodeEnum.PARAM_ERROR);
            return false;
        }
        // 是商家实物兑换，且领取方式为快递的才需要校验
        if (ExchangeWareTypeEnum.isNeedSku(submitExchangeParam.getExchangeWareType())
                && DeliveryModeEnum.needAddress(submitExchangeParam.getDeliveryMode())) {
            if (StringUtils.isBlank(submitExchangeParam.getUserName())
                    || StringUtils.isBlank(submitExchangeParam.getAddressDetail())
                    || StringUtils.isBlank(submitExchangeParam.getUserPhone())) {
                log.error("【参数异常】快递实物未传入有效收货地址，context=【{}】", JSON.toJSONString(context));
                context.setError(ResultCodeEnum.PARAM_ERROR);
                return false;
            }
        }
        //vop自营商品必须有 省市区ID
        if (ExchangeWareTypeEnum.isVopProduct(submitExchangeParam.getExchangeWareType())) {
            if (Objects.isNull(submitExchangeParam.getProvinceId())
                    || Objects.isNull(submitExchangeParam.getCityId())
                    || Objects.isNull(submitExchangeParam.getTownId())) {
                log.error("【参数异常】VOP自营商品，必须传入省市区id，context=【{}】", JSON.toJSONString(context));
                context.setError(ResultCodeEnum.PARAM_ERROR);
                return false;
            }
        }
        //权益中心卡密
        if (submitExchangeParam.getExchangeWareType().equals(ExchangeWareTypeEnum.RIGHTS_VIRTUAL_CARD.getCode())) {
            //卡密必须填手机号码
            String secretCodePhone = submitExchangeParam.getSecretCodePhone();
            if (StringUtils.isEmpty(secretCodePhone)) {
                log.error("【参数异常】权益卡密，必须手机号secretCodePhone，context=【{}】", JSON.toJSONString(context));
                context.setError(ResultCodeEnum.PARAM_ERROR);
                return false;
            }
            //校验是否真的是手机号码
            if (!checkPhone(secretCodePhone)) {
                log.error("【参数异常】权益卡密，手机号secretCodePhone格式非法，context=【{}】", JSON.toJSONString(context));
                context.setError(ResultCodeEnum.PARAM_ERROR);
                return false;
            }
        }
        Integer orderType = submitExchangeParam.getOrderType();
        if (Objects.isNull(orderType)) {
            log.error("【参数异常】订单类型orderType不能为空，context=【{}】", JSON.toJSONString(context));
            context.setError(ResultCodeEnum.PARAM_ERROR);
            return false;
        }
        Set<Integer> allowedOrderTypeSet = Arrays.stream(OrderTypeEnum.values()).map(OrderTypeEnum::getCode).collect(Collectors.toSet());
        if (!allowedOrderTypeSet.contains(orderType)) {
            log.error("【参数异常】订单类型orderType非法，暂不支持，context=【{}】", JSON.toJSONString(context));
            context.setError(ResultCodeEnum.PARAM_ERROR);
            return false;
        }
        return true;
    }

    /**
     * 检查手机号
     */
    private Boolean checkPhone(String phone) {
        String regex = "^(1[3-9]\\d{9}$)";
        if (phone.length() == 11) {
            Pattern p = Pattern.compile(regex);
            Matcher m = p.matcher(phone);
            return m.matches();
        }
        return false;
    }

    /**
     * 自测手机号代码checkPhone功能
     */
    public static void main(String[] args) {
        String phone = "18788962676";
        ParamCheckHandler paramCheckHandler = new ParamCheckHandler();
        System.out.println(paramCheckHandler.checkPhone(phone));
    }
}