[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-native-reverse)

[]()[]()  
# 反向调试
 

针对C/C++开发场景，DevEco Studio在提供基础调试能力的基础上，同时提供反向调试能力，帮助开发者更好地理解代码和更迅速定位问题。
 
反向调试是指在调试过程中可以回退到历史行和历史断点，查看历史调试信息，包括线程、堆栈和变量信息。支持的调试操作为：
 

- 进入/退出反向调试模式

- 反向Step Over回退到历史行

- 反向Resume执行到历史断点

- 在程序执行历史的记录点上查看全局、静态、局部变量值

 
[]()[]()
#### 前提条件

在File > Settings（macOS为DevEco Studio > Preferences/Settings） > Build,Execution,Deployment > Debugger > C++ Debugger设置界面，勾选Enable time travel debug开启C++反向调试开关。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/SC4sFDA0TPGXR4LjZ-LyZQ/zh-cn_image_0000002838591689.png)
 
 
[]()[]()
#### 操作步骤


- 设置断点，进入调试模式。

- 开启反向调试开关后，在Debugger中会出现反向调试相关按钮。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/xMLbbKn8ShK67WkCQ8h6CQ/zh-cn_image_0000002838591685.png)
 
需要查看历史调试信息时，点击“Open Time Travel Debug”按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/t56cUQCxR6el6YLHiNAidA/zh-cn_image_0000002838591681.png)进入反向调试模式，您可以在此模式下进行调试。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/FhnhJA7BSzKjtlz1v0nggw/zh-cn_image_0000002838711703.png)
 
其中，操作按钮说明如下：
 

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/OUHnIWsETkanEoTq6H_c5Q/zh-cn_image_0000002810591770.png)：退出反向调试模式。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/yLMEo_lwSK2d07oIt_pCSg/zh-cn_image_0000002810591764.png)：切换当前高亮行到下一个历史断点，并显示断点相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/pxQ-7wGnRgexLTNYbci4yA/zh-cn_image_0000002810431770.png)：切换当前高亮行到上一个历史断点，并显示断点相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/2Fl2DJ1FQUCYqhanDHHRhg/zh-cn_image_0000002810431766.png)：切换当前高亮行到下一个历史行，并显示历史行相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/ICJwU_e0Sr2QIk41rq6gnw/zh-cn_image_0000002810431772.png)：切换当前高亮行到上一个历史行，并显示历史行相关信息。

 



 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/ti2v_GZ4RkWJvzaMFtqLPw/note_3.0-zh-cn.png) 

某些功能在反向调试模式下无法使用，此时会根据您的行为进行对应提示。
