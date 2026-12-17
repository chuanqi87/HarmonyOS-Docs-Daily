[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfosets)

[]()[]()  
# ServiceCollaboration_CollaborationDeviceInfoSets
 
 
[]()[]()
#### 概述

通过[HMS_ServiceCollaboration_GetCollaborationDeviceInfos](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_getcollaborationdeviceinfos)获取的对端设备信息对象集合。
 
起始版本： 5.0.0(12)
 
相关模块： [ServiceCollaboration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-capi-module)
 
所在头文件： [service_collaboration_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-capi-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | uint32_t [size](#size)  | 对端设备信息对象集合的大小。 
 
 | [ServiceCollaboration_CollaborationDeviceInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfo) * [deviceInfoSets](#deviceinfosets)  | 对端设备信息对象集合。 
  
 
 
  
[]()[]()
#### 结构体成员变量说明

  
[]()[]()
#### [h2]deviceInfoSets

```c
ServiceCollaboration_CollaborationDeviceInfo* ServiceCollaboration_CollaborationDeviceInfoSets::deviceInfoSets
```
 
描述
 
对端设备信息对象集合。
 
  
[]()[]()
#### [h2]size

```c
uint32_t ServiceCollaboration_CollaborationDeviceInfoSets::size
```
 
描述
 
对端设备信息对象集合的大小。
