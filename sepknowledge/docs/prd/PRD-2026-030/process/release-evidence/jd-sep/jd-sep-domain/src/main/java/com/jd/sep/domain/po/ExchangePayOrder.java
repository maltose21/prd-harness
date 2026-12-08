/*
 * Powered By []
 * Web Site: 
 * 
 */

package com.jd.sep.domain.po;

import lombok.Data;
import java.io.Serializable;
import org.springframework.format.annotation.DateTimeFormat;
import java.util.Date;


/**
 * @author  c.z
 * @version 1.0
 * @since 1.0
 */
@Data
public class ExchangePayOrder implements Serializable {
private static final long serialVersionUID = -6428021974143332187L;

	/**
	 * id
	 */
	private Long id;

	/**
	 * 业务类型
	 */
	private Integer businessType;

	/**
	 * 兑换单id
	 */
	private Long exchangeId;

	/**
	 * 渠道订单id
	 */
	private String channelOrderId;

	/**
	 * 源交易号(创建支付订单)，退款和撤销时需要
	 */
	private String otradeNum;

	/**
	 * 支付渠道：1-京东、2-微信
	 */
	private Integer payChannel;

	/**
	 * 金额,分
	 */
	private Long payAmount;

	/**
	 * 订单状态，0-待支付、1-已支付、2-支付失败、3-待撤销、4-已撤销、5-撤销失败、6-待退款、7-已退款、8-退款失败、9-退款失败,可重试、10-订单支付超时、99-未知
	 */
	private Integer payOrderStatus;

	/**
	 * 订单生成时间，格式为“yyyyMMddHHmmss”
	 */
	private String tradeTime;

	/**
	 * 交易完成的时间
	 */
	@DateTimeFormat(pattern = "yyyy-MM-dd HH:mm:ss")
	private Date finishTime;

	/**
	 * 支付过期时间
	 */
	@DateTimeFormat(pattern = "yyyy-MM-dd HH:mm:ss")
	private Date payExpireTime;

	/**
	 * Erp订单支付链接
	 */
	private String erpOrderPayUrl;

	/**
	 * 创建时间
	 */
	@DateTimeFormat(pattern = "yyyy-MM-dd HH:mm:ss")
	private Date created;

	/**
	 * 创建人
	 */
	private String createdBy;

	/**
	 * 更新时间
	 */
	@DateTimeFormat(pattern = "yyyy-MM-dd HH:mm:ss")
	private Date modified;

	/**
	 * 修改人
	 */
	private String modifiedBy;

	/**
	 * 有效状态
	 */
	private Integer yn;

	/**
	 * 是否支持0元单 true支持 false不支持
	 */
	private boolean zeroOrderSupport;
}




