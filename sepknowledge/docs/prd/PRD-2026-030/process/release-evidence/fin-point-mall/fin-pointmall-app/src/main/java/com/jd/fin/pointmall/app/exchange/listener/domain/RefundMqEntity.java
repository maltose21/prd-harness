package com.jd.fin.pointmall.app.exchange.listener.domain;

import java.math.BigDecimal;
import java.util.Date;
import java.util.Map;

/**
 * @Author: ext.huwei51
 * @Version: V1.0
 * @Date: 2025/10/31 10:01
 * @FileEffect[功能描述]:
 */
public class RefundMqEntity  implements java.io.Serializable {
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


    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getCustomerId() {
        return customerId;
    }

    public void setCustomerId(String customerId) {
        this.customerId = customerId;
    }

    public String getPhoneNumber() {
        return phoneNumber;
    }

    public void setPhoneNumber(String phoneNumber) {
        this.phoneNumber = phoneNumber;
    }

    public String getRequestPerson() {
        return requestPerson;
    }

    public void setRequestPerson(String requestPerson) {
        this.requestPerson = requestPerson;
    }

    public String getRequestPersonName() {
        return requestPersonName;
    }

    public void setRequestPersonName(String requestPersonName) {
        this.requestPersonName = requestPersonName;
    }

    public Date getRequestDate() {
        return requestDate;
    }

    public void setRequestDate(Date requestDate) {
        this.requestDate = requestDate;
    }

    public String getRequestReason() {
        return requestReason;
    }

    public void setRequestReason(String requestReason) {
        this.requestReason = requestReason;
    }

    public String getOrderId() {
        return orderId;
    }

    public void setOrderId(String orderId) {
        this.orderId = orderId;
    }

    public Integer getRefundType() {
        return refundType;
    }

    public void setRefundType(Integer refundType) {
        this.refundType = refundType;
    }

    public Integer getRefundStatus() {
        return refundStatus;
    }

    public void setRefundStatus(Integer refundStatus) {
        this.refundStatus = refundStatus;
    }

    public BigDecimal getRefundAmount() {
        return refundAmount;
    }

    public void setRefundAmount(BigDecimal refundAmount) {
        this.refundAmount = refundAmount;
    }

    public Integer getRefundReason() {
        return refundReason;
    }

    public void setRefundReason(Integer refundReason) {
        this.refundReason = refundReason;
    }

    public Map<String, Object> getExt() {
        return ext;
    }

    public void setExt(Map<String, Object> ext) {
        this.ext = ext;
    }
}
