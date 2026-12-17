[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-hwaccount-0000002236337010)

[]()[]()   
# 华为账号
   
    
您可以在应用中集成华为账号认证方式，让您的用户可以使用自己的华为账号进行HarmonyOS 开发者中心身份验证。
    
     []()[]()     
#### 前提条件
     
      
- 您需要在HarmonyOS 开发者中心[开通认证服务](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-enable-service-0000002271422405)和[申请华为账号权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-config-permissions)。
      
- 您需要先在您的应用中[集成SDK](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-integration-sdk-0000002236337006)。
     
    
    
     []()[]()     
#### 配置应用签名公钥指纹
     
      
- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入“应用管理”页面。
      
- 在左上角的下拉列表中选择您的应用/元服务。
      
- 左侧导航栏选择“基础信息 > 基本信息”，点击“SHA256证书/公钥指纹”后的“添加公钥指纹”。       
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/zSn24xITR-2mgHTCIjDJkg/zh-cn_image_0000002718930548.png)

      
- 在“添加SHA256公钥指纹”窗口，“添加方式”选择“选择指纹”，然后选择应用/元服务使用的证书对应的指纹，点击“确认”。       
        ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/joKAp1bSSjaM82LcWOT-uQ/note_3.0-zh-cn.png)         
         
          
- 调试阶段请选择应用/元服务使用的[调试证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-cert-0000002283256797)指纹，发布阶段请选择应用/元服务使用的[发布证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-release-cert-0000002283336729)指纹。
          
- 过期或废弃的证书不在此展示。
         
        
       
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/S0L9tfJgTrmjq8cJy2ao-g/zh-cn_image_0000002719090462.png)

      
- 指纹添加成功后，将展示在“SHA256证书/公钥指纹”栏。       
        ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/q6VaZH9MTxWe3YBrQG0MuA/note_3.0-zh-cn.png)         
         
指纹最迟在25小时后生效。如您急需指纹生效，请执行下一步操作。
        
       
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/mb9tHggWQba_IxyEIWKoFw/zh-cn_image_0000002748610445.png)

      
- （可选）如果希望配置的公钥指纹快速生效，请在指纹成功配置10分钟后，通过改变应用/元服务工程“app.json5”文件中的“versionCode”字段的值触发指纹生效。例如，原先值为“1000000”，修改为“1000001”。       
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/59DAEy4TRyi9UZofn5OCwA/zh-cn_image_0000002748528983.png)

     
    
    
     []()[]()     
#### 配置Client ID
     
      
- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入“应用管理”页面。
      
- 在左上角的下拉列表中选择您的应用/元服务。
      
- 左侧导航栏选择“基础信息 > 基本信息”，获取“OAuth 2.0客户端ID”后的Client ID值。       
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/mPD7lX1_TpmCevttOZoC1g/zh-cn_image_0000002757096103.png)

      
- 在工程中“entry”模块的“module.json5”文件中，新增metadata，配置name为client_id，value为上一步获取的Client ID的值。示例如下：       
```screen
"module": {
  "name": "xxx",
  "type": "entry",
  "description": "xxx",
  "mainElement": "xxx",
  "deviceTypes": [],
  "pages": "xxx",
  "abilities": [],
  "metadata": [ // 配置信息如下
    {
      "name": "client_id",
      "value": "xxx"
    }
  ]
}
```

     
    
    
     []()[]()     
#### 开发步骤
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/46b67LWZTyCJDTL3koko0w/zh-cn_image_0000002748530367.png)
     
      调用[Auth.signIn](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-auth-0000002273777093#section136957141012)，登录华为账号。      
```typescript
import auth from '@hw-agconnect/auth';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

auth.signIn({
  autoCreateUser: true,
  "credentialInfo": {
    "kind": 'hwid'
  }
}).then(signInResult => {
    hilog.info(0x0000, 'testTag', '%{public}s',  `signInHwid success. result: ${signInResult.getUser().getUid()}`);
  })
  .catch((error: BusinessError) => {
    hilog.error(0x0000, 'testTag', '%{public}s', `signInHwid error, Code: ${error.code}, message: ${error.message}`);
  })
```
     
    
    
     []()[]()     
#### 更多信息
     
      
- 您如果想让用户可以使用多个账号登录您的应用，可以[将多个账号进行关联](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-linkaccount-0000002236496838)。
      
- 当用户不需要使用应用，或者需要切换其他账号登录认证，可以先执行[登出](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-logout-0000002236337014)。
      
- 当用户需要注销当前用户，可以进行[销户](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-deregistration-0000002271496197)。
      
- 对于销户、修改密码、关联账号以及重置手机账号和邮箱账号等敏感操作，为了提高安全性，需要用户必须在5分钟内登录过才能执行。如果用户执行敏感操作时登录超过5分钟，需要[账号重认证](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-reauthenticate-0000002271416149)后再执行敏感操作。
      
- 您可以参考[异常处理](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-troubleshooting-0000002236337022)实现自己的异常处理机制，从而减少异常情况的发生。
      
- 您可以使用云函数触发器来接收用户注册、登录、销户等关键事件，从而[扩展认证服务的能力](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-extension-0000002237645842)。
      
- 您可以参考[管理用户](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-user-manage-0000002236496846)对用户进行解锁、停用等操作。
