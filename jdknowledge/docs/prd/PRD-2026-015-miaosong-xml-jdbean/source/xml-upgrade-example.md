# 真自营组套结构升级 xml 示例

# B2C销品切量了一品多供结构的场景

订单xml使用自营一品多供结构，在stockDomainSnapshotData 节点中增加skuRelation （暂定）节点,标识货品和销品的关联关系，如真自营场景会保存b2c销品信息。

 


![](https://apijoyspace.jd.com/v2/pages/ifeRBu6mI01dLCtfoYmv/file/11z1Byolzrc4zKomnODL/link)
 


stockDomainSnapshotData 节点内容

> &lt;ExtTagPair&gt;


>           &lt;Key&gt;stockDomainSnapshotData&lt;/Key&gt; 


>              &lt;Val&gt;{


>                     &quot;skuExtParam&quot;: &quot;000000000100000000000&quot;,


>                     &quot;profitLossId&quot;: &quot;301&quot;,


>                     &quot;skuRelation&quot;:&quot;&quot;,   //  新增节点


>                     &quot;vendorSkuList&quot;: [


>                         {


>                             &quot;id&quot;: &quot;300118081746&quot;,    


>                             &quot;uuid&quot;: &quot;uuid8&quot;,


>                             &quot;supplyType&quot;: &quot;1&quot;, //销售品


>                             &quot;dcId&quot;: &quot;686&quot;,//虚配


>                             &quot;sid&quot;: &quot;501&quot;, //虚仓


>                             &quot;siteId&quot;:&quot;5348875&quot;, //秒送仓ID


>                             &quot;venderSource&quot;:&quot;10&quot;, //门店来源，10：秒送仓


>                             &quot;pl2&quot;: &quot;[{\&quot;num\&quot;:1,\&quot;purchaseId\&quot;:\&quot;1001\&quot;,\&quot;salesType\&quot;:\&quot;2\&quot;}]&quot;,


>                             &quot;shopId&quot;: &quot;1044637600&quot;, //秒送平台门店ID


>                             &quot;saleVenderSource&quot;:&quot;11&quot;, // 秒送平台门店来源


>                             &quot;isVMI&quot;: &quot;0&quot;,


>                             &quot;bcJIT&quot;: &quot;0&quot;,


>                             &quot;skuExtParam&quot;: &quot;00000000000000000&quot;


>                         },


>             {


>                 &quot;id&quot;: &quot;300118081748&quot;,


>                 &quot;uuid&quot;: &quot;uuid9&quot;,


>                 &quot;supplyType&quot;: &quot;2&quot;, //供货品


>                 &quot;dcId&quot;: &quot;686&quot;,//虚配


>                 &quot;sid&quot;: &quot;501&quot;,//虚仓


>                 &quot;siteId&quot;:&quot;5348875&quot;,//秒送仓ID


>                 &quot;venderSource&quot;:&quot;10&quot;,//门店来源，10：秒送仓


>                 &quot;shopId&quot;: &quot;1044637600&quot;,//秒送平台门店ID


>                 &quot;saleVenderSource&quot;:&quot;11&quot;, // 秒送平台门店来源


>                 &quot;isVMI&quot;: &quot;0&quot;,


>                 &quot;bcJIT&quot;: &quot;0&quot;,


>                 &quot;skuExtParam&quot;: &quot;00000000000000000&quot;


>             }


>                     ]


>                 }&lt;/Val&gt;


> &lt;/ExtTagPair&gt;


             


 


 


# B2C销品未切量一品多供结构的场景

## 方案一，使用供销结构

 


> &lt;SKU&gt;


> &lt;Id&gt;sku0的skuid&lt;/Id&gt;


> &lt;Name&gt;sku0商品名称&lt;/Name&gt;


> &lt;TheExtTags&gt;  


> &lt;ExtTagPair&gt;


> &lt;!--已有节点：取自库存预占的fatherSku  --&gt;


> &lt;Key&gt;ParentSkuId&lt;/Key&gt;


> &lt;Val&gt;10035366168811&lt;/Val&gt;


> &lt;/ExtTagPair&gt;


> &lt;ExtTagPair&gt;


>    &lt;!--已有节点：取自库存预占的fatherType  0无关系 1POP供销 2一盘货 5一品多码  x 真自营 --&gt;


>           &lt;Key&gt;FatherType&lt;/Key&gt; 


>           &lt;Val&gt;3&lt;/Val&gt;


> &lt;/ExtTagPair&gt;


> &lt;TheExtTags&gt;


> &lt;/SKU&gt;


       


       


## 方案二，使用一品多供结构， 两个vendorSkuList 保存为B2C 的sku

> &lt;SKU&gt;


> &lt;Id&gt;sku0的skuid&lt;/Id&gt;    //O2O  销品


> &lt;Name&gt;sku0商品名称&lt;/Name&gt;


> &lt;TheExtTags&gt;  


> &lt;ExtTagPair&gt;


> &lt;Key&gt;vendorSkuList&lt;/Key&gt;


> &lt;!--id 为 B2C 销品  --&gt;


> &lt;Val&gt;[{&quot;id&quot;:&quot;B2C skuId&quot;,&quot;uuid&quot;:&quot;xxx&quot;,&quot;num&quot;:1,&quot;source&quot;:1}]&lt;/Val&gt;


> &lt;/ExtTagPair&gt;


> &lt;ExtTagPair&gt;


>           &lt;Key&gt;stockDomainSnapshotData&lt;/Key&gt; 


>              &lt;Val&gt;{


>                     &quot;skuExtParam&quot;: &quot;000000000100000000000&quot;,


>                     &quot;profitLossId&quot;: &quot;301&quot;,


>                     &quot;skuRelation&quot;:&quot;&quot;,   //  新增节点


>                     &quot;vendorSkuList&quot;: [


>                         {


>                             &quot;id&quot;: &quot;300118081746&quot;,    // id为B2C 销品


>                             &quot;uuid&quot;: &quot;uuid8&quot;,


>                             &quot;supplyType&quot;: &quot;1&quot;,  //供销一体  ；   1 销品  2 供品


>                             &quot;dcId&quot;: &quot;686&quot;,//虚配


>                             &quot;sid&quot;: &quot;501&quot;, //虚仓


>                             &quot;siteId&quot;:&quot;5348875&quot;, //秒送仓ID


>                             &quot;venderSource&quot;:&quot;10&quot;, //门店来源，10：秒送仓


>                             &quot;pl2&quot;: &quot;[{\&quot;num\&quot;:1,\&quot;purchaseId\&quot;:\&quot;1001\&quot;,\&quot;salesType\&quot;:\&quot;2\&quot;}]&quot;,


>                             &quot;shopId&quot;: &quot;1044637600&quot;, //秒送平台门店ID


>                             &quot;saleVenderSource&quot;:&quot;11&quot;, // 秒送平台门店来源


>                             &quot;isVMI&quot;: &quot;0&quot;,


>                             &quot;bcJIT&quot;: &quot;0&quot;,


>                             &quot;skuExtParam&quot;: &quot;00000000000000000&quot;


>                         }


>                     ]


>                 }&lt;/Val&gt;


> &lt;/ExtTagPair&gt;


> &lt;TheExtTags&gt;


> &lt;/SKU&gt;

