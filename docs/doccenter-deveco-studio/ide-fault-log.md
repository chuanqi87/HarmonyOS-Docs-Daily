[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-fault-log)

[]()[]()  
# FaultLog
 

当应用运行发生错误导致应用进程终止时，应用将会抛出错误日志以通知应用崩溃的原因，开发者可通过查看错误日志分析应用崩溃的原因及引起崩溃的代码位置。
 
FaultLog由系统自动从设备进行收集，包括如下几类故障信息：
 

- [AppFreeze](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-faultlog-appfreeze)

- CPP Crash

- JS Crash

- System Freeze

- [ASan](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-asan)

- [HWASan](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hwasan)

- [TSan](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-tsan)

- [UBSan](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ubsan)

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/C13UNzoPR1WTzI4mrjbB1A/note_3.0-zh-cn.png) 

调试模式（debug和attach）下，DevEco Studio会屏蔽当前工程的App Freeze和System Freeze等超时检测，避免调试过程出现超时检测影响开发者调试。
 
当前支持屏蔽的App Freeze故障类型：
 

- THREAD_BLOCK_3S/THREAD_BLOCK_6S：应用主线程卡死检测，卡住3秒/6秒。

- APP_INPUT_BLOCK：输入响应超时。

 
当前支持屏蔽的System Freeze故障类型：
 

- LIFECYCLE_TIMEOUT：app、ability生命周期切换超时。

 

 
[]()[]()
#### 查看FaultLog日志

 
[]()[]()
#### [h2]查看设备历史抛出的FaultLog日志

打开FaultLog窗口，将显示当前选中设备抛出的所有FaultLog日志。
 
FaultLog故障信息左侧按照应用/元服务包名 > 故障类型 > 故障时间结构组成，选中具体的故障日期，则会在右侧展示详细的故障信息，并对部分关键信息进行高亮展示，便于开发者进行故障定位。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/BMS3vyAIS6Cn0eelXWLNkw/zh-cn_image_0000002792863822.png)
 
 
[]()[]()
#### [h2]查看设备实时抛出的FaultLog日志

当设备抛出FaultLog日志时，DevEco Studio将弹出消息提示框，点击Jump to Log即可跳转至FaultLog窗口查看日志信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/fuXtjrWBTaC1rEJdOeDIHg/zh-cn_image_0000002821743729.png)
 
 
[]()[]()
#### [h2]跳转至引起错误的代码行

若抛出的FaultLog中的堆栈信息中的链接或偏移地址指向的是当前工程中的某行代码，该段信息将会被转换为超链接形式，点击后可跳转至对应代码行。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/FGGs5wX9Q3KE2Vatwgq6rA/zh-cn_image_0000002792863824.png)
 
 
[]()[]()
#### 导出日志

开发者可将当前显示的日志信息保存到本地，以便进一步分析。可根据需要选择保存当前选中节点的日志或保存所有日志。
 

- 保存当前选中节点的日志：

- 在当前选中节点右键点击Export FaultLog。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/VlrWexkBRfurQAciM_GUAw/zh-cn_image_0000002821743733.png)
 

- 点击Export FaultLog按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/-fsaD8xYSSa8ZSbSp-wfVw/zh-cn_image_0000002793023786.png)，弹出子选项后进一步点击Export Selected FaultLog。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/1Fo1uJCxQduJXRMUuoEYSw/zh-cn_image_0000002821823735.png)
 

 

- 保存所有日志：点击Export FaultLog按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/ZHJEvOtBQOmmEaK5lyQ-qQ/zh-cn_image_0000002821743727.png)，弹出子选项后进一步点击Export All FaultLog。
