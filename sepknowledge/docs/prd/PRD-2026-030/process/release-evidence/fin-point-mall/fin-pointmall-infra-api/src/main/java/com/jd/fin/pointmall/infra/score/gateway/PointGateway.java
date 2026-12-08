package com.jd.fin.pointmall.infra.score.gateway;

import com.jd.fin.pointmall.infra.common.GatewayResult;
import com.jd.fin.pointmall.infra.score.dataobject.DeductPointResult;
import com.jd.fin.pointmall.infra.score.dataobject.RollbackDeductPointResult;
import com.jd.fin.pointmall.infra.score.dataobject.PointBO;

/**
 * 积分中台相关jsf接口
 *
 * @author 周强
 */
public interface PointGateway {

    /**
     * 积分扣减
     */
    GatewayResult<DeductPointResult> deductPoint(PointBO param);

    /**
     * 积分回滚
     */
    GatewayResult<RollbackDeductPointResult> rollbackDeductPoint(PointBO param);


    /**
     * 用户积分余额
     */
    int getUserPointBalance(String shopId, String pin, Integer bizType);
}
