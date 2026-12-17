[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-config-app-identity-info)

[]()[]()  
# 端侧应用配置
 

可下载并参考[示例代码-客户端](https://gitcode.com/HarmonyOS_Samples/payment-kit-sample-code-clientdemo-arkts)，以此来快速的完成商户端侧应用开发环境的构建。
 
通过下载示例代码或商户自行创建端侧应用后，需完成以下配置：
 

- 
配置bundleName
  

- 
配置应用属性
  

  
[]()[]()
#### 配置bundleName

在HarmonyOS应用/元服务“AppScope/app.json5”下的bundleName配置需要与开发者在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)中[创建应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)时的包名保持一致。
 
配置内容示例如下：
 
```json
{
  "app": {
    "bundleName": "com.huawei.******.******.demo",
  }
}
```
 
  
[]()[]()
#### 配置应用属性

在HarmonyOS应用/元服务“entry/src/main/module.json5”文件中module的metadata节点下增加client_id和app_id属性配置。
 
配置内容示例如下：
 
```json
{
    "module": {
        "metadata": [
            {
                "name": "app_id",
                "value": "..."
            },
            {
                "name": "client_id",
                "value": "..."
            },
        ]
    }
}
```
 

- 
其中app_id的value值为应用的APP ID（在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)平台点击“开发者管理”，选择“ID、证书和Profile > APP ID”，在APP ID列表页面点击应用名称，进入应用详情页面，获取“APP ID”的值），详见下图的标号1处。
  

- 
其中client_id的value值为应用的OAuth 2.0客户端ID（在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)平台“开发者管理”，选择“ID、证书和Profile > APP ID”，在APP ID列表页面点击应用名称，进入应用详情页面，获取“OAuth 2.0客户端ID（凭据）：Client ID”的值），详见下图的标号2处。
  

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/D607SKZ0SNqWuMmvGsQhwQ/zh-cn_image_0000002792878208.png)
