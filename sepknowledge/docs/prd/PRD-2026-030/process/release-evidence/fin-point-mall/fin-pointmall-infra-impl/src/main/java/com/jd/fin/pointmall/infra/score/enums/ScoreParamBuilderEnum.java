package com.jd.fin.pointmall.infra.score.enums;

import java.util.Arrays;

public enum ScoreParamBuilderEnum {

    /**
     * http
     */
    HTTP("scoreHttpParamBuilder", "Http配置方式", "httpScoreSupplier"),
    /**
     * jsf
     */
    JSF("scoreJsfParamBuilder", "JSF配置方式", "jsfScoreSupplier"),
    /**
     * 积分中台
     */
    POINTS("scorePointsParamBuilder", "积分中台", "pointsScoreSupplier"),
    /**
     * crm
     */
    CRM("scoreCrmParamBuilder", "CRM", "crmScoreSupplier"),
    /**
     * 万家
     */
    WANJIA("scoreWanJiaParamBuilder", "万家", "wanjiaScoreSupplier");

    ScoreParamBuilderEnum(String bean, String desc, String supplier) {
        this.bean = bean;
        this.desc = desc;
        this.supplier = supplier;
    }

    private String bean;

    private String desc;

    private String supplier;

    public static ScoreParamBuilderEnum getEnumBySupplier(String supplier) {
        return Arrays.stream(ScoreParamBuilderEnum.values())
                .filter(scoreParamBuilderEnum -> scoreParamBuilderEnum.getSupplier().equals(supplier))
                .findFirst()
                .orElseThrow(() -> new RuntimeException(String.format("ScoreParamBuilderEnum with %s not exists", supplier)));
    }

    public String getBean() {
        return bean;
    }

    public String getDesc() {
        return desc;
    }

    public String getSupplier() {
        return supplier;
    }
}
