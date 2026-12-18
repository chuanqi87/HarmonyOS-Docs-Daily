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

在文件 > 设置 > 扩展 > C++调试界面，勾选开启反向调试后点击应用，开启C++反向调试开关。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/tChuBqLKSoCgZfISK2OFzQ/zh-cn_image_0000002838447009.png)
 
 
[]()[]()
#### 操作步骤


- 设置断点，进入调试模式。

- 开启反向调试开关后，在调试器中会出现反向调试相关按钮。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/btxv-n1EQe-psvTdSXULaA/zh-cn_image_0000002838447007.png)
 
需要查看历史调试信息时，点击“Open Reverse Mode”按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/EPx4meXNSY-GdZegugyDzQ/zh-cn_image_0000002810167076.png)进入反向调试模式，您可以在此模式下进行调试。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/s-VnX2-7QCCUMXRDDWqVXg/zh-cn_image_0000002838367001.png)
 
其中，操作按钮说明如下：

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/vVljt-2jTX6ri8wckTe6IA/zh-cn_image_0000002810327068.png)：退出反向调试模式。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/TrVDgcYIQuSO2oWmf6y9PQ/zh-cn_image_0000002810327066.png)：切换当前高亮行到下一个历史断点，并显示断点相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/an7NbLopQVy8J98BxP10pg/zh-cn_image_0000002810167082.png)：切换当前高亮行到上一个历史断点，并显示断点相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/enZ2xaUuRAG6A4uvZZTyWA/zh-cn_image_0000002810167078.png)：切换当前高亮行到下一个历史行，并显示历史行相关信息。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/9yjrKBvMREGmscA7xCib9w/zh-cn_image_0000002810327064.png)：切换当前高亮行到上一个历史行，并显示历史行相关信息。

 
 

 
 
[]()[]()
#### 时间线视图

进入反向调试模式后，支持C++调试流程中停留过的历史断点和历史行之间的跳转和调试信息查看。
 
图中的红点表示历史停留过的断点或行，点击跳转到对应断点或行，并显示相关栈帧信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/0nUyazseRxu3O5tYIJMRAw/zh-cn_image_0000002838447011.png)
