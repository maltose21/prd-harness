package com.jd.fin.pointmall.infra.rights.erp.dataobject;

import lombok.Data;

import java.util.List;

@Data
public class JingBeanCostDetailDTO {
    private String skuId;
    private List<CostDetail> costDetail;

    @Data
    public static class CostDetail {
        private String deptName;
        private Integer jingbeanAmount;
    }
}
