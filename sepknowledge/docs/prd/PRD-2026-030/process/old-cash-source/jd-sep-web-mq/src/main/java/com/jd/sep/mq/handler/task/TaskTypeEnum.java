package com.jd.sep.mq.handler.task;

import lombok.AllArgsConstructor;
import lombok.Getter;

/**
 * tasktype enum
 *
 * @author huangjinzhao
 * @date 2022/8/19 10:59
 * @since V1.0
 */
@AllArgsConstructor
public enum TaskTypeEnum {
  BROWSE_TASK(4, "浏览任务"),

  PURCHASE_TASK(5, "加购任务"),

  SUBSCRIBE_TASK(6, "预约任务"),

  FOLLOW_TASK(7, "关注任务"),

  BRAND_MEMBERSHIP(8, "品牌入会"),

  FOLLOW_CHANNEL(12, "关注频道页");

  @Getter final Integer code;

  @Getter final String value;
}
