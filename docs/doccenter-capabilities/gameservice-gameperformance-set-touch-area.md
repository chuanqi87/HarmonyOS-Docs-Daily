[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/gameservice-gameperformance-set-touch-area)

[]()[]()   
# 设置游戏触控区域（ArkTS）
   
    
从API版本26.0.1开始，游戏场景感知服务支持触控区域优化设置触控区域能力。通过传入游戏触控区域信息，优化游戏跟手性，提升游戏触控响应速度。
    
     []()[]()     
#### 业务流程
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/zmEHLqwiTGinLOXL4cxLdg/zh-cn_image_0000002793037980.png)
     
      
-        
游戏启动后调用[gamePerformance.init()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit)接口对游戏场景感知进行初始化。
      
      
-        
初始化成功后，游戏调用[gamePerformance.updateGameInfo()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo)接口向游戏场景感知上报游戏触控信息。
      
      
-        
游戏场景感知服务根据接收到的游戏上报的触控信息设置触控区域。
      
     
    
    
     []()[]()     
#### 接口说明
     
具体API说明详见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance)。
     
      
               
          | 接口名          | 描述        
                      
          | [init](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit)(gamePackageInfo: GamePackageInfo): Promise<void>          | 游戏初始化接口，对游戏场景感知进行初始化，通过Promise对象获取返回值。        
        
          | [updateGameInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo)<T extends BaseGameInfo>(gameInfo: T): Promise<void>          | 更新游戏信息接口，主要用于上报游戏信息（包信息、配置信息、场景信息、网络信息和游戏触控信息等），通过Promise对象获取返回值。        
             
     
    
    
     []()[]()     
#### 接入步骤
    
    
     []()[]()     
#### [h2]导入模块
     
导入Game Service Kit及公共模块。
     
```typescript
import { gamePerformance } from '@kit.GameServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
```
    
    
     []()[]()     
#### [h2]初始化
     
导入相关模块后，需先调用[init()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit)接口对游戏场景感知进行初始化。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/1YURPcthQo6UNYz_VD1T1Q/note_3.0-zh-cn.png)       
       
init接口是调用其他接口的前提，如果未初始化或初始化失败，将无法调用其他接口。
      
     
     
```TypeScript
let gamePackageInfo: gamePerformance.GamePackageInfo = {
  messageType: 0,
  bundleName: 'com.example.demo', // 仅示例，请替换为实际的游戏包名
  appVersion: '1.0'
};
try {
  gamePerformance.init(gamePackageInfo).then(() => {
    // 初始化成功
    hilog.info(0x0001, 'demo', `Succeeded in initializing.`);
  });
} catch (error) {
  // 初始化失败
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to initialize. Code: ${err.code}, message: ${err.message}`);
}
```
    
    
     []()[]()     
#### [h2]上报游戏触控信息
     
初始化成功后，可以通过调用[updateGameInfo()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo)接口上报游戏触控信息，提升游戏触控响应速度。
     
```typescript
let gameTouchArea: gamePerformance.GameTouchArea = {
  areaShape: gamePerformance.GameTouchAreaShape.RECTANGLE,
  coordinateType: gamePerformance.GameTouchAreaCoordinateType.NORMALIZED,
  xMin: 0.0,
  xMax: 1.0,
  yMin: 0.8,
  yMax: 1
};
let gameTouchInfo: gamePerformance.GameTouchInfo = {
  touchAreas: [gameTouchArea],
  messageType: 5
};
try {
  gamePerformance.updateGameInfo(gameTouchInfo).then(() => {
    console.info(`Update game touch info succeeded.`);
    this.logText = 'Update game touch info succeeded.'
  });
} catch (err) {
  let error = err as BusinessError;
  console.error(`Update game touch info failed. errCode is ${error.code}, errMessage is ${error.message}`);
  this.logText = `Update game touch info failed. errCode is ${error.code}, errMessage is ${error.message}`;
}
```
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/LK9gQ_2-SHutL9QVn6QMiA/note_3.0-zh-cn.png)       
       
如果发生折叠屏幕切换/屏幕旋转等事件，需要重新设置热区。
      
     
    
    
     []()[]()     
#### 使用HiSmartPerf验证收益
     
您可以使用[HiSmartPerf](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/smartperf-tool-0000001873208929)工具查看游戏设置触控区域前后的性能变化，验证设置触控区域的收益。
     
      
-        
安装HiSmartPerf工具并完成准备工作，详情请参见[准备工作](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/smartperf-tool-preparation-0000001530990002)。
      
      
-        
点击“游戏性能分析 > CPU Trace”，进入CPU Trace页面设置trace采集配置。设置完成后点击“开始采集”，分别采集设置触控区域前后，在游戏内点击相同区域时的trace信息。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/LCUP-nx6SVWGWRlsRQHMTw/zh-cn_image_0000002792878010.png)
      
      
-        
采集结束后，点击“查看Trace”查看采集的trace文件。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/ZLw3ARkKReKXj9KcZ7EjlA/zh-cn_image_0000002821837917.png)
      
      
-        
在trace文件内搜索“thp”，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/Lh3VCDebQruRvgXlsRWGaw/zh-cn_image_0000002821757919.png)打开对应的进程，并点击thp旁的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/7lUxrYDyRmi9BtRjgQvktw/zh-cn_image_0000002793037982.png)进行标记。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/6pfZ4RGgRBmJl2QSeIe43w/zh-cn_image_0000002792878012.png)
      
      
-        
在trace文件内搜索“aptouch_daemon”，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/emt2SZ26R_O8dOg-ELUqpg/zh-cn_image_0000002821757919.png)打开对应的进程，并点击aptouch_daemon旁的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/qlcZMXGQQRevVuRuL13ysQ/zh-cn_image_0000002793037982.png)进行标记。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/n2V3A92ISN6VZ2CNFpwNuA/zh-cn_image_0000002821837919.png)
      
      
-        
在trace文件内搜索“mmi_service”，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/pAmPFdZdRXKLxICLsLDPfw/zh-cn_image_0000002821757919.png)打开对应的进程，并点击mmi_service旁的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/mTNAd78GSKigl5pwoxvIIg/zh-cn_image_0000002793037982.png)进行标记。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/ruEY6EXVRjOA0quQm719oQ/zh-cn_image_0000002821757921.png)
      
      
-        
展开测试游戏的包名，并点击游戏包名和touchEventDispatch旁的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/EoY1Bl-JT4S0PLWJyM5WdA/zh-cn_image_0000002793037982.png)进行标记。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/TlQbjudIRgyOJPvs1CbhmQ/zh-cn_image_0000002793037984.png)
      
      
-        
通过对比设置触控区域前后从出现thp信号到mmi响应的时间，即可验证设置触控区域的效果。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/gQGYMwq7RbevbwaxfYUKdQ/zh-cn_image_0000002792878014.png)
