[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-reverse)

[]()[]()  
# 反向调试
 

针对C/C++开发场景，鸿蒙电脑DevEco Studio在提供基础调试能力的基础上，同时提供反向调试能力，帮助开发者更好地理解代码和更迅速定位问题。
 
反向调试是指在调试过程中可以回退到历史行和历史断点，查看历史调试信息，包括线程、堆栈和变量信息。支持的调试操作为：
 

- 进入/退出反向调试模式。

- 反向Step Over回退到历史行。

- 反向Resume执行到历史断点。

- 在程序执行历史的记录点上查看全局、静态、局部变量值。

 
[]()[]()
#### 前提条件

在文件 > 设置 > 扩展 >  C++调试界面，勾选开启反向调试后点击应用，开启C++反向调试开关。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/t4Nfsf9RRMKVP5p2Ju_h7g/zh-cn_image_0000002820680965.png)
 
 
[]()[]()
#### 操作步骤


- 设置断点，进入调试模式。

- 开启反向调试开关后，在调试器中会出现反向调试相关按钮。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/W7d6HIh3SHaGU8o9iXyYwg/zh-cn_image_0000002820720977.png)
 
需要查看历史调试信息时，点击“Open Reverse Mode”按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/4_7syzL6SUWB5vOhhWNI-A/zh-cn_image_0000002792001014.png)进入反向调试模式，您可以在此模式下进行调试。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/udIYWb6WR0Wby01F2lqLsw/zh-cn_image_0000002791841030.png)
 
其中，操作按钮说明如下：

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/ZK-B3OZaSe-VuTusUtqNDw/zh-cn_image_0000002791841038.png)：退出反向调试模式。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/ZWLq7mcsRpSKOxub83Unlg/zh-cn_image_0000002820680967.png)：切换当前高亮行到下一个历史断点，并显示断点相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/GS9TL2c9TfOQ1O1oaG2qSg/zh-cn_image_0000002791841034.png)：切换当前高亮行到上一个历史断点，并显示断点相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/d4HtAlsfTzuTmEqhf-PpHQ/zh-cn_image_0000002820680971.png)：切换当前高亮行到下一个历史行，并显示历史行相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/P9kYtqjPTEajSkVvgeyfAw/zh-cn_image_0000002791841036.png)：切换当前高亮行到上一个历史行，并显示历史行相关信息。

 
 

 
 
[]()[]()
#### 时间线视图

进入反向调试模式后，支持C++调试流程中停留过的历史断点和历史行之间的跳转和调试信息查看。
 
图中的红点表示历史停留过的断点或行，点击跳转到对应断点或行，并显示相关栈帧信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/kciaZKTMSyme8f7ug9KAzQ/zh-cn_image_0000002792001012.png)
