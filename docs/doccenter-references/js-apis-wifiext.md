[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifiext)

[]()[]()  
# @ohos.wifiext (WLAN扩展接口)
 

该模块主要提供Wi-Fi扩展接口，供非通用类型产品使用。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/Gc2F4qPvTYiAfjIkBCpFCw/note_3.0-zh-cn.png) 
 
本模块首批接口从API version 8开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
 
该文档中的接口只供非通用类型产品使用，如路由器等，对于常规类型产品，不应该使用这些接口。
 
从API version 9开始，该接口不再维护，推荐使用[@ohos.wifiManagerExt (WLAN扩展接口)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanagerext)等相关接口。
  

  
[]()[]()
#### 导入模块

```js
import wifiext from '@ohos.wifiext';
```
 
  
[]()[]()
#### wifiext.enableHotspot(deprecated)

enableHotspot(): boolean;
 
启用Wi-Fi热点。
 
调用此接口前，您可以调用[wifiManager.isWlanSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported)查询设备是否支持Wi-Fi。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/PvlyFbRSRF-nEC5TZQ_q0g/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃。建议使用[wifiManagerExt.enableHotspot](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextenablehotspotdeprecated)替代。
  

 
需要权限： ohos.permission.MANAGE_WIFI_HOTSPOT_EXT
 
系统能力： SystemCapability.Communication.WiFi.AP.Extension
 
返回值：
  


 | 类型  | 说明 
  
 | boolean  | 操作结果， true: 成功， false: 失败。 
  
 
 
  
[]()[]()
#### wifiext.disableHotspot(deprecated)

disableHotspot(): boolean;
 
禁用Wi-Fi热点。
 
调用此接口前，您可以调用[wifiManager.isWlanSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported)查询设备是否支持Wi-Fi。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/etOXXgGtT-6rK5xZfwpiUQ/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃。建议使用[wifiManagerExt.disableHotspot](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextdisablehotspotdeprecated)替代。
  

 
需要权限： ohos.permission.MANAGE_WIFI_HOTSPOT_EXT
 
系统能力： SystemCapability.Communication.WiFi.AP.Extension
 
返回值：
  


 | 类型  | 说明 
  
 | boolean  | 操作结果， true: 成功， false: 失败。 
  
 
 
  
[]()[]()
#### wifiext.getSupportedPowerModel(deprecated)

getSupportedPowerModel(): Promise<Array<PowerModel>>
 
获取支持的功率模式。使用Promise异步回调。
 
调用此接口前，您可以调用[wifiManager.isWlanSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported)查询设备是否支持Wi-Fi。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/Y771JfR3SS2ji7hegWdmfA/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃。建议使用[wifiManagerExt.getSupportedPowerMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextgetsupportedpowermode)替代。
  

 
需要权限： ohos.permission.GET_WIFI_INFO
 
系统能力： SystemCapability.Communication.WiFi.AP.Extension
 
返回值：
  


 | 类型  | 说明 
  
 | Promise<Array<[PowerModel](#powermodel)>>  | Promise对象。表示功率模式。 
  
 
 
  
[]()[]()
#### PowerModel

表示功率模式的枚举。
 
系统能力： SystemCapability.Communication.WiFi.AP.Extension
  


 | 名称  | 值  | 说明 
  
 | SLEEPING  | 0  | 睡眠模式。 
 
 | GENERAL  | 1  | 常规模式。 
 
 | THROUGH_WALL  | 2  | 穿墙模式。 
  
 
 
  
[]()[]()
#### wifiext.getSupportedPowerModel(deprecated)

getSupportedPowerModel(callback: AsyncCallback<Array<PowerModel>>): void
 
获取支持的功率模式。使用callback异步回调。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/KRoxnf6WQUaLYYzRUqywfA/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃。建议使用[wifiManagerExt.getSupportedPowerMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextgetsupportedpowermode)替代。
  

 
需要权限： ohos.permission.GET_WIFI_INFO
 
系统能力： SystemCapability.Communication.WiFi.AP.Extension
 
参数：
  


 | 参数名  | 类型  | 必填  | 说明 
  
 | callback  | AsyncCallback<Array<[PowerModel](#powermodel)>>  | 是  | 回调函数。当操作成功时，err为0，data表示支持的功率模式。如果err为非0，表示处理出现错误。 
  
 
 
  
[]()[]()
#### wifiext.getPowerModel(deprecated)

getPowerModel(): Promise<PowerModel>
 
获取功率模式，使用Promise异步回调。
 
调用此接口前，您可以调用[wifiManager.isWlanSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported)查询设备是否支持Wi-Fi。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/757RFsDOQqaCEyWfBYsh0w/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃。建议使用[wifiManagerExt.getPowerMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextgetpowermode)替代。
  

 
需要权限： ohos.permission.GET_WIFI_INFO
 
系统能力： SystemCapability.Communication.WiFi.AP.Extension
 
返回值：
  


 | 类型  | 说明 
  
 | Promise<[PowerModel](#powermodel)>  | Promise对象。表示功率模式。 
  
 
 
  
[]()[]()
#### wifiext.getPowerModel(deprecated)

getPowerModel(callback: AsyncCallback<PowerModel>): void
 
获取功率模式。使用callback异步回调。
 
调用此接口前，您可以调用[wifiManager.isWlanSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported)查询设备是否支持Wi-Fi。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/n_0HluU6RcesRGPE3tsIqw/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃。建议使用[wifiManagerExt.getPowerMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextgetpowermode-1)替代。
  

 
需要权限： ohos.permission.GET_WIFI_INFO
 
系统能力： SystemCapability.Communication.WiFi.AP.Extension
 
参数：
  


 | 参数名  | 类型  | 必填  | 说明 
  
 | callback  | AsyncCallback<[PowerModel](#powermodel)>  | 是  | 回调函数。当操作成功时，err为0，data表示功率模式。如果err为非0，表示处理出现错误。 
  
 
 
  
[]()[]()
#### wifiext.setPowerModel(deprecated)

setPowerModel(model: PowerModel) : boolean;
 
设置功率模式。
 
调用此接口前，您可以调用[wifiManager.isWlanSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported)查询设备是否支持Wi-Fi。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/baQq5PuWQbSRqQO6WpvGMg/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃。建议使用[wifiManagerExt.setPowerMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wifimanagerext#wifimanagerextsetpowermodedeprecated)替代。
  

 
需要权限： ohos.permission.MANAGE_WIFI_HOTSPOT_EXT
 
系统能力： SystemCapability.Communication.WiFi.AP.Extension
 
参数：
  


 | 参数名  | 类型  | 必填  | 说明 
  
 | model  | [PowerModel](#powermodel)  | 是  | 功率模式。 
  
 
 
返回值：
  


 | 类型  | 说明 
  
 | boolean  | 操作结果， true: 成功， false: 失败。
