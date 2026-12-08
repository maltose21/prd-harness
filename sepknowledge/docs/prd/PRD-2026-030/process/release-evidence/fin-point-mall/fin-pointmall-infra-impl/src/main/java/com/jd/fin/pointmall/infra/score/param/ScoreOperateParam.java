package com.jd.fin.pointmall.infra.score.param;

import com.jd.tp.common.masterdata.UniformBizInfo;

import java.io.Serializable;
import java.util.Date;

/**
 * 积分新增，扣减，回滚操作
 */
public class ScoreOperateParam<T extends ScoreSupplierParam> implements Serializable {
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
        return "ScoreOperateParam{" +
                "scoreBasicParam=" + scoreBasicParam +
                ", uuid='" + uuid + '\'' +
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
