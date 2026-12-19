[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-fault-clustering-details-0000002805980742)

[]()[]()  
# 获取故障聚类详情
 

[]()[]()
#### 功能介绍

获取某一故障聚类特征（faultCharacteristic）下的具体问题列表，每个问题包含日志下载地址。
 
操作流程如下：
 

- 调用[获取故障聚类列表](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-fault-clustering-list-0000002834380433#ZH-CN_TOPIC_0000002834380433)接口，获取聚类列表（Array<[ClusterData](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-clusterdata-0000002807143326#ZH-CN_TOPIC_0000002807143326)>）。

- 从返回结果中选定目标条目的故障聚类特征（faultCharacteristic）后，再调用获取故障聚类详情接口获取该聚类下的具体问题列表及downloadUrl。

- 通过downloadUrl下载具体日志文件。

 
 
[]()[]()
#### 接口原型
 


 | 
承载协议
   | 
HTTPS POST
  
 
 | 
接口方向
   | 
开发者服务器 -> 华为服务器
  
 
 | 
接口URL
   | 
https://connect-api.cloud.huawei.com/api/oas-open/v2/fault-details
  
 
 | 
数据格式
   | 
请求：Content-Type: application/json
 
响应：Content-Type: application/json
  
  
 
 
 
[]()[]()
#### 请求参数


 
 
[]()[]()
#### [h2]Header

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/zgzSJDrxSQ6lih_P4KSb9A/note_3.0-zh-cn.png) 

本接口支持仅支持API客户端方式，请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。
 

 
请求认证头
  


 | 
参数名称
   | 
必选(M)/可选(O)
   | 
类型
   | 
参数说明
  
  
 | 
client_id
   | 
M
   | 
String
   | 
客户端ID。
  
 
 | 
Authorization
   | 
M
   | 
String
   | 
认证信息。 格式：Authorization: Bearer ${access_token}
  
  
 
 
其他请求头
  


 | 
参数名称
   | 
必选(M)/可选(O)
   | 
类型
   | 
参数说明
  
  
 | 
packageName
   | 
M
   | 
String
   | 
当前查询指标的应用包名。
  
 
 | 
appId
   | 
M
   | 
String
   | 
应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。
  
  
 
 
 
[]()[]()
#### [h2]Body
 


 | 
参数名称
   | 
必选(M)/可选(O)
   | 
类型
   | 
参数说明
  
  
 | 
faultCharacteristic
   | 
M
   | 
String
   | 
聚类特征ID，来源于获取故障聚类列表接口的返回结果，不可自行构造。
  
 
 | 
faultName
   | 
M
   | 
String
   | 
故障大类，固定取值：CRASH、FREEZE、OOM。
  
 
 | 
startTime
   | 
M
   | 
Long
   | 
毫秒时间戳，有效范围 2000-01-01 至 2100-01-01，查询指标的开始时间。与 endTime 相差不能超过 30 天。
  
 
 | 
endTime
   | 
M
   | 
Long
   | 
毫秒时间戳，有效范围 2000-01-01 至 2100-01-01，查询指标的结束时间。与 startTime 相差不能超过 30 天。
  
 
 | 
filters
   | 
O
   | 
[OpenFilters](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-openfilters-0000002807302218#ZH-CN_TOPIC_0000002807302218)
   | 
查询指标的过滤条件，内部条件通过and逻辑组合。
  
 
 | 
pageNumber
   | 
O
   | 
Integer
   | 
页码，从1开始，不传默认1。
  
 
 | 
pageSize
   | 
O
   | 
Long
   | 
每页数据量，范围10~200，不传默认200。
  
  
 
 
body请求样例：
 
```screen
{
  "faultCharacteristic": "a9913e8e6e4e646011d0d467e1a63368e6ca15f53d9d9dcac8e9bd4ac4cce3f2",
  "faultName": "CRASH",
  "startTime": 1726000000000,
  "endTime": 1726100000000,
  "filters": {
    "versionAndCode": {
      "17.0.2": "1000000",
      "10.0.1.200": "1000014"
    },
    "deviceType": ["phone"],
    "faultType": ["JS_ERROR", "CPP_CRASH"],
    "osReleaseType": ["Release", "Beta"],
    "foreground": ["YES", "NO"]
  },
  "pageNumber": 1,
  "pageSize": 50
}
```
 
 
[]()[]()
#### 响应参数
 


 | 
参数名称
   | 
必选(M)/可选(O)
   | 
类型
   | 
参数说明
  
  
 | 
requestId
   | 
M
   | 
String
   | 
请求ID，单次请求唯一。
  
 
 | 
errorCode
   | 
M
   | 
String
   | 
错误码，"0" 表示成功。
  
 
 | 
message
   | 
M
   | 
String
   | 
请求状态信息。
  
 
 | 
data
   | 
M
   | 
[ResData](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-resdata-0000002807142298#ZH-CN_TOPIC_0000002807142298)
   | 
分页查询结果。
  
  
 
 
响应样例：
 
```screen
{
  "requestId": "req-20260921-def456",
  "errorCode": "0",
  "message": "success",
  "data": {
    "list": [
      {
        "appVersionName": "1.0.1",
        "appVersionCode": "1000000",
        "romVersion": "7.0.0.105(C00E105R3P3)",
        "deviceModel": "SGT-AL10",
        "processName": "com.example.dfx_test",
        "osReleaseType": "Release",
        "foreground": "YES",
        "fingerprint": "9fb488f15fc76b32eca9d245a880efd6bf2d078a5524df32f72a8dc9e217dc7d",
        "moduleName": "com.example.dfx_test",
        "faultStack": "anonymous entry (entry/src/main/ets/pages/1_APPCRASH.ets:631:27)",
        "faultType": "JS_ERROR",
        "faultCharacteristic": "a9913e8e6e4e646011d0d467e1a63368e6ca15f53d9d9dcac8e9bd4ac4cce3f2",
        "eventId": "aa10b90c-b9c8-4a99-8c63-faa56569769e",
        "faultDemarcation": "APP",
        "downloadUrl": "https://oas-download.huawei.com/logs/aa10b90c-b9c8-4a99-8c63-faa56569769e",
        "happenTime": "2026-09-21 11:28:49.612",
        "deviceType": "phone",
        "appRunningUniqueId": "18266188533182564295",
        "faultCauseL1": "JS_ERROR",
        "faultCauseL2": "Error",
        "faultCauseL3": "Force Crash",
        "extraMessage": "Buffer Underflow XXX"
      }
    ],
    "totalCount": 1,
    "pageSize": 50,
    "pageNumber": 1
  }
}
```
 

 
 
[]()[]()
#### 错误码
 


 | 
错误码
   | 
说明
  
  
 | 
400001
   | 
请求参数缺失或格式错误
  
 
 | 
500001
   | 
内部服务错误
