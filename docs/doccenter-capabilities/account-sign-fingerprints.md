[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-sign-fingerprints)

[]()[]()  
# 配置签名和指纹
 

请参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”章节，完成以下操作步骤：
 

- 
创建项目和工程（如已完成，请跳过此步骤）。
  

- 
配置签名信息。针对开发调试场景，从DevEco Studio 26.0.0 Beta2版本开始，新增了更高效的自动签名方案，开发者可以选择以下其中一种方式进行调试阶段的应用签名。
  

- 
[自动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-auto)：
  
应用运行的HarmonyOS系统版本低于HarmonyOS 6.0.0(20)时，仅未成年人模式接口支持自动签名。
  
应用运行的HarmonyOS系统版本为HarmonyOS 6.0.0(20)及以上时，所有接口均支持使用自动签名方式进行配置。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/31Pg4Os6RkOmzvxMuum1EQ/zh-cn_image_0000002792877846.png)
  

- 
[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)：
  
所有接口均支持使用手动签名方式配置签名。
  

  

- 
添加公钥指纹。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/jHt2TU4wQ6OScWFmyEQ7HQ/caution_3.0-zh-cn.png) 
 
 发布阶段，请参考[发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app)，重新配置用于应用发布的签名信息、添加公钥指纹（必选）。
  

  

- 
检查是否需要配置公钥指纹：应用仅接入未成年人模式或compatibleSdkVersion>=20不需要配置公钥指纹，其他场景均需配置。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/nJcHBQ81SJigNyXNAENg9w/zh-cn_image_0000002821837753.png)
  

- 
检查公钥指纹是否配置成功：请在[开发与服务](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html#/myProject)中选择对应的项目和应用，检查是否已成功配置该应用的公钥指纹。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/gudwWrmXShmeOXKiQH5u4A/zh-cn_image_0000002821757755.png)
  

- 
公钥指纹最迟会在25小时后生效。
 
（可选） 配置公钥指纹10分钟后，您可通过修改应用工程中app.json5配置文件的versionCode触发公钥指纹生效。
  
图1 修改前
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/qFpN-hMlRCmljozbRwAGGg/zh-cn_image_0000002821757753.png)
  
图2 修改后
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/_Oi2UFRFQTuFLGbOJxRSDQ/zh-cn_image_0000002793037816.png)
