[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcallback)

[]()[]()  
# OH_TrafficFilter_PacketCallback
 

```c
typedef OH_TrafficFilter_PacketDecision (*OH_TrafficFilter_PacketCallback)(
    const OH_TrafficFilter_PacketDesc* packet,
    void* userData
)
```
  
[]()[]()
#### 概述

报文回调函数类型。
 
起始版本： 26.0.1
 
相关模块： [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)
 
所在头文件： [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]参数
 


 | 名称  | 描述 
  
 | [const OH_TrafficFilter_PacketDesc](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetdesc)* packet  | 报文描述符。 
 
 | void* userData  | 用户数据。 
  
 
 
  
[]()[]()
#### [h2]返回
 


 | 类型  | 说明 
  
 | [OH_TrafficFilter_PacketDecision](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetdecision)  | 报文处理决策（接受或丢弃）。
