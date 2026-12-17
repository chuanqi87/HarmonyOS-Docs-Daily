[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-config-agc)

[]()[]()  
# 开通支付服务
 

请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作及指纹配置，再继续进行以下开发活动。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/oTcZtLzGTKaS7LS84a0g4g/note_3.0-zh-cn.png) 
 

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
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/PBZEmZ--Rp6XsuP78pfGOg/zh-cn_image_0000002793038170.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/mQYm8gL_TxuYRxIL1KyWNg/zh-cn_image_0000002792878200.png)
  

- 
开通服务，操作路径如下：
  

- 
元服务：“应用管理 > 支付与交易 > 鸿蒙支付 > 支付服务（非虚拟类）> 立即开通”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/LCNWhH8-RKGc_-VlTM21aQ/zh-cn_image_0000002821838107.png)
  

- 
HarmonyOS应用：“应用管理 > 盈利 > 鸿蒙支付服务 > 支付服务（非虚拟类）> 立即开通”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/Eaw2qy7GRKaOqplTj8x0-g/zh-cn_image_0000002821758109.png)
  

  

- 
如涉及商户入网，在服务开通后需要为商户号申请绑定AppID，详细参见[商户号绑定AppID](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-binding-appid-to-merc)（如未完成商户入网，可点击“申请支付商户号”先进行商户入网，详细介绍参考[商户入网](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-merc-regist-apply)章节）。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/0g1RSc8dTZWr_9t9lRF6Dw/zh-cn_image_0000002793038172.png)
