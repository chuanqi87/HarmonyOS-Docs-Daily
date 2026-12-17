[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-config-agc)

[]()[]()   
# 开发准备
   
    
     
-       
参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作。
     
     
-       
（仅针对“扫码直达”必选）接入[App Linking](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-linking-startupapp)，您需要完成以下步骤：
      
       
- 在HarmonyOS 开发者中心平台开通App Linking服务。
       
- 在开发者网站上关联应用。
       
- 在App Linking中配置二维码、条形码关联的网址域名。
       
- 在应用的module.json5文件中关联域名。
      
     
    
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/fZTAGKmsSv6YxyC6IY5Tkg/note_3.0-zh-cn.png)      
      
       
-         
App Linking方式当前仅支持HTTPS网址，具备应用和网页两种呈现方式。当应用安装时则优先直达应用内服务页，当应用未安装时，浏览器也可以为用户提供服务。
       
       
-         
App Linking还广泛应用于社交分享、沉默唤醒、广告引流等场景。
       
       
-         
接入App Linking不能使用DevEco的自动签名功能，必须使用[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)。
