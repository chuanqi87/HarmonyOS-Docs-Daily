[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mindspore-oh-ai-tensorhandlearray)

[]()[]()  
# OH_AI_TensorHandleArray
 

```c
typedef struct OH_AI_TensorHandleArray {...} OH_AI_TensorHandleArray
```
  
[]()[]()
#### 概述

张量数组结构体，用于存储张量数组指针和张量数组长度。
 
起始版本： 9
 
相关模块： [MindSpore](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mindspore)
 
所在头文件： [model.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-model-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | size_t handle_num  | 张量数组长度。 
 
 | [OH_AI_TensorHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mindspore-oh-ai-tensorhandle)* handle_list  | 指向张量数组的指针。
