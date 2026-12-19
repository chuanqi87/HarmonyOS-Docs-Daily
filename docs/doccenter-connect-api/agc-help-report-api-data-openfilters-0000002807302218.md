[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-openfilters-0000002807302218)

[]()[]()  
# OpenFilters
 
 


 | 
参数名称
   | 
必选(M)/可选(O)
   | 
类型
   | 
参数说明
  
 
 | 
versionAndCode
   | 
O
   | 
Map
   | 
应用版本号到构建号的映射，如 {"17.0.2": "1000000"}。
  
 
 | 
deviceType
   | 
O
   | 
Array
   | 
设备类型集合，如 ["phone"]。
  
 
 | 
faultType
   | 
O
   | 
Array
   | 
故障类型（一级根因）集合，取值取决于faultName：
 

- CRASH 支持 JS_ERROR/CPP_CRASH/GWP-ASAN/FDSAN。

- FREEZE 支持 LIFECYCLE_TIMEOUT/APP_INPUT_BLOCK/THREAD_BLOCK_6S

- OOM 不支持此过滤条件（传值会报错）。

  
 
 | 
osReleaseType
   | 
O
   | 
Array
   | 
系统发布类型集合，如 ["Release", "Beta"]。
  
 
 | 
foreground
   | 
O
   | 
Array
   | 
前后台，取值 ["YES", "NO"]。
  
 
 | 
fingerprint
   | 
O
   | 
String
   | 
故障指纹，空串视同不传。
