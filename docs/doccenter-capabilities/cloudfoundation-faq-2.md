[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-faq-2)

[]()[]()   
# 使用云存储上传文件失败，app日志提示“"state":65”，upload进程日志提示“403 Forbidden”
   
    
问题现象
    
使用云存储上传文件失败，出现如下错误提示：
    
     
-       
app日志提示“"state":65”
      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/Lz-VJXulRCWUH9muuNNc_Q/zh-cn_image_0000002793037956.png)
     
     
-       
upload进程的日志提示“403 Forbidden”（通过设置“No filters”模式、过滤“C01C50”关键字查找）
      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/4im7sm7tSvCKr8UVmVyCJg/zh-cn_image_0000002792877986.png)
     
    
    
解决措施
    
出现此问题，可按照如下步骤排查和解决：
    
     
-       
请确认应用的签名方式正确。当前Cloud Foundation Kit支持[关联注册应用进行自动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-auto#section6333421192714)和[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)两种方式。
     
     
-       
请确认已通过[AuthProvider](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cloudfoundation-cloudcommon#authprovider)获取用户凭据。未配置用户凭据的情况下，服务端会返回“403 Forbidden”错误。
