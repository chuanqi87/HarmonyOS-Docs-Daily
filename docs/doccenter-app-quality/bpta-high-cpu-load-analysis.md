[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-high-cpu-load-analysis)

[]()[]()  
# CPU高负载分析
 
 
[]()[]()
#### 日志获取

对于CPU高负载问题的分析，需要在Profiler工具中启动Energy模板分析任务，并重现问题场景。
 
IDE工具中集成了CPU高负载故障的异常检测功能，操作步骤如下：
 

- 
点击Profiler工具，选择要分析的应用进程，创建一个Energy Session，按照复现路径操作应用，捕获大约15秒的信息。
  

- 
观察Energy Anomaly泳道，若标注为红色的异常则表示已识别到CPU高负载异常。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/HRnCZemnS3Cs2j3zvDlwkg/zh-cn_image_0000002835942577.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/ZU7xfWwxRTG-euhnOSNLuQ/note_3.0-zh-cn.png) 
 
CPU负载是3秒内的平均负载值。如果线程连续在大核最高频率下运行3秒，负载值将达到100%。当线程在不同的核心、不同的频率下运行，且运行时间不同时，将根据芯片的计算能力和运行时间进行相应的比例折算。
  

  

- 
点击下方中的三角形，可展开后直接查看当前函数执行的总时间比较长的函数，可接着分析函数执行时间长的原因。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/Zs3EE0AFQNWBOLY11QFcvA/zh-cn_image_0000002807502584.png)
  

 
  
[]()[]()
#### 分析思路

CPU高负载问题通常涉及以下三种情况：
 

- 
GC线程负载高。需要通过Allocation和Snapshot模板来分析内存使用情况。
  

- 
UI线程负载高。应通过Trace泳道分析是否存在冗余绘制及组件未复用等问题，主要结合应用主进程、render_service、RSUniRenderThre以及RSHardwareThread这些管线中的帧率、帧长和未送显情况进行详细分析。
  

- 
应用侧其他线程负载高。需要借助callstack泳道分析函数栈，排查应用的业务逻辑是否存在异常，是否频繁执行了长耗时任务，或因异常业务逻辑导致了无限循环。
  

 
针对上述情况进行详细分析和定位，确认根本原因后进行修复，随后观察功耗和发热情况是否满足性能要求。如不满足，则需重复上述分析和定位过程。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/2oHUDMd9Tkm7H-cb94zbnw/zh-cn_image_0000002807782576.png)
 
  
[]()[]()
#### 分析步骤

  
[]()[]()
#### [h2]案例一：应用侧某线程负载过高

某应用使用过程中，边刷视频边查看评论或推荐时，手机发烫严重，关闭应用后逐渐恢复正常。
 

- 
在Profiler工具中开启Energy模板分析任务并复现问题场景。
  

- 
观察CPU Core泳道找到运行时长占比比较高的线程，详细分析方法可参考：[CPU活动分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-cpu)。
 
选择CPU Core泳道，通过下方详情区可以看出应用进程占比时长较高。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/4VB0gkaASLqztw_1v9Kcgw/zh-cn_image_0000002835662577.png)
  
查看CPU频点情况，通过查看Frequency泳道发现CPU核的频点都很高，CPU调度非常频繁。
  
Frequency子泳道：表示CPU频率，鼠标悬浮在Frequency泳道上，可以看到CPU的运行频率。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/2kytSOMdSE6NmytExDLmHQ/zh-cn_image_0000002835942579.png)
  
当所有CPU核频点都较高时，选择CPU Core泳道，查看CPU负载来源。通过详情区，可以看到CPU负载主要来源于应用侧的子线程（线程号55523）。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/xSvSUHr9TpWX5h3AnsbIWg/zh-cn_image_0000002807502586.png)
  

- 
根据CPU高负载线程类型进行详细排查。本案例中，CPU负载主要来源于应用侧的子线程（线程号55523）。需要借助[点击完成时延分析](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-click-to-complete-delay-analysis)该线程执行的任务，结合函数栈排查业务逻辑是否存在异常。大多情况下都是由于该线程频繁执行长耗时任务或者无限循环逻辑导致的。
  

 
  
