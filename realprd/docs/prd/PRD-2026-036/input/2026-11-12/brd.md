# 【BRD】月卡1124续费激发-卡中台


1. 因月卡架构升级权益发放由月卡业务系统收口，需卡中台月卡即买即用链路（购物车、结算调用链路）未购卡时查询月卡权益的接口，由调用黄流前端（[饭卡业务Jsf服务接口文档](https://joyspace.jd.com/pages/fLTs7tn3ufKKw2tEhrHl)维护人miaokai）变为调用本地系统（维护人：huxiaopeng、zhangjiaxiang）


   1. 预期入参不变



   1. 出参新增：



      1. 用户状态



      1. 过期天数



      1. 累计省钱金额数据



      1. 用户常购门店月卡覆盖比例


[【PRD】月卡续费激发-本地月卡系统](https://joyspace.jd.com/pages/9xHQ9JTTjYacAohznZjw)

接口文档[MonthCardStatusQueryService 月卡规则与用户月卡档案查询接口](https://joyspace.jd.com/pages/zSlDdLkmKB2lrfTgwyUO)


1. 是否走新接口需上游接实验控制，若有实验标则走新功能新接口


 

