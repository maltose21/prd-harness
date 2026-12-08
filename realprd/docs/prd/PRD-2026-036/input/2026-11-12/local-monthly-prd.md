# 【PRD】月卡续费激发-本地月卡系统

# 一、需求背景

**K总餐饮日会待办要求：月卡省钱心智激发不足，需要加强省钱心智强化，提升开卡与续卡。**

业务经细拆策略围绕【超级月卡省钱心智】在用户购物**全链路（购前—购中—购后）的分人群激发**，旨在提升月卡渗透率（首开拉新）与续卡率（续卡/续卡召回）

## 2.1 平台视角


- **会员资产未充分转化**：月卡是秒送频道会员化运营的核心抓手，当前各购物链路触点对月卡利益的激发不足，会员渗透率与续卡留存存在提升空间。


- **GMV 与 LTV 放大机会**：提升开卡转化率与续卡/续费率可直接带动频道 GMV 增长，并通过持续省钱体验提升用户 LTV。


- **统一省钱叙事缺失**：各触点（频道页/详情页/结算页/支付成功页/订单列表页）缺乏统一的「省钱/回本」叙事与分人群策略，会员资产价值未被链路化放大。

## 2.2 用户视角


- **购前感知弱**：未开卡用户对月卡省钱概念认知少，需要通过更直接的省钱数据/厌恶损失提升心智


- **购中转化受阻**：结算页，非一单回本场景增加“不回本退差价”透传，降低用户顾虑


- **购后缺少省钱 Aha 时刻**：支付成功页、订单列表页仅对已开卡月卡订单展示省钱金额，未对未开卡用户展示「损失金额」、未对续卡/过期人群做激发，用户无法感知「省钱/回本」价值，续卡意愿低。


- **续费率持续走低：没有效期内续卡功能，导致续费持续走低（从30%下降至23%）。**


## 2.3 商家视角


- **进店转化提升**：月卡用户进店转化与复购高于普通用户，门头券「开卡一单回本」与店品「月卡优惠金额」透传可提升进店转化与点击。


- **客单与复购放大**：分人群激发帮助商家沉淀高价值月卡用户，提升客单价与复购频次。


- **门店差异化运营**：门店详情页按本店订单历史、近 30 天省钱数据做分人群激发，为门店提供精细化会员运营抓手。

# 二、需求内容

## 续费激发用户状态 

**整体原则：区分以下四种状态，读取月卡用户数据库信息，向黄流前端下发每种状态类型和对应的展示数据**


1. 月卡过期



1. 月卡外卖券用光



1. 月卡临期



1. 月卡省钱爽点时刻



1. 若用户123三种状态都没命中，走线上逻辑，仅按照已开卡未开卡区分展示


各个调用方


1. 门详



1. 支付成功页（服务楼层）



1. 卡中台（即买即用渠道购物车结算页）


<table><tr><td rowspan="1" colspan="1">

场景


</td><td rowspan="1" colspan="1">

前端示意


</td><td rowspan="1" colspan="1">

逻辑


</td></tr><tr><td rowspan="1" colspan="1">

月卡过期


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/DAGanN8hJIUR9VgqNTiP/link)
调用方-门详

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/55mUvsVCNiOtPGi80WKd/link)
调用方：卡中台（通过购物车中台提供给前台）

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/9oaIj9Tiw810VyY8mOWK/link)
调用方-支付成功页

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/aDbsPxntEoRZNAWwoClP/link)
暂无调用方


</td><td rowspan="1" colspan="1">


1. 下发条件：入参pin读取数据库信息



   1. 用户维度当前无剩余生效外卖券：查资产账主账户接口



   1. 及 用户维度当前月卡过期



   1. 及 用户月卡过期时间距离请求当天间隔x天内，x暂定为7，支持配置


      1. 例如：用户月卡8月1日23点59分失效，则8月2日 至 8月8日（包含当天）均为过期状态



1. 下发数据：



   1. **pin维度累计已省金额**：支持切量控制读取资产账主账户接口or本地实时数据


      1. 接实验



         1. 实验组1：仅读取外卖券累计省钱金额



         1. 实验组2：读本地数据库，查询pin维度刨除售后成功订单的累计月卡省钱金额



   1. **pin维度过期天数**：用户月卡过期时间距离请求当天间隔


      1. 用户月卡8月1日23点59分失效，则8月2日过期1天，8月7日过期6天



1. 支持调用方选择兜底 or 不兜底：



   1. 兜底：省钱金额小于x元则不下发此状态，x支持配置



   1. 不兜底：无论省钱金额均下发此状态



</td></tr><tr><td rowspan="1" colspan="1">

月卡外卖券用光


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/xRt1BDCnuuxz9qHFQoWz/link)
调用方-门详

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/henyVZ2rLk06Ak6KFhWF/link)
调用方-卡中台-&gt;购物车中台


</td><td rowspan="1" colspan="1">


1. 下发条件：入参pin读取数据库信息



   1. 用户维度当前没有剩余生效外卖券



   1. 及 用户维度月卡未过期



   1. 及用户外卖券用光



1. 下发数据：



   1. **pin维度累计已省金额**：支持切量控制读取资产账主账户接口or本地实时数据


      1. 接实验



         1. 实验组1：仅读取外卖券累计省钱金额



         1. 实验组2：读本地数据库，查询pin维度刨除售后成功订单的累计月卡省钱金额



1. 支持调用方选择兜底 or 不兜底：



   1. 兜底：省钱金额小于x元则不下发此状态，x支持配置



   1. 不兜底：无论省钱金额均下发此状态



</td></tr><tr><td rowspan="1" colspan="1">

月卡临期


</td><td rowspan="1" colspan="1">

门详

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/QSUpGT3KTp6kmFiofjan/link)
调用方-门详

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/XUIuxfn2wAFAWqkNXEkr/link)
调用方-支付成功页

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/kQZ8hcHtVddpaRFpOvwb/link)
暂无调用方


</td><td rowspan="1" colspan="1">


1. 下发条件：入参pin读取数据库信息



   1. 用户维度当前有剩余生效外卖券



   1. 及 用户维度月卡未过期



   1. 用户月卡过期时间距离请求当天间隔x天内，x暂定为7，支持配置


      1. 例如：用户月卡8月7日23点59分失效，则8月1日 至 8月7日（包含当天）均为临期状态



1. 下发数据：



   1. **pin维度累计已省金额**：支持切量控制读取资产账主账户接口or本地实时数据


      1. 接实验



         1. 实验组1：仅读取外卖券累计省钱金额



         1. 实验组2：读本地数据库，查询pin维度刨除售后成功订单的累计月卡省钱金额



   1. **pin维度临期天数**：请求当天距离用户月卡过期时间间隔x天内，x暂定为3，支持配置


      1. 用户月卡8月1日23点59分失效，则8月2日过期1天，8月7日过期6天



1. 支持调用方选择兜底 or 不兜底：



   1. 兜底：省钱金额小于x元则不下发此状态，x支持配置



   1. 不兜底：无论省钱金额均下发此状态



</td></tr><tr><td rowspan="1" colspan="1">

月卡省钱爽点时刻


</td><td rowspan="1" colspan="1">

调用方-支付成功页

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/aXBdjctQEU4lj3HDY3dC/link)

</td><td rowspan="1" colspan="1">


1. 下发条件：入参pin读取数据库信息



   1. 用户维度当前有剩余生效外卖券



   1. 及 用户维度月卡未过期



1. 下发数据：



   1. **pin维度累计已省金额**：支持切量控制读取资产账主账户接口or本地实时数据


      1. 接实验



         1. 实验组1：仅读取外卖券累计省钱金额



         1. 实验组2：读本地数据库，查询pin维度刨除售后成功订单的累计月卡省钱金额



   1. pin维度省钱金额超过用户比例



      1. 根据pin的累计省钱金额配置4档，档位阈值和比例支持配置


<table><tr><td rowspan="1" colspan="1">

**档位**


</td><td rowspan="1" colspan="1">

**比例**


</td></tr><tr><td rowspan="1" colspan="1">

1-10元


</td><td rowspan="1" colspan="1">

10%


</td></tr><tr><td rowspan="1" colspan="1">

10-20元


</td><td rowspan="1" colspan="1">

20%


</td></tr><tr><td rowspan="1" colspan="1">

20-50元


</td><td rowspan="1" colspan="1">

50%


</td></tr><tr><td rowspan="1" colspan="1">

50元及以上


</td><td rowspan="1" colspan="1">

80%


</td></tr></table>


1. 支持调用方选择兜底 or 不兜底：



   1. 兜底：省钱金额小于x元则不下发此状态，x支持配置



   1. 不兜底：无论省钱金额均下发此状态


             



</td></tr></table>

## 结算页新增覆盖门店比例

<table><tr><td rowspan="1" colspan="1">

结算页-覆盖门店比例

