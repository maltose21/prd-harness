package com.jd.fin.pointmall.infra.right.gateway.impl;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import com.alibaba.fastjson.TypeReference;
import com.jd.component.donglog.log.DongLogger;
import com.jd.fin.pointmall.constants.UmpConstant;
import com.jd.fin.pointmall.domain.exchange.constant.Constants;
import com.jd.fin.pointmall.enums.*;
import com.jd.fin.pointmall.exception.BizExceptionFactory;
import com.jd.fin.pointmall.infra.common.DeviceInfo;
import com.jd.fin.pointmall.infra.ducc.gateway.DuccGateway;
import com.jd.fin.pointmall.infra.rights.erp.dataobject.*;
import com.jd.fin.pointmall.infra.rights.erp.gateway.JdPassSubmitOrderGateway;
import com.jd.fin.pointmall.infra.vsc.util.IpUtil;
import com.jd.jsf.gd.error.ClientTimeoutException;
import com.jd.tp.common.masterdata.UniformBizInfo;
import com.jd.tp.common.masterdata.UniformBizInfoBuilder;
import com.jd.trade2.base.export.biztag.VerticalTag;
import com.jd.trade2.base.export.identity.IdentityInfoParam;
import com.jd.trade2.base.export.identity.systeminfo.SystemInfo;
import com.jd.trade2.base.export.identity.tag.RequestTagParam;
import com.jd.trade2.base.export.model.adapter.AdapterManagerImpl;
import com.jd.trade2.base.export.model.domain.DomainCollectionDTO;
import com.jd.trade2.base.export.model.domain.DomainCollectionParam;
import com.jd.trade2.base.export.relation.BasketRelation;
import com.jd.trade2.base.export.relation.BundleRelation;
import com.jd.trade2.base.export.relation.OrderRelation;
import com.jd.trade2.base.export.relation.Relation;
import com.jd.trade2.base.export.result.Result;
import com.jd.trade2.base.export.sendpay.SendPay;
import com.jd.trade2.base.export.sign.SignParam;
import com.jd.trade2.base.export.transfer.SendPayBitEnum;
import com.jd.trade2.core.description.trade.trade.TradeCodeDesc;
import com.jd.trade2.core.domain.address.export.param.AbstractAddressItemParam;
import com.jd.trade2.core.domain.address.export.param.AddressCollectionParam;
import com.jd.trade2.core.domain.address.export.param.DefaultAddressItemParam;
import com.jd.trade2.core.domain.amount.export.dto.model.AmountCollectionDTO;
import com.jd.trade2.core.domain.amount.export.param.model.AmountCollectionParam;
import com.jd.trade2.core.domain.coupon.export.param.model.AbstractCouponItemParam;
import com.jd.trade2.core.domain.coupon.export.param.model.CouponCollectionParam;
import com.jd.trade2.core.domain.coupon.export.param.model.DefaultCouponItemParam;
import com.jd.trade2.core.domain.freight.export.param.model.AbstractFreightItemParam;
import com.jd.trade2.core.domain.freight.export.param.model.DefaultFreightItemParam;
import com.jd.trade2.core.domain.freight.export.param.model.FreightCollectionParam;
import com.jd.trade2.core.domain.invoice.export.enums.InvoiceTypeEnum;
import com.jd.trade2.core.domain.invoice.export.param.model.AbstractInvoiceItemParam;
import com.jd.trade2.core.domain.invoice.export.param.model.InvoiceCollectionParam;
import com.jd.trade2.core.domain.invoice.export.param.model.normalinvoice.NormalInvoiceItemParam;
import com.jd.trade2.core.domain.order.export.dto.model.OrderCollectionDTO;
import com.jd.trade2.core.domain.order.export.param.model.AbstractOrderItemParam;
import com.jd.trade2.core.domain.order.export.param.model.DefaultOrderItemParam;
import com.jd.trade2.core.domain.order.export.param.model.OrderCollectionParam;
import com.jd.trade2.core.domain.price.export.param.model.AbstractPriceItemParam;
import com.jd.trade2.core.domain.price.export.param.model.DefaultPriceItemParam;
import com.jd.trade2.core.domain.price.export.param.model.PriceCollectionParam;
import com.jd.trade2.core.domain.product.export.param.AbstractProductItemParam;
import com.jd.trade2.core.domain.product.export.param.DefaultProductItemParam;
import com.jd.trade2.core.domain.product.export.param.ProductCollectionParam;
import com.jd.trade2.core.domain.promotion.export.param.AbstractPromotionItemParam;
import com.jd.trade2.core.domain.promotion.export.param.PromotionCollectionParam;
import com.jd.trade2.core.domain.promotion.export.param.general.DefaultPromotionItemParam;
import com.jd.trade2.core.domain.promotion.export.param.part.PromotionShoppingItemPartParam;
import com.jd.trade2.core.domain.quantity.export.param.model.AbstractQuantityItemParam;
import com.jd.trade2.core.domain.quantity.export.param.model.DefaultQuantityItemParam;
import com.jd.trade2.core.domain.quantity.export.param.model.QuantityCollectionParam;
import com.jd.trade2.core.domain.shoppinglist.export.enums.ItemTypeEnum;
import com.jd.trade2.core.domain.shoppinglist.export.param.model.AbstractShoppingItemParam;
import com.jd.trade2.core.domain.shoppinglist.export.param.model.DefaultShoppingItemParam;
import com.jd.trade2.core.domain.shoppinglist.export.param.model.ShoppingListCollectionParam;
import com.jd.trade2.core.domain.tax.export.param.model.AbstractTaxItemParam;
import com.jd.trade2.core.domain.tax.export.param.model.DefaultTaxItemParam;
import com.jd.trade2.core.domain.tax.export.param.model.TaxCollectionParam;
import com.jd.trade2.core.domain.terminal.export.adapter.param.AbstractTerminalItemParam;
import com.jd.trade2.core.domain.terminal.export.adapter.param.DefaultTerminalItemParam;
import com.jd.trade2.core.domain.terminal.export.adapter.param.TerminalCollectionParam;
import com.jd.trade2.core.domain.trade.export.param.TradeCollectionParam;
import com.jd.trade2.core.export.param.submit.SubmitOrderParam;
import com.jd.trade2.core.export.result.submit.SubmitOrderResult;
import com.jd.trade2.core.export.service.SubmitOrderExportService;
import com.jd.trade2.horizontal.base.domain.product.export.param.decorator.item.HJBProductItemAttrDecoratorParam;
import com.jd.trade2.vertical.tool.ParseTool;
import com.jd.ump.profiler.CallerInfo;
import com.jd.ump.profiler.proxy.Profiler;
import org.apache.commons.collections.CollectionUtils;
import org.apache.commons.lang3.StringUtils;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;
import org.springframework.util.Assert;

