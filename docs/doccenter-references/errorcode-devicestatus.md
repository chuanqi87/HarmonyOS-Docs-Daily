[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-devicestatus)

[]()[]()   
# 设备状态感知错误码
   
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/XJMHxrHqS9aXj666sf-_jA/note_3.0-zh-cn.png)      
      
以下仅介绍本模块特有错误码，通用错误码请参考[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)说明文档。
     
    
    
     []()[]()     
#### 32500001 服务异常
     
错误信息
     
Service exception.
     
错误描述
     
当调用deviceStatus模块on、off接口时，若服务异常，会报此错误码。
     
可能原因
     
服务状态异常。
     
处理步骤
     
      
- 定时重试操作，如间隔1s或者按照指数增长间隔重试。
      
- 连续重试3次不可用则停止尝试，期间可优先尝试获取器件列表方式进一步获取设备可用性。
     
    
    
     []()[]()     
#### 32500002 订阅失败
     
错误信息
     
Subscription failed.
     
错误描述
     
当调用deviceStatus模块on接口时，若订阅失败，会报此错误码。
     
可能原因
     
订阅异常。
     
处理步骤
     
      
- 定时重试操作，如间隔1s或者按照指数增长间隔重试。
      
- 连续重试3次不可用则停止尝试。
     
    
    
     []()[]()     
#### 32500003 取消订阅失败
     
错误信息
     
Unsubscription failed.
     
错误描述
     
当调用deviceStatus模块off接口时，若取消订阅失败，会报此错误码。
     
可能原因
     
取消订阅异常。
     
处理步骤
     
      
- 定时重试操作，如间隔1s或者按照指数增长间隔重试。
      
- 连续重试3次不可用则停止尝试。
