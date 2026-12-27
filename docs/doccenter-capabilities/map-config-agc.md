[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-config-agc)

[]()[]()  
# 开发准备
 

请优先[开通地图服务](#开通地图服务)后，再参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作，然后再继续进行以下开发活动。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/-WYi7wF-Q1Ok12CUZ6MdRA/note_3.0-zh-cn.png) 
 

- 
从HarmonyOS 5.0.2(14)版本开始，开发者无需配置公钥指纹和Client ID。
  

- 
从DevEco Studio 6.0.0 Beta5版本开始，支持在DevEco Studio中开通地图服务。
  

  

  
[]()[]()
#### 开通地图服务

Map Kit提供2种方式开通地图服务：
 

- 
通过DevEco Studio开通地图服务。
  

- 
通过HarmonyOS 开发者中心网站开通地图服务。
  

 
方式一：通过DevEco Studio开通地图服务
 

- 
登录DevEco Studio应用。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/Kf65yMplS5yZ95Q4yBfIPg/zh-cn_image_0000002843778871.png)
  

- 
选择文件，点击项目结构。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/wi70ducqQXGn-pUhCHVkoQ/zh-cn_image_0000002815739080.png)
  

- 
进入“Signing Configs”页面，点击“Enable open capabilities”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/eKzNGooJQWeCkNW3IUlYtQ/zh-cn_image_0000002815579110.png)
  

- 
勾选“Map Kit”选项，点击“OK”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/m7US_gZdSVeMsBQ-cOQDhw/zh-cn_image_0000002843858853.png)
  

- 
选择“Apply”应用地图服务配置，点击“OK”完成地图服务配置。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/yjlXT-1lTCCO5zVZfHf4ag/zh-cn_image_0000002843778873.png)
  

 
方式二：通过HarmonyOS 开发者中心网站开通地图服务。
 

- 
登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)网站，选择“应用管理”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/ZSbryuTXRP6pMCFL6xcrlw/zh-cn_image_0000002815739082.jpg)
  

- 
选择开放能力管理，找到“地图服务”开关，打开开关。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/Xk6bAW9PTUu7OzT58gta_A/zh-cn_image_0000002815579112.jpg)
  

- 
确认已经开启“地图服务”开放能力，并完成签名。
  

- 调试阶段必须[申请调试证书](https://developer.huawei.com/consumer/cn/doc/app/agc-help-add-debugcert-0000001914263178)、[注册设备](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-add-device-0000002283189937)、开启"地图服务"后重新[申请调试Profile文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-profile-0000002248181278)，并完成[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)。

- 发布前请确保开通地图服务，然后请参考[发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/S1c2QLujS8q_YaDsvIBsZA/note_3.0-zh-cn.png) 
 
若使用原有的Profile文件，请确保在申请Profile文件之前已开启“地图服务”。
