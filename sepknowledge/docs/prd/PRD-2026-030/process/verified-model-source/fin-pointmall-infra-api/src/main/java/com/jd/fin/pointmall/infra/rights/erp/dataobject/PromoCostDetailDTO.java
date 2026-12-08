package com.jd.fin.pointmall.infra.rights.erp.dataobject;


import lombok.Data;

import java.util.List;

@Data
public class PromoCostDetailDTO {
    private String skuId;
    private List<CostDetail> costDetail;

    @Data
    public static class CostDetail {
        private String deptName;
        private String costAmount;
    }
}
