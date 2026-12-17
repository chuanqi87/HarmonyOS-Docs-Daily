[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt-ffrt-deps-t)

[]()[]()  
# ffrt_deps_t
 

```c
typedef struct {...} ffrt_deps_t
```
  
[]()[]()
#### 概述

依赖结构体，用于保存任务的依赖列表。
 
起始版本： 10
 
相关模块： [FFRT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt)
 
所在头文件： [type_def.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-type-def-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | uint32_t len  | 依赖数量。 
 
 | const [ffrt_dependence_t*](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt-ffrt-dependence-t) items  | 依赖数据数组。
