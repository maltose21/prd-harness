package com.jd.sep.mq.handler;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import com.jd.jmq.client.consumer.MessageListener;
import com.jd.jmq.common.message.Message;
import com.jd.sep.domain.third.refund.RefundMqEntity;
import com.jd.sep.mq.handler.common.ErpOrderHandler;
import com.jd.sep.mq.handler.common.OrderMsg;
import com.jd.ump.profiler.CallerInfo;
import com.jd.ump.profiler.proxy.Profiler;
import lombok.extern.slf4j.Slf4j;
import org.apache.commons.lang3.StringUtils;
import org.springframework.beans.factory.annotation.Autowired;

import java.util.List;

/**
 * todo 回滚缓存
 * erp订单：接受主站(聚宝盆)的退款消息
 * 主题：RefundFinishMessage
 *
 * @author chenxinfan1
 * @Date 2022/4/14 6:14 下午
 */
@Slf4j
public class ErpOrderRefundConsumeHandler implements MessageListener {

    @Autowired
    private ErpOrderHandler erpOrderHandler;

    private static final Integer REFUND_SUCCESS = 13; //退款成功的状态为13

    private static final String umpKey = "com.jd.sep.mq.handler.ErpOrderRefundConsumeHandler";

    @Override
    public void onMessage(List<Message> list) throws Exception {
        CallerInfo info = null;
        try {
            info = Profiler.registerInfo(umpKey, true, true);
            for (Message message : list) {
                consumeMessage(message);
            }
        } catch (Exception e) {
            Profiler.functionError(info);
            log.error("ErpOrderRefundConsumeHandler.onMessage, exception : ", e);
            throw e;
        } finally {
            Profiler.registerInfoEnd(info);
        }
    }

    private void consumeMessage(Message msg) {
        String message = msg.getText();
        RefundMqEntity refundMqEntity = JSON.parseObject(message, RefundMqEntity.class);
        if (refundMqEntity == null || refundMqEntity.getExt() == null || refundMqEntity.getExt().isEmpty()) {
            log.error("ErpOrderRefundConsumeHandler refundMqEntity is null or ext is null or empty, RefundMqEntity:{}", JSONObject.toJSONString(refundMqEntity));
            return;
        }
        String sendPay = (String) refundMqEntity.getExt().get("sendPay");
        Integer refundStatus = refundMqEntity.getRefundStatus();

        if (!erpOrderHandler.orderBelongToSep(sendPay)) {
            //非积分商城渠道的订单，直接跳过
            return;
        }

        log.info("<----------ErpOrderRefundConsumeHandler start---------->");
        log.info("ErpOrderRefundConsumeHandler topic:{} message:{}", msg.getTopic(), msg.getText());

        //退款只处理退款成功的
        if (!REFUND_SUCCESS.equals(refundStatus)) {
            return;
        }

        //主站订单id
        String businessOrderId = refundMqEntity.getOrderId();
        if (StringUtils.isBlank(businessOrderId)) {
            return;
        }


        OrderMsg orderMsg = new OrderMsg();
        orderMsg.setOrderId(businessOrderId);
        orderMsg.setUserPin(refundMqEntity.getCustomerId());
        erpOrderHandler.doOrderRefund(orderMsg);

        log.info("<----------ErpOrderRefundConsumeHandler end---------->");
    }
}
