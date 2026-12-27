[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/gameservice-gameperformance-set-touch-area)

[]()[]()   
# 设置游戏触控区域（ArkTS）
   
    
从API版本26.0.1开始，游戏场景感知服务支持触控区域优化设置触控区域能力。通过传入游戏触控区域信息，优化游戏跟手性，提升游戏触控响应速度。
    
     []()[]()     
#### 业务流程
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/gnokSJcUQqy3x9nVkFLe9w/zh-cn_image_0000002843778765.png)
     
      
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
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/0C-1LqZkR_qqmrSwEqo8sQ/note_3.0-zh-cn.png)       
       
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
     
```TypeScript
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
    // 更新游戏触控信息成功
    hilog.info(0x0001, 'demo', `Update game touch info succeeded.`);
  });
} catch (error) {
  // 更新游戏触控信息失败
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Update game touch info failed. errCode is ${err.code}, errMessage is ${err.message}`);
}
```
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/yKgspFBjQFWy4VjApFi7Fw/note_3.0-zh-cn.png)       
       
如果发生折叠屏幕切换/屏幕旋转等事件，需要重新设置热区。
      
     
    
    
     []()[]()     
#### 使用HiSmartPerf验证收益
     
您可以使用[HiSmartPerf](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/smartperf-tool-0000001873208929)工具查看游戏设置触控区域前后的性能变化，验证设置触控区域的收益。
     
      
-        
安装HiSmartPerf工具并完成准备工作，详情请参见[准备工作](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/smartperf-tool-preparation-0000001530990002)。
      
      
-        
点击“游戏性能分析 > CPU Trace”，进入CPU Trace页面设置trace采集配置。设置完成后点击“开始采集”，分别采集设置触控区域前后，在游戏内点击相同区域时的trace信息。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/vDwBWPvrQjC9wp-W7EA5uA/zh-cn_image_0000002815738974.png)
      
      
-        
采集结束后，点击“查看Trace”查看采集的trace文件。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/DG6ZTTDoRni7zEVpYZmvnA/zh-cn_image_0000002815579004.png)
      
      
-        
在trace文件内搜索“thp”，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/8lnN7c6zTgeJC1veoPyzwA/zh-cn_image_0000002843858747.png)打开对应的进程，并点击thp旁的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/L6aru8_pSIulKLoKPVMZXQ/zh-cn_image_0000002843778767.png)进行标记。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/MPH9RCdXR3-aRGdJi0Ofcw/zh-cn_image_0000002815738976.png)
      
      
-        
在trace文件内搜索“aptouch_daemon”，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/V4Ixy8FURGCTzqJyvvQ3PA/zh-cn_image_0000002843858747.png)打开对应的进程，并点击aptouch_daemon旁的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/mXnwQzYOTbKNqRNAbTUoCw/zh-cn_image_0000002843778767.png)进行标记。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/uamy2u0MTIWWA9q6tpazfQ/zh-cn_image_0000002815579006.png)
      
      
-        
在trace文件内搜索“mmi_service”，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/WEkcqGhEQRiMbYuobhiMbg/zh-cn_image_0000002843858747.png)打开对应的进程，并点击mmi_service旁的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/rWey2L_ARyS2J1ZdSM850Q/zh-cn_image_0000002843778767.png)进行标记。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/Fh_7VAWoTbOEJtCRMm1h-Q/zh-cn_image_0000002843858749.png)
      
      
-        
展开测试游戏的包名，并点击游戏包名和touchEventDispatch旁的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/HYb8mcbcT_W63YCrifSs1g/zh-cn_image_0000002843778767.png)进行标记。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/sBn2_u8iQW6AcglRzFNbgQ/zh-cn_image_0000002843778769.png)
      
      
-        
通过对比设置触控区域前后从出现thp信号到mmi响应的时间，即可验证设置触控区域的效果。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/JSoI1aBaSV-bRGUzl1RTDg/zh-cn_image_0000002815738978.png)
