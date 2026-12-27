[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt-ffrt-task-attr-t)

[]()[]()  
# ffrt_task_attr_t
 

```c
typedef struct {...} ffrt_task_attr_t
```
  
[]()[]()
#### 概述

任务属性结构体，用于存储任务的属性信息。
 
起始版本： 10
 
相关模块： [FFRT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt)
 
所在头文件： [type_def.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-type-def-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | uint32_t storage[(ffrt_task_attr_storage_size + sizeof(uint32_t) - 1) / sizeof(uint32_t)]  | 任务属性的内部存储。请勿直接访问，通过[ffrt_task_attr_init()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-task-h#ffrt_task_attr_init)和ffrt_task_attr_set_*等接口管理内容。
