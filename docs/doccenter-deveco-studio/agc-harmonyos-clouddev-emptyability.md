[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-emptyability)

[]()[]()  
# 通用云开发模板
 

[]()[]()
#### 适用范围
 


 | 
模板名称
   | 
通用云开发模板（[CloudDev]Empty Ability）
  
 
 | 
模板说明
   | 
DevEco Studio内预置的端云一体化开发模板。当前使用Cloud Foundation Kit（云开发服务，包括云函数、云数据库和云存储）搭建了基础的演示项目，不含业务属性。您可参考模板学习如何进行基础的端云工程开发，后续开发时可删除预置的页面代码。
  
 
 | 
支持的应用类型
   | 

- HarmonyOS应用

- 元服务

  
  
 
 
 
[]()[]()
#### 效果图

以下为通用云开发模板主要功能模块的效果图。
 
  


 | 
功能模块
   | 
效果图
   | 
功能说明
  
  
 | 
云函数
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/LV-SAFP0SUqsiP04SpaUeg/zh-cn_image_0000002279416936.png)
   | 
点击“Generate Global Unique ID”时，调用云函数SDK执行部署在HarmonyOS 开发者中心的云对象“id-generator”，生成UUID。
  
 
 | 
云数据库
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/wgeAUz4fSWe7KlUt1P5WJQ/zh-cn_image_0000002533828117.png)
   | 
点击“New”创建数据，可在HarmonyOS 开发者中心查看到创建的数据。
  
 
 | 
云存储
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/EGhiIMUcQ8qulLTgc2pYOg/zh-cn_image_0000002279426024.png)
   | 
点击“Upload Image”上传本地图片，成功后可获取图片链接。
  
  
 
 
[]()[]()
#### 体验模板

如您希望在设备上亲自体验该模板的功能和页面效果，可按如下流程操作：
 

- [使用模板创建端云一体化开发工程](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-devproject)。

- [将云侧工程一键部署至HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-deploy)。

- []()[]()配置云存储安全策略。
[]()[]()由于端云一体化开发工程的初始化代码未[配置AccessToken](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cloudfoundation-cloudcommon#getaccesstoken)，因此您还需配置云存储的安全策略为始终可读写，否则会导致云存储无法上传文件。具体操作如下：
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入“应用管理”页面。

- 
在左上角的应用列表中点击“切换至项目”，选择您的项目。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/c6mcCAY_RtqPKXN0-Mxs6Q/zh-cn_image_0000002765419093.png)
 

- 选择“开放能力配置 > 云存储”，进入云存储页面。

- 选择“安全”页签，在“配置策略”页面修改默认安全策略为始终可读写后，点击“发布”。
```screen
agc.cloud.storage[
    match: /{bucket}/{path=**} {
        allow read, write: if true;
    }
]
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/-G_VM6m0TwO0WPhZ3w72eg/zh-cn_image_0000002492564672.png)
 

 

 

- 将模板工程推包到手机上，在手机上开通应用访问数据权限，即可开始体验模板。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/HQQF_6LlQOC2IsOG-25HCA/caution_3.0-zh-cn.png) 

当前自动签名仅支持“[关联注册应用进行签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-auto#section6333421192714)”方式。
 
如使用模拟器体验，请参考[使用模拟器调试](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-emulator)操作。
