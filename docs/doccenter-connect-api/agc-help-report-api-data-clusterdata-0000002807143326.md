[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-clusterdata-0000002807143326)

[]()[]()  
# ClusterData
 
 


 | 
参数名称
   | 
必选(M)/可选(O)
   | 
类型
   | 
参数说明
  
  
 | 
faultType
   | 
M
   | 
String
   | 
一级根因，如 JS_ERROR、CPP_CRASH、APP_INPUT_BLOCK。
  
 
 | 
faultCharacteristic
   | 
M
   | 
String
   | 
故障特征ID，作为获取故障聚类详情接口的入参。
  
 
 | 
faultDemarcation
   | 
M
   | 
String
   | 
应用/系统定界，如 APP、SYSTEM。
  
 
 | 
faultStack
   | 
M
   | 
String
   | 
故障堆栈摘要。
  
 
 | 
faultRate
   | 
M
   | 
Float
   | 
故障发生率。
  
 
 | 
faultCount
   | 
M
   | 
Integer
   | 
该聚类故障发生次数。
  
 
 | 
faultDeviceCount
   | 
M
   | 
Integer
   | 
影响设备数量。
  
 
 | 
faultDeviceRate
   | 
M
   | 
Float
   | 
影响设备率。
  
 
 | 
appVersionMin
   | 
M
   | 
String
   | 
最小应用版本号。
  
 
 | 
appVersionMax
   | 
M
   | 
String
   | 
最大应用版本号。
