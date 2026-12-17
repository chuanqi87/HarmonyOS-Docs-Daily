[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype-asset-result)

[]()[]()  
# Asset_Result
 

```c
typedef struct {...} Asset_Result
```
  
[]()[]()
#### 概述

单条关键资产的查询结果。
 
起始版本： 11
 
相关模块： [AssetType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype)
 
所在头文件： [asset_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-asset-type-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | uint32_t count  | 关键资产属性的个数。 
 
 | [Asset_Attr](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype-asset-attr) *attrs  | 指向关键资产属性数组的指针。
