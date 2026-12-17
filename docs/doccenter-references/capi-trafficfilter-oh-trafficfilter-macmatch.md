[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-macmatch)

[]()[]()  
# OH_TrafficFilter_MACMatch
 

```c
typedef struct OH_TrafficFilter_MACMatch {...} OH_TrafficFilter_MACMatch
```
  
[]()[]()
#### 概述

MAC地址匹配条件。
 
起始版本： 26.0.1
 
相关模块： [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)
 
所在头文件： [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | bool enable  | 是否启用MAC地址匹配，true表示启用MAC地址匹配，false表示不启用MAC地址匹配。 
 
 | bool invert  | 是否反转匹配结果。true表示反转匹配结果，false表示不反转匹配结果。 
 
 | char srcMac[OH_TRAFFICFILTER_MAC_ADDRSTRLEN]  | 源MAC地址（XX:XX:XX:XX:XX:XX格式）。
