[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-fault-log)

[]()[]()  
# FaultLog
 

当应用运行发生错误使应用进程终止时，应用将会抛出错误日志以通知应用崩溃的原因，开发者可通过查看错误日志分析应用崩溃的原因及引起崩溃的代码位置。
 
FaultLog由系统自动从设备进行收集，包括如下几类故障信息：
 

- AppFreeze：应用冻屏。

- CPP Crash：C/C++运行时崩溃。

- JS Crash：JS运行时崩溃。

- System Freeze：系统无响应。

- [ASan](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-asan)（Address-Sanitizer）：C/C++内存错误检测。

- [HWASan](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hwasan)（Hardware-Assisted Address Sanitizer）：硬件辅助的C/C++内存错误检测。

- [TSan](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-tsan)（ThreadSanitizer）：C/C++线程数据竞争检测。

- [UBSan](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-ubsan)（Undefined Behavior Sanitizer）：C/C++未定义行为检测。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/GjjJTZAtSLKzVjHU5JjTwA/note_3.0-zh-cn.png) 

调试模式（debug和attach）下，DevEco Studio会屏蔽当前工程的AppFreeze和System Freeze等超时检测，避免调试过程出现超时检测影响开发者调试。
 
当前支持屏蔽的AppFreeze故障类型：
 

- THREAD_BLOCK_3S/THREAD_BLOCK_6S：应用主线程卡死检测，卡住3秒/6秒。

- APP_INPUT_BLOCK：输入响应超时。

 
当前支持屏蔽的System Freeze故障类型：
 

- LIFECYCLE_TIMEOUT：app、ability生命周期切换超时。

 

 
[]()[]()
#### 查看FaultLog日志

 
[]()[]()
#### [h2]查看设备历史抛出的FaultLog日志

点击鸿蒙电脑DevEco Studio底部![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/Q6ENZVO4Tz23B6zdxcmyWg/zh-cn_image_0000002827031117.png)图标打开日志面板，选择FaultLog，将显示当前选中设备抛出的所有FaultLog日志。
 
FaultLog故障信息左侧按照应用/元服务包名 > 故障类型 > 故障时间结构组成，选中具体的故障日期，则会在右侧展示详细的故障信息，并对部分关键信息进行高亮展示，便于开发者进行故障定位。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/tZOPoh_ESEGOl2gr6eP1hA/zh-cn_image_0000002798751154.png)
 
 
[]()[]()
#### [h2]查看设备实时抛出的FaultLog日志

当设备抛出FaultLog日志时，DevEco Studio将会弹出消息提示框，点击Jump To Log即可跳转至FaultLog窗口查看日志信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/P3zb2vN_QXq4FuWm4WbOxQ/zh-cn_image_0000002827191073.png)
 
 
[]()[]()
#### [h2]自动定位到最新FaultLog日志

在FaultLog窗口点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/9ykwaO_PQf6Sev6Lyap_wA/zh-cn_image_0000002827031121.png)按钮，将自动选中当前最新的日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/BVL4vyDxQ-CzYsMEod8V7Q/zh-cn_image_0000002827191081.png)
 
 
[]()[]()
#### [h2]跳转至引起错误的代码行

若抛出的FaultLog中的堆栈信息中的链接或偏移地址指向的是当前工程中的某行代码，该段信息将会被转换为超链接形式，点击后可跳转至对应代码行。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/wvg5mn-oTXO_zgHk8TXlgA/zh-cn_image_0000002798591238.png)
 
 
[]()[]()
#### 导出日志

开发者可将当前显示的日志信息保存到本地，以便进一步分析。可根据需要选择保存当前选中节点的日志或保存所有日志。
 

- 保存当前选中节点的日志：

- 在当前选中节点右键点击导出故障日志。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/VXvLNwPpQ7-T_VFtowdNHA/zh-cn_image_0000002798751152.png)
 

- 点击导出按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/gt4g4GxDQLuqvOF59UFuZw/zh-cn_image_0000002798591234.png)，弹出子选项后进一步点击导出选中的故障日志。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/VcbrvCxzRV26FAk1trdCxA/zh-cn_image_0000002827191077.png)
 

 

 
 

- 保存所有日志：点击导出按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/prz4vRjWQB6AR-yLGrm8Pw/zh-cn_image_0000002798591232.png)，弹出子选项后进一步点击导出所有故障日志。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/LidBMViYR0e_vIwccZ9P3Q/zh-cn_image_0000002827031125.png)
