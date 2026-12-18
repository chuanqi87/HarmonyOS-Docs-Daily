[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-config-agc)

[]()[]()  
# 开通支付服务
 

请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作及指纹配置，再继续进行以下开发活动。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/bQYNpgPlT2uc2PBKhCiKsw/note_3.0-zh-cn.png) 
 

- 
后续接入涉及AppID绑定，仅限企业开发者接入。开发者注册后发起实名认证请选择[企业开发者实名认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-edrna-0000002752527889)，并且需要准备企业营业执照等必要材料。
  

- 
每个应用/元服务最多支持添加4个签名证书指纹。
  

- 
[配置签名信息](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview#配置签名信息)需选择手动签名。
  

  

  
[]()[]()
#### 开通步骤


- 
登录[HarmonyOS开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)。
  

- 
点击“开发者管理”，左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID列表”页签，点击右上角“创建”。在打开的“新建APP ID”页面，创建应用及项目。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/uDd-NlqRTJKoXwVKa0nRQg/zh-cn_image_0000002838524965.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/3DPjUqpDSieVPJuIgZ5G1A/zh-cn_image_0000002810525062.png)
  

- 
开通服务，操作路径如下：
  

- 
元服务：“应用管理 > 支付与交易 > 鸿蒙支付 > 支付服务（非虚拟类）> 立即开通”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/sArjOPquRZu72sEdeMsNbg/zh-cn_image_0000002838484995.png)
  

- 
HarmonyOS应用：“应用管理 > 盈利 > 鸿蒙支付服务 > 支付服务（非虚拟类）> 立即开通”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/5jqfzIxSSYiN-smy2A0W8w/zh-cn_image_0000002810365068.png)
  

  

- 
如涉及商户入网，在服务开通后需要为商户号申请绑定AppID，详细参见[商户号绑定AppID](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-binding-appid-to-merc)（如未完成商户入网，可点击“申请支付商户号”先进行商户入网，详细介绍参考[商户入网](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-merc-regist-apply)章节）。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/YAZ5mp15SuO3L1SalnfMdA/zh-cn_image_0000002838524967.png)
