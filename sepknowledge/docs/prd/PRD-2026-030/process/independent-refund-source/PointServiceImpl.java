package com.jd.fin.pointmall.domain.point.service.impl;

import com.alibaba.fastjson.JSON;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.domain.exchange.bo.ExchangeOrderPayBO;
import com.jd.fin.pointmall.domain.exchange.bo.ShopBo;
import com.jd.fin.pointmall.domain.exchange.repository.ExchangeOrderPayRepository;
import com.jd.fin.pointmall.domain.point.service.PointService;
import com.jd.fin.pointmall.domain.shop.service.ShopService;
import com.jd.fin.pointmall.enums.OrderTypeEnum;
import com.jd.fin.pointmall.enums.ScoreOptStatusEnum;
import com.jd.fin.pointmall.infra.common.GatewayResult;
import com.jd.fin.pointmall.infra.ducc.gateway.DuccGateway;
import com.jd.fin.pointmall.infra.plus.gateway.PlusGateway;
import com.jd.fin.pointmall.infra.score.dataobject.DeductPointResult;
import com.jd.fin.pointmall.infra.score.dataobject.PointBO;
import com.jd.fin.pointmall.infra.score.dataobject.RollbackDeductPointResult;
import com.jd.fin.pointmall.infra.score.gateway.PointGateway;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.Date;
import java.util.Objects;

@Service
public class PointServiceImpl implements PointService {

    private final DongLogger log = DongLogger.getLogger(PointServiceImpl.class);

    @Resource
    private PointGateway pointGateway;

    @Resource
    private ExchangeOrderPayRepository exchangeOrderPayRepository;


    @Resource
    private ShopService shopService;

    @Resource
    private DuccGateway duccGateway;

    @Resource
    private PlusGateway plusGateway;

    @Override
    public GatewayResult<DeductPointResult> deductPoint(PointBO pointBO) {
        return pointGateway.deductPoint(pointBO);
    }

    @Override
    public GatewayResult<RollbackDeductPointResult> rollbackPoint(PointBO pointBO) {
        return pointGateway.rollbackDeductPoint(pointBO);
    }


    @Override
    public GatewayResult<RollbackDeductPointResult> rollbackDeductPointFromCancel(PointBO pointBO) {
        // ERP订单单独处理
        if (OrderTypeEnum.ERP.getCode().equals(pointBO.getOrderType())) {
            log.info("【ERP订单取消退款消息】处理回滚积分链路;兑换单ID={}", pointBO.getExchangeOrderId());
            GatewayResult<RollbackDeductPointResult> gatewayResult = buildFailedGatewayResult(pointBO);
            ExchangeOrderPayBO exchangeOrderPayBO = exchangeOrderPayRepository.queryOrderPayByExchangeOrderId(pointBO.getExchangeOrderId(), pointBO.getUserPin());
            if (Objects.isNull(exchangeOrderPayBO)) {
                gatewayResult.setOperationResult("兑换单支付信息不存在，兑换单ID：" + pointBO.getExchangeOrderId());
                return gatewayResult;
            }
            if (ScoreOptStatusEnum.HasReduced.equals(exchangeOrderPayBO.getPointStatus())) {
                ShopBo shopBo = shopService.queryByShopId(String.valueOf(exchangeOrderPayBO.getShopId()));
                if (Objects.isNull(shopBo)) {
                    gatewayResult.setOperationResult("店铺分组不存在，兑换单ID：" + pointBO.getExchangeOrderId());
                    return gatewayResult;
                }
                //仅支持plus业务组和bplus业务组，效期结束不退积分
                if (duccGateway.jingBeanNotBackGroupList(shopBo.getBizType())) {
                    boolean plusValidity = plusGateway.plusValidity(pointBO.getUserPin(), pointBO.getCreateTime());
                    if (!plusValidity) {
                        // plus业务组且有效期中断无需回滚积分 需要修改支付表为无需回滚
                        exchangeOrderPayBO.setPointStatus(ScoreOptStatusEnum.NoNeedRollBack);
                        exchangeOrderPayBO.setModified(new Date());
                        exchangeOrderPayBO.setModifiedBy(pointBO.getUserPin());
                        exchangeOrderPayRepository.updatePointStatus(exchangeOrderPayBO);
                        gatewayResult.setSuccess(true);
                        return gatewayResult;
                    }
                }
                // 非plus业务组或者有效期未中断则回滚积分
                return this.rollbackPoint(pointBO);
            } else if (ScoreOptStatusEnum.NoNeedRollBack.equals(exchangeOrderPayBO.getPointStatus())) {
                // 无需回滚状态需要修改兑换单状态为已取消
                gatewayResult.setSuccess(true);
                gatewayResult.setOperationResult("积分操作状态为无需回滚，仅支持状态修改即可 兑换单ID：" + pointBO.getExchangeOrderId());
                return this.rollbackPoint(pointBO);
            } else {
                gatewayResult.setSuccess(true);
                gatewayResult.setOperationResult("积分操作状态非已扣减或者无需回滚，不需要任何操作,返回成功 兑换单ID：" + pointBO.getExchangeOrderId());
                return gatewayResult;
            }
        }
        return this.rollbackPoint(pointBO);
    }


    private static GatewayResult<RollbackDeductPointResult> buildFailedGatewayResult(PointBO pointBO) {
        GatewayResult<RollbackDeductPointResult> result = new GatewayResult<>();
        result.setSuccess(false);
        result.setRequestId(pointBO.getRequestId());
        result.setOperateTime(new Date());
        result.setOperationParam(JSON.toJSONString(pointBO));
        return result;
    }


}
