[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-js-crash-opt)

[]()[]()  
# JS Crash类问题优化建议
 
 
[]()[]()
#### 优化建议1：Source Maps归档保存

生产环境归档SourceMap便于后续源码还原，遇到JS Crash应先进行[堆栈轨迹分析](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides-V5/ide-release-app-stack-analysis-V5)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/-1-GTqU-SM6m73VMk0GDMA/note_3.0-zh-cn.png) 
 
编译时SourceMap的获取位置详见：[ArkTS调试产物sourceMap](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section666114451518)。
  

 
  
[]()[]()
#### 优化建议2：崩溃预防机制

可使用errorManager注册错误观测器。注册后可以捕获到应用产生的JS Crash，应用崩溃时进程不会退出。详见[错误管理开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/errormanager-guidelines)。
