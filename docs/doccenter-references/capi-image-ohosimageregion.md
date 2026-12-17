[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimageregion)

[]()[]()  
# OhosImageRegion
 

```c
struct OhosImageRegion {...}
```
  
[]()[]()
#### 概述

定义图像源解码的范围选项。是[OhosImageDecodingOps](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagedecodingops)的成员变量。
 
起始版本： 10
 
相关模块： [Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image)
 
所在头文件： [image_source_mdk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | int32_t x  | 起始x坐标，用pixels表示。 
 
 | int32_t y  | 起始y坐标，用pixels表示。 
 
 | int32_t width  | 宽度范围，用pixels表示。 
 
 | int32_t height  | 高度范围，用pixels表示。