import javax.annotation.Resource;
import java.math.BigDecimal;
import java.util.*;

@Component
public class JdPassSubmitOrderGatewayImpl implements JdPassSubmitOrderGateway {
    private static final DongLogger log = DongLogger.getLogger(JdPassSubmitOrderGatewayImpl.class);


    public static final String JMI_GENERAL_TRADE = "jmi-general-trade";
    public static final String SDK_VERSION = "1.0.1-SNAPSHOT";
    public static final String LANGUAGE_CODE = "zh";
    public static final String COUNTRY_CODE = "CN";
    public static final String CURRENCY_CODE = "CNY";
    public static final String TIMEZONE_OFFSET = "GMT+8";
    public static final int TENANT_ID = 1024;
    public static final String COUPON_HAS_BEEN_USED_ERROR_CODE = "HJB-DM@101710-CD@2.300003";
    public static final String PAAS_CREATE_ORDER_NO_STOCK = "C-DM@1013-CD@2.500101";
    public static final String VERTICAL_TAG_CHILD_IDENTITY_PLUS = "cn_retail_sep_plus";

    /**
     * 代表SOP（Sale On POP）
     */
    private static String ORDER_TYPE = "22";

    /**
     * 通用下单分配的业务号，非积分商城店铺id
     */
    private static Integer BUSINESS_TYPE = 100887;

    /**
     * 京东商城
     */
    private static String ORG_TYPE = "2";


    private Map<String, String> freightTypeMap = new HashMap<>();


    @Value("${sep.soa.system.name}")
    private String systemName;

    /**
     * 代表H5 WEB
     */
    private static Integer USER_AGENT_ID = 1;

    /**
     * 代表主站
     */
    private static String BUID = "301";

    {
        freightTypeMap.put(OrderSubTypeEnum.ERP_POP.getCode(), "1000");
        freightTypeMap.put(OrderSubTypeEnum.ERP_SELF.getCode(), "10");
    }

    @Resource
    private SubmitOrderExportService submitOrderExportService;

    @Resource
    private DuccGateway duccGateway;


    @Override
    public SubmitPaasOrderResult createPaasErpOrder(SubmitPassOrderParam param) {
        IdentityInfoParam identityInfoParam = buildIdentityInfoParam(param.getUserAgentId());
        SubmitOrderParam submitOrderParam = buildSubmitOrderParam(param);

        String exchangeOrderId = param.getExchangeOrderId();
        String businessType = param.getBusinessType();
        String businessName = param.getBusinessName();


        CallerInfo info = null;
        Result<com.jd.trade2.core.export.result.submit.SubmitOrderResult> submitOrderResultResult = null;
        try {
            info = Profiler.registerInfo(UmpConstant.JD_PAAS_ERP_CREATE_ERP_ORDER, UmpConstant.JD_SEP_SOA, false, true);
            log.info("【京东内单:{}】 submitOrderExportService.submitOrder identityInfoParam:{} submitOrderParam:{}",
                    exchangeOrderId, JSONObject.toJSONString(identityInfoParam), JSONObject.toJSONString(submitOrderParam));
            submitOrderResultResult = submitOrderExportService.submitOrder(identityInfoParam, submitOrderParam);
            log.info("【京东内单:{}】 submitOrderExportService.submitOrder result:{}", exchangeOrderId, JSONObject.toJSONString(submitOrderResultResult));
        } catch (Throwable e) {
            if (e instanceof ClientTimeoutException || e.getCause() instanceof ClientTimeoutException) {
                log.error("【京东内单:{}】通用下单，调用超时!", exchangeOrderId, e);
                throw BizExceptionFactory.build(ResultCodeEnum.ERROR_CODE_INVOKE_SERVICE_EXCEPTION);
            }
            Profiler.functionError(info);
            log.error("【京东内单:{}】通用下单，调用报错!", exchangeOrderId, e);
        } finally {
            Profiler.registerInfoEnd(info);
        }

        SubmitPaasOrderResult submitPaasOrderResult = new SubmitPaasOrderResult();
        if (Objects.isNull(submitOrderResultResult) || !TradeCodeDesc.SUCCESS.getFullCode().equals(submitOrderResultResult.getResultCode())) {
            submitPaasOrderResult.setSuccess(false);
            String errorMsg = "";
            if (Objects.nonNull(submitOrderResultResult)) {
                submitPaasOrderResult.setResultCode(submitOrderResultResult.getResultCode());
                submitPaasOrderResult.setMessage(submitOrderResultResult.getMessage());
                submitPaasOrderResult.setHelpMessage(submitOrderResultResult.getHelpMessage());
                errorMsg = String.format("【京东内单:%s】paas通用下单失败 businessType:%s, businessName: %s, message: %s, helpMessage: %s, resultCode: %s",
                        exchangeOrderId, businessType, businessName, submitOrderResultResult.getMessage(), submitOrderResultResult.getHelpMessage(), submitOrderResultResult.getResultCode());
            } else {
                errorMsg = String.format("【京东内单:%s】paas通用下单失败 businessType:%s, businessName: %s, submitOrderResultResult is null",
                        exchangeOrderId, businessType, businessName);
            }
            Profiler.businessAlarm(UmpConstant.JD_PAAS_ERP_CREATE_ERP_ORDER_BUSINESS_ALARM,
                    System.currentTimeMillis(),
                    errorMsg);

            log.error(errorMsg);

        } else {
            // 解析结果
            SubmitOrderResult resultInfo = submitOrderResultResult.getResultInfo();
            List<DomainCollectionDTO> domainCollectionDTOS = resultInfo.getDomainCollectionDTOs();
            ParseTool parseTool = new ParseTool(domainCollectionDTOS);
            // 获取订单数据
            OrderCollectionDTO orderCollectionDTO = parseTool.getCollectionDTO(OrderCollectionDTO.class);
            // 获取订单号
            String orderId = orderCollectionDTO.getChildList().get(0).getOrderId();
            // 获取金额数据
            AmountCollectionDTO amountCollectionDTO = parseTool.getCollectionDTO(AmountCollectionDTO.class);
            // 获取订单应付金额
            BigDecimal factOrderAmount = amountCollectionDTO.getFactOrderAmount();
            submitPaasOrderResult.setOrderId(orderId);
            submitPaasOrderResult.setFactOrderAmount(factOrderAmount);
            submitPaasOrderResult.setSuccess(true);
            submitPaasOrderResult.setResultCode(submitOrderResultResult.getResultCode());
            submitPaasOrderResult.setMessage(submitOrderResultResult.getMessage());
            submitPaasOrderResult.setHelpMessage(submitOrderResultResult.getHelpMessage());
            log.info("【erp订单:{}】 submitPaasOrderResult:{}", exchangeOrderId, JSON.toJSONString(submitPaasOrderResult));
        }
        return submitPaasOrderResult;
    }

