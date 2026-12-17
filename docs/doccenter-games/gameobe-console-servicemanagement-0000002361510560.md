[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-console-servicemanagement-0000002361510560)

[]()[]()  
# 服务管理
 

在服务管理页面，联机对战提供了当前服务状态展示、服务关闭及接入安全加固开启/关闭等功能。
 
[]()[]()
#### 前提条件

您已[开通联机对战服务](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-enable-0000002395350369)。
 
 
[]()[]()
#### 操作步骤


- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，选择“应用管理”。

- 
[]()[]()点击应用名称右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/kdr46IHZT2iMArkVWwJ8gg/zh-cn_image_0000002765219124.png)，在列表中选择您的游戏应用。
 

- 
[]()[]()在左侧导航栏中选择“开放能力配置 > 联机对战服务”或点击顶部搜索按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/ZQbtAeM6TJGiis-Pc-TZag/zh-cn_image_0000002765219126.png)搜索“联机对战服务”，进入联机对战服务页面。
 

 
 
[]()[]()
#### [h2]开启安全加固

开启安全加固功能，有助于增强服务的安全性。
 

- 在联机对战服务管理页面，通过开关控件，选择开启安全加固功能。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/YBdQzNQ8TEqONSLjU5RoGA/note_3.0-zh-cn.png) 

开启接入安全加固功能后，您还需要生成签名用于初始化SDK完成接入鉴权，具体请参见[使用签名初始化SDK](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-signature-js-0000002395350417)。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/Mx1X82niRw65iJ2jkwYsGg/zh-cn_image_0000002395190873.png)
 

- 在弹出的提示框中，点击“确定”。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/e4D8IMzRThurUOjivOWjLw/caution_3.0-zh-cn.png) 

如需停止使用接入安全加固功能，可通过开关控件，关闭该功能。关闭接入安全加固功能后，您的数据安全会存在潜在风险，请谨慎操作。
 

 

- []()[]()计算签名需要使用您的游戏私钥，请先前往“开放能力配置 > 游戏服务”开通游戏服务，并记录下“游戏私钥”信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/JWdmZG-ESwm01NXlBD6mIw/zh-cn_image_0000002794577619.png)
 

 
 
[]()[]()
#### [h2]关闭服务

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/D-knKLk7Taurm-R3ld7FEQ/caution_3.0-zh-cn.png) 

关闭服务后，联机对战服务将立即停止，但游戏中的玩家在结束游戏前仍可继续进行对战。同时，关闭服务将会导致您的配置信息丢失，请您谨慎操作。
 

 

- 在联机对战服务管理页面，通过开关控件，选择关闭服务。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/Ix9eQ_UgQfuDXhT0myzHUw/zh-cn_image_0000002395350737.png)
 

- 在弹出的确认框中，点击“确定”。