![](https://apijoyspace.jd.com/v2/pages/0VJAqM1jW3DLMvfvkOzR/files/VGEmfwxl10dzcZXhoBWJ/link)
调用方-卡中台


</td><td rowspan="1" colspan="1">

在给黄流前端展示的杰夫接口新增数据：


1. 上游入参pin



   1. 本地系统读大数据离线hive表 底表待提供


   1. pin维度查询 近30天用户完单月卡覆盖门店数 / 用户近30天内去重交易成功总外卖门店数


   1. 将比例返回上游卡中台



1. 阈值卡控：



   1. ~~用户近30天外卖订单量 &lt; X 时不下发比例数据，X支持配置~~



   1. 覆盖门店比例（近30天用户完单月卡覆盖门店数 / 用户近30天内去重交易成功总外卖门店数）&lt;X不下发，X支持配置，X暂定50%


1. 兜底：离线表无pin维度相关数据，则不下发比例数值



1. sql实时表更新频次：每天早8点更新


 


```plaintext
参考sql
WITH-- ============================================================-- 1. 获取用户近30天外卖完成订单---- 这里只保留用户、门店两个字段：--     user_log_acct：用户--     shop_id：外卖门店-- ============================================================takeaway_order AS (    SELECT        user_log_acct AS pin,        shop_id    FROM adm.adm_jdr_wm_m04_trade_order_finish_di    WHERE dt >= date_sub('${data_dt}', 29)      AND dt <= '${data_dt}'      AND is_takeaway_order = 1),-- ============================================================-- 2. 获取月卡权益覆盖门店---- is_month_card = 1：--     表示该门店属于月卡权益覆盖门店-- ============================================================month_card_shop AS (    SELECT DISTINCT        shop_id    FROM bi_dm.dm_dj_cam_shop_promotion_tag_df    WHERE cal_dt = '${data_dt}'      AND source_type = 2      AND is_month_card = 1),-- ============================================================-- 3. 按用户统计近30天门店数量---- total_takeaway_shop_cnt：--     用户近30天去重后的外卖门店数，作为分母---- month_card_shop_cnt：--     用户近30天去重后的月卡覆盖门店数，作为分子-- ============================================================user_metric AS (    SELECT        o.pin,        -- 用户近30天去重交易成功总外卖门店数        COUNT(DISTINCT o.shop_id)            AS total_takeaway_shop_cnt,        -- 用户近30天去重完单月卡覆盖门店数        COUNT(            DISTINCT CASE                WHEN m.shop_id IS NOT NULL THEN o.shop_id            END        ) AS month_card_shop_cnt    FROM takeaway_order o    -- 关联月卡权益覆盖门店    LEFT JOIN month_card_shop m        ON o.shop_id = m.shop_id    GROUP BY o.pin),-- ============================================================-- 4. 计算覆盖门店比例---- 覆盖门店比例 =--     月卡覆盖门店数--     /--     总外卖门店数-- ============================================================user_metric_with_ratio AS (    SELECT        pin,        total_takeaway_shop_cnt,        month_card_shop_cnt,        CASE            WHEN total_takeaway_shop_cnt > 0            THEN CAST(month_card_shop_cnt AS DOUBLE)                 / total_takeaway_shop_cnt            ELSE NULL        END AS coverage_shop_ratio    FROM user_metric)-- ============================================================-- 5. 应用覆盖门店比例阈值---- 0.5 代表 50%---- 覆盖门店比例 >= 50%：--     下发比例---- 覆盖门店比例 < 50%：--     比例字段返回 NULL-- ============================================================SELECT    pin,    total_takeaway_shop_cnt,    month_card_shop_cnt,    CASE        WHEN coverage_shop_ratio >= 0.5        THEN coverage_shop_ratio        ELSE NULL    END AS coverage_shop_ratioFROM user_metric_with_ratio;      
```


</td></tr></table>

## 省钱明细记录

<table><tr><td rowspan="1" colspan="1">

**需求点**


</td><td rowspan="1" colspan="1">

**需求描述**


</td></tr><tr><td rowspan="1" colspan="1">

**整体原则**


</td><td rowspan="1" colspan="1">


1. 监听订单消息，根据用券/卡xml中的省钱金额落在月卡用户pin维度数据库中



1. pin维度省钱金额数据：


<table><tr><td rowspan="1" colspan="1">

pin


</td><td rowspan="1" colspan="1">

交易订单号


</td><td rowspan="1" colspan="1">

月卡权益类型

（外卖券、1v1券、家政券、爆品券）


</td><td rowspan="1" colspan="1">

订单状态

（交易成功、售后成功）


</td><td rowspan="1" colspan="1">

每笔订单月卡省钱金额


</td></tr></table>


1. 支持包接口按照pin维度提供除售后成功外，累计省钱金额


 


 



</td></tr><tr><td rowspan="1" colspan="1">

**增量数据**


</td><td rowspan="1" colspan="1">

**正向：**

监听订单完成消息 [ODC消息Topic（主站消息Topic列表）](https://joyspace.jd.com/pages/4hVJpimxtAe9HRNV2Nri)


1. 用卡（外卖券）订单


监听sendpay 1414=1订单，查订单xml记录：


- pin-用卡订单号-卡省的钱


```plaintext
卡节点
<AssetPaymentInfo>  <Amount>0.78</Amount>                    <!-- 非礼品卡类资产合计，含券补贴，不等于赠金 -->  <AssetInfoList>    <AssetInfo>      <AssetType>32</AssetType>            <!-- ① 品牌饭卡赠金(红包) -->      <AssetAmount>0.78</AssetAmount>      <!-- ② 32类本单小计 -->      <AssetList>        <AssetItem>          <Type>2</Type>                   <!-- ③ 赠金子类型 -->          <Content>品牌饭卡</Content>          <PayMoney>0.78</PayMoney>        <!-- ④ 本单实际抵扣(月卡省的钱) -->          <AssetExtList>            <AssetExt><ExtKey>extJson</ExtKey>              <ExtVal>{"sendType":"6", ...}</ExtVal>   <!-- ⑤ 决定性：6=外卖超级月卡赠金 -->            </AssetExt>            <AssetExt><ExtKey>faceValue</ExtKey><ExtVal>2.00</ExtVal></AssetExt>  <!-- 面值 -->            <AssetExt><ExtKey>balance</ExtKey><ExtVal>2.00</ExtVal></AssetExt>    <!-- 用前余额 -->            <AssetExt><ExtKey>memberId</ExtKey><ExtVal>15-133268853-2</ExtVal></AssetExt>            <AssetExt><ExtKey>apportionDetail</ExtKey>...
```


  - 节点位置：/Order/AssetPaymentInfo/AssetInfoList/AssetInfo[AssetType=&#39;32&#39;]/AssetList/AssetItem



  - 判断条件： AssetExt[ExtKey=&#39;extJson&#39;]/ExtVal 解析后 sendType == &#39;6&#39;



  - 节点中的payMoney表示为外卖超级月卡赠金



1. 用券订单 


```plaintext
券节点
<TheCoupons>  <Coupon>    <Id>1084799258533</Id>    <CouponType>17</CouponType>          <!-- 券平台码值，≠业务CouponType -->    <CouponStyle>54</CouponStyle>        <!-- 金额券(0,54) / 折扣券(3) -->    <Discount>5.00</Discount>            <!-- 面额 -->    <DiscountCurrentUsed>2.90</DiscountCurrentUsed>   <!-- 本单实际抵扣＝省的钱 -->    <Pici>1568276663</Pici>              <!-- 批次 -->    <AssetExtList>      <AssetExt><ExtKey>multiLabels</ExtKey>        <ExtVal>{"otherL":["WMKDQ","USEINCJYK","OVOFWFQ","DJWMQ"]}</ExtVal>  <!-- 决定性 -->      </AssetExt>      <AssetExt><ExtKey>couponLimitInfo</ExtKey><ExtVal>超级月卡1对1急送券</ExtVal></AssetExt>      <AssetExt><ExtKey>apportionDetail</ExtKey>...   <!-- 按SKU分摊 -->    </AssetExtList>  </Coupon></TheCoupons>
```


  - 节点位置：/Order/TheCoupons/Coupon/AssetExtList/AssetExt[ExtKey=&#39;multiLabels&#39;]/ExtVal



  - 判断条件：otherl含USEINCJYK，则为月卡券


  - 节点的DiscountCurrentUsed为省的金额


```plaintext
xml完整示例
<Order xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">  <Province>1</Province>  <City>72</City>  <County>55690</County>  <Name/>  <Id>0</Id>  <WhereENC>AAT50iRMl+5xFjX10tQfA5TLrgVZHsALTniQJXL1UfZ2dn5G5pLWcSxfY8stuukTLi3Gnm5iMAyjCv3N/Hkf+DFcWGjR5D0EKLziurLc1z0NS1l/Vg+TuE1/FGfx6vq2XjeZNeAt</WhereENC>  <MobileENC>AAT50iRMl+5xFjX10tQfA5TL3/L8Tvsw4kL8YggWOU7JZt53ZKA=</MobileENC>  <NameENC>AAT50iRMl+5xFjX10tQfA5TLR42rIycgxRXpc/KRmi/pWss4I8c=</NameENC>  <Pin>jd_yhLDKkvxIZLu</Pin>  <TypeId>0</TypeId>  <IdProvince>1</IdProvince>  <IdCity>72</IdCity>  <IdArea>55690</IdArea>  <IdTown>0</IdTown>  <IdCountry>0</IdCountry>  <IsPromiseShipment>false</IsPromiseShipment>  <SelectedBankId>0</SelectedBankId>  <SelectedPeriod>0</SelectedPeriod>  <CouponDiscount>22.90</CouponDiscount>  <PromotionPrice>53.80</PromotionPrice>  <DiscountLipinka>38.02</DiscountLipinka>  <TotalFee>3.00</TotalFee>  <MoneyBalance>0</MoneyBalance>  <IsUseBalance>false</IsUseBalance>  <IsPopEmpty>true</IsPopEmpty>  <OrderGuid>38404229-b453-41c2-a160-c90fa011495d</OrderGuid>  <Price>59.60</Price>  <Discount>5.80</Discount>  <OrderId>3612218005448003</OrderId>  <ShipTime>0</ShipTime>  <UserOrderId>3612218005448003</UserOrderId>  <IdPaymentType>4</IdPaymentType>  <IdShipmentType>70</IdShipmentType>  <RfType>0</RfType>  <IdInvoiceType>3</IdInvoiceType>  <IdInvoiceHeaderType>4</IdInvoiceHeaderType>  <IdInvoiceContentsType>1</IdInvoiceContentsType>  <IdInvoicePutType>3</IdInvoicePutType>  <IsPutBookInvoice>false</IsPutBookInvoice>  <IdInvoiceContentTypeBook>4</IdInvoiceContentTypeBook>  <CODTime>1</CODTime>  <CodDate>2026-09-05T00:00:00</CodDate>  <IsCodInform>false</IsCodInform>  <PaymentWay>0</PaymentWay>  <IdPickSite>0</IdPickSite>  <IsInv>true</IsInv>  <TheCoupons>    <Coupon>      <Id>837990526295</Id>      <Key>0000-8379-9052-6295</Key>      <CouponType>1</CouponType>      <CouponStyle>0</CouponStyle>      <Discount>20.00</Discount>      <Quota>40.00</Quota>      <TimeBegin>2026-09-05T12:54:01</TimeBegin>      <TimeEnd>2026-09-05T23:59:59</TimeEnd>      <Pici>1527708890</Pici>      <CanUsed>true</CanUsed>      <IsUsed>false</IsUsed>      <State>2</State>      <VendorId>0</VendorId>      <DiscountCurrentUsed>20.00</DiscountCurrentUsed>      <CouponLimitType>1</CouponLimitType>      <DiscountAllocation>20.00</DiscountAllocation>      <CouponMultiType>2</CouponMultiType>      <ParallelShare>true</ParallelShare>      <IsBreakdown>false</IsBreakdown>      <Parallel>false</Parallel>      <AssetExtList>        <AssetExt>          <ExtKey>pin</ExtKey>          <ExtVal>jd_yhLDKkvxIZLu</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>multiLabels</ExtKey>          <ExtVal>{"otherL":["CYBTQ","DJMSQ","DJWMQ"]}</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>couponApportionOrder</ExtKey>          <ExtVal>0</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>acquisitionMethod</ExtKey>          <ExtVal>指定渠道领取</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>supportPackingPrice</ExtKey>          <ExtVal>true</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>extraSubsidyTotalAmount</ExtKey>          <ExtVal>0</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>couponLimitInfo</ExtKey>          <ExtVal>七鲜咖啡券</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>apportionDetail</ExtKey>          <ExtVal>[{"skuUuid":"1012_d1m3d1W1653045820404584448","realSharedDiscount":10.00,"realWastingMoney":"0"},{"skuUuid":"1012_d1J1S4N1653045838214074368","realSharedDiscount":0.00,"realWastingMoney":"0"},{"skuUuid":"1012_d1j1vj1653045746189516800","realSharedDiscount":10.00,"realWastingMoney":"0"}]</ExtVal>        </AssetExt>      </AssetExtList>    </Coupon>    <Coupon>      <Id>1084799258533</Id>      <Key>0001-0847-9925-8533</Key>      <CouponType>17</CouponType>      <CouponStyle>54</CouponStyle>      <Discount>5.00</Discount>      <Quota>0.01</Quota>      <TimeBegin>2026-09-04T21:31:21</TimeBegin>      <TimeEnd>2026-10-04T23:59:59</TimeEnd>      <Pici>1568276663</Pici>      <CanUsed>true</CanUsed>      <IsUsed>false</IsUsed>      <State>2</State>      <VendorId>0</VendorId>      <DiscountCurrentUsed>2.90</DiscountCurrentUsed>      <CouponLimitType>0</CouponLimitType>      <DiscountAllocation>5.00</DiscountAllocation>      <CouponMultiType>2</CouponMultiType>      <ParallelShare>true</ParallelShare>      <IsBreakdown>false</IsBreakdown>      <Parallel>false</Parallel>      <AssetExtList>        <AssetExt>          <ExtKey>pin</ExtKey>          <ExtVal>jd_yhLDKkvxIZLu</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>multiLabels</ExtKey>          <ExtVal>{"otherL":["WMKDQ","USEINCJYK","OVOFWFQ","DJWMQ"]}</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>couponApportionOrder</ExtKey>          <ExtVal>0</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>acquisitionMethod</ExtKey>          <ExtVal>指定渠道领取</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>extraSubsidyTotalAmount</ExtKey>          <ExtVal>0</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>couponLimitInfo</ExtKey>          <ExtVal>超级月卡1对1急送券</ExtVal>        </AssetExt>        <AssetExt>          <ExtKey>apportionDetail</ExtKey>          <ExtVal>[{"skuUuid":"1012_d1m3d1W1653045820404584448","realSharedDiscount":1.45,"detail":[{"type":"3003","sharedDiscount":"1.45"}],"realWastingMoney":"0"},{"skuUuid":"1012_d1j1vj1653045746189516800","realSharedDiscount":1.45,"detail":[{"type":"3003","sharedDiscount":"1.45"}],"realWastingMoney":"0"}]</ExtVal>        </AssetExt>      </AssetExtList>    </Coupon>  </TheCoupons>  <TheLipinkas>    <CouponLPK>      <Id>JDSM0003567005949</Id>      <Key>70B4052ECB73E829C6D5A5598D7C7D6142137470F68D5558</Key>      <CouponType>2</CouponType>      <CouponStyle>0</CouponStyle>      <Discount>100.0000</Discount>      <Quota>0</Quota>      <TimeBegin>2026-07-23T11:50:06</TimeBegin>      <TimeEnd>2100-01-01T00:00:00</TimeEnd>      <Pici>0</Pici>      <CanUsed>false</CanUsed>      <IsUsed>false</IsUsed>      <State>0</State>      <VendorId>0</VendorId>      <CouponLimitType>0</CouponLimitType>      <ParallelShare>false</ParallelShare>      <IsBreakdown>false</IsBreakdown>      <Parallel>false</Parallel>      <DiscountUsed>0.0000</DiscountUsed>      <DiscountCurUsed>38.02</DiscountCurUsed>      <DiscountBind>0</DiscountBind>      <Pin>jd_yhLDKkvxIZLu</Pin>      <checked>false</checked>      <OrgId>6</OrgId>      <CardBrand>301994</CardBrand>      <GiftCardExtList>        <GiftCardExt>          <ExtKey>subBrandType</ExtKey>          <ExtVal>8</ExtVal>        </GiftCardExt>        <GiftCardExt>          <ExtKey>deductedSkuUuids</ExtKey>          <ExtVal>["1012_d1m3d1W1653045820404584448","1012_d1j1vj1653045746189516800"]</ExtVal>        </GiftCardExt>        <GiftCardExt>          <ExtKey>giftCardSupportSkuUuids</ExtKey>          <ExtVal>["1012_d1j1vj1653045746189516800","1012_d1m3d1W1653045820404584448"]</ExtVal>        </GiftCardExt>        <GiftCardExt>          <ExtKey>giftCardShareIndex</ExtKey>          <ExtVal>1</ExtVal>        </GiftCardExt>        <GiftCardExt>          <ExtKey>brandType</ExtKey>          <ExtVal>4</ExtVal>        </GiftCardExt>        <GiftCardExt>          <ExtKey>memberId</ExtKey>          <ExtVal>15-133268853-2</ExtVal>        </GiftCardExt>        <GiftCardExt>          <ExtKey>style</ExtKey>          <ExtVal>0</ExtVal>        </GiftCardExt>        <GiftCardExt>          <ExtKey>brandName</ExtKey>          <ExtVal>品牌饭卡</ExtVal>        </GiftCardExt>        <GiftCardExt>          <ExtKey>cardExtendInfo</ExtKey>          <ExtVal>{"rechargeScene":"1","shuntInfo":{"mealCardBridge":"1"}}</ExtVal>        </GiftCardExt>        <GiftCardExt>          <ExtKey>memberSubType</ExtKey>          <ExtVal>2</ExtVal>        </GiftCardExt>        <GiftCardExt>          <ExtKey>cardBrandName</ExtKey>          <ExtVal>七鲜咖啡饭卡</ExtVal>        </GiftCardExt>      </GiftCardExtList>    </CouponLPK>  </TheLipinkas>  <IdSchool>0</IdSchool>  <IdCompanyBranch>6</IdCompanyBranch>  <IdDelivery>0</IdDelivery>  <OrderType>22</OrderType>  <IsUseTelecomIntegral>false</IsUseTelecomIntegral>  <UnionAlternationDays>0</UnionAlternationDays>  <UnionId>0</UnionId>  <UnionTime>0001-01-01T00:00:00</UnionTime>  <ClientIP>123.112.60.4</ClientIP>  <UserId>3231805424</UserId>  <IsRegister>true</IsRegister>  <UserLevel>50</UserLevel>  <userScore>5974</userScore>  <RePrice>0.00</RePrice>  <IdBank>0</IdBank>  <PayType>0</PayType>  <BidId>0</BidId>  <Ver>0</Ver>  <IsNewOrder>false</IsNewOrder>  <StoreId>-1</StoreId>  <ParentId>0</ParentId>  <FromId>0</FromId>  <SplitType>7</SplitType>  <PayMoney>0</PayMoney>  <Executor>jd_yhLDKkvxIZLu</Executor>  <OrderBulk>0</OrderBulk>  <IsJdShip>false</IsJdShip>  <Tags>    <int>3011</int>    <int>2013</int>  </Tags>  <SendPay>00000000200000000005000002001000030030100000000000600000000001030000000000000000000100000000000100000000000000000000000000000000000000000000000000000000000000000000000000001000000000000200021300000000000000000000000000000000000000000020002000000000000000000000000000000000000000000000001010000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000</SendPay>  <TheExtTags>    <ExtTagPair>      <Key>InvoicePersonalNameENC</Key>      <Val>AAT50iRMl+5xFjX10tQfA5TLzWHzmnrefWtA4ygcO+doNuMtLio=</Val>    </ExtTagPair>    <ExtTagPair>      <Key>IsUsedGiftECard</Key>      <Val>true</Val>    </ExtTagPair>    <ExtTagPair>      <Key>mt_ext</Key>    </ExtTagPair>    <ExtTagPair>      <Key>TradeBizTags</Key>      <Val>{"newPrePay":"1","packingChargesInThreshold":"1"}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>add_lng</Key>      <Val>116.452778</Val>    </ExtTagPair>    <ExtTagPair>      <Key>SendPayDict</Key>      <Val>288:1|33:3|196:0|36:3|38:1|199:0|232:0|8:2|233:0|234:2|172:1|238:2|50:6|83:1|341:1|185:2|25:2|189:2|61:1|190:1|286:1|191:3|95:1|63:3</Val>    </ExtTagPair>    <ExtTagPair>      <Key>jnbtFlow</Key>      <Val>1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>addressId</Key>      <Val>8342407674</Val>    </ExtTagPair>    <ExtTagPair>      <Key>newInvoiceVersion</Key>      <Val>1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>user_mta_statistics_info</Key>      <Val>{"pv_sid":"1089","device_ts":"1788584148807","site_id":"JA2015_311210","uuid":"bdc54020559585f9ad2d0859b06acc5a6ad92b2b","os_plant":"apple","app_version":"15.10.71","rtm":"1788584148866"}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>Rpc_Remote_SOP_Freight</Key>      <Val>-1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>ofcSplitShuntInfo</Key>      <Val>{"ofcGiftPauseShuntFlag":"0","ofcUseSharePriceOcsDataFlag":"1","notUseAppSplitStrategiesFlag":"1"}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>giftCardDiscountList</Key>      <Val>{"usedGiftCardDiscount":0,"usedConsignmentCardDiscount":0}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>newPayShipBean</Key>      <Val>true</Val>    </ExtTagPair>    <ExtTagPair>      <Key>payToolOrderType</Key>      <Val>22</Val>    </ExtTagPair>    <ExtTagPair>      <Key>giftGivingFriendsNum</Key>      <Val/>    </ExtTagPair>    <ExtTagPair>      <Key>samSxSplit</Key>      <Val>1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>pfinderId</Key>      <Val>7139341.41435.17885841488501053</Val>    </ExtTagPair>    <ExtTagPair>      <Key>finance_ocs_uuid</Key>      <Val>bdbf179d-0ec4-4b44-9288-4853fd1a50bb</Val>    </ExtTagPair>    <ExtTagPair>      <Key>AutoShowCancelTime</Key>      <Val>1800</Val>    </ExtTagPair>    <ExtTagPair>      <Key>AutoCancelTimeSource</Key>      <Val>37</Val>    </ExtTagPair>    <ExtTagPair>      <Key>gridId</Key>      <Val>100416840660</Val>    </ExtTagPair>    <ExtTagPair>      <Key>clientSystemName</Key>      <Val>apple+15.10.71</Val>    </ExtTagPair>    <ExtTagPair>      <Key>cancelTimeReply</Key>      <Val>{'isCalculate':true,'needReCalculate':false,'cancelType':37,'timeOut':1800,'showTimeOut':1800}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>couponSupportSkuIDs</Key>      <Val>{"837990526295":[10200633419719,10232475360208,10206565206513],"1084799258533":[10200633419719,10232475360208]}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>eid</Key>      <Val>eidI2032812334s3vOCdEChkTJG6HTyUTRNhnrzgnntBAgWNSvVNOpnLDvFXzCrK/DYb8Hlh8jsoAnmpWSKxBU/Il4vCvyCBAfkPjCGBM7IAyTKYqTlj</Val>    </ExtTagPair>    <ExtTagPair>      <Key>costCenterInfo</Key>      <Val>[{"couponId":"837990526295","ruleInfo":{"ruleId":"102670226000000009001","skUuid":"1012_d1J1S4N1653045838214074368","skuId":"10206565206513"}},{"couponId":"837990526295","ruleInfo":{"ruleId":"102670226000000009001","skUuid":"1012_d1j1vj1653045746189516800","skuId":"10232475360208"}},{"couponId":"837990526295","ruleInfo":{"ruleId":"102670226000000009001","skUuid":"1012_d1m3d1W1653045820404584448","skuId":"10200633419719"}},{"promotionId":"445999378894","promotionUuId":"1035_1653046295447183363","ruleInfo":{"ruleId":"CO105900260000054881847","skUuid":"1012_d1J1S4N1653045838214074368","skuId":"10206565206513"}},{"promotionId":"455112723770","promotionUuId":"1035_1653046295447183364","ruleInfo":{"ruleId":"102670274000000008001","skUuid":"1012_d1j1vj1653045746189516800","skuId":"10232475360208"}},{"promotionId":"383502998806","promotionUuId":"1035_1653046295447183367","ruleInfo":{"ruleId":"102670274000000008001","skUuid":"1012_d1m3d1W1653045820404584448","skuId":"10200633419719"}},{"promotionId":"445999378894","promotionUuId":"1035_1653046295447183368","ruleInfo":{"ruleId":"CO105900260000054881847","skUuid":"1012_d1m3d1W1653045820404584448","skuId":"10200633419719"}},{"promotionId":"445999378894","promotionUuId":"1035_1653046295447183365","ruleInfo":{"ruleId":"CO105900260000054881847","skUuid":"1012_d1j1vj1653045746189516800","skuId":"10232475360208"}}]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>BasicGlobalDongContext</Key>      <Val>{"abTag":{"extMap":{"uts":{"c":"S","clazz":"java.lang.String","name":"uts","value":"0f31TVRjBSsyu8Pa5YLaY0NnF8fZliZuAvCFUKJhWZ1Vtnayyk8UkAc3N3d1hg/ufp7H2bnBaj1wIHwzVUCS/uu4YRnKidmJV7TRC1zI8lPvMbuOMFX1J+HL6FOHPGyMc9RCUDabDaOp4FNwQ7LchZuwYBDLMf1/OLoDszQY43Nhv9mrptSrfD2WLBwqDs7YqvXmfAVKXIEYKU7aQlgGVA=="}}},"appClient":{"areaParam":{"cityId":2802,"countyId":54757,"nationId":0,"provinceId":1,"tenant":"JD","townId":0},"brand":"apple","clientName":"apple","clientVersion":"15.10.71","extMap":{"area":{"c":"LS","clazz":"java.util.List","name":"area","value":["1","2802","54757","0"]},"frontendAppKey":{"c":"S","clazz":"java.lang.String","name":"frontendAppKey","value":"vygmwcxg14ui3jxw"},"xSdWhws":{"c":"S","clazz":"java.lang.String","name":"xSdWhws","value":"BApXW3pvhbMVDS2tQ0hJ7MUtkRH_idtsWSyiYLARX9xJ1Mtczh4O28XTqjnr_Y9F2ducA4ffV0PXZcMs"}},"ip":"123.112.60.4","model":"iPhone14,2","osVersion":"26.6.1"},"envSetting":{"currency":"CNY","extMap":{"clientMode":{"c":"S","clazz":"java.lang.String","name":"clientMode","value":"0"},"region":{"c":"S","clazz":"java.lang.String","name":"region","value":"CN"}},"language":"zh_CN"},"trafficTag":{"extMap":{},"functionId":"submitOrder","requestId":"10104892152-118335-1788584148837"},"userBasicInfo":{"eid":"eidI2032812334s3vOCdEChkTJG6HTyUTRNhnrzgnntBAgWNSvVNOpnLDvFXzCrK/DYb8Hlh8jsoAnmpWSKxBU/Il4vCvyCBAfkPjCGBM7IAyTKYqTlj","extMap":{"openudid":{"c":"S","clazz":"java.lang.String","name":"openudid","value":"bdc54020559585f9ad2d0859b06acc5a6ad92b2b"}},"pin":"jd_yhLDKkvxIZLu","uuid":"hjudwgohxzVu96krv/T6Hg=="}}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>range</Key>      <Val>{"basket":{"CombinationBundleRelation_1653045846697762816":["BundleRelation_1653045847024918528"]},"bundle":{"BundleRelation_1653045847024918528":["1012_d1m3d1W1653045820404584448","1012_d1J1S4N1653045838214074368","1012_d1j1vj1653045746189516800"]},"combinationBundle":{"CombinationBundleRelation_1653045846697762816":["BundleRelation_1653045847024918528"]},"order":{"1430476424":["CombinationBundleRelation_1653045846697762816"]}}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>aiRiskOrderEmbeddig</Key>      <Val/>    </ExtTagPair>    <ExtTagPair>      <Key>shopIdFlags</Key>      <Val>[{"siteId":1031950998,"shopId":"20507225","skuId":10206565206513},{"siteId":1031950998,"shopId":"20507225","skuId":10232475360208},{"siteId":1031950998,"shopId":"20507225","skuId":10200633419719}]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>wapuuid</Key>      <Val>bdc54020559585f9ad2d0859b06acc5a6ad92b2b</Val>    </ExtTagPair>    <ExtTagPair>      <Key>newSopShopTag</Key>      <Val>2015</Val>    </ExtTagPair>    <ExtTagPair>      <Key>order_origin_channels</Key>      <Val>1-手机端</Val>    </ExtTagPair>    <ExtTagPair>      <Key>forceBotTag</Key>      <Val>000</Val>    </ExtTagPair>    <ExtTagPair>      <Key>giftCardType</Key>      <Val>{"70B4052ECB73E829C6D5A5598D7C7D6142137470F68D5558":0}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>adid</Key>      <Val>93367F2B-7B12-4077-A863-1180F358317C</Val>    </ExtTagPair>    <ExtTagPair>      <Key>OFC_UseOfcParentOcsData</Key>      <Val>1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>skuSopJzd</Key>      <Val>[]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>couponNew</Key>      <Val>true</Val>    </ExtTagPair>    <ExtTagPair>      <Key>upmp2_trial_version</Key>      <Val>1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>poiId</Key>      <Val>35326A44796D514266667A4F334932784A5864583959</Val>    </ExtTagPair>    <ExtTagPair>      <Key>cjgCode</Key>      <Val>cn_retail_jd</Val>    </ExtTagPair>    <ExtTagPair>      <Key>projectid</Key>      <Val/>    </ExtTagPair>    <ExtTagPair>      <Key>ofcTimeLimitSplitFlag</Key>      <Val>1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>matchArea</Key>      <Val>1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>unpl</Key>      <Val>JF8EAGpnNSttURtdAx5QHEcWHA9QWVwBHhAGPGFXAA8LG1QCE1AdERl7XlVdWhRKHx9uZxRXX1NLVw4aASsiE0pfUldaCk4TBl9XBVBUXU46BisBGyIQSm1kX20PeyczZ2ADUFxRe1U1GjIrEyBI</Val>    </ExtTagPair>    <ExtTagPair>      <Key>os_version</Key>      <Val>26.6.1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>usePoi</Key>      <Val>true</Val>    </ExtTagPair>    <ExtTagPair>      <Key>updateTime</Key>      <Val>1787395204138</Val>    </ExtTagPair>    <ExtTagPair>      <Key>mt_subsite</Key>      <Val/>    </ExtTagPair>    <ExtTagPair>      <Key>add_tag</Key>      <Val>0</Val>    </ExtTagPair>    <ExtTagPair>      <Key>mt_xid</Key>      <Val>|</Val>    </ExtTagPair>    <ExtTagPair>      <Key>partner</Key>      <Val>apple</Val>    </ExtTagPair>    <ExtTagPair>      <Key>InvoiceExpend</Key>      <Val>不可见</Val>    </ExtTagPair>    <ExtTagPair>      <Key>freightAfterCoupon</Key>      <Val>true</Val>    </ExtTagPair>    <ExtTagPair>      <Key>originalOrderType</Key>      <Val>22</Val>    </ExtTagPair>    <ExtTagPair>      <Key>SOP_VENDER_SENDPAY</Key>      <Val/>    </ExtTagPair>    <ExtTagPair>      <Key>DisChannels</Key>      <Val>PHONE_MJQ</Val>    </ExtTagPair>    <ExtTagPair>      <Key>addressCreateTime</Key>      <Val>1787395185699</Val>    </ExtTagPair>    <ExtTagPair>      <Key>zwx_jdv</Key>      <Val>0|kong|t_2037863454_|apns|4810_6a96cd571e580a021ee85449@&amp;2606487a0ddfa423dc75cd0e12601868bdc772580c337d59b7b84bc8666fa53a|1788275523</Val>    </ExtTagPair>    <ExtTagPair>      <Key>isDefaultAddress</Key>      <Val>2</Val>    </ExtTagPair>    <ExtTagPair>      <Key>PromoUuid</Key>      <Val>PROMO-1788584148929</Val>    </ExtTagPair>    <ExtTagPair>      <Key>limitBuyResponseInfo</Key>      <Val>{"totalAmount":"0","balanceAmount":"0","status":5}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>add_lat</Key>      <Val>39.826822</Val>    </ExtTagPair>    <ExtTagPair>      <Key>carValueAddedService</Key>      <Val>{"serviceInfoList":[]}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>sdkServerName</Key>      <Val>6.89.69.41</Val>    </ExtTagPair>    <ExtTagPair>      <Key>couponSupportSkuUuidList</Key>      <Val>{"837990526295":["1012_d1m3d1W1653045820404584448","1012_d1J1S4N1653045838214074368","1012_d1j1vj1653045746189516800"],"1084799258533":["1012_d1m3d1W1653045820404584448","1012_d1j1vj1653045746189516800"]}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>uuidOccupyMark</Key>      <Val>1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>riskInfoToXml</Key>      <Val>{"sL":"20"}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>venderHonorInfo</Key>      <Val>{"133268853":"0"}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>deviceUuid</Key>      <Val>bdc54020559585f9ad2d0859b06acc5a6ad92b2b</Val>    </ExtTagPair>    <ExtTagPair>      <Key>cardInfo</Key>      <Val>[]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>addressDetailENC</Key>      <Val>AAT50iRMl+5xFjX10tQfA5TLqUW8LMWMYQ4vVl32MvRS56BG6fhUAe9tlf8pvfarT5va0m4+b6lQm4MHuCVSRoZZvD7LwA==</Val>    </ExtTagPair>    <ExtTagPair>      <Key>AutoCancelTime</Key>      <Val>1800</Val>    </ExtTagPair>    <ExtTagPair>      <Key>gisCoordinates</Key>      <Val>116.452625-39.826786</Val>    </ExtTagPair>    <ExtTagPair>      <Key>newCouponDian</Key>      <Val>[{"costType":6,"batchId":"1527708890","activityKey":"DJ_FP#zbau1iij","multiLabels":{"otherL":["CYBTQ","DJMSQ","DJWMQ"]},"couponMulti":{"costInfo":"{\"businessId\":111111111,\"costRuleBusinessType\":13050100}","shareSinkFlag":"1","acquisitionMethod":"指定渠道领取","djActivityInfo":"{\"djCouponId\":1047823007}","resultType":"2"},"couponId":"837990526295","couponLimitType":1,"couponPlatform":1,"couponStyle":0,"couponType":1,"popBrandRate":0.0,"venderRate":1.0,"orgType":[4],"parallelCoupon":true,"openParallelApportion":true,"breakdown":false,"limitAreaType":-1,"areaLevel":2,"selfCostType":1,"binaryType":0},{"costType":6,"batchId":"1568276663","activityKey":"DJ_BA#bazc3s8l","multiLabels":{"otherL":["WMKDQ","USEINCJYK","OVOFWFQ","DJWMQ"]},"couponMulti":{"costInfo":"{\"businessId\":1566102200056418,\"costRuleBusinessType\":13050100}","shareSinkFlag":"1","acquisitionMethod":"指定渠道领取","djActivityInfo":"{\"djCouponId\":1566102200056418}","resultType":"2"},"couponId":"1084799258533","couponLimitType":0,"couponPlatform":1,"couponStyle":54,"couponType":17,"popBrandRate":1.0,"venderRate":0.0,"orgType":[4],"parallelCoupon":true,"openParallelApportion":true,"breakdown":false,"limitAreaType":-1,"areaLevel":2,"selfCostType":1,"binaryType":0}]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>tradeSoaMerger</Key>      <Val>1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>splitGiftRelation</Key>      <Val>2</Val>    </ExtTagPair>    <ExtTagPair>      <Key>outerIds</Key>      <Val>{"10206565206513":"3840672700","10200633419719":"3764325292","10232475360208":"10232475360208"}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>giftGivingType</Key>      <Val/>    </ExtTagPair>    <ExtTagPair>      <Key>aerfaTime</Key>      <Val>{"apt":[{"venderId":133268853,"codDate":"2026-09-05T00:00:00","batch":null,"codTime":null,"carrier":"[]","idSopShipmentType":71,"offset":0,"batchId":0,"menDianId":0,"stationId":0,"halfReceive":0,"cyjx":0,"selectedItem":1,"newstoretype":"3","finalDelieveredTime":"2026-09-05 13:29:00","businessBeginTime":null,"shipType":2,"businessEndTime":null,"siteId":1031950998,"transferDays":null,"idStorePickShipmentType":null,"skuUuidList":null,"isWorkerIn":true,"isCrssDay":false,"Speedhour":"65","IsNewVersion":1}],"dpt":[]}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>couponPlatFormType</Key>      <Val>{"837990526295":1,"1084799258533":1}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>OrderSplitShuntInfo</Key>      <Val>{"pointsShareAdjustment":1,"storeFreightOcsSplitFlag":1,"jingDouSkuDeductionFlag":1,"sameSkuPriceCouponShareAdjustment":1,"couponSortSplitFlag":1,"serviceFeeShareNewRule":1,"freightCouponShareAdjustment":1,"sameSkuPriceCardShareAdjustment":1,"sameSkuPriceRedPacketShareAdjustment":1,"indexCompositeSuit":1,"contractPhoneSortOptimize":1,"openParallelApportion":1,"tradeInDeliverNewFirst":1,"stepParallelMix":1,"tradeInShuntFlag":1,"mixedSettlement":1,"isCentUnit":1,"endPaymentPromiseFlag":1,"tradeInOldDeductionFlag":1,"freightShareAdjustment":1,"inventoryAntiArbitrageFlag":1}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>jdBeanDeductionRule</Key>      <Val>{"beanBalance":215,"channelId":10000,"deductionAmount":0.00,"deductionRatio":50,"deductionType":0,"enjoyValue":5974,"exchangeRate":100,"lowerEnableAmount":20.00,"lowerLimit":500,"orderAmount":36.80,"ruleId":3,"siteId":301,"usableOrderAmount":36.80,"userMark":1}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>biometricSDKToken</Key>      <Val>jdd0173YL25QRDZQE7BU2BPMWVUBOSMUCH7UL2XCGZXVM4LFDKZN74RPXJR2YN5BBI7TDQLQQ4SG53RTJBDP57PRV7Y7GHHGJPRGXRLEZFUQ01234567</Val>    </ExtTagPair>    <ExtTagPair>      <Key>port</Key>      <Val/>    </ExtTagPair>    <ExtTagPair>      <Key>couponRecommendTraceId</Key>      <Val>0fd43272-ffdc-4bfa-b370-a2ff9a520c3d</Val>    </ExtTagPair>    <ExtTagPair>      <Key>basketTag</Key>      <Val>{"allHorizontalTags":["core.trade-HTG#jd.cn.jdr.jszt:main"],"allVerticalTags":["CombinationBundleRelation_1653045846697762816"],"horizontalTags":{"CombinationBundleRelation_1653045846697762816":["core.trade-HTG#jd.cn.jdr.jszt:main"]},"orderTagNamespace":["jd.cn.jdr.jszt:order:main"],"verticalTags":{"CombinationBundleRelation_1653045846697762816":"core.trade-VTG#jd.cn.jdr.3c:jd.daojia"}}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>requestConditionTypes</Key>      <Val>[105,106,301,305,509,546,307,311,324,107,326,327,325,351,353,508,521,522,523,529,528,525,515,1005,1013,535,106,542,543,519,550,553,551,559,560,562,561,542,566,538,540]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>orderSnapshot</Key>      <Val>{"product":{"collection":{},"empty":false,"itemList":[{"empty":false,"item":{"skuId":"10232475360208"},"supportUuidList":["1012_d1j1vj1653045746189516800"]},{"empty":false,"item":{"skuId":"10200633419719"},"supportUuidList":["1012_d1m3d1W1653045820404584448"]},{"empty":false,"item":{"skuId":"10206565206513"},"supportUuidList":["1012_d1J1S4N1653045838214074368"]}],"nameSpace":"product"},"trade":{"collection":{"functionTags":"[invoiceUpgrade, 3CreditSwap, exchangeRateQuery, surpriseRedEnvelopeCoupon, showGovSubsidyInPreSale, checkLimitAreaZfxfq, giftGivingGiftBox, superMonthlyBrandMealCardKeepSelect, deliveryPriceSupportRedPacket, speedDeliveryStorePick, ppfkdwcDefaultSelect, indexSuit, onsiteMeasure, supportService3csPromise, index, portPick, ebikeRegisterOptimization, hkPopDirectMail, deliveryGroupBuying, turnOrgTypeOpt, indexGovSubsidy, notReceiveAliPayTag, mixYsfPaySupport, transferShipment, o2nAppleValuation, multiInstantChargeMealCard, deliveryInstallPromise, idCardUploadOptimize, healthCardRedPacket, rideStorePick, unUseDefaultServiceItem, mealNewCombo, topUpForMe, recommendGovSubsidy, checkOutPaymentFront, needSupportOverseasLocalDelivery, useAdvancedCouponPackage, sevenFreshPlusInterest, oneToOneTag, overseasFreightCoupon, govSubsidyOverlayPlus, offshoreDutyFree, govSubsidyInvoiceImprove, 3cRecyclePriceLimit, supportTaxRefund, changeOverseaJdShip, supportPresaleInvoiceModify, supportPickCalendarList, popDirectShip, bPlusJmjyRenew, shoppingCardSubAsset, bookIncentive, supportSplitDelivery, futureCalcGov, specifyPosition, recommendCalendar, privacyProtectionTag, trialProductSupportSelect, serviceFeeCoupon, xnztHitTag, o2nCarTires, cloudQuickPay, userPreferencesFlag, overseaSettlement, packingChargesInThreshold, govSubsidyInvoiceOptimization, brandP0, PLUS_YYLM, assetShieldGov, installPromiseOptimization, cardRightUpgrade, tariffNotifyQuery, checkOutWithRechargeShoppingCardV2, supportSaveMoneyRedPacket, daoJiaSupportInvoice, brandP1, supportEasyPayment, instantCharge, onTimeDelivery, multipleLogistics, outOfStockRecommend, getSelectRechargeCardResult, takeOutRemarkRule, medicalInsuranceNewVersion, mealCardFloor, regularEnjoyFirst, giftGivingTabSelf, o2nUnionPay, jingDouSkuDeduction, giftBoxSelectVal, supportExpectShowType, transferUuidToCart, couponSuitDiscountBuy, pickUpToStoreMode, depositUseGiftCard, zsdInstallPhaseTwo, forwardPromiseRequestRorPendingOrder, mixJdAndYsfPaySupport, trueSelfOperatedO2O, PLUS_LX_SUPPORT_ZERO, calendarTimePoint, giftBoxSelect, selectMedical, superMonthlyBrandMealCardCoupon, supportCalendarExtendDay, zcPromise, mealCardGroup, enterpriseRelaxationCT, userPhoneCheck, openRXJXQ, unUseDefaultFreeload, popForceFreePostal, multipleCalendarFlag, giftBox, supportUseCreditCard, realtimeCouponPackage, brandSuperStore, paymentDiscount, supportMainYhdCouponPack, couponPackageMix, govQualityGroup, aggressivePromise, subsidyReduce, policyDiscount, deliverNewFirst, healthIncentive, balanceSkuDeduction, supportPlusSignNumber, sevenFreshCoffeeDiy, plusxnk, yhdCSZ, remarkRule, fullRiderNewVersion, superMonthlyBrandMealCard, supportDefaultInvoice]","tradeEntranceList":"[30, 52, 30]"},"empty":false,"itemList":[],"nameSpace":"trade"},"shoppingList":{"collection":{},"empty":false,"itemList":[{"empty":false,"item":{"freight.pop.interface":{},"shipment.ship.interface":{"storeType":"3","factoryShip":"0","isLOC":"0","productCategory":"1012"}},"supportUuidList":["1012_d1J1S4N1653045838214074368"]},{"empty":false,"item":{"freight.pop.interface":{},"shopping.amount":[{"domainNamespace":"core.trade-DM#trade.price","relationUUID":"1012_d1j1vj1653045746189516800","amount":"29.80"},{"specificItem":"discount","domainNamespace":"core.trade-DM#trade.promotion","relationUUID":"1012_d1j1vj1653045746189516800","amount":"2.90"},{"domainNamespace":"core.trade-DM#trade.promotion","relationUUID":"1012_d1j1vj1653045746189516800","amount":"2.90"},{"domainNamespace":"core.trade-DM#trade.serviceFee","relationUUID":"1012_d1j1vj1653045746189516800","amount":"2.45"},{"specificItem":"riderServiceFee","domainNamespace":"core.trade-DM#trade.serviceFee","relationUUID":"1012_d1j1vj1653045746189516800","amount":"1.45"},{"specificItem":"packageFee","domainNamespace":"core.trade-DM#trade.serviceFee","relationUUID":"1012_d1j1vj1653045746189516800","amount":"1.00"},{"domainNamespace":"core.trade-DM#trade.coupon","relationUUID":"1012_d1j1vj1653045746189516800","amount":"10.00"},{"domainNamespace":"core.trade-DM#trade.freight","relationUUID":"1012_d1j1vj1653045746189516800","amount":"1.50"},{"specificItem":"couponDiscount","domainNamespace":"core.trade-DM#trade.coupon","relationUUID":"1012_d1j1vj1653045746189516800","amount":"10.00"},{"specificItem":"serviceFeeCouponDiscount","domainNamespace":"core.trade-DM#trade.coupon","relationUUID":"1012_d1j1vj1653045746189516800","amount":"1.45"},{"specificItem":"riderServiceFeeCouponDiscount","domainNamespace":"core.trade-DM#trade.coupon","relationUUID":"1012_d1j1vj1653045746189516800","amount":"1.45"},{"domainNamespace":"core.trade-DM#trade.giftCard","relationUUID":"1012_d1j1vj1653045746189516800","amount":"19.40"},{"specificItem":"insteadRechargeServiceFee","domainNamespace":"core.trade-DM#trade.giftCard","relationUUID":"1012_d1j1vj1653045746189516800","amount":"19.01"},{"specificItem":"totalShoppingDeliveryPrice","domainNamespace":"core.trade-DM#trade.amount","relationUUID":"1012_d1j1vj1653045746189516800","amount":"16.56"},{"specificItem":"deliveryPrice","domainNamespace":"core.trade-DM#trade.amount","relationUUID":"1012_d1j1vj1653045746189516800","amount":"16.56"},{"specificItem":"shoppingFactAmount","domainNamespace":"core.trade-DM#trade.amount","relationUUID":"1012_d1j1vj1653045746189516800","amount":"19.01"},{"specificItem":"shoppingPledgeAmount","domainNamespace":"core.trade-DM#trade.amount","relationUUID":"1012_d1j1vj1653045746189516800","amount":"16.90"}],"shipment.ship.interface":{"storeType":"3","factoryShip":"0","isLOC":"0","productCategory":"1012"}},"supportUuidList":["1012_d1j1vj1653045746189516800"]},{"empty":false,"item":{"freight.pop.interface":{},"shopping.amount":[{"domainNamespace":"core.trade-DM#trade.price","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"29.80"},{"specificItem":"discount","domainNamespace":"core.trade-DM#trade.promotion","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"2.90"},{"domainNamespace":"core.trade-DM#trade.promotion","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"2.90"},{"domainNamespace":"core.trade-DM#trade.serviceFee","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"2.45"},{"specificItem":"riderServiceFee","domainNamespace":"core.trade-DM#trade.serviceFee","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"1.45"},{"specificItem":"packageFee","domainNamespace":"core.trade-DM#trade.serviceFee","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"1.00"},{"domainNamespace":"core.trade-DM#trade.coupon","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"10.00"},{"domainNamespace":"core.trade-DM#trade.freight","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"1.5"},{"specificItem":"couponDiscount","domainNamespace":"core.trade-DM#trade.coupon","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"10.00"},{"specificItem":"serviceFeeCouponDiscount","domainNamespace":"core.trade-DM#trade.coupon","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"1.45"},{"specificItem":"riderServiceFeeCouponDiscount","domainNamespace":"core.trade-DM#trade.coupon","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"1.45"},{"domainNamespace":"core.trade-DM#trade.giftCard","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"19.40"},{"specificItem":"insteadRechargeServiceFee","domainNamespace":"core.trade-DM#trade.giftCard","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"19.01"},{"specificItem":"totalShoppingDeliveryPrice","domainNamespace":"core.trade-DM#trade.amount","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"16.56"},{"specificItem":"deliveryPrice","domainNamespace":"core.trade-DM#trade.amount","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"16.56"},{"specificItem":"shoppingFactAmount","domainNamespace":"core.trade-DM#trade.amount","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"19.01"},{"specificItem":"shoppingPledgeAmount","domainNamespace":"core.trade-DM#trade.amount","relationUUID":"1012_d1m3d1W1653045820404584448","amount":"16.90"}],"shipment.ship.interface":{"storeType":"3","factoryShip":"0","isLOC":"0","productCategory":"1012"}},"supportUuidList":["1012_d1m3d1W1653045820404584448"]}],"nameSpace":"shoppingList"},"shipment":{"collection":{},"empty":false,"itemList":[{"empty":false,"item":{"isSelected":"true","shipmentType":"71"},"supportUuidList":["1012_d1m3d1W1653045820404584448","1012_d1J1S4N1653045838214074368","1012_d1j1vj1653045746189516800"]}],"nameSpace":"shipment"},"serviceTag":{"collection":{},"empty":false,"itemList":[{"empty":false,"item":{"tagType":"tsfw","tagCode":"p178"},"supportUuidList":["1012_d1m3d1W1653045820404584448"]},{"empty":false,"item":{"tagType":"tsfw","tagCode":"p193"},"supportUuidList":["1012_d1m3d1W1653045820404584448"]},{"empty":false,"item":{"tagType":"tsfw","tagCode":"p178"},"supportUuidList":["1012_d1j1vj1653045746189516800"]},{"empty":false,"item":{"tagType":"tsfw","tagCode":"p193"},"supportUuidList":["1012_d1j1vj1653045746189516800"]},{"empty":false,"item":{"tagType":"tsfw","tagCode":"p178"},"supportUuidList":["1012_d1J1S4N1653045838214074368"]},{"empty":false,"item":{"tagType":"tsfw","tagCode":"p193"},"supportUuidList":["1012_d1J1S4N1653045838214074368"]}],"nameSpace":"serviceTag"},"stock":{"collection":{},"empty":false,"itemList":[{"empty":false,"item":{"stockState":"33"},"supportUuidList":["1012_d1m3d1W1653045820404584448"]},{"empty":false,"item":{"stockState":"33"},"supportUuidList":["1012_d1J1S4N1653045838214074368"]},{"empty":false,"item":{"stockState":"33"},"supportUuidList":["1012_d1j1vj1653045746189516800"]}],"nameSpace":"stock"}}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>subsidySupportBiz</Key>      <Val>{"supportTenBillion":"1"}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>newPromotionRisk</Key>      <Val>2019</Val>    </ExtTagPair>    <ExtTagPair>      <Key>riskUser</Key>      <Val>false</Val>    </ExtTagPair>    <ExtTagPair>      <Key>orderSourceInfo</Key>      <Val>{"skuSource":92,"sourceType":6}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>ClientVersion</Key>      <Val>15.10.71</Val>    </ExtTagPair>    <ExtTagPair>      <Key>openudid</Key>      <Val>bdc54020559585f9ad2d0859b06acc5a6ad92b2b</Val>    </ExtTagPair>    <ExtTagPair>      <Key>notHitGovActivityReason</Key>      <Val>{"allSku":{"allActivity":6}}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>promotionCostRuleInfo</Key>      <Val>[{"costInfo":"{\"businessId\":\"QmssjueicnullVcQdod\",\"costRuleBusinessType\":13040800}","djActivityInfo":"{\"djActivityId\":\"QmssjueicnullVcQdod\",\"djPromoId\":\"DJFP_23565741_126381278\",\"djType\":\"8_0\"}","levelId":"26281162","promotionId":"445999378894","promotionUuId":"1035_1653046295447183363"},{"costInfo":"{\"businessId\":\"ALL_S8_BUSINESS_ID\",\"costRuleBusinessType\":\"13010100\"}","djActivityInfo":"{\"djActivityId\":\"2742556295\",\"djPromoId\":\"122999231684\",\"djType\":\"4\"}","promotionId":"455112723770","promotionUuId":"1035_1653046295447183364"},{"costInfo":"{\"businessId\":\"ALL_S8_BUSINESS_ID\",\"costRuleBusinessType\":\"13010100\"}","djActivityInfo":"{\"djActivityId\":\"2679362136\",\"djPromoId\":\"97895449167\",\"djType\":\"4\"}","promotionId":"383502998806","promotionUuId":"1035_1653046295447183367"},{"costInfo":"{\"businessId\":\"QmssjueicnullVcQdod\",\"costRuleBusinessType\":13040800}","djActivityInfo":"{\"djActivityId\":\"QmssjueicnullVcQdod\",\"djPromoId\":\"DJFP_23565741_126381278\",\"djType\":\"8_0\"}","levelId":"26281162","promotionId":"445999378894","promotionUuId":"1035_1653046295447183368"},{"costInfo":"{\"businessId\":\"QmssjueicnullVcQdod\",\"costRuleBusinessType\":13040800}","djActivityInfo":"{\"djActivityId\":\"QmssjueicnullVcQdod\",\"djPromoId\":\"DJFP_23565741_126381278\",\"djType\":\"8_0\"}","levelId":"26281162","promotionId":"445999378894","promotionUuId":"1035_1653046295447183365"}]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>limitBuy_areaHitInfo</Key>      <Val>{}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>tradeEntranceList</Key>      <Val>["30","52","30"]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>UserAgent</Key>      <Val>JD4iPhone/170968%20(iPhone;%20iOS%2026.6.1;%20Scale/3.00);jdmall;iphone;version/15.10.71;build/170968;network/wifi;screen/1170x2532;os/26.6.1;lang/zh_CN;apmHit/20</Val>    </ExtTagPair>    <ExtTagPair>      <Key>client</Key>      <Val>apple</Val>    </ExtTagPair>    <ExtTagPair>      <Key>orderPromotionTags</Key>      <Val>[2019]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>__jda</Key>      <Val>122270672.17864238401301869947919.1786423840.1786423840.1786423840.1||bdc54020559585f9ad2d0859b06acc5a6ad92b2b||null</Val>    </ExtTagPair>    <ExtTagPair>      <Key>app_lbs_info</Key>      <Val>{"lbs_lat":"39.826822","lbs_lng":"116.452778","phone_model":"an"}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>orderSource</Key>      <Val>0010020200</Val>    </ExtTagPair>    <ExtTagPair>      <Key>orderPre</Key>      <Val>0</Val>    </ExtTagPair>    <ExtTagPair>      <Key>plusUserFlag</Key>      <Val>1000000000000000201000000000012100000000000000005200001002000000000000000000000000010000000000000000</Val>    </ExtTagPair>    <ExtTagPair>      <Key>vendorRemarkInfo</Key>      <Val>[{"deliveryRemark":[{"level1":"1","type":"3","level2":"家门口"},{"level1":"1","type":"4","level2":"需要打电话"},{"level1":"1","type":"7","level2":"需要敲门/按门铃"},{"level1":"1","type":"9","level2":"需要发短信"},{"level1":"1","type":"8","level2":"需要"}],"vendorId":133268853,"siteId":"1031950998"}]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>payToolSendPay</Key>      <Val>{"287":"1","1414":"1","288":"0","289":"1","1460":"1","96":"1"}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>JDCombineSiteInfo</Key>      <Val>[{"tableware":"商家按餐量提供","latitude":39.865608,"siteName":"七鲜咖啡·京东自营（时代Life店）","open_service":1,"businessEndTime":"20:50","registerSource":"7","addressCityCode":"2805","chanelId":10001,"addressCountryCode":"55637","siteCodeFlag":"0","omni_channel_store":1,"addressProvinceCode":"1","longitude":116.435627,"effectiveness":1,"siteAddress":"北京丰台区方庄街道北京市丰台区方庄时代life广场地下一层B1-PW-01（七鲜超市）","siteLogo":"jfs/t1/522677/39/184/310704/6a9aa57cF5a8d22a1/012f32032086b4c2.png","businessStartTime":"09:00","storeTagInfo":{"dining_in":"7","is_hegui":"1","pickup_packing_fee":"2","Instant_consume":"1","support_self":"1","store_nature":"1","DDTGMD_lyfs":"0","city_delivery":"0","pickup_code":"0","boss_pay":"1","pickup_type":"0","support_redeem":"1","takeaway_store":"1","hide_phone":"0","zyms":"1","order_adjust":"1","omni_channel_store":"1","monthly_card":"1","effectiveness":"1","yjs_center":"2","overdue_free_order":"0","today_reserve":"0","exclusive_sale":"1","yaojisong":"2","order_adjust_list":"1|2|3","meal_card":"1","all_day_open":"2","dj_o2o_store":"1","support_delivery":"1","privacy_num":"1","gap_reserve":"1","store_dada":"1","home_packing_fee":"1","jddj_store":"1","delivery_logo":"2","location_feature":"2","delivery_mode":"2"},"addressStreetCode":"0","categoryId2":"1931","delivery_strategy":3,"jddj_store":1,"siteId":"1031950998","service_no":"order_adjust","addressProvinceName":"北京","businessServiceList":[1],"delivery_mode":2}]</Val>    </ExtTagPair>    <ExtTagPair>      <Key>jiesuan_custom_biz_tags</Key>      <Val>{"0":"1","3":"1"}</Val>    </ExtTagPair>    <ExtTagPair>      <Key>ofc_order_num</Key>      <Val>3</Val>    </ExtTagPair>    <ExtTagPair>      <Key>venderRootOrderId</Key>      <Val>3612218005448003</Val>    </ExtTagPair>    <ExtTagPair>      <Key>limitBuyUUID</Key>      <Val>3612218005448003</Val>    </ExtTagPair>    <ExtTagPair>      <Key>__jdv</Key>      <Val>232945309|kong|t_2037863454_|apns|4810_6a96cd571e580a021ee85449@&amp;2606487a0ddfa423dc75cd0e12601868bdc772580c337d59b7b84bc8666fa53a|1788275523</Val>    </ExtTagPair>    <ExtTagPair>      <Key>oldToNewFlow</Key>      <Val>1</Val>    </ExtTagPair>    <ExtTagPair>      <Key>userFlagTags</Key>      <Val>{"20000003":"1","20000002":"0","20000004":"1","2189413":"1","253962":"0","253963":"0","2293652":"1","255796":"100022873091;0,100029019138;0,100030361289;0,100015916939;0,100030303884;0,100026196452;0","2186368":"222","31":"1","20000001":"0","2442990":"PL9h3M0wXF","240568":"1","2452503":"7","217794":"1","10000034":"0","968":"0","2188536":"201","2188537":"2011","2240126":"0","2240125":"0","2240127":"0","2245018":"0","2245017":"0","2245016":"0","2188981":"0","10000033":"0","2453846":"0","10000017":"0","10000018":"0","2458617":"1","985":"0","986":"0","2297319":"7;8","10000001":"1","10000002":"0","10000007":"2","10000008":"0","2184360":"1","991":"0","2184361":"0","992":"1","2184362":"1","2443312":"PL9h3M0wXF,P7f7R3T6JD","240582":"1792252799","2188838":"1","2184359":"1","2292906":"1","2283116":"1","2187037":"00","2239193":"1","2464226":"3;1,7;2,15;7,30;15,60;15","2246744":"1","240387":"2","2297939":"1","2245536":"3","2440706":"low","2242930":"4","2373620":"4"}</Val>    </ExtTagPair>  </TheExtTags>  <CSOrderType>0</CSOrderType>  <InitFactPrice>38.02</InitFactPrice>  <Status>5</Status>  <Status2>9</Status2>  <Printx>0</Printx>  <Ziti>0</Ziti>  <Yn>1</Yn>  <IsForAddCoupon>false</IsForAddCoupon>  <IsSubsidy>false</IsSubsidy>  <CreateDate>2026-09-05T12:55:49</CreateDate>  <ScareBuyState>0</ScareBuyState>  <Pop>    <VenderId>133268853</VenderId>    <VenderName>上海鲜莳极速达电子商务有限公司北京安化北里分公司</VenderName>    <VenderType>111</VenderType>    <AreaNum>1</AreaNum>  </Pop>  <froms/>  <IsUseScore>false</IsUseScore>  <JiFenCount>0</JiFenCount>  <JiFenDiscountMoney>0</JiFenDiscountMoney>  <bigItemCodTime>0</bigItemCodTime>  <PaymentInfoList>    <OrderPaymentInfo>      <IdPaymentType>4</IdPaymentType>      <SupportedSkuIdList>        <long>10206565206513</long>        <long>10232475360208</long>        <long>10200633419719</long>      </SupportedSkuIdList>      <SupportedSkuUuidList>        <string>1012_d1J1S4N1653045838214074368</string>        <string>1012_d1j1vj1653045746189516800</string>        <string>1012_d1m3d1W1653045820404584448</string>      </SupportedSkuUuidList>    </OrderPaymentInfo>  </PaymentInfoList>  <ShipmentInfoList>    <OrderShipmentInfo>      <IdShipmentType>70</IdShipmentType>      <SupportedSkuIdList>        <long>10232475360208</long>        <long>10200633419719</long>        <long>10206565206513</long>      </SupportedSkuIdList>      <IsJdShip>false</IsJdShip>      <PaymentWay>0</PaymentWay>      <CodDate>2026-09-05T00:00:00</CodDate>      <CodTime>1</CodTime>      <IsCodInform>false</IsCodInform>      <IdPickSite>0</IdPickSite>      <SupportedSkuUuidList>        <string>1012_d1m3d1W1653045820404584448</string>        <string>1012_d1J1S4N1653045838214074368</string>        <string>1012_d1j1vj1653045746189516800</string>      </SupportedSkuUuidList>      <IdStorePickShipmentType>0</IdStorePickShipmentType>    </OrderShipmentInfo>  </ShipmentInfoList>  <FreightInfo>    <FreightEntity>      <Wid>0</Wid>      <VendorId>133268853</VendorId>      <Num>0</Num>      <NeedFee>3.00</NeedFee>      <Type>3</Type>      <FreightList>        <Freight>          <Fee>3.00</Fee>          <Type>1111</Type>          <SkuUuidList>            <string>1012_d1J1S4N1653045838214074368</string>            <string>1012_d1j1vj1653045746189516800</string>            <string>1012_d1m3d1W1653045820404584448</string>          </SkuUuidList>          <SubType>0</SubType>          <FeeUuid>1</FeeUuid>        </Freight>        <Freight>          <Fee>3.00</Fee>          <Type>1113</Type>          <SkuUuidList>            <string>1012_d1J1S4N1653045838214074368</string>            <string>1012_d1j1vj1653045746189516800</string>            <string>1012_d1m3d1W1653045820404584448</string>          </SkuUuidList>          <SubType>0</SubType>          <FeeUuid>2</FeeUuid>        </Freight>        <Freight>          <Fee>0</Fee>          <Type>1117</Type>          <SkuUuidList>            <string>1012_d1J1S4N1653045838214074368</string>            <string>1012_d1j1vj1653045746189516800</string>            <string>1012_d1m3d1W1653045820404584448</string>          </SkuUuidList>          <siteActualFavour>3.00</siteActualFavour>          <SubType>1</SubType>          <FeeUuid>3</FeeUuid>        </Freight>      </FreightList>      <VendorType>111</VendorType>      <SiteId>1031950998</SiteId>      <BeforeSiteActualFavour>6.00</BeforeSiteActualFavour>      <TheExtTags>        <ExtTagPair>          <Key>supplyPrice</Key>          <Val>0</Val>        </ExtTagPair>        <ExtTagPair>          <Key>weatherLevel</Key>          <Val>1</Val>        </ExtTagPair>        <ExtTagPair>          <Key>originalPeriodPrice</Key>          <Val>0.00</Val>        </ExtTagPair>      </TheExtTags>    </FreightEntity>  </FreightInfo>  <DParentId>0</DParentId>  <IsShcoolPick>false</IsShcoolPick>  <ServiceInfo>    <OrderServiceInfoList>      <OrderServiceInfo>        <OrderServiceType>3501</OrderServiceType>        <OrderServiceName>轻餐饮打包费</OrderServiceName>        <OrderTotalFee>2.00</OrderTotalFee>      </OrderServiceInfo>      <OrderServiceInfo>        <OrderServiceType>3003</OrderServiceType>        <OrderServiceName>1v1急送服务费</OrderServiceName>        <OrderTotalFee>2.9</OrderTotalFee>      </OrderServiceInfo>      <OrderServiceInfo>        <OrderServiceType>3002</OrderServiceType>        <OrderServiceName>小时购包装费</OrderServiceName>        <OrderTotalFee>0.00</OrderTotalFee>      </OrderServiceInfo>      <OrderServiceInfo>        <OrderServiceType>4602</OrderServiceType>        <OrderServiceName>代我充用卡还款项</OrderServiceName>        <OrderTotalFee>38.02</OrderTotalFee>      </OrderServiceInfo>    </OrderServiceInfoList>    <ServiceTypeList>      <ServiceType>        <ServiceTypeId>3501</ServiceTypeId>        <IdInfoList>          <IdInfo>            <Id>133268853</Id>            <TotalFee>2.00</TotalFee>            <ServiceList>              <Service>                <ServiceId>1</ServiceId>                <FeeList>                  <Fee>                    <PerFee>1.00</PerFee>                    <SkuUuidList>                      <string>1012_d1j1vj1653045746189516800</string>                    </SkuUuidList>                    <PerFeeUuid>1</PerFeeUuid>                    <TheExtTags>                      <ExtTagPair>                        <Key>packingFeePattern</Key>                        <Val>1</Val>                      </ExtTagPair>                      <ExtTagPair>                        <Key>skuShareAmount</Key>                        <Val>[{"amount":1.00,"skuUuid":"1012_d1j1vj1653045746189516800"}]</Val>                      </ExtTagPair>                    </TheExtTags>                  </Fee>                </FeeList>              </Service>              <Service>                <ServiceId>1</ServiceId>                <FeeList>                  <Fee>                    <PerFee>1.00</PerFee>                    <SkuUuidList>                      <string>1012_d1m3d1W1653045820404584448</string>                    </SkuUuidList>                    <PerFeeUuid>2</PerFeeUuid>                    <TheExtTags>                      <ExtTagPair>                        <Key>packingFeePattern</Key>                        <Val>1</Val>                      </ExtTagPair>                      <ExtTagPair>                        <Key>skuShareAmount</Key>                        <Val>[{"amount":1.00,"skuUuid":"1012_d1m3d1W1653045820404584448"}]</Val>                      </ExtTagPair>                    </TheExtTags>                  </Fee>                </FeeList>              </Service>            </ServiceList>            <SiteId>1031950998</SiteId>            <ServiceMainType>3</ServiceMainType>            <ServiceSceneType>3</ServiceSceneType>            <ServiceBizType>2</ServiceBizType>          </IdInfo>        </IdInfoList>      </ServiceType>      <ServiceType>        <ServiceTypeId>3003</ServiceTypeId>        <IdInfoList>          <IdInfo>            <Id>133268853</Id>            <TotalFee>2.9</TotalFee>            <ServiceList>              <Service>                <FeeList>                  <Fee>                    <PerFee>2.9</PerFee>                    <SkuUuidList>                      <string>1012_d1m3d1W1653045820404584448</string>                      <string>1012_d1J1S4N1653045838214074368</string>                      <string>1012_d1j1vj1653045746189516800</string>                    </SkuUuidList>                    <PerFeeUuid>3</PerFeeUuid>                    <TheExtTags>                      <ExtTagPair>                        <Key>skuShareAmount</Key>                        <Val>[{"skuUuid":"1012_d1m3d1W1653045820404584448","amount":"1.45"},{"skuUuid":"1012_d1j1vj1653045746189516800","amount":"1.45"}]</Val>                      </ExtTagPair>                    </TheExtTags>                  </Fee>                </FeeList>              </Service>            </ServiceList>            <SiteId>1031950998</SiteId>            <ServiceMainType>3</ServiceMainType>            <ServiceSceneType>3</ServiceSceneType>            <ServiceBizType>2</ServiceBizType>          </IdInfo>        </IdInfoList>      </ServiceType>      <ServiceType>        <ServiceTypeId>3002</ServiceTypeId>        <IdInfoList>          <IdInfo>            <Id>133268853</Id>            <TotalFee>0.00</TotalFee>            <ServiceList>              <Service>                <ServiceId>1</ServiceId>                <FeeList>                  <Fee>                    <PerFee>0.00</PerFee>                    <SkuUuidList>                      <string>1012_d1J1S4N1653045838214074368</string>                      <string>1012_d1j1vj1653045746189516800</string>                      <string>1012_d1m3d1W1653045820404584448</string>                    </SkuUuidList>                    <PerFeeUuid>4</PerFeeUuid>                  </Fee>                </FeeList>              </Service>            </ServiceList>            <SiteId>1031950998</SiteId>            <ServiceMainType>3</ServiceMainType>            <ServiceSceneType>3</ServiceSceneType>            <ServiceBizType>2</ServiceBizType>          </IdInfo>        </IdInfoList>      </ServiceType>      <ServiceType>        <ServiceTypeId>4602</ServiceTypeId>        <IdInfoList>          <IdInfo>            <Id>0</Id>            <TotalFee>38.02</TotalFee>            <ServiceList>              <Service>                <ServiceId>46021</ServiceId>                <ServiceName>代我充用卡还款项</ServiceName>                <FeeList>                  <Fee>                    <PerFee>38.02</PerFee>                    <SkuUuidList>                      <string>1012_d1m3d1W1653045820404584448</string>                      <string>1012_d1j1vj1653045746189516800</string>                    </SkuUuidList>                    <PerFeeUuid>5</PerFeeUuid>                    <TheExtTags>                      <ExtTagPair>                        <Key>relatedGiftCardId</Key>                        <Val>JDSM0003567005949</Val>                      </ExtTagPair>                      <ExtTagPair>                        <Key>memberSubType</Key>                        <Val>2</Val>                      </ExtTagPair>                    </TheExtTags>                  </Fee>                </FeeList>              </Service>            </ServiceList>          </IdInfo>        </IdInfoList>      </ServiceType>    </ServiceTypeList>  </ServiceInfo>  <AssetPaymentInfo>    <Amount>0.78</Amount>    <AssetInfoList>      <AssetInfo>        <AssetType>32</AssetType>        <AssetAmount>0.78</AssetAmount>        <AssetList>          <AssetItem>            <Id>71639323875</Id>            <Type>2</Type>            <Content>品牌饭卡</Content>            <PayMoney>0.78</PayMoney>            <SupportSkuUuids>              <string>1012_d1m3d1W1653045820404584448</string>              <string>1012_d1j1vj1653045746189516800</string>            </SupportSkuUuids>            <AssetExtList>              <AssetExt>                <ExtKey>activityId</ExtKey>                <ExtVal>4583982</ExtVal>              </AssetExt>              <AssetExt>                <ExtKey>balance</ExtKey>                <ExtVal>2.00</ExtVal>              </AssetExt>              <AssetExt>                <ExtKey>beginTime</ExtKey>                <ExtVal>2026-07-23T11:50:01</ExtVal>              </AssetExt>              <AssetExt>                <ExtKey>endTime</ExtKey>                <ExtVal>2026-09-21T23:59:59</ExtVal>              </AssetExt>              <AssetExt>                <ExtKey>channel</ExtKey>                <ExtVal>virtual-card-sdk-jd-com</ExtVal>              </AssetExt>              <AssetExt>                <ExtKey>faceValue</ExtKey>                <ExtVal>2.00</ExtVal>              </AssetExt>              <AssetExt>                <ExtKey>HbState</ExtKey>                <ExtVal>3</ExtVal>              </AssetExt>              <AssetExt>                <ExtKey>extJson</ExtKey>                <ExtVal>{"orgType":"Takeout_Brand_Card","skuCostInfo":"{\"1012_d1m3d1W1653045820404584448\":{\"supplierRatio\":\"100\"},\"1012_d1j1vj1653045746189516800\":{\"supplierRatio\":\"100\"}}","costType":"5","hbFlag":"0","sendType":"6","orgFlag":"0000000000000000000000010000000000000000000000000000000000000000","card_discountOrder":"1"}</ExtVal>              </AssetExt>              <AssetExt>                <ExtKey>platformHbType</ExtKey>                <ExtVal>2</ExtVal>              </AssetExt>              <AssetExt>                <ExtKey>memberId</ExtKey>                <ExtVal>15-133268853-2</ExtVal>              </AssetExt>              <AssetExt>                <ExtKey>apportionDetail</ExtKey>                <ExtVal>[{"skuUuid":"1012_d1m3d1W1653045820404584448","realSharedDiscount":0.39},{"skuUuid":"1012_d1j1vj1653045746189516800","realSharedDiscount":0.39}]</ExtVal>              </AssetExt>            </AssetExtList>          </AssetItem>        </AssetList>      </AssetInfo>    </AssetInfoList>  </AssetPaymentInfo>  <InvoiceTitleENC>AAT50iRMl+5xFjX10tQfA5TLDTPGGPoUwetFWorYbrZV6KY2Kuk=</InvoiceTitleENC>  <MobileStoreInfoList>    <OrderMobileStoreInfo>      <IdMobileStore>1031950998</IdMobileStore>      <SupportedSkuUuidList>        <string>1012_d1m3d1W1653045820404584448</string>        <string>1012_d1J1S4N1653045838214074368</string>        <string>1012_d1j1vj1653045746189516800</string>      </SupportedSkuUuidList>      <SupportedSkuIdList>        <long>10200633419719</long>        <long>10206565206513</long>        <long>10232475360208</long>      </SupportedSkuIdList>    </OrderMobileStoreInfo>  </MobileStoreInfoList>  <UserChooseBusinessInfoList>    <UserChooseBusinessInfo>      <BusinessType>5</BusinessType>      <BusinessContent>京瞬达</BusinessContent>      <SendPayMarkPosition>171,1</SendPayMarkPosition>      <SupportedSkuUuidList>        <string>1012_d1m3d1W1653045820404584448</string>        <string>1012_d1J1S4N1653045838214074368</string>        <string>1012_d1j1vj1653045746189516800</string>      </SupportedSkuUuidList>    </UserChooseBusinessInfo>  </UserChooseBusinessInfoList>  <OrderPayShipmentInfo>[{"packageType":1,"idPaymentType":4,"paymentWay":0,"idShipmentType":71,"promiseType":null,"timeType":"4","codDate":"2026-09-05","batch":"13:19-13:29","batchId":0,"batchType":0,"cutTime":null,"codTime":null,"carrier":null,"offset":0,"menDianId":0,"stationId":0,"halfReceive":0,"cyjx":0,"supportedUuIdList":"1012_d1J1S4N1653045838214074368,1012_d1j1vj1653045746189516800,1012_d1m3d1W1653045820404584448","idPickSite":0,"idPickSiteName":null,"cutOrder":0,"venderId":133268853,"isNewVersion":1,"selectedItem":1,"mobilestoretype":0,"finalDelieveredTime":"2026-09-05 13:29:00","timeRange":null,"delieveredTime":null,"productionEndTime":null,"cutOrderTime":null,"newStoreType":3,"promisesendpay35":null,"bondedArea":null,"speedHour":"65","speedMark":null,"businessBeginTime":null,"businessEndTime":null,"tagType":null,"tagContent":null,"shipType":0,"venderType":111,"siteId":1031950998,"bondedAreaName":null,"selfPickSiteType":0,"transferDays":null,"promiseSendPay":{"366":"0","367":"1","172":"2"},"serviceSiteId":null,"deliverType":null,"consolidationCode":null,"consolidationName":null,"promiseMsg":null,"lightBatchType":"1","containCalendarBatchs":"1","lastDeliveryDate":0,"netWorkType":-1,"shopType":"3","pickDate":null,"deliveredDate":null,"model":null,"detailShipType":["9966"],"distance":5826.0,"shopLoad":null,"installDate":null,"deferInstall":null,"popHomeDelivery":null,"receiveMode":null,"isVenderPick":null,"immediateTime":"13:29","immediateDate":"2026-09-05","etaLabel":"V8-1554019121794940930-1920-240-0-240-3900-3780-N-N-3-1-N-5826.0-1-N-3780-0-0-2_1-N-N-0-N-1-180-170037056971552323","splitDeliverFlag":null,"availableShipFirst":null,"opPickDate":null,"opDeliveredDate":null,"newIdShipmentType":"71","dateStr":null,"supportHomeDelivery":null,"installBatch":null,"installBatchId":null,"directMailCode":null,"transferStockId":null,"transferAreaIds":null,"transferAddress":null,"transferContactPersonPhone":null,"idStorePickShipmentType":null,"userSelfPickMobile":null,"capacityReserveDate":null,"pickDateStr":null,"homeFitting":null,"idSubPaymentType":null,"batchTime":null,"slowAgingFlag":false,"pickSiteLocationType":null,"timeFormat":null,"isSupportJdShip":false,"agingMode":null,"extInfo":{"oneToOneFasterMin":"24","calendarResType":"3"},"selectGather":null,"warehouseCode":null,"shopNewShipTypeList":null,"shopShipTypeList":["3"],"exposureDeliveryTimeByBig":null,"temperatureDeliveryServiceType":2,"logisticsDeliveryMode":null,"storeCodDate":null,"supportPetsShipping":false,"satelliteStockInfo":null,"hkPromiseMsg":null,"showType":2,"pointDayStr":"2026-09-05","startTime":"13:19","endTime":"13:29","batchTimeText":null,"batchTimeRedText":null,"aggressiveTimeRange":null,"aggressiveTimeRangeText":null,"specialShipType":null,"jdNow":null,"crssDay":false,"workerIn":true,"ETAInfo":null}]</OrderPayShipmentInfo>  <I18nInfo>    <buID>301</buID>    <country>CN</country>    <timeZone>GMT+8</timeZone>    <currency>CNY</currency>    <language>zh_CN</language>    <tenantId>1024</tenantId>    <channelId>1</channelId>    <ua>2</ua>    <saleSiteId>301</saleSiteId>  </I18nInfo>  <NewStoreTypeList>    <NewStoreTypeInfo>      <NewStoreType>3</NewStoreType>      <SupportedSkuUuidList>        <string>1012_d1m3d1W1653045820404584448</string>        <string>1012_d1J1S4N1653045838214074368</string>        <string>1012_d1j1vj1653045746189516800</string>      </SupportedSkuUuidList>    </NewStoreTypeInfo>  </NewStoreTypeList>  <ShipmentServiceSku/>  <TotalPlusRebate>0.00</TotalPlusRebate>  <SendPayMap>{"9":"2","20":"5","26":"2","29":"1","34":"3","37":"3","39":"1","51":"6","62":"1","64":"3","84":"1","96":"1","173":"1","186":"2","190":"2","191":"1","192":"3","235":"2","239":"2","287":"1","289":"1","342":"1","945":"1","1278":"1","1334":"1","1414":"1","1460":"1","2045":"1"}</SendPayMap>  <ActualFavour>3.00</ActualFavour>  <TotalGiftCashDiscount>0</TotalGiftCashDiscount>  <EncryptedSwitch>2</EncryptedSwitch>  <EncryptedIndex>{"EncryptedMobileIndex":"bqAP5wZ/TAWQbzJFEQbzJFEQbqAP5wber5MAZ/TAWQbzJFEQZiVHwQalJbrAZiVHwQ","EncryptedNameIndex":"tq1v7Auptt5w","EncryptedWhereIndex":"urlH5wu498MAualNEQtq1j7Aurlq5wuoVf5wuI9yWwtqJ47Auqlg5wurlq5wto1v7AurhK5wuptm5wuq595wber5MAualPEQGany/wurlq5wcnhM7AbqAP5wbzJFEQurpn5wuZBsEQbqAP5wurhF5wurBT5wber5MAalJbrAbzJFEQber5MA"}</EncryptedIndex>  <StaticGridId>100416840660</StaticGridId>  <PromotionSummaryInfo/>  <TotalReduceFreight>3.00</TotalReduceFreight>  <InvoiceDetailList>    <InvoiceDetail>      <IdInvoiceType>3</IdInvoiceType>      <IdInvoiceHeaderType>4</IdInvoiceHeaderType>      <IdInvoicePutType>3</IdInvoicePutType>      <IdInvoiceContentsType>1</IdInvoiceContentsType>      <ExtInfo>        <ExtTagPair>          <Key>InvoiceTitleENC</Key>          <Val>AAT50iRMl+5xFjX10tQfA5TLfQJ1QmQQJHadS/Eme5ANDZzG/50=</Val>        </ExtTagPair>        <ExtTagPair>          <Key>InvoicePersonalNameENC</Key>          <Val>AAT50iRMl+5xFjX10tQfA5TLTSH4gEog0cIjo4DLae7g5y+7sq4=</Val>        </ExtTagPair>        <ExtTagPair>          <Key>InvoiceExpend</Key>          <Val>{"invoiceConsigneeEmail":null,"invoiceConsigneeEmailENC":"AAT50iRMl+5xFjX10tQfA5TLxCCU07+htoqrvO6zWhB7qcXZFDs=","invoiceConsigneePhone":null,"invoiceConsigneePhoneENC":"AAT50iRMl+5xFjX10tQfA5TLoTCy12HdL0nna+o9KELsf2mzm40="}</Val>        </ExtTagPair>        <ExtTagPair>          <Key>IdInvoiceContentTypeBook</Key>          <Val>4</Val>        </ExtTagPair>        <ExtTagPair>          <Key>IsPutBookInvoice</Key>          <Val>false</Val>        </ExtTagPair>        <ExtTagPair>          <Key>newInvoiceVersion</Key>          <Val>1</Val>        </ExtTagPair>        <ExtTagPair>          <Key>SkuUuidList</Key>          <Val>["1012_d1m3d1W1653045820404584448","1012_d1J1S4N1653045838214074368","1012_d1j1vj1653045746189516800"]</Val>        </ExtTagPair>      </ExtInfo>    </InvoiceDetail>  </InvoiceDetailList></Order>
```


   1. 若otherl含OVOFWFQ：1v1急送权益


   1. 若otherl含YKJZFWQ：家政服务


   1. 若otherl含WMHYDJQ：爆品券


   1. 支持根据监听到的券otherl配置新增权益类型


 


**逆向：**

监听售后消息[售后全节点消息](https://joyspace.jd.com/pages/r7SP2jeI3QVrODWP1Njh)，判断为售后成功，匹配已记录的用月卡权益交易订单号，若售后成功，则更改行维度订单状态，由 交易成功-&gt;售后成功


</td></tr><tr><td rowspan="1" colspan="1">

**初始化**


</td><td rowspan="1" colspan="1">

查3.19号后xml全量订单和售后全量订单，记录pin维度省钱金额数据

1、订单号 2、月卡权益类型（外卖券、1v1券、家政券、爆品券）3、订单状态（交易成功、售后成功）4、月卡省钱金额

```plaintext
xml表查询示例（格式就是json+数组）
SELECT	sale_ord_id,	item_sku_id,	sku_uuid,	asset_payment_info,	the_couponsFROM	gdm.gdm_jdr_sch_m04_trade_ord_det_sku_xml_snapshot    --gdm_jdr_sch_m04_trade_ord_det_sku_xml_notakeaway_snapshot（不含外卖）WHERE	dt = '2026-09-05'	AND sale_ord_id = '3612218005448003'
```

![](https://apijoyspace.jd.com/v2/pages/9xHQ9JTTjYacAohznZjw/files/2mXOh79FMu0X5selfx0y/link)

</td></tr></table>
