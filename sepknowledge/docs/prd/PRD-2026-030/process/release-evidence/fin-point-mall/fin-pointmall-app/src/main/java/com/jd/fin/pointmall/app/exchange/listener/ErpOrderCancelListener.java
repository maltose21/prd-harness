package com.jd.fin.pointmall.app.exchange.listener;

import com.alibaba.fastjson.JSONObject;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.infra.mq.dataobject.OrderMsgBO;
import com.jd.fin.pointmall.infra.mq.gateway.OrderCancelGateway;
import com.jd.jmq.client.consumer.MessageListener;
import com.jd.jmq.common.message.Message;
import com.jd.purchase.domain.old.bean.Order;
import com.jd.purchase.order.msg.domain.PurchaseOrderMsg;
import com.jd.purchase.utils.serializer.dict.SerializeType;
import com.jd.purchase.utils.serializer.helper.SerializersHelper;
import com.jd.ump.profiler.CallerInfo;
import com.jd.ump.profiler.proxy.Profiler;
import com.jd.xn.api.exception.ApiErrCodeException;
import org.apache.commons.lang3.StringUtils;

import javax.annotation.Resource;
import java.util.List;

/**
 * @Author: ext.huwei51
 * @Version: V1.0
 * @Date: 2025/10/29 17:27
 * @FileEffect[功能描述]:
 */
public class ErpOrderCancelListener implements MessageListener {

    private static final DongLogger LOGGER = DongLogger.getLogger(ErpOrderCancelListener.class);

    private static final String umpKey = "com.jd.fin.pointmall.app.exchange.listener.ErpOrderCancelListener";

    @Resource
    private OrderCancelGateway orderCancelGateway;

    @Override
    public void onMessage(List<Message> list) {
        CallerInfo info = null;
        try {
            info = Profiler.registerInfo(umpKey, false, true);
            for (Message message : list) {
                consumeMessage(message);
            }
        } catch (ApiErrCodeException apiErrCodeException) {
            LOGGER.error("ErpOrderCancelListener.onMessage, apiErrCodeException : ", apiErrCodeException);
        } catch (Exception e) {
            Profiler.functionError(info);
            LOGGER.error("ErpOrderCancelListener.onMessage, exception : ", e);
            throw e;
        } finally {
            Profiler.registerInfoEnd(info);
        }
    }

    private void consumeMessage(Message msg) {
        PurchaseOrderMsg purchaseMsg = SerializersHelper.ofString(msg.getText(), PurchaseOrderMsg.class, SerializeType.PROTOSTUFF.getCode());
        // 解析 order 对象
        Order order = SerializersHelper.ofString(purchaseMsg.getOrderBody(), Order.class, purchaseMsg.getSerializationType());
        String sendPay = order.getSendPay();

        if (!orderCancelGateway.checkSep(sendPay)) {
            //非积分商城渠道的订单，直接跳过
            return;
        }
        LOGGER.info("ErpOrderCancelListener topic=======>{} Order=======>{}", msg.getTopic(), JSONObject.toJSONString(order));
        //主站的订单id
        String businessOrderId = order.getOrderId() + "";
        if (StringUtils.isBlank(businessOrderId)) {
            return;
        }
        OrderMsgBO orderMsgBO = new OrderMsgBO();
        orderMsgBO.setOrderId(businessOrderId);
        orderMsgBO.setPhoneENC(order.getPhoneENC());
        orderMsgBO.setUserPin(order.getPin());
        orderCancelGateway.doOrderCancel(orderMsgBO);
        LOGGER.info("<----------ErpOrderCancelListener end---------->");
    }
}
