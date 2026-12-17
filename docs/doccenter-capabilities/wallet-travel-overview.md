[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-overview)

[]()[]()  
# 概述
 

出行凭证即在用户购买机票或车票后所产生的电子乘车凭据，用户可在华为钱包中方便查看。
  
[]()[]()
#### 系统架构

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/AKxEukbtSCikh_C6g3K0Aw/zh-cn_image_0000002793038320.png)
  


 | 角色  | 说明 
  
 | 开发者服务器  | 负责卡片管理的云侧实现。 
 
 | Wallet Kit服务器  | 提供服务器接口，用于开发者进行云云对接，推送卡片数据。 
 
 | 受理端POS  | 提供扫码能力。 
 
 | 开发者客户端  | 负责卡片管理的端侧实现。 
 
 | 钱包App  | 实现数字卡片业务能力。 
 
 | Wallet Kit框架  | 提供Wallet Kit对外接口。 
  
 
 
  
[]()[]()
#### UI设计

  
[]()[]()
#### [h2]出行凭证开通

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/W0BNoqkGTz2-Xbn7NUW-gg/zh-cn_image_0000002821758271.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/CEaSJSbuQaeys9Uj0nZrKA/zh-cn_image_0000002793038334.png)
 
  
[]()[]()
#### [h2]出行凭证展示

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/EiRy0Xt7QdaS1rxsno6sWg/zh-cn_image_0000002792878364.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/v5FPE-S2R1OWwqihl0xULA/zh-cn_image_0000002821838271.png)
 
  
[]()[]()
#### 接入流程

开发者可以参考以下接入流程，完成出行凭证业务相关准备及场景化能力开发。
  


 | 序号  | 步骤  | 说明 
  
 | 1  | 应用开发准备  | 请先参考[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)完成基本准备工作和指纹配置，再继续以下开发活动。 
 
 | 2  | 创建Wallet Kit服务  | 参考开发准备，[创建Wallet Kit服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-prepare#创建wallet-kit服务)。 
 
 | 3  | 开通出行凭证  | 开通卡片，参考[开通出行凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-open)章节。 
 
 | 4  | 查看出行凭证  | 查看卡片，参考[查看出行凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-view)章节。 
 
 | 5  | 更新出行凭证  | 更新卡片，参考[更新出行凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-update)章节。 
 
 | 6  | 删除出行凭证  | 删除卡片，参考[删除出行凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-delete)章节。
