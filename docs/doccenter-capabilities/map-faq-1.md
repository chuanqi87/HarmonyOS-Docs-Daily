[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-faq-1)

[]()[]()   
# 地图不显示
   
    
现象描述
    
无法加载地图。
    
可能原因
    
     
-       
无网络。
     
     
-       
应用身份校验失败或地图权限未开通。
     
     
-       
未完成基本准备工作。
     
    
    
处理步骤
    
     
-       
检查是否存在日志：get network status error, code: 201, message:Permission denied。日志存在，说明应用缺少获取网络状态的权限。
      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/jt-HmoMMSEK5fFb6bCQgHw/zh-cn_image_0000002815579170.png)
      
请在应用的module.json5文件中配置获取网络状态的权限。
      
```typescript
{
  "module" : {
    // ...
    "requestPermissions": [
      {
        "name": "ohos.permission.INTERNET",
        "usedScene": {
          "when": "always"
        }
      },
      {
        "name": "ohos.permission.GET_NETWORK_INFO",
        "usedScene": {
          "when": "always"
        }
      }
    ]
  }
}
```
      
请检查应用日志中是否存在日志：The network is unavailable。日志存在，说明设备网络存在问题，请检查网络状态。
      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/z4aCE5JaTzqC-CivS-bayw/zh-cn_image_0000002843858913.png)
     
     
-       
请检查应用日志中是否存在日志：The app does not have map permission。日志存在，说明应用身份校验失败。
      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/eKuX-rYyS3yZR5ek5xE2bA/zh-cn_image_0000002843778933.png)
      
查看com.huawei.hms.mapservice进程日志，检查是否存在该日志：App authentication failed. code: 1002600003。参考[1002600003](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-map#section1002600003-应用身份校验失败)完成应用身份校验。
      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/EzzTuqhiQDuIuYcajlJ8jA/zh-cn_image_0000002815739142.png)
     
     
-       
请参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”检查是否完成基本准备工作。
