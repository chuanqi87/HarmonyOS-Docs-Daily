[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-debugger)

[]()[]()  
# 使用调试器
 

Debug界面有三个tab页，分别是“entry”、“entry(PandaDebugger)”和“entry(Native)”。
 
通常第一个tab页“entry”用于展示推包安装过程。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/hRU3tB0gSWSh4qCPq0LXwQ/zh-cn_image_0000002808766907.png)
 
第二个tab页“entry(PandaDebugger)”和第三个tab页“entry(Native)”是调试器，用于调试Debugger功能，其中“entry(Native)”仅在涉及Native调试时才会拉起。调试器包含两个窗格，[Debugger](#section1437520119316)和[Console](#section327153017314)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/V5C_i4xvThaPM0LiEpC1gA/zh-cn_image_0000002808766901.png)
 
[]()[]()
#### Debugger窗格

Debugger显示两个独立的窗格：
 

- 左侧区域是Frames，当应用调试到某个断点时，Frames区会显示当前代码所引用的代码位置。

- 右侧区域是Variables，用于展示当前变量。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/FTiAyfE0SdOxAghHhnBR5A/zh-cn_image_0000002808766903.png)
 
Debugger窗格有多个按钮： 

表1 调试器按钮
 | 
按钮
   | 
名称
   | 
快捷键
   | 
功能
  
  
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/RYuTc7yTTYemMOmPVpEkPA/zh-cn_image_0000002779407340.png)
   | 
Resume Program
   | 
F9（macOS为Option+Command+R）
   | 
当程序执行到断点时停止执行，单击此按钮程序继续执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/TUvvLtD1T2Kg7sBmr5j36w/zh-cn_image_0000002779407336.png)
   | 
Step Over
   | 
F8（macOS为F8）
   | 
在单步调试时，直接前进到下一行（如果在函数中存在子函数时，不会进入子函数内单步执行，而是将整个子函数当作一步执行）。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/l5Xs7H1yQd68B7lpTkI44A/zh-cn_image_0000002779407352.png)
   | 
Step Into
   | 
F7（macOS为F7）
   | 
在单步调试时，遇到子函数后，进入子函数并继续单步执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/73CgYtdyRqGtdGJxti9v1A/zh-cn_image_0000002779407350.png)
   | 
Smart Step Into
   | 
Shift+F7（macOS为Shift+F7）
   | 
代码行存在多个函数嵌套或调用时，可以智能步入选择想进入的方法。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/ikTFSEN4S-2F42QhUZzHOg/zh-cn_image_0000002779567332.png)
   | 
Step Out
   | 
Shift+F8（macOS为Shift+F8）
   | 
在单步调试执行到子函数内时，单击Step Out会执行完子函数剩余部分，并跳出返回到上一层函数。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/5iPncMsIQgCRnAZeuGB2YQ/zh-cn_image_0000002808886991.png)
   | 
Stop
   | 
Ctrl+F2（macOS为Command+F2）
   | 
停止调试任务。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/JNLPep0sQG6ATJs742biPw/zh-cn_image_0000002779407338.png)
   | 
Run To Cursor
   | 
Alt+F9（macOS为Option+F9）
   | 
断点执行到鼠标停留处。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/wxOcbP-qR5S5aag3hHGB5g/zh-cn_image_0000002779407348.png)
   | 
JSVM Debug Port
   | 
无
   | 
转发JSVM调试的端口，转发后可以在浏览器的DevTools工具上进行[JSVM-API调试](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/jsvm-debugger-cpuprofiler-heapsnapshot)。
 
 说明： 

仅Native调试器中支持该按钮。
 

  
  
 
 
 
 
[]()[]()
#### [h2]Resume Program

点击Resume Program图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/ryCB-jujQv2UkjZQIqefuQ/zh-cn_image_0000002779567326.png)，如果存在断点，命中下一个断点，并展示对应的Frames和Variables信息；如果不存在断点，设备上的应用正常运行，Frames和Variables信息会消失。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/1-tTgRqyThqkMvzosSsaZg/zh-cn_image_0000002808886985.png)
 
 
[]()[]()
#### [h2]Pause Program

点击Pause Program图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/7egESaG5Q8y88C68ArL7aw/zh-cn_image_0000002779567334.png)，存在对应源代码时，应用会暂停。
 
 
[]()[]()
#### [h2]Step Over

点击Step Over![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/XfIPLOz0RQqHi2eqKAKNMA/zh-cn_image_0000002779407354.png)，当前代码执行到下一行代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/hVp399ReRZm-GpH--CSPgw/zh-cn_image_0000002779567324.png)
 
 
[]()[]()
#### [h2]Step Into

点击Step Into![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/o2fR0IIiSKmnP5E2vjp-bw/zh-cn_image_0000002808886997.png)，当前代码进入到方法内部。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/TNaLsA1CTGiSGQf1q_rn6g/zh-cn_image_0000002808886987.png)
 
例如代码进入add方法的定义处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/T9tz4DzDS-KFtSWMdn4hmw/zh-cn_image_0000002779567330.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/xB0ef9g2SvKBvaBMEs82WQ/zh-cn_image_0000002808766899.png)
 
 
[]()[]()
#### [h2]Step Out

点击Step Out![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/neTXZ2G7RCa5L-zgezQDdg/zh-cn_image_0000002779567328.png)，代码会从方法内部回到调用处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/Zq1VZJYnR2ybnIepJaSiVw/zh-cn_image_0000002808887003.png)
 
 
[]()[]()
#### [h2]Run to Cursor

点击Run to Cursor![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/198k2xr4Sz2B4cVJUAyHaA/zh-cn_image_0000002779567316.png)，代码停留在鼠标停留处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/dg2EzvK0QHySD_kzj_IT0w/zh-cn_image_0000002808766919.png)
 
 
[]()[]()
#### [h2]JSVM Debug Port

点击JSVM Debug Port![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/6t6QO7qMSdK07djX_rEMcg/zh-cn_image_0000002808766917.png)，弹出输入转发端口的面板，输入端口并点击OK后会开始转发，转发成功后会有弹窗提示，根据提示对JS代码进行调试。具体的调试方法请参考[JSVM-API调试&定位](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/jsvm-debugger-cpuprofiler-heapsnapshot)。
 
该功能从DevEco Studio 5.1.0 Release版本开始支持。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/dNpkdn13RqmIP0pz45SSKw/zh-cn_image_0000002808886979.png)          ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/0SmvH1nESmSammPouF0_2Q/zh-cn_image_0000002779567340.png)
 
 
[]()[]()
#### Console窗格

Console窗格用于展示已加载的ets、js或so。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/gLQezkMdRzyJm6-S2m2RyQ/zh-cn_image_0000002808886999.png)
