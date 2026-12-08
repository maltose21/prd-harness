package com.jd.fin.pointmall.app.exchange.listener;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.app.exchange.listener.domain.RefundMqEntity;
import com.jd.fin.pointmall.infra.mq.dataobject.OrderMsgBO;
import com.jd.fin.pointmall.infra.mq.gateway.OrderRefundGateway;
import com.jd.jmq.client.consumer.MessageListener;
import com.jd.jmq.common.message.Message;
import com.jd.ump.profiler.CallerInfo;
import com.jd.ump.profiler.proxy.Profiler;
import com.jd.xn.api.exception.ApiErrCodeException;
import org.apache.commons.lang3.StringUtils;

import javax.annotation.Resource;
import java.util.List;

/**
 * @Author: ext.huwei51
 * @Version: V1.0
 * @Date: 2025/10/31 9:58
 * @FileEffect[功能描述]:
 */
public class ErpOrderRefundListener implements MessageListener {

    private static final DongLogger LOGGER = DongLogger.getLogger(ErpOrderRefundListener.class);


    private static final Integer REFUND_SUCCESS = 13; //退款成功的状态为13

    private static final String umpKey = "com.jd.fin.pointmall.app.exchange.listener.ErpOrderRefundListener";


    @Resource
    private OrderRefundGateway orderRefundGateway;

    @Override
    public void onMessage(List<Message> list) {
        CallerInfo info = null;
        try {
            info = Profiler.registerInfo(umpKey, true, true);
            for (Message message : list) {
                consumeMessage(message);
            }
        } catch (ApiErrCodeException apiErrCodeException) {
            LOGGER.error("ErpOrderRefundListener.onMessage, apiErrCodeException : ", apiErrCodeException);
        } catch (Exception e) {
            Profiler.functionError(info);
            LOGGER.error("ErpOrderRefundListener.onMessage, exception : ", e);
            throw e;
        } finally {
            Profiler.registerInfoEnd(info);
        }
    }

    private void consumeMessage(Message msg) {
        String message = msg.getText();
        RefundMqEntity refundMqEntity = JSON.parseObject(message, RefundMqEntity.class);
        if (refundMqEntity == null || refundMqEntity.getExt() == null || refundMqEntity.getExt().isEmpty()) {
            LOGGER.error("ErpOrderRefundListener refundMqEntity is null or ext is null or empty, RefundMqEntity:{}", JSONObject.toJSONString(refundMqEntity));
            return;
        }
        String sendPay = (String) refundMqEntity.getExt().get("sendPay");
        Integer refundStatus = refundMqEntity.getRefundStatus();

        if (!orderRefundGateway.checkSep(sendPay)) {
            //非积分商城渠道的订单，直接跳过
            return;
        }

        LOGGER.info("<----------ErpOrderRefundListener start---------->");
        LOGGER.info("ErpOrderRefundListener topic:{} message:{}", msg.getTopic(), msg.getText());

        //退款只处理退款成功的
        if (!REFUND_SUCCESS.equals(refundStatus)) {
            return;
        }
        //主站订单id
        String businessOrderId = refundMqEntity.getOrderId();
        if (StringUtils.isBlank(businessOrderId)) {
            return;
        }
        OrderMsgBO orderMsg = new OrderMsgBO();
        orderMsg.setOrderId(businessOrderId);
        orderMsg.setUserPin(refundMqEntity.getCustomerId());
        orderRefundGateway.doOrderRefund(orderMsg);

        LOGGER.info("<----------ErpOrderRefundListener end---------->");
    }
}
