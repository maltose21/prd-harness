package com.jd.fin.pointmall.infra.score.param;

import com.jd.tp.common.masterdata.UniformBizInfo;

import java.io.Serializable;
import java.util.Date;


public class ScoreRollBackParam<T extends ScoreSupplierParam> implements Serializable {
    private static final long serialVersionUID = 674020184079809236L;

    /**
     * 积分租户配置信息
     */
    private ScoreBasicParam<T> scoreBasicParam;

    /**
     * uuid-请求唯一标识
     */
    private String uuid;

    /**
     * rollBackUuid--请求唯一标识[回滚]
     */
    private String rollBackUuid;

    /**
     * 原积分数（回滚逆向时需要）
     */
    private Integer oldScore;

    /**
     * 操作处理积分数
     */
    private Integer operateScore;

    /**
     * 操作备注
     */
    private String operateRemark;

    /**
     * 操作类型: 1扣减 2增加
     */
    private Integer operateType;

    /**
     * 业务扩展字段1
     */
    private String businessBill1;

    /**
     * 业务扩展字段2
     */
    private String businessBill2;

    /**
     * 创建时间
     */
    private Date createDate;

    /**
     * 四要素
     */
    private UniformBizInfo uniformBizInfo;

    public ScoreBasicParam<T> getScoreBasicParam() {
        return scoreBasicParam;
    }

    public void setScoreBasicParam(ScoreBasicParam<T> scoreBasicParam) {
        this.scoreBasicParam = scoreBasicParam;
    }

    public String getUuid() {
        return uuid;
    }

    public void setUuid(String uuid) {
        this.uuid = uuid;
    }

    public String getRollBackUuid() {
        return rollBackUuid;
    }

    public void setRollBackUuid(String rollBackUuid) {
        this.rollBackUuid = rollBackUuid;
    }

    public Integer getOldScore() {
        return oldScore;
    }

    public void setOldScore(Integer oldScore) {
        this.oldScore = oldScore;
    }

    public Integer getOperateScore() {
        return operateScore;
    }

    public void setOperateScore(Integer operateScore) {
        this.operateScore = operateScore;
    }

    public String getOperateRemark() {
        return operateRemark;
    }

    public void setOperateRemark(String operateRemark) {
        this.operateRemark = operateRemark;
    }

    public Integer getOperateType() {
        return operateType;
    }

    public void setOperateType(Integer operateType) {
        this.operateType = operateType;
    }

    public String getBusinessBill1() {
        return businessBill1;
    }

    public void setBusinessBill1(String businessBill1) {
        this.businessBill1 = businessBill1;
    }

    public String getBusinessBill2() {
        return businessBill2;
    }

    public void setBusinessBill2(String businessBill2) {
        this.businessBill2 = businessBill2;
    }

    public Date getCreateDate() {
        return createDate;
    }

    public void setCreateDate(Date createDate) {
        this.createDate = createDate;
    }

    public UniformBizInfo getUniformBizInfo() {
        return uniformBizInfo;
    }

    public void setUniformBizInfo(UniformBizInfo uniformBizInfo) {
        this.uniformBizInfo = uniformBizInfo;
    }

    @Override
    public String toString() {
        return "ScoreRollBackParam{" +
                "scoreBasicParam=" + scoreBasicParam +
                ", uuid='" + uuid + '\'' +
                ", rollBackUuid='" + rollBackUuid + '\'' +
                ", oldScore=" + oldScore +
                ", operateScore=" + operateScore +
                ", operateRemark='" + operateRemark + '\'' +
                ", operateType=" + operateType +
                ", businessBill1='" + businessBill1 + '\'' +
                ", businessBill2='" + businessBill2 + '\'' +
                ", createDate=" + createDate +
                ", uniformBizInfo=" + uniformBizInfo +
                '}';
    }
}
