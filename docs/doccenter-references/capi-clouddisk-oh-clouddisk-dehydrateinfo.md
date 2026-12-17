[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-dehydrateinfo)

[]()[]()  
# OH_CloudDisk_DehydrateInfo
 

```c
typedef struct OH_CloudDisk_DehydrateInfo {...} OH_CloudDisk_DehydrateInfo
```
  
[]()[]()
#### 概述

脱水授权信息。
 
起始版本： 26.0.1
 
相关模块： [CloudDisk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk)
 
所在头文件： [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | [CloudDisk_PathInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo) filePath  | 
同步根内相对文件路径。
 
起始版本： 26.0.1
  
 
 | bool allow  | 
是否允许脱水。true表示允许对该文件执行脱水；false表示不允许脱水，应用应跳过该文件的脱水操作。
 
起始版本： 26.0.1