    private SubmitOrderParam buildSubmitOrderParam(SubmitPassOrderParam param) {
        List<String> couponIds = param.getCouponIds();
        String userPin = param.getUserPin();
        String userIp = param.getUserIp();
        DeviceInfo deviceInfo = param.getDeviceInfo();
        Integer activityType = param.getActivityType();
        Integer zeroOrder = param.getZeroOrder();
        Integer quantity = param.getQuantity();
        BigDecimal payAmount = param.getPayAmount();

        SubmitOrderParam submitOrderParam = new SubmitOrderParam();
        // 构建整体的relation（关系表），默认一个子单一个包裹
        // 这里的uuid建议使用orderguid、使用pin的hashCode
        Relation relation = new Relation(String.valueOf(userPin.hashCode()));
        OrderRelation order = new OrderRelation();
        BasketRelation basket = new BasketRelation();
        BundleRelation bundle = new BundleRelation();


        // 绑定订单与子单的关系
        relation.putBasketToOrder(order, basket);
        // 绑定子单与包裹的关系
        relation.putBundleToBasket(basket, bundle);

        log.info("buildSubmitOrderParam param:{}", JSONObject.toJSONString(param));

        // sign Param
        SignParam signParam = new SignParam();
        signParam.setPin(userPin);

        // 构建各个域的数据
        List<DomainCollectionParam> domainCollectionParams = new ArrayList<>();
        // 地址域参数
        addAddressParam(param, domainCollectionParams, relation, basket);
        // 终端
        addTerminalParam(userIp, domainCollectionParams, relation, deviceInfo);
        // 清单
        AbstractShoppingItemParam shoppingItemParam = addShoppingListParam(domainCollectionParams, relation, bundle);
        // 商品
        addProductParam(param, domainCollectionParams, relation, shoppingItemParam);

        if (ZeroOrderEnum.zeroOrderActivity(activityType, zeroOrder)) {
            addPriceParam(BigDecimal.ZERO, domainCollectionParams, relation, shoppingItemParam);
        }
        if (ActivityTypeEnum.isSpecPriceActivity(activityType)) {
            // 指定价格订单传入指定价格，即活动商品的兑换价
            addPriceParam(payAmount, domainCollectionParams, relation, shoppingItemParam);
        }

        // 价格
        // 数量
        addQuantityParam(quantity, domainCollectionParams, relation, shoppingItemParam);
        // 运费
        addFreightParamNew(param, domainCollectionParams, relation, shoppingItemParam);
        // 税费
        addTaxParam(param, domainCollectionParams, relation, shoppingItemParam);
        // 订单
        addOrderParam(param, domainCollectionParams, relation);
        //发票
        addInvoice(param, domainCollectionParams, relation, shoppingItemParam);
        // 优惠券
        addCouponParam(domainCollectionParams, couponIds);
        // 金额
        addAmountParam(param, domainCollectionParams);
        // 促销
        addPromotionParam(param, domainCollectionParams, relation, shoppingItemParam);

        submitOrderParam.setDomainCollectionParams(domainCollectionParams);
        submitOrderParam.setRelationParam(relation);
        submitOrderParam.setSignParam(signParam);
        return submitOrderParam;
    }
    //参考文档 https://joyspace.jd.com/pages/gL4CyS3ttfimq6Hxs4VQ
    //bplus业务组场景下，订单xml   invoice_kaipiaofangshi = 3  代表集中开 - 结算页提单时写
    private void addInvoice(SubmitPassOrderParam param, List<DomainCollectionParam> domainCollectionParams, Relation relation, AbstractShoppingItemParam shoppingItemParam) {
        Integer businessGroup = param.getBusinessGroup();
        Boolean bPinPlusBusinessGroup = duccGateway.isBpinPlusBusinessGroup(businessGroup);
        if (bPinPlusBusinessGroup){
            AbstractInvoiceItemParam invoiceItemEleNormalParam = new NormalInvoiceItemParam();
            invoiceItemEleNormalParam.setSelected(true);
            invoiceItemEleNormalParam.setSupportInvoice(true);
            invoiceItemEleNormalParam.setInvoiceType(InvoiceTypeEnum.ELE_NORMAL_INVOICE.val());
            InvoiceCollectionParam collectionParam = new InvoiceCollectionParam();
            collectionParam.addChild(invoiceItemEleNormalParam);
            // 绑定到清单上
            relation.bindToShoppingItem(invoiceItemEleNormalParam, shoppingItemParam);
            domainCollectionParams.add(collectionParam);
        }
    }

