[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-enable-account-kit-0000002317894820)

[]()[]()  
# 准备游戏信息
 

[]()[]()
#### 获取APP ID

APP ID是快游戏的唯一标识，在HarmonyOS 开发者中心创建快游戏后生成。APP ID将在多个服务中使用，您需提前记录下APP ID。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入开发者管理页面。在左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID”页面，左上角下拉选择“Android”，在APP ID列表中找到并点击选择需要查询信息的快游戏。

- 在应用详情页面下即可获取快游戏的APP ID。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/o2q_WGOZRCSRsbg0NsYa4Q/zh-cn_image_0000002399803477.png)
 

 
 
[]()[]()
#### 获取游戏公钥和私钥

若在服务端对账号登录数据进行加签、验签，您需提前记录下游戏公钥和游戏私钥。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入应用管理页面，在左上角筛选需要查询信息的快游戏。

- 选择“开放能力配置 > 游戏服务”，记录下游戏公钥与游戏私钥。

- 游戏公钥：RSA公钥，可验证华为游戏服务器的验签结果。

- 游戏私钥：RSA私钥，可对登录数据进行加签，并传递给华为游戏服务器。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/vYZETDzCSYWJFqEm8VYUiw/zh-cn_image_0000002366163684.png)
 

 
 
[]()[]()
#### 获取支付公钥

若快游戏需在服务端对购买返回数据进行验签，以保证数据未被篡改，您需提前记录下支付公钥。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入应用管理页面，在左上角筛选需要查询信息的快游戏。

- 选择“盈利 > 应用内支付服务”，若首次设置应用内支付服务的配置项，请点击“设置”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/QOmw0y5ZQ42e27mjFcl4YA/zh-cn_image_0000002399683577.png)
 

- 在“应用内支付服务 > 应用配置”页面记录快游戏的支付公钥。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/SHZavTwQSZagfsYpVTl2eg/zh-cn_image_0000002366003784.png)
 

 
 
[]()[]()
#### 获取支付ID

支付ID是由华为开发者联盟给开发者分配，即商户ID。支付ID、商户ID和开发者ID三者相同。用于开发中对merchantId参数的设置。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入开发者管理页面。

- 在“生态服务”卡片内选择“支付”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/2gKksSa5TDW1amsm7Oqogg/zh-cn_image_0000002399803481.png)
 

- 点击“获取支付信息”打开“获取支付信息”窗口。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/ILtMV66nTUGxN0mkdEsUWw/note_3.0-zh-cn.png) 

如果在“支付”页面没有找到需要使用支付ID的应用，表示应用尚未申请支付服务，请检查是否已为应用申请支付服务。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/SVn3aoOpRr-HWtcIlWsHcw/zh-cn_image_0000002366163688.png)
 

- 在“获取支付信息”窗口获取支付ID，即商户ID。支付ID、商户ID和开发者ID三者相同。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/JK-onZqoQU-y1YjyDK_1Pg/zh-cn_image_0000002399683581.png)
 

 
 
[]()[]()
#### 获取项目ID


- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入开发者管理页面。在左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID”页面，左上角下拉选择“Android”，在APP ID列表中找到并点击选择需要查询信息的快游戏。

- 点击“项目管理”，记录项目下的“项目ID”信息。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/o4beY9TgR2ebSZqtjauU6g/zh-cn_image_0000002594221392.png)
 

 
 
[]()[]()
#### 获取Client ID


- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入开发者管理页面。在左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID”页面，左上角下拉选择“Android”，在APP ID列表中找到并点击选择需要查询信息的快游戏。

- 在应用详情页面下即可记录应用下的“Client ID”信息。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/5lNMUxNsRxqnHF3sgVbEVQ/zh-cn_image_0000002624620861.png)
