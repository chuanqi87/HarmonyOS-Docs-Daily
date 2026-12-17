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
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/TxH90GpCTfKGV_1GZL9LbQ/zh-cn_image_0000002808886189.png)
 
 
[]()[]()
#### 操作步骤


- 设置断点，进入调试模式。

- 开启反向调试开关后，在Debugger中会出现反向调试相关按钮。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/m8nDXZxzTgerbhwmaMKUfQ/zh-cn_image_0000002808766105.png)
 
需要查看历史调试信息时，点击“Open Time Travel Debug”按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/2tTl3h9PTSOc8iHuJWOwjw/zh-cn_image_0000002808766109.png)进入反向调试模式，您可以在此模式下进行调试。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/QX_YucM9SzaSC3Uboe-VaQ/zh-cn_image_0000002779406548.png)
 
其中，操作按钮说明如下：
 

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/q4pym4izRvKNBZ7JaBGN7g/zh-cn_image_0000002779406552.png)：退出反向调试模式。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/qnislT_KQIywl_95lMaAjg/zh-cn_image_0000002808886193.png)：切换当前高亮行到下一个历史断点，并显示断点相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/WCjVSizASkSb9jB6jiEvBQ/zh-cn_image_0000002779566532.png)：切换当前高亮行到上一个历史断点，并显示断点相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/S7SgHAnsTCWtsT_9VEUpGQ/zh-cn_image_0000002808886185.png)：切换当前高亮行到下一个历史行，并显示历史行相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/xDtJdDy-TLuJo3nm-88boA/zh-cn_image_0000002779566528.png)：切换当前高亮行到上一个历史行，并显示历史行相关信息。

 



 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/qUqd1oflT1mLoD7TkpdGBw/note_3.0-zh-cn.png) 

某些功能在反向调试模式下无法使用，此时会根据您的行为进行对应提示。