    private void addTaxParam(SubmitPassOrderParam param, List<DomainCollectionParam> domainCollectionParams,
                             Relation relation, AbstractShoppingItemParam shoppingItemParam) {
        boolean isOverseaPurchase = param.isOverseaPurchase();
        UserTaxParam userTaxParam = param.getUserTaxParam();
        // 全球购税费逻辑
        if (isOverseaPurchase) {
            if (Objects.isNull(userTaxParam) || Objects.isNull(userTaxParam.getTaxItemList())) {
                throw new RuntimeException("build paas submit tax param error: must add user tax");
            }

            TaxCollectionParam taxCollectionParam = new TaxCollectionParam();
            taxCollectionParam.setCustomerAmountFlag(true);
            for (UserTaxItemParam userTaxItemParam : userTaxParam.getTaxItemList()) {
                AbstractTaxItemParam abstractTaxItemParam = new DefaultTaxItemParam();
                abstractTaxItemParam.setTaxAmount(userTaxItemParam.getTaxAmount().toString());
                abstractTaxItemParam.setTaxType(userTaxItemParam.getTaxType().toString());
                taxCollectionParam.addChild(abstractTaxItemParam);
                // 绑定到清单上
                relation.bindToShoppingItem(abstractTaxItemParam, shoppingItemParam);
            }

            domainCollectionParams.add(taxCollectionParam);
        }
        // 如果不包邮不用传，通下会重新查询税费，这样刚好做个校验
    }

    /**
     * 构建地址域参数
     *
     * @param domainCollectionParams
     * @param relation
     * @param basket
     */
    private void addAddressParam(SubmitPassOrderParam param, List<DomainCollectionParam> domainCollectionParams, Relation relation, BasketRelation basket) {
        AddressCollectionParam addressCollectionParam = new AddressCollectionParam();
        String userAddressId = param.getUserAddressId();
        Assert.notNull(userAddressId, "user address id mut not null");
        // 地址基本信息
        AbstractAddressItemParam addressItemParam = new DefaultAddressItemParam();
        // 设置addressId
        addressItemParam.setAddressId(Long.valueOf(userAddressId));
        // 选中
        addressItemParam.setSelectedFlag(true);
        // 地址基础信息
        if (duccGateway.isVerticalTagChildEnable()) {
            addressItemParam.setAddressType("1");// 地址类型，固定传1
            addressItemParam.setAddressDetail(param.getAddressDetail());
            addressItemParam.setConsigneeName(param.getUserName());
            addressItemParam.setMobile(param.getUserPhone());
            List<Integer> list = new ArrayList<>();
            list.add(param.getProvinceId());
            list.add(param.getCityId());
            list.add(param.getCountyId());
            list.add(param.getTownId());
            // list.add(1);
            // list.add(2810);
            // list.add(51081);
            // list.add(0);
            addressItemParam.setAreaIdList(list);
        }

        // 添加地址项到地址数据里（相当于地址表插入了一条数据）
        addressCollectionParam.addChild(addressItemParam);
        // 添加地址数据到请求参数里
        domainCollectionParams.add(addressCollectionParam);
        relation.bindToBasket(addressItemParam, basket);
    }


    /**
     * 终端域参数
     *
     * @param userIp
     * @param domainCollectionParams
     * @param relation
     */
    private void addTerminalParam(String userIp, List<DomainCollectionParam> domainCollectionParams, Relation relation,
                                  DeviceInfo deviceInfoDTO) {
        TerminalCollectionParam terminalCollectionParam = new TerminalCollectionParam();
        AbstractTerminalItemParam terminalItemParam = new DefaultTerminalItemParam();
        terminalItemParam.setServerName(systemName);
        terminalItemParam.setUserIP(userIp);
        terminalItemParam.setSdkServerIp(IpUtil.getCurrentContainerIp());
        terminalItemParam.setClientSystemName(systemName);

        // 如果设备信息不为空判断是否有eid
        if (Objects.nonNull(deviceInfoDTO)) {
            // 如果eid不为空则设置eid
            String eid = deviceInfoDTO.getEid();
            if (StringUtils.isNotBlank(eid)) {
                terminalItemParam.setEid(eid);
            }
        }

        terminalCollectionParam.addChild(terminalItemParam);
        domainCollectionParams.add(terminalCollectionParam);
        relation.bindToOrder(terminalItemParam);
    }


    /**
     * 清单
     *
     * @param domainCollectionParams
     * @param relation
     * @return
     */
    private AbstractShoppingItemParam addShoppingListParam(List<DomainCollectionParam> domainCollectionParams, Relation relation, BundleRelation bundle) {
        ShoppingListCollectionParam shoppingListCollectionParam = new ShoppingListCollectionParam();
        // 构造清单 由于我们都是一单一品 仅构建一个
        AbstractShoppingItemParam shoppingItemParam = new DefaultShoppingItemParam();
        // 清单类型，1:单品；13:赠品；4：虚拟组套虚品
        shoppingItemParam.setItemType(ItemTypeEnum.MAIN_ITEM.getId());
        shoppingListCollectionParam.addChild(shoppingItemParam);
        relation.putShoppingItemToBundle(bundle, shoppingItemParam);
        domainCollectionParams.add(shoppingListCollectionParam);
        return shoppingItemParam;
    }

    /**
     * 商品域
     *
     * @param domainCollectionParams
     * @param relation
     * @param shoppingItemParam
     */
    private void addProductParam(SubmitPassOrderParam param, List<DomainCollectionParam> domainCollectionParams, Relation relation, AbstractShoppingItemParam shoppingItemParam) {
        String wareBusinessId = param.getWareBusinessId();
        ProductCollectionParam productCollectionParam = new ProductCollectionParam();
        // 构造商品
        AbstractProductItemParam productItemParam = new DefaultProductItemParam();
        productItemParam.setSkuId(wareBusinessId);
        productCollectionParam.addChild(productItemParam);
        // 活动商品中如果有促销或者京豆成本分摊，写入商品xml
        writeCostInProductXML(productItemParam, param);

        domainCollectionParams.add(productCollectionParam);
        // 绑定商品到对应的清单上
        relation.bindToShoppingItem(productItemParam, shoppingItemParam);
    }

