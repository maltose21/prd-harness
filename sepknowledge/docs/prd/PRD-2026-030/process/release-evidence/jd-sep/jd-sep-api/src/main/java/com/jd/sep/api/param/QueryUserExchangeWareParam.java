package com.jd.sep.api.param;

import com.jd.sep.api.param.base.BaseParam;

import java.io.Serializable;
import java.util.List;

public class QueryUserExchangeWareParam extends BaseParam implements Serializable {

    private static final long serialVersionUID = 1835070634932526465L;

    // 外部业务类型
    private String userPin;
    // 商品业务Id，从活动商品列表的返回值中获取
    private List<UserExchangeWareParam> wares;


    public String getUserPin() {
        return userPin;
    }

    public void setUserPin(String userPin) {
        this.userPin = userPin;
    }

    public List<UserExchangeWareParam> getWares() {
        return wares;
    }

    public void setWares(List<UserExchangeWareParam> wares) {
        this.wares = wares;
    }
}
