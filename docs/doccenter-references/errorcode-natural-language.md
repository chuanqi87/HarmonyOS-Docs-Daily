[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-natural-language)

[]()[]()  
# ArkTS API错误码
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/7LW6uP0IRFCiFZ31u7recg/note_3.0-zh-cn.png) 
 
以下仅介绍本模块特有错误码，通用错误码请参考[通用错误码说明文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)。
  

  
[]()[]()
#### 200 运行超时

错误信息
 
Run timed out, please try again later.
 
错误描述
 
运行超时，请重试。
 
可能原因
 

- 
当前存在大量请求。
  

- 
当前设备CPU或者NPU占用过高。
  

- 
当前设备内存不足。
  

 
处理步骤
 
重启设备或者清理后台业务之后，等待一段时间再重试。
 
  
[]()[]()
#### 1011200001 运行失败

错误信息
 
Failed to run, please try again.
 
错误描述
 
运行失败，请重试。
 
可能原因
 
输入不符合要求，或服务存在异常。
 
处理步骤
 
过一段时间重试，并做好相关的逻辑判断。
 
  
[]()[]()
#### 1011200002 服务异常

错误信息
 
The service is abnormal.
 
错误描述
 
服务异常时，系统会产生此错误码。
 
可能原因
 
服务异常。
 
处理步骤
 
系统异常，建议重启设备重试。
