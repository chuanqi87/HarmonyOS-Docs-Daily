[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-worker-0000002318054656)

[]()[]()   
# 多线程Worker
   
    
     []()[]()     
#### 场景介绍
     
游戏默认每16ms刷新一次屏幕，若主线程在16ms内出现耗时任务，将不能及时刷新游戏画面，导致游戏画面不流畅、用户体验不佳，因此建议开发者把耗时任务放置在Worker子线程中运行，这种异步处理方式将大大提高游戏程序的运行流畅度。
    
    
     []()[]()     
#### 工作原理
     
Worker子线程与主线程在执行任务方式、通信方式均采用异步方式：
     
      
- 执行任务方式：Worker子线程独立于主线程，支持处理主线程中较耗时的任务，但不会阻塞主线程执行任务。
      
- 通信方式：主线程通知子线程执行耗时任务，Worker子线程任务执行结束后，再把任务完成结果反馈给主线程。
     
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/bSvz0-MqRVe0hZxKJm7eoQ/zh-cn_image_0000002366164092.png)
    
    
     []()[]()     
#### 可行性评估
     
快游戏的Worker子线程、主线程与Web Worker存在差异，在能力的体现上对比如下：
     
      
               
          |           
能力
                   |           
快游戏Worker子线程
                   |           
快游戏主线程
                   |           
Web Worker
                 
                      
          |           
渲染能力
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/zDGJqxbHTIiT6gkT0nUSlg/zh-cn_image_0000002399803933.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/LMYlVsLRSGqmyFFyZYheZg/zh-cn_image_0000002366004216.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/8s4dcPzeTgywX37FUdWPCA/zh-cn_image_0000002399684021.png)
                 
        
          |           
JS(qg) API
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/oyOz6ENYSQ-3qkcUGp8gKQ/zh-cn_image_0000002366164100.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/GXX2SIanRjqMS-Yp0L9AsA/zh-cn_image_0000002399803937.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/vD-xK8E9QsO7Z4IVsOweUA/zh-cn_image_0000002366004220.png)
                 
        
          |           
网络I/O
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/Yb-hzil5T2mP7ALf_WJqQQ/zh-cn_image_0000002399684029.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/U986ptlnSqi-ly3r167ChQ/zh-cn_image_0000002366164104.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/kZL58cNDTkGbe5Dta7Cjkg/zh-cn_image_0000002399803941.png)
                 
        
          |           
JS 运行时
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/V_Klwct6RgKHNwElvCG5vg/zh-cn_image_0000002366004228.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/QZAVIu-dTYOcgVR73rNzsA/zh-cn_image_0000002399684033.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/oxjROv0WSIiw6fxzQf_PyA/zh-cn_image_0000002366164108.png)
                 
        
          |           
计时器
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/W2bkk-YPQ_2MMAOXHqB-wA/zh-cn_image_0000002399803945.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/zbiitSwMQdCkE01Hvh3Hug/zh-cn_image_0000002366004232.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/2uQdcSmiR9qi_set_1mfzA/zh-cn_image_0000002399684041.png)
                 
        
          |           
JIT
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/4ij7KB8STNimiudbKwcK0A/zh-cn_image_0000002366164116.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/02BozSW3TTa6fpoGlO6I3A/zh-cn_image_0000002399803949.png)
                   |           
-
                 
        
          |           
引擎能力
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/7wV4bKxhSe-wrXz1yDhMNQ/zh-cn_image_0000002366004236.png)
                   |           
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/HHb92Ju9T8-AwO8_6NGzcw/zh-cn_image_0000002399684045.png)
                   |           
-
                 
        
          |           
并发数量
                   |           
不能超过1个
                   |           
-
                   |           
无限制
                 
        
          |           
线程通信数据传输方式
                   |           
结构化克隆
                   |           
-
                   |           
结构化克隆/可转移对象
                 
        
          |           
线程通信数据传输类型
                   |           
JS对象类型及基本类型
                   |           
-
                   |           
JS对象类型及基本类型
                 
             
     
    
    
     []()[]()     
#### 开发步骤
     
      
- 在快游戏目录下新建Worker脚本文件。示例如下：       
```screen
workers/index.js
```
       
        添加文件后的目录结构示例如下：        
```screen
├── game.js 
├── manifest.json 
└── workers      // 存放Worker脚本的目录，支持放置JS文件，例如Worker脚本及其require脚本；不支持放置图片、视频等静态文件。     
      └── index.js 
```
       

      
- 在manifest.json文件中配置Worker脚本的路径。       
```screen
{
  "workers": {
    "path": "workers",  // 必选，指定Worker脚本的相对路径
  }
}
```

      
- （可选）目前仅支持同时存在1个Worker子线程。若存在已创建且未销毁的Worker子线程，您需先在主线程中调用[Worker.terminate](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-worker-0000002366156880#section135891211462)结束之前的Worker子线程。       
```screen
worker.terminate()
```

      
- 调用[qg.createWorker](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-worker-0000002366156880#section95225429541)，在主线程中创建新的Worker子线程。       
```screen
const worker = qg.createWorker('workers/index.js')
```

      
- 在主线程或Worker子线程中发送消息。       
        ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/kmbl0MN4TkOUjgt0kvyVbw/note_3.0-zh-cn.png)         
         
Worker子线程不支持qg开头的快游戏API接口。
        
       
       
```screen
// 主线程向Worker线程发送消息
// worker是主线程调用qg.createWorker接口返回的对象
worker.postMessage({
  msg: 'hello from main'
})

// Worker线程向主线程发送消息
// 在Worker子线程中，worker是全局变量
worker.postMessage({
  msg: 'hello from worker'
})
```

      
- 在主线程或Worker子线程中接收消息。       
```screen
// 主线程接收Worker线程发送的消息
// worker是主线程调用qg.createWorker接口返回的对象
worker.onMessage((message) => {
  console.log(`received message from worker: ${message}`)
})

// Worker线程接收主线程发送的消息
// 在Worker子线程中，worker是全局变量
worker.onMessage((message) => {
  console.log(`received message from main: ${message}`)
})
```
