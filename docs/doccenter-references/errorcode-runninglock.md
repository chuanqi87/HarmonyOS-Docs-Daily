[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-runninglock)

[]()[]()   
# RunningLock锁错误码
   
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/gu1JOc9US3OvhaxX015KVQ/note_3.0-zh-cn.png)      
      
以下仅介绍本模块特有错误码，通用错误码请参考[通用错误码说明文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)。
     
    
    
     []()[]()     
#### 4900101 连接服务失败
     
错误信息
     
Failed to connect to the service.
     
错误描述
     
操作失败，连接系统服务发生异常。
     
可能原因
     
      
-        
系统服务停止运行。
      
      
-        
系统服务内部通讯发生异常。
      
     
     
处理步骤
     
检查系统服务是否正常运行。
     
      
-        
在控制台中输入如下命令，查看当前的系统服务列表。
       
```bash
> hdc shell hidumper -ls
```
      
      
-        
查看系统服务列表中是否包含PowerManagerService系统服务。