    private void writeCostInProductXML(AbstractProductItemParam productItemParam, SubmitPassOrderParam param) {

        boolean isJingBeanBusinessGroup = duccGateway.isJingBeanBusinessGroup(param.getBusinessGroup());
        if (!isJingBeanBusinessGroup){
            log.info("非京豆通业务组，不写入成本分摊。兑换单ID={}，业务组Group={}", param.getExchangeOrderId(), param.getBusinessGroup());
            return;
        }

        HJBProductItemAttrDecoratorParam itemAttrDecoratorParam = (HJBProductItemAttrDecoratorParam) AdapterManagerImpl.getInstance()
                .getAdapter(productItemParam, HJBProductItemAttrDecoratorParam.class);
        Map<String, String> extMap = new HashMap<>();
        try {
            if (StringUtils.isNotEmpty(param.getPromoCostDetail())) {
                List<PromoCostDetailDTO> promoDetails = JSON.parseObject(param.getPromoCostDetail(), new TypeReference<List<PromoCostDetailDTO>>() {
                });
                promoDetails
                        .forEach(promo -> {
                            if (Objects.equals(promo.getSkuId(), param.getWareBusinessId())) {
                                extMap.put("promoCostDetail", JSON.toJSONString(promo.getCostDetail()));
                            }
                        });
            }
        } catch (Exception e) {
            log.error("【系统异常】促销成本分摊存入解析异常", e);
            throw e;
        }
        try {
            if (StringUtils.isNotEmpty(param.getJingbeanCostDetail())) {
                List<JingBeanCostDetailDTO> jingBeanCostDetails = JSON.parseObject(param.getJingbeanCostDetail(), new TypeReference<List<JingBeanCostDetailDTO>>() {
                });
                jingBeanCostDetails
                        .forEach(promo -> {
                            if (Objects.equals(promo.getSkuId(), param.getWareBusinessId())) {
                                extMap.put("jingbeanCostDetail", JSON.toJSONString(promo.getCostDetail()));
                            }
                        });
            }
        } catch (Exception e) {
            log.error("【系统异常】京豆成本分摊存入解析异常", e);
            throw e;
        }

        extMap.put("businessType", String.valueOf(param.getBusinessType()));
        extMap.put("activityId", String.valueOf(param.getActivityId()));
        extMap.put("activityWareId", String.valueOf(param.getActivityWareId()));
        extMap.put("skuId", param.getWareBusinessId());
        extMap.put("businessGroup", String.valueOf(param.getBusinessGroup()));
        extMap.put("outerBusinessType", param.getOutBusinessId());
        extMap.put("activityWareUrl",
                String.format("https://m-sep.jd.com/ProductDetail?businessType=%s&activityId=%s&skuId=%s",
                        param.getBusinessType(), param.getActivityId(), param.getWareBusinessId()
                ));

        if (!extMap.isEmpty()) {
            Map<String, String> xmlProperties = new HashMap<>();
            xmlProperties.put("cnRetailSepSkuInfo", JSON.toJSONString(extMap));
            itemAttrDecoratorParam.setConvertXMLProperties(xmlProperties);
        }
    }

    /**
     * 价格域
     *
     * @param domainCollectionParams
     * @param relation
     * @param shoppingItemParam
     */
    private void addPriceParam(BigDecimal price, List<DomainCollectionParam> domainCollectionParams, Relation relation, AbstractShoppingItemParam shoppingItemParam) {
        PriceCollectionParam priceCollectionParam = new PriceCollectionParam();
        // 构造价格项数据（买几种商品，这里就传几个item）
        AbstractPriceItemParam priceItemParam = new DefaultPriceItemParam();
        // 记录商品促销前价格，即在没有参与促销活动的情况下，商品售卖的价格
        priceItemParam.setPrice(price); // 单位是元
        priceCollectionParam.addChild(priceItemParam);
        domainCollectionParams.add(priceCollectionParam);
        // 绑定到清单上，记录是谁的价格
        relation.bindToShoppingItem(priceItemParam, shoppingItemParam);

    }

    /**
     * 数量域
     *
     * @param quantity
     * @param domainCollectionParams
     * @param relation
     * @param shoppingItemParam
     */
    private void addQuantityParam(Integer quantity, List<DomainCollectionParam> domainCollectionParams, Relation relation, AbstractShoppingItemParam shoppingItemParam) {
        QuantityCollectionParam quantityCollectionParam = new QuantityCollectionParam();
        AbstractQuantityItemParam quantityItemParam = new DefaultQuantityItemParam();
        quantityItemParam.setBuyNum(BigDecimal.valueOf(quantity));
        quantityItemParam.setNum(BigDecimal.valueOf(quantity));
        quantityCollectionParam.addChild(quantityItemParam);
        domainCollectionParams.add(quantityCollectionParam);
        relation.bindToShoppingItem(quantityItemParam, shoppingItemParam);
    }

