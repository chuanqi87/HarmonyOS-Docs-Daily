[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/call-faq-1)

[]()[]()   
# 来电横幅无法拉起
   
    
问题现象
    
调用[voipCall.reportIncomingCall](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcallreportincomingcall)上报来电信息，但来电横幅无法显示。
    
解决措施
    
     
-       
检查应用是否已开启[通知权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/notification-enable)。
     
     
-       
检查是否继承UIAbility，调用[pushService.receiveMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-pushservice#pushservicereceivemessage)并在接收后调用上报接口。
     
     
-       
来电信息中获取的callId，上报给通话服务接口的callId，二者应该保持一致。
     
     
-       
检查构造的callInfo信息是否有参数错误，参考[开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/incoming-calls#开发步骤)。
     
     
-       
如还未解决，请通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题，华为支持人员会及时处理。
