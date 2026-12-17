[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-deregistration-0000002271496197)

[]()[]()  
# 销户
 

[]()[]()
#### 前提条件


- 您需要在HarmonyOS 开发者中心[开通认证服务](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-enable-service-0000002271422405)。

- 您需要先在您的应用中[集成SDK](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-integration-sdk-0000002236337006)。

 
 
[]()[]()
#### 开发步骤

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/g_qpGUTORg2kKRrIBeQMBg/zh-cn_image_0000002718929328.png)
 

 
当用户不再使用应用，可以注销当前用户。您需要调用[Auth.deleteUser](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-auth-0000002273777093#section197703751114)实现该功能，用户一旦被注销，将会在删除服务端侧用户信息的同时，清空客户端侧用户信息和Token。
 
```typescript
import auth from '@hw-agconnect/auth';

auth.deleteUser();
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/50gZk_5JSFuPo0l3hQKN6A/note_3.0-zh-cn.png) 

对于销户操作，要求用户必须在5分钟内登录过应用才能执行。若登录已超时，请参见[账号重认证](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-reauthenticate-0000002271416149)先完成重认证。
