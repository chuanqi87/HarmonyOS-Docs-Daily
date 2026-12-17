[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-select-invoice-title)

[]()[]()   
# 获取发票抬头
   
    
     []()[]()     
#### 场景介绍
     
当应用需要获取用户发票抬头时，可使用Account Kit提供的发票助手能力，打开发票抬头选择页面，帮助用户快速选择或管理发票抬头。以下对Account Kit提供的发票助手能力进行介绍，获取发票抬头功能还可使用场景化控件[选择发票抬头Button](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-button-invoice-title)进行实现。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/YeKYpHO_SCa--H3SIPPZOg/zh-cn_image_0000002792877860.png)
    
    
     []()[]()     
#### 约束与限制
     
Wearable、TV设备暂不支持使用获取发票抬头功能。
    
    
     []()[]()     
#### 业务流程
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/8w5nQta6Tpe9NZEUSzu4og/zh-cn_image_0000002821837767.png)
     
流程说明：
     
      
-        
用户需要使用发票抬头时，应用程序调用选择发票抬头API，打开华为账号发票抬头选择页。
      
      
-        
用户可以在发票抬头选择页选择已有发票抬头或者跳转到发票抬头管理页进行增加，点击确认后可将选择的发票抬头返回给应用。
      
     
    
    
     []()[]()     
#### 接口说明
     
获取发票抬头关键接口如下表所示，具体API说明详见[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-invoiceassistant)。
     
      
               
          | 接口名          | 描述        
                      
          | [selectInvoiceTitle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-invoiceassistant#selectinvoicetitle)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<[InvoiceTitle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-invoiceassistant#invoicetitle)>          | 调用该方法打开发票抬头选择页面，使用Promise异步回调返回选择的发票抬头。        
             
     
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/UJp-C47LRJKIY__KjNPzlw/caution_3.0-zh-cn.png)       
       
上述接口需在页面或自定义组件生命周期内调用。
      
     
    
    
     []()[]()     
#### 开发前提
     
在进行代码开发前，请确保已按照“开发准备”章节中的指导完成[配置签名和指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-sign-fingerprints)、[配置Client ID](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-client-id)。此场景无需申请账号权限。
    
    
     []()[]()     
#### 开发步骤
     
      
-        
导入[invoiceAssistant](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-invoiceassistant)模块及相关公共模块。
       
```TypeScript
import { hilog } from '@kit.PerformanceAnalysisKit';
import { invoiceAssistant } from '@kit.AccountKit';
import { BusinessError } from '@kit.BasicServicesKit';
```
      
      
-        
调用[selectInvoiceTitle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-invoiceassistant#selectinvoicetitle)方法选择发票抬头页面。
       
```TypeScript
try {
  if (canIUse('SystemCapability.HuaweiID.InvoiceAssistant')) {
    invoiceAssistant.selectInvoiceTitle(context).then((data: invoiceAssistant.InvoiceTitle) => {
      // ...
    }).catch((error: BusinessError) => {
      hilog.error(domainId, logTag,
        `Failed to selectInvoiceTitle. BusinessError errCode: ${error.code}, errMessage: ${error.message}`);
    });
  } else {
    hilog.error(domainId, logTag, 'The API is not supported on this device.');
  }
} catch (error) {
  hilog.error(domainId, logTag,
    `Failed to selectInvoiceTitle. errCode: ${error.code}, errMessage: ${error.message}`);
}
```
