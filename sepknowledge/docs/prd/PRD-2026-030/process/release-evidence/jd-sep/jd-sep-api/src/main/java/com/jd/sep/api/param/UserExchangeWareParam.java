package com.jd.sep.api.param;

/**
 * UserExchangeWareParam
 *
 * @author wangxianghui6
 * @date 2022/4/24 1:04 PM
 */
public class UserExchangeWareParam {

    private String wareBusinessId;

    private Integer exchangeWareType = 1;

    public String getWareBusinessId() {
        return wareBusinessId;
    }

    public void setWareBusinessId(String wareBusinessId) {
        this.wareBusinessId = wareBusinessId;
    }

    public Integer getExchangeWareType() {
        return exchangeWareType;
    }

    public void setExchangeWareType(Integer exchangeWareType) {
        this.exchangeWareType = exchangeWareType;
    }
}