    /**
     * 运费域
     * 在B2C订单里面 运费默认为0
     *
     * @param domainCollectionParams
     * @param relation
     * @param shoppingItemParam
     */
    private void addFreightParamNew(SubmitPassOrderParam param, List<DomainCollectionParam> domainCollectionParams, Relation relation, AbstractShoppingItemParam shoppingItemParam) {
        String exchangeOrderId = param.getExchangeOrderId();
        String userPin = param.getUserPin();
        Integer activityType = param.getActivityType();
        Integer zeroOrder = param.getZeroOrder();
        BigDecimal farePrice = param.getFarePrice();
        String orderSubOrder = param.getOrderSubOrder();

        Integer businessGroup = param.getBusinessGroup();
        boolean isPlusUser = param.isPlusUser();
        Integer activityOrderType = param.getActivityOrderType();
        String orderSubType = param.getOrderSubOrder();
        Integer storeType = param.getStoreType();
        String freightTypeCode = param.getFreightTypeCode();

        // 0元单，传ture，不用运费
        if (ZeroOrderEnum.zeroOrderActivity(activityType, zeroOrder)) {
            log.info("【兑换ID={}】JdPaasSubmitOrderServiceImpl.addFreightParamNew, 命中0元单，useCustomFreightFlag:true", exchangeOrderId);
            FreightCollectionParam freightCollectionParam = new FreightCollectionParam();
            freightCollectionParam.setUseCustomFreightFlag(true);
            AbstractFreightItemParam freightItemParam = new DefaultFreightItemParam();
            freightCollectionParam.addChild(freightItemParam);
            domainCollectionParams.add(freightCollectionParam);
            relation.bindToShoppingItem(freightItemParam, shoppingItemParam);
            return;
        }
        // 获取活动商品上的运费类型
        FreightTypeEnum freightType = FreightTypeEnum.fromCode(freightTypeCode);
        boolean isHuiYuanBusinessGroup = duccGateway.isHuiYuanBusinessGroup(businessGroup);
        boolean isPlus = duccGateway.isPlusFreeShipping() && isPlusUser;
        boolean isSelf = OrderSubTypeEnum.isSelf(activityOrderType, orderSubType);
        // 运费
        BigDecimal totalFreight = Objects.nonNull(farePrice) ? farePrice : new BigDecimal(0);
        log.info("【兑换ID={}】JdPaasSubmitOrderServiceImpl.addFreightParamNew farePrice:{}", exchangeOrderId, totalFreight);
        FreightCollectionParam freightCollectionParam = new FreightCollectionParam();
        // 设置总运费
        freightCollectionParam.setTotalFreight(totalFreight);

        // 店铺会员业务组、且是plus用户且自营订单useCustomFreightFlag标传true，其他都传fasle、noUseInterest所有场景标都传1（店铺会员不让用PLUS权益）
        if (isHuiYuanBusinessGroup) {
            freightCollectionParam.setUseCustomFreightFlag(isPlus && isSelf);
            // 非plus 或 poperp 都不允许使用plus减免
            if (!freightCollectionParam.isUseCustomFreightFlag()) {
                TradeCollectionParam tradeCollectionParam = new TradeCollectionParam();
                tradeCollectionParam.putExtParam("noUseInterest", "1");
                domainCollectionParams.add(tradeCollectionParam);
            }
            log.info("【兑换ID={}】JdPaasSubmitOrderServiceImpl.addFreightParamNew,店铺会员 useCustomFreightFlag:{}，pin:{}", exchangeOrderId, freightCollectionParam.isUseCustomFreightFlag(), userPin);
        } else {
            if (freightType == FreightTypeEnum.SUPPLIER_PAY) {
                freightCollectionParam.setUseCustomFreightFlag(true);
                log.info("【兑换ID={}】JdPaasSubmitOrderServiceImpl.addFreightParamNew,非店铺会员-SUPPLIER_PAY，useCustomFreightFlag:true，pin:{}", exchangeOrderId, userPin);
            } else if (freightType == FreightTypeEnum.USER_PAY_ALL) {
                freightCollectionParam.setUseCustomFreightFlag(false);
                // 非自定义运费场景，直接 new TradeCollectionParam 并 putExtParam
                TradeCollectionParam tradeCollectionParam = new TradeCollectionParam();
                tradeCollectionParam.putExtParam("noUseInterest", "1");
                domainCollectionParams.add(tradeCollectionParam);
                log.info("【兑换ID={}】JdPaasSubmitOrderServiceImpl.addFreightParamNew 非店铺会员-USER_PAY_ALL,useCustomFreightFlag:false,noUseInterest=1,pin:{}", exchangeOrderId, userPin);
            } else if (freightType == FreightTypeEnum.USER_PAY_EXCEPT_PLUS) {
                freightCollectionParam.setUseCustomFreightFlag(false);
                log.info("【兑换ID={}】JdPaasSubmitOrderServiceImpl.addFreightParamNew 非店铺会员-USER_PAY_EXCEPT_PLUS,useCustomFreightFlag:false,pin:{}", exchangeOrderId, userPin);
            } else {
                // 未知类型或未配置
                freightCollectionParam.setUseCustomFreightFlag(false);
                log.info("【兑换ID={}】JdPaasSubmitOrderServiceImpl.addFreightParamNew 非店铺会员-未知运费类型: {}，useCustomFreightFlag:false,pin:{}", exchangeOrderId, freightTypeCode, userPin);
            }
        }
        // 运费小项
        AbstractFreightItemParam freightItemParam = new DefaultFreightItemParam();
        if (StringUtils.isBlank(orderSubOrder)) {
            orderSubOrder = OrderSubTypeEnum.getCodeByStoreType(storeType);
        }
        freightItemParam.setFreightType(freightTypeMap.get(orderSubOrder));
        // 运费小项金额
        freightItemParam.setFreight(farePrice);
        freightCollectionParam.addChild(freightItemParam);
        domainCollectionParams.add(freightCollectionParam);
        relation.bindToShoppingItem(freightItemParam, shoppingItemParam);
    }

