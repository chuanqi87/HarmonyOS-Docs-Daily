[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/iap-config-app-identity-info)

[]()[]()  
# 配置应用身份信息
 
 
[]()[]()
#### bundleName配置

在工程“AppScope/app.json5”下的bundleName需要与开发者在应用开发准备中[创建应用](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview#创建应用)时的包名保持一致。
 
配置内容示例如下：
 
```json
{
  "app": {
    "bundleName": "com.huawei.***.***.demo"
  }
}
```
 
  
[]()[]()
#### 配置应用身份信息


- 
登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，点击“应用管理”，选择目标应用，在“基础信息”页“OAuth 2.0客户端ID（凭据）”栏获取目标应用的Client ID。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/P30CH5ikQr6Cl-LFHMPF4Q/note_3.0-zh-cn.png) 
  

- 
下图中的APP ID可用于服务器API接口请求。
  

- 
如果开发者应用的compatibleSdkVersion>=14，则接入IAP Kit不要求开发者[添加公钥指纹](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview#条件必选添加公钥指纹)以及配置应用身份信息。
  

  

  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/FDaq5lwwQNC9hQW_ddps2g/zh-cn_image_0000002838524801.png)
  

- 
在工程“entry/src/main/module.json5”的module节点增加如下client_id属性配置，用于IAP Kit接口的应用身份鉴权。
  
```json
{
  "module":{
    "type": "***",
    "name": "***",
    "description": "***",
    "mainElement": "***",
    "deviceTypes": ["***"],
    "metadata": [
      {
        "name": "client_id",
        "value": "***"
      }
    ]
  }
}
```
