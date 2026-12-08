package com.jd.fin.pointmall.domain.exchange.bo;

import com.jd.fin.pointmall.enums.ExchangeOperateTypeEnum;
import com.jd.fin.pointmall.enums.OperateStatusEnum;
import com.jd.fin.pointmall.enums.YnEnum;
import org.springframework.util.CollectionUtils;

import java.util.Date;
import java.util.List;
import java.util.Objects;
import java.util.stream.Collectors;

public class ExchangeOrderOperateBO {

    /**
     * id
     */
    private String id;

    /**
     * 兑换单编号
     */
    private String exchangeOrderId;

    /**
     * 用户pin
     */
    private String userPin;

    /**
     * 店铺id
     */
    private Integer shopId;

    /**
     * 请求id，用作幂等字段
     */
    private String requestId;

    /**
     * 操作类型
     */
    private ExchangeOperateTypeEnum operateType;

    /**
     * 操作时间
     */
    private Date operateTime;

    /**
     * 操作用户
     */
    private String operateUser;

    /**
     * 操作参数
     */
    private String operateParam;

    /**
     * 操作结果
     */
    private String operateResult;

    /**
     * 失败原因错误码
     */
    private String errorCode;

    /**
     * 失败原因描述
     */
    private String errorDesc;

    /**
     * 状态
     */
    private OperateStatusEnum status;

    /**
     * 有效状态
     */
    private YnEnum yn;

    /**
     * 创建时间
     */
    private Date created;

    /**
     * 创建人
     */
    private String createdBy;

    /**
     * 更新时间
     */
    private Date modified;

    /**
     * 修改人
     */
    private String modifiedBy;


    public ExchangeOrderOperateBO() {
    }

    public String getId() {
        return id;
    }

    public void setId(String id) {
        this.id = id;
    }

    public String getExchangeOrderId() {
        return exchangeOrderId;
    }

    public void setExchangeOrderId(String exchangeOrderId) {
        this.exchangeOrderId = exchangeOrderId;
    }

    public String getUserPin() {
        return userPin;
    }

    public void setUserPin(String userPin) {
        this.userPin = userPin;
    }

    public Integer getShopId() {
        return shopId;
    }

    public void setShopId(Integer shopId) {
        this.shopId = shopId;
    }

    public String getRequestId() {
        return requestId;
    }

    public void setRequestId(String requestId) {
        this.requestId = requestId;
    }

    public ExchangeOperateTypeEnum getOperateType() {
        return operateType;
    }

    public void setOperateType(ExchangeOperateTypeEnum operateType) {
        this.operateType = operateType;
    }

    public Date getOperateTime() {
        return operateTime;
    }

    public void setOperateTime(Date operateTime) {
        this.operateTime = operateTime;
    }

    public String getOperateUser() {
        return operateUser;
    }

    public void setOperateUser(String operateUser) {
        this.operateUser = operateUser;
    }

    public String getOperateParam() {
        return operateParam;
    }

    public void setOperateParam(String operateParam) {
        this.operateParam = operateParam;
    }

    public String getOperateResult() {
        return operateResult;
    }

    public void setOperateResult(String operateResult) {
        this.operateResult = operateResult;
    }

    public String getErrorCode() {
        return errorCode;
    }

    public void setErrorCode(String errorCode) {
        this.errorCode = errorCode;
    }

    public String getErrorDesc() {
        return errorDesc;
    }

    public void setErrorDesc(String errorDesc) {
        this.errorDesc = errorDesc;
    }

    public OperateStatusEnum getStatus() {
        return status;
    }

    public void setStatus(OperateStatusEnum status) {
        this.status = status;
    }

    public YnEnum getYn() {
        return yn;
    }

    public void setYn(YnEnum yn) {
        this.yn = yn;
    }

    public Date getCreated() {
        return created;
    }

    public void setCreated(Date created) {
        this.created = created;
    }

    public String getCreatedBy() {
        return createdBy;
    }

    public void setCreatedBy(String createdBy) {
        this.createdBy = createdBy;
    }

    public Date getModified() {
        return modified;
    }

    public void setModified(Date modified) {
        this.modified = modified;
    }

    public String getModifiedBy() {
        return modifiedBy;
    }

    public void setModifiedBy(String modifiedBy) {
        this.modifiedBy = modifiedBy;
    }


    public  boolean isSaveExchangeOrder() {
        return this.operateType == ExchangeOperateTypeEnum.SAVE_EXCHANGE_ORDER;
    }


    public static ExchangeOrderOperateBO querySaveExchangeOrderOperate(List<ExchangeOrderOperateBO> operates) {

        if (CollectionUtils.isEmpty(operates)) {
            throw new RuntimeException("operates can not be null or empty");
        }
        List<ExchangeOrderOperateBO> list =  operates.stream()
                .filter(Objects::nonNull)
                .filter(ExchangeOrderOperateBO::isSaveExchangeOrder)
                .collect(Collectors.toList());
        if (CollectionUtils.isEmpty(list)) {
            throw new RuntimeException("saveExchangeOrderOperate can not found");
        }
        if (list.size() > 1) {
            throw new RuntimeException("saveExchangeOrderOperate has more than one");
        }
        return list.get(0);
    }
}
