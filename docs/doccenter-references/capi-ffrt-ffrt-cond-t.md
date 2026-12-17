[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt-ffrt-cond-t)

[]()[]()  
# ffrt_cond_t
 

```c
typedef struct {...} ffrt_cond_t
```
  
[]()[]()
#### 概述

条件变量结构体，用于存储条件变量的内部数据。
 
起始版本： 10
 
相关模块： [FFRT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt)
 
所在头文件： [type_def.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-type-def-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | uint32_t storage[(ffrt_cond_storage_size + sizeof(uint32_t) - 1) / sizeof(uint32_t)]  | 条件变量的内部存储。请勿直接访问，通过ffrt_cond_*等接口管理。
