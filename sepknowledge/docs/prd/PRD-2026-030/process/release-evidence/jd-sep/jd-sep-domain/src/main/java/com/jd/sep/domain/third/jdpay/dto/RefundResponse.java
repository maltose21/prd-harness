package com.jd.sep.domain.third.jdpay.dto;

import com.jd.jr.pay.gate.signature.vo.JdPayBaseResponse;
import com.jd.sep.domain.third.jdpay.enums.JdPayTradeType;


public class RefundResponse extends JdPayBaseResponse {

	/**
	 * 
	 */
	private static final long serialVersionUID = 1L;

	private String tradeNum;

	private String oTradeNum;

	private String amount;

	private String currency;

	private String tradeTime;

	private Integer status;

	private String note;

	private Integer tradeType;

	/**
	 * @return the note
	 */
	public String getNote() {
		return note;
	}

	/**
	 * @param note
	 *            the note to set
	 */
	public void setNote(String note) {
		this.note = note;
	}

	/**
	 * @return the tradeNum
	 */
	public String getTradeNum() {
		return tradeNum;
	}

	/**
	 * @param tradeNum
	 *            the tradeNum to set
	 */
	public void setTradeNum(String tradeNum) {
		this.tradeNum = tradeNum;
	}

	/**
	 * @return the oTradeNum
	 */
	public String getoTradeNum() {
		return oTradeNum;
	}

	/**
	 * @param oTradeNum
	 *            the oTradeNum to set
	 */
	public void setoTradeNum(String oTradeNum) {
		this.oTradeNum = oTradeNum;
	}

	/**
	 * @return the amount
	 */
	public String getAmount() {
		return amount;
	}

	/**
	 * @param amount
	 *            the amount to set
	 */
	public void setAmount(String amount) {
		this.amount = amount;
	}

	/**
	 * @return the currency
	 */
	public String getCurrency() {
		return currency;
	}

	/**
	 * @param currency
	 *            the currency to set
	 */
	public void setCurrency(String currency) {
		this.currency = currency;
	}

	/**
	 * @return the tradeTime
	 */
	public String getTradeTime() {
		return tradeTime;
	}

	/**
	 * @param tradeTime
	 *            the tradeTime to set
	 */
	public void setTradeTime(String tradeTime) {
		this.tradeTime = tradeTime;
	}

	/**
	 * @return the status
	 */
	public Integer getStatus() {
		return status;
	}

	/**
	 * @param status
	 *            the status to set
	 */
	public void setStatus(Integer status) {
		this.status = status;
	}

	public Integer getTradeType() {
		return tradeType;
	}

	public void setTradeType(Integer tradeType) {
		this.tradeType = tradeType;
	}

	/**
	 * @Title:        toString 
	 * @Description:  TODO(这里用一句话描述这个方法的作用) 
	 * @param:        @return    
	 * @throws 
	 * @author       mythling
	 * @Date          2016年4月25日 下午8:17:59 
	 */
	@Override
	public String toString() {
		return "RefundResponse [tradeNum=" + tradeNum + ", oTradeNum=" + oTradeNum + ", amount=" + amount + ", currency="
				+ currency + ", tradeTime=" + tradeTime + ", status=" + status + ", note=" + note + ", getVersion()="
				+ getVersion() + ", getMerchant()=" + getMerchant() + ", getResult()=" + getResult() + "]";
	}

	

	
}