    /**
     * 订单域
     *
     * @param domainCollectionParams
     * @param relation
     */
    private void addOrderParam(SubmitPassOrderParam param, List<DomainCollectionParam> domainCollectionParams, Relation relation) {
        String uuid = param.getRequestId();
        Integer activityType = param.getActivityType();
        Integer zeroOrder = param.getZeroOrder();
        Integer businessGroup = param.getBusinessGroup();
        String wareBusinessId = param.getWareBusinessId();
        Long exchangeScore = param.getExchangeScore();
        boolean isOverseaPurchase = param.isOverseaPurchase();


        OrderCollectionParam orderCollectionParam = new OrderCollectionParam();
        AbstractOrderItemParam orderItemParam = new DefaultOrderItemParam();

        // 单唯一标识，可以根据此标识在下完单后反查订单号，用于防重
        orderItemParam.setOrderGuid(uuid);
        // 设置 sendpay 分配结果：已分配订单标记 位置：261-262 枚举值：71 代表：兑鸥积分商城
        Map<SendPay, String> sendPayMap = new HashMap<>();
        sendPayMap.put(SendPayBitEnum.SEND_PAY_BIT_261, "7");
        sendPayMap.put(SendPayBitEnum.SEND_PAY_BIT_262, "1");
        // 如果是全球购，第8位打标6
        if (isOverseaPurchase) {
            sendPayMap.put(SendPayBitEnum.SEND_PAY_BIT_5, "0");
            sendPayMap.put(SendPayBitEnum.SEND_PAY_BIT_6, "0");
            sendPayMap.put(SendPayBitEnum.SEND_PAY_BIT_7, "0");
            sendPayMap.put(SendPayBitEnum.SEND_PAY_BIT_8, "6");
        }
        SendPay SEND_PAY_BIT_1129 = SepSendPayBitEnum.SEND_PAY_BIT_1129::getSendPayBit;
        // 零元单
        boolean isZeroOrder = ZeroOrderEnum.zeroOrderActivity(activityType, zeroOrder);

        // bPLUS业务组打标逻辑
        makeOrderSendPayAboutBPin(sendPayMap, isZeroOrder, businessGroup);

        // cPlus业务组打标逻辑
        boolean isPlusBusinessGroup = duccGateway.isPlusBusinessGroup(businessGroup);
        if (isPlusBusinessGroup && isZeroOrder) {
            // plus业务组 0元单1129打1
            sendPayMap.put(SEND_PAY_BIT_1129, "1");
        }
        if (isPlusBusinessGroup && !isZeroOrder) {
            // plus业务组非 0元单1129打2
            sendPayMap.put(SEND_PAY_BIT_1129, "2");
        }

        // 京豆联盟业务组打标逻辑
        boolean isJingBeanBusinessGroup = duccGateway.isJingBeanBusinessGroup(businessGroup);
        if (isJingBeanBusinessGroup && isZeroOrder) {
            // 京豆联盟业务组 0元单1129打3
            sendPayMap.put(SEND_PAY_BIT_1129, "3");
        }
        if (isJingBeanBusinessGroup && !isZeroOrder) {
            // 京豆联盟业务组非 0元单1129打4
            sendPayMap.put(SEND_PAY_BIT_1129, "4");
        }

        // 汪贝业务组打标逻辑
        if (duccGateway.isWangBeiBusinessGroup(businessGroup)) {
            SendPay SEND_PAY_BIT_1299 = SepSendPayBitEnum.SEND_PAY_BIT_1299::getSendPayBit;
            sendPayMap.put(SEND_PAY_BIT_1299, "1");
        }

        orderItemParam.setOrderSendPay(sendPayMap);

        // 扩展字段
        Map<String, String> orderExtInfoMap = new HashMap<>();
        orderExtInfoMap.put("sepSku", wareBusinessId);
        orderExtInfoMap.put("sepScore", String.valueOf(exchangeScore));
        orderItemParam.setOrderCredentialExtNode(orderExtInfoMap);

        // 自定义订单类型，如果不指定，由中台计算，不要传，传了会以传入的为准
//        if (Objects.equals(business.getStoreType(), BusinessStoreTypeEnum.POP.getCode())) {
//            orderItemParam.setOrderType(ORDER_TYPE);
//        }
//        orderItemParam.setCreateDate(System.currentTimeMillis());

        orderCollectionParam.addChild(orderItemParam);
        // 将订单域数据推到入参中
        domainCollectionParams.add(orderCollectionParam);
        // 绑定到整单上
        relation.bindToOrder(orderItemParam);
    }

    /**
     * bPlus业务组sendpay大表逻辑
     * <p>
     * sendpay 40 位需要打6 ，代表Bpin下单；
     * sendpay 516位需要打1，代表企业购用户下单；
     * sendpay72位需要打1，代表走政企侧系统的集中开票；
     * sengpay37打3代表电子普票
     * 订单xml   invoice_kaipiaofangshi = 3  代表集中开 - 结算页提单时写
     * 订单识别
     * bplus业务组 0元单1129打5
     * bplus业务组非 0元单（含指定价格订单）1129打6
     */
    private void makeOrderSendPayAboutBPin(Map<SendPay, String> sendPayMap, boolean isZeroOrder, Integer businessGroup) {
        //BpinPlus业务组
        Boolean bPinPlusBusinessGroup = duccGateway.isBpinPlusBusinessGroup(businessGroup);
        if (bPinPlusBusinessGroup) {
            sendPayMap.put(SendPayBitEnum.SEND_PAY_BIT_40, "6");
            SendPay SEND_PAY_BIT_516 = SepSendPayBitEnum.SEND_PAY_BIT_516::getSendPayBit;
            sendPayMap.put(SEND_PAY_BIT_516, "1");
            sendPayMap.put(SendPayBitEnum.SEND_PAY_BIT_72, "1");
            sendPayMap.put(SendPayBitEnum.SEND_PAY_BIT_37, "3");
            if (isZeroOrder) {
                sendPayMap.put(SepSendPayBitEnum.SEND_PAY_BIT_1129::getSendPayBit, "5");
            } else {
                sendPayMap.put(SepSendPayBitEnum.SEND_PAY_BIT_1129::getSendPayBit, "6");
            }
        }
    }

    /**
     * 优惠券域
     *
     * @param domainCollectionParams
     * @param couponIds
     */
    private void addCouponParam(List<DomainCollectionParam> domainCollectionParams, List<String> couponIds) {
        if (CollectionUtils.isNotEmpty(couponIds)) {
            CouponCollectionParam couponCollectionParam = new CouponCollectionParam();

            // 如果进结算页需要默认选中最优券，这里传true
//            couponCollectionParam.setUseBestCoupon(true);

            // 需要覆盖调用优惠券的rpc机构号----对应老通下中的clientInfo.orgType
            couponCollectionParam.setOrgType(ORG_TYPE);

            couponIds.forEach(couponId -> {
                AbstractCouponItemParam couponItemParam = new DefaultCouponItemParam();
                // 设置优惠券id（传选中的，如果是要选，传要选的）
                couponItemParam.setId(couponId);
                couponCollectionParam.addChild(couponItemParam);
            });

            domainCollectionParams.add(couponCollectionParam);
        }
    }

