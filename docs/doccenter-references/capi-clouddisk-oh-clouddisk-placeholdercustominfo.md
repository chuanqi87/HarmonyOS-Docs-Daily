[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-placeholdercustominfo)

[]()[]()  
# OH_CloudDisk_PlaceholderCustomInfo
 

```c
typedef struct OH_CloudDisk_PlaceholderCustomInfo OH_CloudDisk_PlaceholderCustomInfo
```
  
[]()[]()
#### 概述

与占位符关联的不透明自定义信息。
 
起始版本： 26.0.1
 
相关模块： [CloudDisk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk)
 
所在头文件： [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | size_t dataLength  | 
自定义信息的长度，单位为字节。
 
起始版本： 26.0.1
  
 
 | const uint8_t *data  | 
指向自定义信息的指针。
 
起始版本： 26.0.1
