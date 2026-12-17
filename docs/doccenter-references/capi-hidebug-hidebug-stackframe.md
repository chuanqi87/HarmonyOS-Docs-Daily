[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-hidebug-stackframe)

[]()[]()  
# HiDebug_StackFrame
 

```c
typedef struct HiDebug_StackFrame {...} HiDebug_StackFrame
```
  
[]()[]()
#### 概述

栈帧内容的定义。该结构体用于表示调试时的栈帧信息，支持获取当前栈的类型以及对应的js栈帧或Native栈帧内容，帮助开发者进行问题定位和调试分析。
 
起始版本： 20
 
相关模块： [HiDebug](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug)
 
所在头文件： [hidebug_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-type-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | HiDebug_StackFrameType type  | 当前栈的类型。 
 
 | frame.js  | 由[HiDebug_JsStackFrame](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-hidebug-jsstackframe)定义的js栈帧内容。 
 
 | frame.native  | 由[HiDebug_NativeStackFrame](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-hidebug-nativestackframe)定义的native栈帧内容。
