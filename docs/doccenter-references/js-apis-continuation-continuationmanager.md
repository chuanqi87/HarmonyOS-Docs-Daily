[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationmanager)

[]()[]()   
# @ohos.continuation.continuationManager (流转/协同管理)
   
    
continuationManager模块提供了流转/协同入口管理服务能力，包括连接/取消流转管理服务，注册/解注册设备连接变化监听，拉起设备选择模块，更新连接状态。
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/5hpbL9b9TC-crmqIJMuABQ/note_3.0-zh-cn.png)      
      
本模块首批接口从API version 8开始支持，从API version 22开始废弃，建议使用[@ohos.distributedDeviceManager (设备管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager)替代。
      
本模块接口仅可在Stage模型下使用。
     
    
    
     []()[]()     
#### 导入模块
     
```ts
import { continuationManager } from '@kit.AbilityKit';
```
    
    
     []()[]()     
#### continuationManager.register(deprecated)
     
register(callback: AsyncCallback<number>): void
     
注册流转管理服务，并获取对应的注册token，无过滤条件，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/Mgj1pxrmQf-sk7AWBDnNsQ/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[on('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#ondevicestatechange)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | callback          | AsyncCallback<number>          | 是          | AsyncCallback形式返回流转管理服务连接后生成的token。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = -1;
continuationManager.register((err, data) => {
  if (err.code != 0) {
    console.error('register failed, cause: ' + JSON.stringify(err));
    return;
  }
  console.info('register finished, ' + JSON.stringify(data));
  token = data;
});
```
    
    
     []()[]()     
#### continuationManager.register(deprecated)
     
register(options: ContinuationExtraParams, callback: AsyncCallback<number>): void
     
连接流转管理服务，并获取对应的注册token，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/I7kjTo0MRDiPQdF818qaYA/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[on('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#ondevicestatechange)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | options          | [ContinuationExtraParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationextraparams)          | 是          | 过滤可选择设备列表的额外参数。        
        
          | callback          | AsyncCallback<number>          | 是          | AsyncCallback形式返回流转管理服务连接后生成的token。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = -1;
continuationManager.register(
  {
    deviceType: ["00E"]
  },
  (err, data) => {
    if (err.code != 0) {
      console.error('register failed, cause: ' + JSON.stringify(err));
      return;
    }
    console.info('register finished, ' + JSON.stringify(data));
    token = data;
});
```
    
    
     []()[]()     
#### continuationManager.register(deprecated)
     
register(options?: ContinuationExtraParams): Promise<number>
     
连接流转管理服务，并获取对应的注册token，使用Promise方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/Vgt-hggZRuu3yu5ehO9rEA/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[on('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#ondevicestatechange)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | options          | [ContinuationExtraParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationextraparams)          | 否          | 过滤可选择设备列表的额外参数，该参数可缺省。        
             
     
     
返回值：
     
      
               
          | 类型          | 说明        
                      
          | Promise<number>          | Promise形式返回流转管理服务连接后生成的token。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let token: number = -1;
continuationManager.register(
  { deviceType: ["00E"] }).then((data) => {
    console.info('register finished, ' + JSON.stringify(data));
    token = data;
  }).catch((err: BusinessError) => {
    console.error('register failed, cause: ' + JSON.stringify(err));
});
```
    
    
     []()[]()     
#### continuationManager.registerContinuation(deprecated)
     
registerContinuation(callback: AsyncCallback<number>): void
     
注册流转管理服务，并获取对应的注册token，无过滤条件，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/l1Dzj1aRRF2aydDM6W-yRg/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[on('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#ondevicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | callback          | AsyncCallback<number>          | 是          | AsyncCallback形式返回流转管理服务连接后生成的token。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600003          | The number of token registration times has reached the upper limit.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = -1;
try {
  continuationManager.registerContinuation((err, data) => {
    if (err.code != 0) {
      console.error('registerContinuation failed, cause: ' + JSON.stringify(err));
      return;
    }
    console.info('registerContinuation finished, ' + JSON.stringify(data));
    token = data;
  });
} catch (err) {
  console.error('registerContinuation failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.registerContinuation(deprecated)
     
registerContinuation(options: ContinuationExtraParams, callback: AsyncCallback<number>): void
     
连接流转管理服务，并获取对应的注册token，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/2TRjcFcxRkaI3RxbxR1kxQ/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[on('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#ondevicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | options          | [ContinuationExtraParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationextraparams)          | 是          | 过滤可选择设备列表的额外参数。        
        
          | callback          | AsyncCallback<number>          | 是          | AsyncCallback形式返回流转管理服务连接后生成的token。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600003          | The number of token registration times has reached the upper limit.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = -1;
try {
  continuationManager.registerContinuation(
    {
      deviceType: ["00E"]
    },
    (err, data) => {
      if (err.code != 0) {
        console.error('registerContinuation failed, cause: ' + JSON.stringify(err));
        return;
      }
      console.info('registerContinuation finished, ' + JSON.stringify(data));
      token = data;
  });
} catch (err) {
  console.error('registerContinuation failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.registerContinuation(deprecated)
     
registerContinuation(options?: ContinuationExtraParams): Promise<number>
     
连接流转管理服务，并获取对应的注册token，使用Promise方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/-5zetaDESqe_rIV7GjIzqA/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[on('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#ondevicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | options          | [ContinuationExtraParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationextraparams)          | 否          | 过滤可选择设备列表的额外参数，该参数可缺省。        
             
     
     
返回值：
     
      
               
          | 类型          | 说明        
                      
          | Promise<number>          | Promise形式返回流转管理服务连接后生成的token。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Incorrect parameter types; 2. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600003          | The number of token registration times has reached the upper limit.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let token: number = -1;
try {
  continuationManager.registerContinuation(
    {
      deviceType: ["00E"]
    }).then((data) => {
      console.info('registerContinuation finished, ' + JSON.stringify(data));
      token = data;
    }).catch((err: BusinessError) => {
      console.error('registerContinuation failed, cause: ' + JSON.stringify(err));
  });
} catch (err) {
  console.error('registerContinuation failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.on('deviceConnect')(deprecated)
     
on(type: 'deviceConnect', callback: Callback<ContinuationResult>): void
     
异步方法，监听设备连接状态，使用Callback形式返回连接的设备信息。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/6tw4Lk1FTgyEbPxny18SPA/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[on('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#ondevicestatechange)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | type          | string          | 是          | 监听的事件类型，固定值"deviceConnect"。        
        
          | callback          | Callback<[ContinuationResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationresult)>          | 是          | 当用户从设备选择模块中选择设备时调用，返回设备ID、设备类型和设备名称供开发者使用。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

continuationManager.on("deviceConnect", (data) => {
  console.info('onDeviceConnect deviceId: ' + JSON.stringify(data.id));
  console.info('onDeviceConnect deviceType: ' + JSON.stringify(data.type));
  console.info('onDeviceConnect deviceName: ' + JSON.stringify(data.name));
});
```
    
    
     []()[]()     
#### continuationManager.on('deviceDisconnect')(deprecated)
     
on(type: 'deviceDisconnect', callback: Callback<string>): void
     
异步方法，监听设备断开状态，使用Callback形式返回断开的设备信息。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/tOuHoiA-Tt2tXBfj-xFboA/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[on('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#ondevicestatechange)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | type          | string          | 是          | 监听的事件类型，固定值"deviceDisconnect"。        
        
          | callback          | Callback<string>          | 是          | 当用户从设备选择模块中断开设备时调用，返回设备ID供开发者使用。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

continuationManager.on("deviceDisconnect", (data) => {
  console.info('onDeviceDisconnect deviceId: ' + JSON.stringify(data));
});
```
    
    
     []()[]()     
#### continuationManager.off('deviceConnect')(deprecated)
     
off(type: 'deviceConnect', callback?: Callback<ContinuationResult>): void
     
异步方法，取消监听设备连接状态，使用Callback形式返回连接的设备信息。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/-L3N2C5rSiqi9LXEGHmtIw/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[off('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#offdevicestatechange)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | type          | string          | 是          | 取消监听的事件类型，固定值"deviceConnect"。        
        
          | callback          | Callback<[ContinuationResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationresult)>          | 否          | 当用户从设备选择模块中选择设备时调用，返回设备ID、设备类型和设备名称供开发者使用。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

continuationManager.off("deviceConnect", (data) => {
  console.info('onDeviceConnect deviceId: ' + JSON.stringify(data.id));
  console.info('onDeviceConnect deviceType: ' + JSON.stringify(data.type));
  console.info('onDeviceConnect deviceName: ' + JSON.stringify(data.name));
});
```
    
    
     []()[]()     
#### continuationManager.off('deviceDisconnect')(deprecated)
     
off(type: 'deviceDisconnect', callback?: Callback<string>): void
     
异步方法，取消监听设备断开状态，使用Callback形式返回连接的设备信息。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/08YlGveWTYm7Qo9Gnt2rQw/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[off('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#offdevicestatechange)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | type          | string          | 是          | 取消监听的事件类型，固定值"deviceDisconnect"。        
        
          | callback          | Callback<string>          | 否          | 当用户从设备选择模块中断开设备时调用，返回设备ID供开发者使用。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

continuationManager.off("deviceDisconnect", (data) => {
  console.info('onDeviceDisconnect deviceId: ' + JSON.stringify(data));
});
```
    
    
     []()[]()     
#### continuationManager.on('deviceSelected')(deprecated)
     
on(type: 'deviceSelected', token: number, callback: Callback<Array<ContinuationResult>>): void
     
异步方法，监听设备连接状态，使用Callback形式返回连接的设备信息。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/btStvH3QQJOPn7O6OH__GA/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[on('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#ondevicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | type          | string          | 是          | 监听的事件类型，固定值"deviceSelected"。        
        
          | token          | number          | 是          | 注册后的token。        
        
          | callback          | Callback<Array<[ContinuationResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationresult)>>          | 是          | 当用户从设备选择模块中选择设备时调用，返回设备ID、设备类型和设备名称供开发者使用。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
        
          | 16600004          | The specified callback has been registered.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = 1;
try {
  continuationManager.on("deviceSelected", token, (data) => {
    console.info('onDeviceSelected len: ' + data.length);
    for (let i = 0; i < data.length; i++) {
      console.info('onDeviceSelected deviceId: ' + JSON.stringify(data[i].id));
      console.info('onDeviceSelected deviceType: ' + JSON.stringify(data[i].type));
      console.info('onDeviceSelected deviceName: ' + JSON.stringify(data[i].name));
    }
  });
} catch (err) {
  console.error('on failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.on('deviceUnselected')(deprecated)
     
on(type: 'deviceUnselected', token: number, callback: Callback<Array<ContinuationResult>>): void
     
异步方法，监听设备断开状态，使用Callback形式返回断开的设备信息。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/xN9XCOWaRySbyC8Mw8cwKQ/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[on('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#ondevicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | type          | string          | 是          | 监听的事件类型，固定值"deviceUnselected"。        
        
          | token          | number          | 是          | 注册后的token。        
        
          | callback          | Callback<Array<[ContinuationResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationresult)>>          | 是          | 当用户从设备选择模块中断开设备时调用，返回设备ID、设备类型和设备名称供开发者使用。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
        
          | 16600004          | The specified callback has been registered.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = 1;
try {
  continuationManager.on("deviceUnselected", token, (data) => {
    console.info('onDeviceUnselected len: ' + data.length);
    for (let i = 0; i < data.length; i++) {
      console.info('onDeviceUnselected deviceId: ' + JSON.stringify(data[i].id));
      console.info('onDeviceUnselected deviceType: ' + JSON.stringify(data[i].type));
      console.info('onDeviceUnselected deviceName: ' + JSON.stringify(data[i].name));
    }
    console.info('onDeviceUnselected finished.');
  });
} catch (err) {
  console.error('on failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.off('deviceSelected')(deprecated)
     
off(type: 'deviceSelected', token: number): void
     
取消监听设备连接状态。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/vaf8dRotTaC_HpdDF9EiaQ/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[off('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#offdevicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | type          | string          | 是          | 取消监听的事件类型，固定值"deviceSelected"。        
        
          | token          | number          | 是          | 注册后的token。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
        
          | 16600004          | The specified callback has been registered.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = 1;
try {
  continuationManager.off("deviceSelected", token);
} catch (err) {
  console.error('off failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.off('deviceUnselected')(deprecated)
     
off(type: 'deviceUnselected', token: number): void
     
取消监听设备断开状态。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/oz5M_8c1STOUlWMlqVdWbA/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[off('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#offdevicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | type          | string          | 是          | 取消监听的事件类型，固定值"deviceUnselected"。        
        
          | token          | number          | 是          | 注册后的token。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
        
          | 16600004          | The specified callback has been registered.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = 1;
try {
  continuationManager.off("deviceUnselected", token);
} catch (err) {
  console.error('off failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.startDeviceManager(deprecated)
     
startDeviceManager(token: number, callback: AsyncCallback<void>): void
     
拉起设备选择模块，可显示组网内可选择设备列表信息，无过滤条件，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/p4SNoq1ESbuC8_0BzFpCwA/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[startDiscovering()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#startdiscovering)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | callback          | AsyncCallback<void>          | 是          | 回调函数。当模块选择完成，err为undefined，否则返回错误对象。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = 1;
continuationManager.startDeviceManager(token, (err) => {
  if (err.code != 0) {
    console.error('startDeviceManager failed, cause: ' + JSON.stringify(err));
    return;
  }
  console.info('startDeviceManager finished. ');
});
```
    
    
     []()[]()     
#### continuationManager.startDeviceManager(deprecated)
     
startDeviceManager(token: number, options: ContinuationExtraParams, callback: AsyncCallback<void>): void
     
拉起设备选择模块，可显示组网内可选择设备列表信息，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/9gVpmvqqTM6kvxdV8QvO-w/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[startDiscovering()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#startdiscovering)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | options          | [ContinuationExtraParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationextraparams)          | 是          | 过滤可选择设备列表的额外参数。        
        
          | callback          | AsyncCallback<void>          | 是          | 回调函数。当模块选择完成，err为undefined，否则返回错误对象。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = 1;
continuationManager.startDeviceManager(
  token,
  {
    deviceType: ["00E"]
  },
  (err) => {
    if (err.code != 0) {
      console.error('startDeviceManager failed, cause: ' + JSON.stringify(err));
      return;
    }
    console.info('startDeviceManager finished. ');
});
```
    
    
     []()[]()     
#### continuationManager.startDeviceManager(deprecated)
     
startDeviceManager(token: number, options?: ContinuationExtraParams): Promise<void>
     
拉起设备选择模块，可显示组网内可选择设备列表信息，使用Promise方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/6sOn9ZSQTEiuO48bIurmoQ/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[startDiscovering()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#startdiscovering)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | options          | [ContinuationExtraParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationextraparams)          | 否          | 过滤可选择设备列表的额外参数，该参数可缺省。        
             
     
     
返回值：
     
      
               
          | 类型          | 说明        
                      
          | Promise<void>          | Promise形式返回接口调用结果。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let token: number = -1;
continuationManager.startDeviceManager(
  token,
  {
    deviceType: ["00E"]
  }).then(() => {
    console.info('startDeviceManager finished. ');
  }).catch((err: BusinessError) => {
    console.error('startDeviceManager failed, cause: ' + JSON.stringify(err));
});
```
    
    
     []()[]()     
#### continuationManager.startContinuationDeviceManager(deprecated)
     
startContinuationDeviceManager(token: number, callback: AsyncCallback<void>): void
     
拉起设备选择模块，可显示组网内可选择设备列表信息，无过滤条件，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/f3Ww8dvaQSmhp-2yJqKKeA/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[startDiscovering()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#startdiscovering)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | callback          | AsyncCallback<void>          | 是          | 回调函数。当模块选择完成，err为undefined，否则返回错误对象。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = -1;
try {
  continuationManager.startContinuationDeviceManager(token, (err) => {
    if (err.code != 0) {
      console.error('startContinuationDeviceManager failed, cause: ' + JSON.stringify(err));
      return;
    }
    console.info('startContinuationDeviceManager finished. ');
  });
} catch (err) {
  console.error('startContinuationDeviceManager failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.startContinuationDeviceManager(deprecated)
     
startContinuationDeviceManager(token: number, options: ContinuationExtraParams, callback: AsyncCallback<void>): void
     
拉起设备选择模块，可显示组网内可选择设备列表信息，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/J1Te5wzcTf2OXXcsjd6epA/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[startDiscovering()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#startdiscovering)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | options          | [ContinuationExtraParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationextraparams)          | 是          | 过滤可选择设备列表的额外参数。        
        
          | callback          | AsyncCallback<void>          | 是          | 回调函数。当模块选择完成，err为undefined，否则返回错误对象。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = -1;
try {
  continuationManager.startContinuationDeviceManager(
    token,
    {
      deviceType: ["00E"]
    },
    (err) => {
      if (err.code != 0) {
        console.error('startContinuationDeviceManager failed, cause: ' + JSON.stringify(err));
        return;
      }
      console.info('startContinuationDeviceManager finished. ');
  });
} catch (err) {
  console.error('startContinuationDeviceManager failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.startContinuationDeviceManager(deprecated)
     
startContinuationDeviceManager(token: number, options?: ContinuationExtraParams): Promise<void>
     
拉起设备选择模块，可显示组网内可选择设备列表信息，使用Promise方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/5jSpDd6zTlCqmZRxtCv-6g/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[startDiscovering()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#startdiscovering)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | options          | [ContinuationExtraParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationextraparams)          | 否          | 过滤可选择设备列表的额外参数，该参数可缺省。        
             
     
     
返回值：
     
      
               
          | 类型          | 说明        
                      
          | Promise<void>          | Promise形式返回接口调用结果。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Incorrect parameter types; 2. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let token: number = -1;
try {
  continuationManager.startContinuationDeviceManager(
    token,
    {
      deviceType: ["00E"]
    }).then(() => {
      console.info('startContinuationDeviceManager finished. ');
    }).catch((err: BusinessError) => {
      console.error('startContinuationDeviceManager failed, cause: ' + JSON.stringify(err));
    });
} catch (err) {
  console.error('startContinuationDeviceManager failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.updateConnectStatus(deprecated)
     
updateConnectStatus(token: number, deviceId: string, status: DeviceConnectState, callback: AsyncCallback<void>): void
     
通知设备选择模块，更新当前的连接状态，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/yR9vPs6xTQqzrOHwHmCC7A/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[getAvailableDeviceListSync()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#getavailabledevicelistsync)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | deviceId          | string          | 是          | 设备ID。        
        
          | status          | [DeviceConnectState](#deviceconnectstatedeprecated)          | 是          | 设备连接状态。        
        
          | callback          | AsyncCallback<void>          | 是          | 回调函数。当通知设备成功，err为undefined，否则返回错误对象。        
             
     
    
    
     []()[]()     
#### continuationManager.updateConnectStatus(deprecated)
     
updateConnectStatus(token: number, deviceId: string, status: DeviceConnectState): Promise<void>
     
通知设备选择模块，更新当前的连接状态，使用Promise方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/TRAgIq1BSLusRAIRDLs0Yg/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[getAvailableDeviceListSync()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#getavailabledevicelistsync)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | deviceId          | string          | 是          | 设备ID。        
        
          | status          | [DeviceConnectState](#deviceconnectstatedeprecated)          | 是          | 设备连接状态。        
             
     
     
返回值：
     
      
               
          | 类型          | 说明        
                      
          | Promise<void>          | Promise形式返回接口调用结果。        
             
     
    
    
     []()[]()     
#### continuationManager.updateContinuationState(deprecated)
     
updateContinuationState(token: number, deviceId: string, status: DeviceConnectState, callback: AsyncCallback<void>): void
     
通知设备选择模块，更新当前的连接状态，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/5gdfNZwxS1CFB9SC4yqgcw/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[getAvailableDeviceListSync()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#getavailabledevicelistsync)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | deviceId          | string          | 是          | 设备ID。        
        
          | status          | [DeviceConnectState](#deviceconnectstatedeprecated)          | 是          | 设备连接状态。        
        
          | callback          | AsyncCallback<void>          | 是          | 回调函数。当通知设备成功，err为undefined，否则返回错误对象。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
             
     
    
    
     []()[]()     
#### continuationManager.updateContinuationState(deprecated)
     
updateContinuationState(token: number, deviceId: string, status: DeviceConnectState): Promise<void>
     
通知设备选择模块，更新当前的连接状态，使用Promise方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/suCyeLjRSFGq9YV1j-RxBw/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[getAvailableDeviceListSync()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#getavailabledevicelistsync)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | deviceId          | string          | 是          | 设备ID。        
        
          | status          | [DeviceConnectState](#deviceconnectstatedeprecated)          | 是          | 设备连接状态。        
             
     
     
返回值：
     
      
               
          | 类型          | 说明        
                      
          | Promise<void>          | Promise形式返回接口调用结果。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
             
     
    
    
     []()[]()     
#### continuationManager.unregister(deprecated)
     
unregister(token: number, callback: AsyncCallback<void>): void
     
解注册流转管理服务，传入注册时获取的token进行解注册，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/awHiilJ8RjqMmXSSpYTWNw/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[off('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#offdevicestatechange)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | callback          | AsyncCallback<void>          | 是          | 回调函数。当解注册成功，err为undefined，否则返回错误对象。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = 1;
continuationManager.unregister(token, (err) => {
  if (err.code != 0) {
    console.error('unregister failed, cause: ' + JSON.stringify(err));
    return;
  }
  console.info('unregister finished. ');
});
```
    
    
     []()[]()     
#### continuationManager.unregister(deprecated)
     
unregister(token: number): Promise<void>
     
解注册流转管理服务，传入注册时获取的token进行解注册，使用Promise方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/64tkga2hTiibXu_LP-RzBA/note_3.0-zh-cn.png)       
       
从API version 9开始废弃，建议使用[off('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#offdevicestatechange)替代。
      
     
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
             
     
     
返回值：
     
      
               
          | 类型          | 说明        
                      
          | Promise<void>          | Promise形式返回接口调用结果。        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let token: number = 1;
continuationManager.unregister(token)
  .then(() => {
    console.info('unregister finished. ');
  }).catch((err: BusinessError) => {
    console.error('unregister failed, cause: ' + JSON.stringify(err));
});
```
    
    
     []()[]()     
#### continuationManager.unregisterContinuation(deprecated)
     
unregisterContinuation(token: number, callback: AsyncCallback<void>): void
     
解注册流转管理服务，传入注册时获取的token进行解注册，使用AsyncCallback方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/LBQq7MbgT065OevL2-3Hkg/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[off('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#offdevicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
        
          | callback          | AsyncCallback<void>          | 是          | 回调函数。当解注册成功，err为undefined，否则返回错误对象。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';

let token: number = 1;
try {
  continuationManager.unregisterContinuation(token, (err) => {
    if (err.code != 0) {
      console.error('unregisterContinuation failed, cause: ' + JSON.stringify(err));
      return;
    }
    console.info('unregisterContinuation finished. ');
  });
} catch (err) {
  console.error('unregisterContinuation failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### continuationManager.unregisterContinuation(deprecated)
     
unregisterContinuation(token: number): Promise<void>
     
解注册流转管理服务，传入注册时获取的token进行解注册，使用Promise方式作为异步方法。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/q9mFOYKsSm--7fhBGhpKHA/note_3.0-zh-cn.png)       
       
从API version 9开始支持，从API version 22开始废弃，建议使用[off('deviceStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#offdevicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
需要权限：ohos.permission.DISTRIBUTED_DATASYNC
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
参数：
     
      
               
          | 参数名          | 类型          | 必填          | 说明        
                      
          | token          | number          | 是          | 注册后的token。        
             
     
     
返回值：
     
      
               
          | 类型          | 说明        
                      
          | Promise<void>          | Promise形式返回接口调用结果。        
             
     
     
错误码：
     
以下错误码的详细介绍请参见[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)和[DistributedSchedule错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-distributedschedule)。
     
      
               
          | 错误码ID          | 错误信息        
                      
          | 201          | Permission verification failed. The application does not have the permission required to call the API.        
        
          | 401          | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.        
        
          | 16600001          | The system ability works abnormally.        
        
          | 16600002          | The specified token or callback is not registered.        
             
     
     
示例：
     
```ts
import { continuationManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let token: number = -1;
try {
  continuationManager.unregisterContinuation(token).then(() => {
      console.info('unregisterContinuation finished. ');
    }).catch((err: BusinessError) => {
      console.error('unregisterContinuation failed, cause: ' + JSON.stringify(err));
  });
} catch (err) {
  console.error('unregisterContinuation failed, cause: ' + JSON.stringify(err));
}
```
    
    
     []()[]()     
#### DeviceConnectState(deprecated)
     
设备连接状态。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/1OVU0srmRlCSfZBDGdbX0g/note_3.0-zh-cn.png)       
       
从API version 22开始废弃，建议使用[DeviceStateChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#devicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
      
               
          | 名称          | 值          | 说明        
                      
          | IDLE          | 0          | 设备连接初始状态。        
        
          | CONNECTING          | 1          | 设备连接中状态。        
        
          | CONNECTED          | 2          | 设备已连接状态。        
        
          | DISCONNECTING          | 3          | 设备断开连接状态。        
             
     
    
    
     []()[]()     
#### ContinuationMode(deprecated)
     
设备选择模块连接模式。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/wcPjoVeHSU2R8TQEKQO6kw/note_3.0-zh-cn.png)       
       
从API version 22开始废弃，建议使用[DeviceStateChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#devicestatechange)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
      
               
          | 名称          | 值          | 说明        
                      
          | COLLABORATION_SINGLE          | 0          | 设备选择模块单选模式。        
        
          | COLLABORATION_MULTIPLE          | 1          | 设备选择模块多选模式。        
             
     
    
    
     []()[]()     
#### ContinuationResult(deprecated)
     
type ContinuationResult = _ContinuationResult
     
流转管理入口返回的设备信息。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/bl3wwcXQS-KImVbcNF1yDQ/note_3.0-zh-cn.png)       
       
从API version 10开始支持，从API version 22开始废弃，建议使用[DeviceBasicInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#devicebasicinfo)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
      
               
          | 类型          | 说明        
                      
          | [_ContinuationResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationresult)          | 表示流转管理入口返回的设备信息。        
             
     
    
    
     []()[]()     
#### ContinuationExtraParams(deprecated)
     
type ContinuationExtraParams = _ContinuationExtraParams
     
流转管理入口中设备选择模块所需的过滤参数。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/c8ZWvsTtQt-e0IhLx2_Cfw/note_3.0-zh-cn.png)       
       
从API version 10开始支持，从API version 22开始废弃，建议使用[DeviceBasicInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#devicebasicinfo)替代。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：SystemCapability.Ability.DistributedAbilityManager
     
      
               
          | 类型          | 说明        
                      
          | [_ContinuationExtraParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationextraparams)          | 表示流转管理入口中设备选择模块所需的过滤参数。