[]()[]()
#### [h2]案例二：GC线程负载过高

某应用使用期间，屏幕发烫严重，壳温高达40摄氏度；结束应用后，温度自行恢复正常。
 

- 
在Profiler工具中开启Energy模板分析任务并复现问题场景。
  

- 
观察CPU Core泳道找到运行时长占比比较高的线程，详细分析方法可参考：[CPU活动分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-cpu)。
 
选择CPU Core泳道，通过下方详情区可以看出，应用进程占比时长较高。不同应用的应用进程名称不同，一般与应用包名一致。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/UkKbdQgRT7We7avmC9CWOg/zh-cn_image_0000002807782578.png)
  
查看CPU频点情况，通过查看Frequency泳道的CPU频率可以看出CPU部分核上频点很高，基本保持在最高频状态运行。即下图中的CPU10、CPU11，其对应的Frequency子泳道基本被填满。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/_aGyB52ASdOEpnTj9bJawA/zh-cn_image_0000002835662579.png)
  
当部分核频点较高时，选择CPU频点比较高的核对应的Slice子泳道，查看CPU负载来源。即CPU10与CPU11对应的Slice子泳道，通过详情区可以看到CPU负载主要来源于应用进程的OS_GC_Thread线程。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/pMf0wGFFRy6hgtGpwUDTtQ/zh-cn_image_0000002835942581.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/4y4mqHXOTMihe6dhI8zOtQ/zh-cn_image_0000002807502588.png)
  

- 
根据CPU高负载线程类型进行详细排查。本案例中，CPU负载主要来源于应用进程的OS_GC_Thread线程。针对GC线程负载高的情况，需要借助Allocation和Snapshot模板具体分析内存使用情况。详细分析方法参考：[基础内存：Allocation分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-allocations)和[内存泄漏：Snapshot分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-snapshot)。
  

 
  
[]()[]()
#### [h2]案例三：UI主线程负载过高

在某应用上进入直播页面进行观看，功耗超100mA，手机温度持续升高。
 

- 
在Profiler工具中开启Energy模板分析任务并复现问题场景。
  

- 
观察CPU Core泳道找到运行时长占比比较高的线程，详细分析方法可参考：[CPU活动分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-cpu)。
 
选择CPU Core泳道，通过下方详情区可以看出，应用进程占比时长较高。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/o2DrIPwUQlmnYHUAkXHVPQ/zh-cn_image_0000002807782580.png)
  
查看CPU频点情况，通过查看Frequency泳道发现CPU部分核（CPU10、CPU11）的频点很高，且每个CPU核调度都非常频繁。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/6qEiJsnkRoOQdiey_Rw_Pg/zh-cn_image_0000002835662581.png)
  
选择CPU Core泳道，查看CPU负载来源。通过详情区，可以看到CPU负载主要来源于应用UI主线程（线程号43436，与应用进程号一致为主线程）。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/pV7CakxITMuNbY8Z6N6hJw/zh-cn_image_0000002835942583.png)
  

- 
根据CPU高负载线程类型进行详细排查。本案例中，CPU负载主要来源于应用UI主线程。需要分析UI主线程的Trace泳道判断是否存在冗余绘制及组件未复用等情况。
 
找到UI主线程对应的Trace泳道（可以根据应用包名或上一步中的线程号查找）。选择对应的线程泳道，可以看到详情区包含了线程运行状态，选择Thread States，可以看出Running状态占比非常高。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/4AXklZGOR_-Fafo8eGAyqw/zh-cn_image_0000002807502590.png)
  
查看Slice List，检查是否存在冗余绘制及组件未复用等情况。选择Slice List，发现id为-1的Image一直在执行绘制任务，Occurrences达到了4万多次。然后借助ArkUI Inspector工具进行排查确认组件是否存在冗余绘制情况。关于ArkUI Inspector的使用可参考：[布局分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-inspector)。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/EreKp-4OQm6W14FKExloNg/zh-cn_image_0000002807782582.png)
