package com.jd.sep.domain.third.refund;

import lombok.Data;

import java.math.BigDecimal;
import java.util.Date;
import java.util.Map;

/**
 * 聚宝盆：退款消息实体
 * 当前类只是使用部分字段
 * 完整字段查阅文档：https://cf.jd.com/pages/viewpage.action?pageId=354928335
 * @author chenxinfan1
 * @Date 2022/4/15 2:43 下午
 */
@Data
public class RefundMqEntity {

    private Long id;

    //客户ID
    private String customerId;

    //手机号
    private String phoneNumber;

    //申请人账号（客户的或者客服的）
    private String requestPerson;

    //申请人姓名
    private String requestPersonName;

    //申请时间
    private Date requestDate;

    //退款申请原因
    private String requestReason;

    //订单号[申请退款的订单号]
    private String orderId;

    // 退款方式
    private Integer refundType;

    //退款状态：只需处理退款成功的情况
    // 0退款单待处理；1待扣款；2待审核；3待付款；4待发短信；7待退库上架；8待作废/冲红发票；10待构建退库单和财务单关系；
    // 11待取消扣款；12待回执退款结果；13退款成功；14退款失败；15待通知售后；16预处理
    private Integer refundStatus;

    //退款总额（单位：元）
    private BigDecimal refundAmount;

    //退款原因
    private Integer refundReason;

    //包含sendPay,sendPayMap字段；通过sendPay类型来判断订单是积分商城支付订单
    private Map<String, Object> ext;

}
