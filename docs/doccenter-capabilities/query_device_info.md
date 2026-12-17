[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/query_device_info)

[]()[]()   
# 穿戴设备信息查询
   
    
```typescript
// 在使用Wear Engine服务前，请导入WearEngine与相关模块
import { wearEngine } from '@kit.WearEngine';
import { BusinessError } from '@kit.BasicServicesKit';
```
    
     []()[]()     
#### 查询穿戴设备是否支持某种WearEngine能力集
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/mswdNGE8TXGJ-b4Irb-ldg/note_3.0-zh-cn.png)       
       
该接口的调用需要在开发者联盟申请设备基础信息权限（请参考[申请接入Wear Engine服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wearengine_apply)）。
      
     
     
通过[Device](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#device)对象中的方法[isWearEngineCapabilitySupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#iswearenginecapabilitysupported)查询穿戴设备是否支持某种WearEngine能力集。
     
      
-        
应用调用[wearEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api)中的[getDeviceClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#wearenginegetdeviceclient)方法，获取[DeviceClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#deviceclient)对象。
       
```TypeScript
let deviceClient: wearEngine.DeviceClient = wearEngine.getDeviceClient(this.getUIContext().getHostContext());
```
      
      
-        
调用[getConnectedDevices](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#getconnecteddevices)方法，获取已连接的设备列表。
       
```TypeScript
let deviceList: wearEngine.Device[] = [];
deviceClient.getConnectedDevices().then(devices => {
  // 存储已连接的设备列表
  deviceList = devices;
  // ...
  console.info(`Succeeded in getting deviceList, devices number is ${deviceList.length}`);
}).catch((error: BusinessError) => {
  // 处理调用失败时捕获到的异常
  // ...
  console.error(`Failed to get deviceList. Code is ${error.code}, message is ${error.message}`);
});
```
      
      
-        
从设备列表中选取需要操作的设备。
      
      
-        
调用[Device](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#device)对象中的[isWearEngineCapabilitySupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#iswearenginecapabilitysupported)接口可查询该设备是否支持传入的WearEngine能力（true：支持；false：不支持），以P2P能力为例。
       
```TypeScript
// ...
if (deviceList.length > 0) {
  // 步骤3 从得到的设备列表中选取目标设备，并定义为device(假设数组中存在已连接设备且第一位即为目标设备)
  let targetDevice: wearEngine.Device = deviceList[0];
  // ...

  // 步骤4 调用设备的方法查询是否支持某种WearEngine能力（以P2P为例）
  let targetDeviceCapability: wearEngine.WearEngineCapability =
    wearEngine.WearEngineCapability.P2P_COMMUNICATION;
  // ...

  targetDevice.isWearEngineCapabilitySupported(targetDeviceCapability).then((isSupportP2P) => {
    // ...
    console.info(`Succeeded in checking p2p capability, result is ${isSupportP2P}`);
  }).catch((error: BusinessError) => {
    // ...
    console.error(`Failed to check p2p capability. Code is ${error.code}, message is ${error.message}`);
  });
}
```
      
     
    
    
     []()[]()     
#### 查询穿戴设备是否支持某种Device能力集
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/w30Thl0LS_qFZu8f6Bu-DA/note_3.0-zh-cn.png)       
       
该接口的调用需要在开发者联盟申请设备基础信息权限（请参考[申请接入Wear Engine服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wearengine_apply)）。
      
     
     
通过[Device](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#device)对象中的方法[isDeviceCapabilitySupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#isdevicecapabilitysupported)查询穿戴设备是否支持某种Device能力集。
     
      
-        
应用调用[wearEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api)中的[getDeviceClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#wearenginegetdeviceclient)方法，获取[DeviceClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#deviceclient)对象。
       
```TypeScript
let deviceClient: wearEngine.DeviceClient = wearEngine.getDeviceClient(this.getUIContext().getHostContext());
```
      
      
-        
调用[getConnectedDevices](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#getconnecteddevices)方法，获取已连接的设备列表。
       
```TypeScript
let deviceList: wearEngine.Device[] = [];
deviceClient.getConnectedDevices().then(devices => {
  // 存储已连接的设备列表
  deviceList = devices;
  // ...
  console.info(`Succeeded in getting deviceList, devices number is ${deviceList.length}`);
}).catch((error: BusinessError) => {
  // 处理调用失败时捕获到的异常
  // ...
  console.error(`Failed to get deviceList. Code is ${error.code}, message is ${error.message}`);
});
```
      
      
-        
从设备列表中选取需要操作的设备。
      
      
-        
调用[Device](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#device)对象中的[isDeviceCapabilitySupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#isdevicecapabilitysupported)接口可查询该设备是否支持传入的Device能力（true：支持；false：不支持）。
       
```TypeScript
// ...
if (deviceList.length > 0) {
  // 步骤3 从得到的设备列表中选取目标设备，并定义为device(假设数组中存在已连接设备且第一位即为目标设备)
  let targetDevice: wearEngine.Device = deviceList[0];
  // ...

  // 步骤4 调用设备的方法查询是否支持某种Device能力（以是否支持应用安装为例）
  let targetDeviceCapability: wearEngine.DeviceCapability = wearEngine.DeviceCapability.APP_INSTALLATION;
  // ...

  targetDevice.isDeviceCapabilitySupported(targetDeviceCapability).then((isSupportInstall) => {
    // ...
    console.info(`Succeeded in checking install app capability, result is ${isSupportInstall}`);
  }).catch((error: BusinessError) => {
    // ...
    console.error(`Failed to check install app capability. Code is ${error.code}, message is ${error.message}`);
  });
}
```
      
     
    
    
     []()[]()     
#### 查询设备SN
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/THb5rIX7QO--84T9B5V-Zw/note_3.0-zh-cn.png)       
       
该接口的调用需要在开发者联盟申请设备标识符权限（受限开放）并获得用户授权（请参考[申请接入Wear Engine服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wearengine_apply)）。
      
     
     
通过[Device](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#device)对象中的方法[getSerialNumber](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#getserialnumber)查询穿戴设备的SN。
     
      
-        
应用调用[wearEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api)中的[getDeviceClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#wearenginegetdeviceclient)方法，获取[DeviceClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#deviceclient)对象。
       
```TypeScript
let deviceClient: wearEngine.DeviceClient = wearEngine.getDeviceClient(this.getUIContext().getHostContext());
```
      
      
-        
调用[getConnectedDevices](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#getconnecteddevices)方法，获取已连接的设备列表。
       
```TypeScript
let deviceList: wearEngine.Device[] = [];
deviceClient.getConnectedDevices().then(devices => {
  // 存储已连接的设备列表
  deviceList = devices;
  // ...
  console.info(`Succeeded in getting deviceList, devices number is ${deviceList.length}`);
}).catch((error: BusinessError) => {
  // 处理调用失败时捕获到的异常
  // ...
  console.error(`Failed to get deviceList. Code is ${error.code}, message is ${error.message}`);
});
```
      
      
-        
从设备列表中选取需要操作的设备。
      
      
-        
调用[Device](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#device)对象中的方法[getSerialNumber](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#getserialnumber)查询穿戴设备的SN。
       
```TypeScript
// ...
if (deviceList.length > 0) {
  // 步骤3 从得到的设备列表中选取目标设备，并定义为device(假设数组中存在已连接设备且第一位即为目标设备)
  let targetDevice: wearEngine.Device = deviceList[0];
  // ...

  // 步骤4 调用设备的方法查询SN
  targetDevice.getSerialNumber().then((sn) => {
    // ...
    console.info(`Succeeded in getting device SN, result is ${sn}`);
  }).catch((error: BusinessError) => {
    // ...
    console.error(`Failed to get device SN. Code is ${error.code}, message is ${error.message}`);
  });
}
```
