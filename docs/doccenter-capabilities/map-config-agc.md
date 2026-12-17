[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-config-agc)

[]()[]()  
# 开发准备
 

请优先[开通地图服务](#开通地图服务)后，再参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作，然后再继续进行以下开发活动。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/Us8QnJmeSZKsLAz-sr4sqA/note_3.0-zh-cn.png) 
 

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
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/Ktevo-PVQLuVUjDU_qLXLA/zh-cn_image_0000002806146442.png)
  

- 
选择文件，点击项目结构。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/L_dsgtvWSca-hiIOlQ78Gg/zh-cn_image_0000002834386201.png)
  

- 
进入“Signing Configs”页面，点击“Enable open capabilities”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/ogwfXZH2SM-JZGg1FJexbQ/zh-cn_image_0000002805986514.png)
  

- 
勾选“Map Kit”选项，点击“OK”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/csXh0UpgRpus2l4Vo1R-FQ/zh-cn_image_0000002834466197.png)
  

- 
选择“Apply”应用地图服务配置，点击“OK”完成地图服务配置。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/P2sgz9kdQt2Xmw7xn64Pqw/zh-cn_image_0000002806146444.png)
  

 
方式二：通过HarmonyOS 开发者中心网站开通地图服务。
 

- 
登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)网站，选择“应用管理”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/re1lxaTZRgeLlQdwXCC0vQ/zh-cn_image_0000002834386203.jpg)
  

- 
选择开放能力管理，找到“地图服务”开关，打开开关。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/o_DQRFH_SpibFfGV1Qq4Lw/zh-cn_image_0000002805986516.jpg)
  

- 
确认已经开启“地图服务”开放能力，并完成签名。
  

- 调试阶段必须[申请调试证书](https://developer.huawei.com/consumer/cn/doc/app/agc-help-add-debugcert-0000001914263178)、[注册设备](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-add-device-0000002283189937)、开启"地图服务"后重新[申请调试Profile文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-profile-0000002248181278)，并完成[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)。

- 发布前请确保开通地图服务，然后请参考[发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/TyO-Lo9tQZ2Emg4ZGmXGCA/note_3.0-zh-cn.png) 
 
若使用原有的Profile文件，请确保在申请Profile文件之前已开启“地图服务”。
