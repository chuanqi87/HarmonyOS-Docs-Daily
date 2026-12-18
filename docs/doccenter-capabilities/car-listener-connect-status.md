[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/car-listener-connect-status)

[]()[]()   
# 监听HiCar的连接状态
   
    
     []()[]()     
#### 场景介绍
     
生态应用可以通过监听智慧出行连接状态接口获取连接信息，适配HiCar业务（如：应用流转）。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/v_MrboZGQySROHwgwFk8hQ/zh-cn_image_0000002810524346.png)
    
    
     []()[]()     
#### 接口说明
     
监听HiCar的连接状态使用接口如下：
     
      
               
          | 接口名          | 描述        
                      
          | [on('smartMobilityStatus')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/car-smartmobilitycommon#onsmartmobilitystatus)          | 注册智慧出行连接状态的监听。        
        
          | [off('smartMobilityStatus')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/car-smartmobilitycommon#offsmartmobilitystatus)          | 取消注册智慧出行连接状态的监听。        
             
     
    
    
     []()[]()     
#### 开发流程
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/vfF0fDd2TMGOUTcz5IDTXA/zh-cn_image_0000002838484279.png)
    
    
     []()[]()     
#### 开发步骤
     
      
-        
导入相关模块。
       
```TypeScript
import { smartMobilityCommon } from '@kit.CarKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
```
      
      
-        
监听HiCar连接状态。
       
应用在适配HiCar时，需要注册智慧出行连接状态的监听，用于对应的业务逻辑处理。
       
```TypeScript
try {
  // 获取SmartMobilityAwareness实例
  let awareness: smartMobilityCommon.SmartMobilityAwareness = smartMobilityCommon.getSmartMobilityAwareness();

  // 业务类型
  let types: smartMobilityCommon.SmartMobilityType[] = [smartMobilityCommon.SmartMobilityType.HICAR];

  // 智慧出行连接状态回调函数
  const callBack = (info: smartMobilityCommon.SmartMobilityInfo) => {
    hilog.info(0x0000, 'testTag', 'Received smart mobility info: ', JSON.stringify(info));
    // ...
    if (info.status === smartMobilityCommon.SmartMobilityStatus.RUNNING) {
      // 连接成功通知
    } else if (info.status === smartMobilityCommon.SmartMobilityStatus.IDLE) {
      // 断开连接通知
    }
  };
  // 注册智慧出行连接状态的监听
  awareness.on('smartMobilityStatus', types, callBack);
  // ...
} catch (e) {
  // 捕获接口调用异常时的错误码并做相应处理
  hilog.error(0x0000, 'testTag', `on smart mobility status listener error, error code: ${e?.code}`);
}
```
      
      
-        
取消监听。
       
在应用退出时，需要取消之前注册的监听，减少系统不必要的资源消耗。
       
```TypeScript
try {
  // 获取SmartMobilityAwareness实例
  let awareness: smartMobilityCommon.SmartMobilityAwareness = smartMobilityCommon.getSmartMobilityAwareness();
  // 业务类型
  let types: smartMobilityCommon.SmartMobilityType[] = [smartMobilityCommon.SmartMobilityType.HICAR];
  // 取消注册智慧出行连接状态的监听
  awareness.off('smartMobilityStatus', types);
  // ...
} catch (e) {
  // 捕获接口调用异常时的错误码并做相应处理
  hilog.error(0x0000, 'testTag', `off smart mobility status listener error, error code: ${e?.code}`);
}
```
