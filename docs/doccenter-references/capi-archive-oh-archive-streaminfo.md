[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-archive-oh-archive-streaminfo)

[]()[]()  
# OH_Archive_StreamInfo
 

```c
typedef struct {...} OH_Archive_StreamInfo
```
  
[]()[]()
#### 概述

流式压缩/解压缩信息结构体。
 
起始版本： 26.0.0
 
相关模块： [Archive](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-archive)
 
所在头文件： [oh_archive.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-archive-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | uint64_t totalInSize  | 
压缩/解压缩前输入数据大小，单位为bytes。
 
起始版本： 26.0.0
  
 
 | uint64_t totalOutSize  | 
压缩/解压缩后输出数据大小，单位为bytes。
 
起始版本： 26.0.0
  
 
 | uint32_t checksum  | 
未压缩数据的校验和。当[OH_Archive_StreamChecksumAlg](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-archive-h#oh_archive_streamchecksumalg)设置为OH_ARCHIVE_NO_CHECKSUM时，checksum为0。
 
起始版本： 26.0.0
