[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-binding-appid-to-merc)

[]()[]()  
# 商户号绑定AppID
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/8j0hcSbJQ4ed2Yt6ziG7vA/note_3.0-zh-cn.png) 
 
商户号绑定AppID的商户需要通过[华为支付商户平台](https://petalpay-merchant.cloud.huawei.com/)入网，详见[商户入网和获取商户号](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-merc-regist-apply)。通过[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)开通[商户服务](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/open-0000001959074873)入网的商户暂不支持直接接入华为支付以及绑定AppID操作。
  

 
商户（以下所称商户均包含所有商户模型）后续支付交易依赖于[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)中[创建应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)生成的AppID与商户号的关联关系。商户在请求预下单接口传递AppID入参，后续可以在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)网站上基于应用维度查看交易报表数据。传递AppID参数后，华为支付侧会校验商户号与传递的AppID是否匹配，如不匹配则会直接响应异常。因此，接入鸿蒙支付服务前商户需要为商户号绑定AppID，如无商户号则需要先申请，详细介绍参考[商户入网和获取商户号](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-merc-regist-apply)。
 
AppID绑定详细可参见[AppID管理及关联](https://developer.huawei.com/consumer/cn/doc/pay-docs/hwzf-appidguanli-0000001757041165)。
  
[]()[]()
#### 基本概念

同主体：商户号与AppID所关联的营业主体信息一致。
 
异主体：商户号与AppID关联的营业主体信息不一致。
 
  
[]()[]()
#### 绑定AppID说明


- 
暂不支持平台子商户及特约商户发起绑定AppID申请。
  

- 
商户发起绑定AppID申请，异主体绑定需要商户与华为支付侧沟通申请开通异主体绑定权限（可参考[产品开通操作](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-product-configuration#场景一产品开通操作)）后才可在[华为支付商户平台](https://petalpay-merchant.cloud.huawei.com/)发起异主体AppID绑定操作。
  

- 
AppID关联的营业主体与特约商户商户号或与服务商商户号关联的营业主体一致，都认为是同主体，可直接发起绑定。
  

- 
商户发起绑定申请后，商户应用管理员登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)网站才能对商户号绑定AppID进行授权（提示“主体不一致”可[参见这里](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-faq-26)）。
  

 
  
[]()[]()
#### 直连商户/平台类商户绑定


- 
请登录[华为支付商户平台](https://petalpay-merchant.cloud.huawei.com/)进入“商户中心 > 产品功能 > AppID管理 > 新增关联AppID”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/qFGNAwSOQhe1ui635qMGAg/zh-cn_image_0000002792878202.png)
  

- 
申请绑定AppID后，应用管理员登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)网站选择对应的项目后，完成对应的商户“授权”操作， 操作路径如下：
  

- 
HarmonyOS应用：“应用管理 > 盈利 > 鸿蒙支付服务 > 支付服务（非虚拟类）> 待关联商户号”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/7IHhT8GnSSycICjUAQHVbw/zh-cn_image_0000002821838109.png)
  

- 
元服务：“应用管理 > 支付与交易 > 鸿蒙支付 > 支付服务（非虚拟类）> 待关联商户号”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/_BI5T05fRoiprp1IznpWhg/zh-cn_image_0000002821758111.png)
  

  

 
  
[]()[]()
#### 服务商绑定

服务商绑定AppID涉及如下场景：
 

- 
服务商绑定AppID
  
服务商需要绑定服务商应用AppID可直接在华为支付商户平台发起绑定申请。
  

- 
服务商邀请特约商户绑定AppID
  
特约商户需要绑定特约商户应用AppID，需要服务商在华为支付商户平台发起邀请特约商户绑定AppID才可以进行绑定。
  

 
  
[]()[]()
#### [h2]服务商绑定AppID


- 
服务商登录[华为支付商户平台](https://petalpay-merchant.cloud.huawei.com/)进入“商户中心 > 产品功能 > AppID管理”，在“服务商绑定的AppID”页签内点击“新增关联AppID”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/K_4fTmLCTaSjatB84JERDg/zh-cn_image_0000002793038174.png)
  

- 
申请绑定AppID后，应用管理员登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)网站选择对应的项目后，完成对应的商户“授权”操作， 操作路径如下：
  

- 
HarmonyOS应用：“应用管理 > 盈利 > 鸿蒙支付服务 > 支付服务（非虚拟类）> 待关联商户号”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/GBUOM95QS7CrNF0UkUUpdA/zh-cn_image_0000002821838109.png)
  

- 
元服务：“应用管理 > 支付与交易 > 鸿蒙支付 > 支付服务（非虚拟类）> 待关联商户号”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/qlcZVox9Qkq60_C2MO5bBg/zh-cn_image_0000002821758111.png)
  

  

 
  
[]()[]()
#### [h2]服务商邀请特约商户绑定AppID


- 
服务商登录[华为支付商户平台](https://petalpay-merchant.cloud.huawei.com/)进入“商户中心 > 产品功能 > AppID管理”，在“特约商户绑定的AppID”页签内根据服务商下的特约商户列表，选择特约商户发起AppID绑定申请邀请。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/FpVf9rtWSXeElxp0hJNYnw/zh-cn_image_0000002792878204.png)
  

- 
特约商户登录[华为支付商户平台](https://petalpay-merchant.cloud.huawei.com/)进入“商户中心 > 产品功能 > AppID管理”选择“服务商为我绑定的AppID列表”中的数据，点击去确认，对服务商邀请绑定AppID进行确认。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/LXLZ8hTET96LtKDTTEEtBA/zh-cn_image_0000002821838111.png)
  

- 
特约商户确认绑定AppID后，应用管理员登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)网站选择对应的项目后，完成对应的商户“授权”操作， 操作路径如下：
  

- 
HarmonyOS应用：“应用管理 > 盈利 > 鸿蒙支付服务 > 支付服务（非虚拟类）> 待关联商户号”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/v6HCTKG_R0qCyOwG3OfPaA/zh-cn_image_0000002821838109.png)
  

- 
元服务：“应用管理 > 支付与交易 > 鸿蒙支付 > 支付服务（非虚拟类）> 待关联商户号”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/b-rGb5TsTfqyELiT2SGy0g/zh-cn_image_0000002821758111.png)
