[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-async-stack-traces)

[]()[]()  
# 查看异步函数堆栈
 

从DevEco Studio 5.1.1 Beta1版本开始，开发者可通过打开异步堆栈跟踪开关、设置异步调用链深度来跟踪异步函数调用的顺序。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/o-w9JP_gT6yHyRQQOTS2Og/note_3.0-zh-cn.png) 


- 异步堆栈跟踪开关为全局设置，开启后所有工程都生效。

- 修改异步堆栈跟踪开关或异步调用链深度后，需要重新启动调试或启动新的调试会话才会生效。

- setTimeout函数异步堆栈不生效。

- 异步堆栈不展示变量列表。

 

 

- 点击File > Settings（macOS为DevEco Studio > Preferences/Settings） > Build, Execution, Deployment > Debugger > Async Stack Traces(ArkTS)。

- 勾选Enable async stack traces打开异步堆栈跟踪开关。

- 设置异步调用链深度Async call chain depth大于0，才能在调试堆栈时展示调用链对应层数。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/ZqHwwQX6QUi-8Q7bwC4xeg/zh-cn_image_0000002821743833.png)
 

- 在异步调用链中设置断点，启动调试，命中断点后，堆栈列表将展示对应调用链层数。如果实际的调用链层数比设置的异步调用链深度小，则只展示实际调用链层数。每个异步调用链以Async call from分隔，后面是调用函数。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/01Ei2ifSR3OLXjn80tqtaA/zh-cn_image_0000002821823839.png)
