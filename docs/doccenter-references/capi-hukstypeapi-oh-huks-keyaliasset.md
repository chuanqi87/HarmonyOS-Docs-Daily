[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-keyaliasset)

[]()[]()  
# OH_Huks_KeyAliasSet
 

```c
struct OH_Huks_KeyAliasSet {...}
```
  
[]()[]()
#### 概述

定义密钥别名集的结构体类型。
 
起始版本： 20
 
相关模块： [HuksTypeApi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi)
 
所在头文件： [native_huks_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-huks-type-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | uint32_t aliasesCnt  | 密钥别名集个数。 
 
 | struct [OH_Huks_Blob](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *aliases  | 指向密钥别名集数据的指针。
