[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-config-agc)

[]()[]()  
# 开发准备
 

请优先[开通地图服务](#开通地图服务)后，再参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作，然后再继续进行以下开发活动。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/3nnkomNFTmyaBD3pJyjsSA/note_3.0-zh-cn.png) 
 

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
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/lJaiod5bQZW3BnUGz773TQ/zh-cn_image_0000002821838021.png)
  

- 
选择文件，点击项目结构。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/qd6Ua-3iSHOawzCpyuVh2A/zh-cn_image_0000002821758023.png)
  

- 
进入“Signing Configs”页面，点击“Enable open capabilities”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/y_bwiIp0TXqW6OfJqJ4czQ/zh-cn_image_0000002793038086.png)
  

- 
勾选“Map Kit”选项，点击“OK”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/UIt8KHLrTDCmfADuopqkKA/zh-cn_image_0000002792878116.png)
  

- 
选择“Apply”应用地图服务配置，点击“OK”完成地图服务配置。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/wbVqzsJWTLaGeA4vPqsmfA/zh-cn_image_0000002821838023.png)
  

 
方式二：通过HarmonyOS 开发者中心网站开通地图服务。
 

- 
登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)网站，选择“应用管理”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/9o8r1jOGSWSHcbIaaVUGvQ/zh-cn_image_0000002821758025.jpg)
  

- 
选择开放能力管理，找到“地图服务”开关，打开开关。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/Me81_OI5QdqnTFyvqk8ElA/zh-cn_image_0000002793038088.jpg)
  

- 
确认已经开启“地图服务”开放能力，并完成签名。
  

- 调试阶段必须[申请调试证书](https://developer.huawei.com/consumer/cn/doc/app/agc-help-add-debugcert-0000001914263178)、[注册设备](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-add-device-0000002283189937)、开启"地图服务"后重新[申请调试Profile文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-profile-0000002248181278)，并完成[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)。

- 发布前请确保开通地图服务，然后请参考[发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/eSO1Mwt6ThWrnYfceU-2pw/note_3.0-zh-cn.png) 
 
若使用原有的Profile文件，请确保在申请Profile文件之前已开启“地图服务”。
