package com.jd.sep.domain.third.jdpay.enums;

import java.util.Arrays;
import java.util.Objects;

public enum JdPayRefundStatus {
    /**
     * 处理中
     */
    PROCESSING("处理中", 0),
    /**
     * 成功
     */
    SUCCESS("成功", 1),
    /**
     * 失败并重试
     */
    FAIL_AND_RETRY("失败并重试", 2),
    /**
     * 失败
     */
    FAIL("失败", 3);

    private Integer code;
    private String name;

    JdPayRefundStatus(String name, Integer code) {
        this.code = code;
        this.name = name;
    }

    public Integer getCode() {
        return code;
    }

    public String getName() {
        return name;
    }

    public static JdPayRefundStatus codeOf(Integer code) {
        return Arrays.stream(JdPayRefundStatus.values())
                .filter(status -> Objects.equals(status.getCode(), code))
                .findAny()
                .orElse(null);
    }

}