    /**
     * 金额域
     *
     * @param domainCollectionParams
     */
    private void addAmountParam(SubmitPassOrderParam param, List<DomainCollectionParam> domainCollectionParams) {
        Map<String, String> extMap = param.getExtMap();
        UserTaxParam userTax = param.getUserTaxParam();
        BigDecimal farePrice = param.getFarePrice();


        AmountCollectionParam amountCollectionParam = new AmountCollectionParam();
        // 单位 分 -》元

        // 应付金额 结算金额=订单总金额（含包税金额） + 运费 + 税费（不包税部分） - 优惠金额(券,礼品卡,余额,京豆) -PLUS减免运费金额
        BigDecimal resultAmount = param.getPayAmount();

        // 优惠券减免金额
        String couponAmountStr = extMap.get(Constants.ERP_ORDER_COUPON_AMOUNT_KEY);
        BigDecimal couponAmount;
        if (duccGateway.isBinaryPromotionsEnable()) {
            couponAmount = BigDecimal.ZERO;
            log.info("【通下订单】 支付金额计算 JdPassSubmitOrderGatewayImpl.addAmountParam  二元促销, 使用优惠券金额为: {}", couponAmount);
        } else {
            couponAmount = new BigDecimal(couponAmountStr);
            log.info("【通下订单】 支付金额计算 JdPassSubmitOrderGatewayImpl.addAmountParam 使用优惠券金额为: {}", couponAmount);
        }

        // PLUS权益，减免运费金额
        String plusRightAmountStr = extMap.get(Constants.ERP_ORDER_RIGHT_SUBTRACT_FREIGHT);
        BigDecimal plusRightAmount = new BigDecimal(plusRightAmountStr);

        // 税费
        BigDecimal payTax = BigDecimal.ZERO;
        if (Objects.nonNull(userTax)) {
            BigDecimal totalTaxFee = userTax.getTotalTaxFee();
            BigDecimal includeTotalTaxFee = userTax.getIncludeTaxFee();

            BigDecimal totalTax = Optional.ofNullable(totalTaxFee).orElse(BigDecimal.ZERO);
            BigDecimal includeTotalTax = Optional.ofNullable(includeTotalTaxFee).orElse(BigDecimal.ZERO);
            payTax = totalTax.subtract(includeTotalTax);
        }

        // 通用下单应付金额
        BigDecimal factOrderAmount =
                new BigDecimal(resultAmount
                        .add(farePrice)
                        .add(payTax)
                        .subtract(couponAmount)
                        .subtract(plusRightAmount)
                        .toString());
        amountCollectionParam.setFactOrderAmount(factOrderAmount);
        domainCollectionParams.add(amountCollectionParam);

    }

    /**
     * 促销域
     *
     * @param domainCollectionParams
     * @param relation
     * @param shoppingItemParam
     */
    private void addPromotionParam(SubmitPassOrderParam param, List<DomainCollectionParam> domainCollectionParams, Relation relation, AbstractShoppingItemParam shoppingItemParam) {
        String promotionId = param.getPromotionId();
        if (StringUtils.isBlank(promotionId)) {
            // 无需设置促销
            return;
        }
        BigDecimal salePrice = param.getSalePrice();
        BigDecimal discount = salePrice.subtract(param.getPayAmount());
        PromotionCollectionParam promotionCollectionParam = new PromotionCollectionParam();
        AbstractPromotionItemParam promotionItemParam = new DefaultPromotionItemParam();
        // 设置促销id
        promotionItemParam.setPromotionId(Long.valueOf(promotionId));
        // 促销优惠了多少钱
        promotionItemParam.setDiscount(discount);
        // 设置促销类型：1:单品促销；4:赠品促销；6:一般套装促销；10:总价促销
        promotionItemParam.setPromotionType(1);
        promotionCollectionParam.setChildList(Arrays.asList(promotionItemParam));
        promotionCollectionParam.setTotalDiscount(discount);// 总折扣
        PromotionShoppingItemPartParam promotionShoppingItemPartParam = new PromotionShoppingItemPartParam();
        promotionShoppingItemPartParam.setShoppingUuid(shoppingItemParam.obtainUUID());
        // 单个的折扣
        promotionShoppingItemPartParam.setDiscount(discount);//"自定义分摊"：注意需要垂直包去掉分摊计算的扩展点

        promotionCollectionParam.putPromotionShoppingItemPartParam(promotionShoppingItemPartParam);
        relation.bindToShoppingItem(promotionItemParam, shoppingItemParam);
        domainCollectionParams.add(promotionCollectionParam);

    }


    private IdentityInfoParam buildIdentityInfoParam(Integer userAgentId) {
        IdentityInfoParam identityInfoParam = new IdentityInfoParam();
        RequestTagParam requestTagParam = new RequestTagParam();
        // 积分商城垂直业身份
        requestTagParam.setVerticalTag(VerticalTag.CN_RETAIL_SEP);
        identityInfoParam.setRequestTags(requestTagParam);

        SystemInfo systemInfo = new SystemInfo();
        if (duccGateway.isVerticalTagChildEnable()) {
            systemInfo.setBizType(VERTICAL_TAG_CHILD_IDENTITY_PLUS);
        }
        systemInfo.setUserAgentId(USER_AGENT_ID);
        systemInfo.setBuId(BUID);

        systemInfo.setCallerAppName(systemName);
        systemInfo.setCallerDataCenter(JMI_GENERAL_TRADE);
        systemInfo.setCallerIP(IpUtil.getCurrentContainerIp());
        systemInfo.setSdkVersion(SDK_VERSION);
        systemInfo.setLanguage("zh_CN");
        systemInfo.setLanguageCode(LANGUAGE_CODE);
        systemInfo.setCountryCode(COUNTRY_CODE);
        systemInfo.setCurrencyCode(CURRENCY_CODE);


        systemInfo.setTimezoneOffset(TIMEZONE_OFFSET);

        // 如果userAgentId为空的话兜底使用默认的USER_AGENT_ID
        if (Objects.isNull(userAgentId)) {
            userAgentId = USER_AGENT_ID;
        }
        systemInfo.setUserAgentId(userAgentId);
        systemInfo.setTenantId(String.valueOf(TENANT_ID));
        systemInfo.setBusinessType(BUSINESS_TYPE);

        UniformBizInfo uniformBizInfo = new UniformBizInfoBuilder()
                .tenantId(TENANT_ID)
                .buId(Integer.valueOf(BUID))
                .channelId(1024)
                .ua(USER_AGENT_ID).build();
        systemInfo.setUniformBizInfo(uniformBizInfo);

        identityInfoParam.setSystemInfo(systemInfo);


        return identityInfoParam;
    }
}
