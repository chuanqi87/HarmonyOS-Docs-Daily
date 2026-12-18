[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-arkts-debugger)

[]()[]()  
# 使用调试器
 

调试界面有两个窗格，分别是“调试器”和“调试器控制台”。第一个窗格“调试器”，用于调试功能；第二个窗格“调试器控制台”用于展示已加载的ets/js。
 
[]()[]()
#### 调试器窗格

调试器面板显示三个独立的窗格：
 

- 左侧区域是堆栈：当应用暂停时，堆栈区会显示当前代码所引用的代码位置。

- 右侧区域是变量：显示当前运行位置上下文变量，开发者可以在此窗口添加需要监控的变量或表达式。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/xys8H0vuQcWULX6q_9arQA/zh-cn_image_0000002810167036.png)
 
调试器窗格有多个按钮：
  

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
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/ltLdNN4QRyquk8B_jwKawA/zh-cn_image_0000002810167044.png)
   | 
继续
   | 
F9
   | 
当程序执行到断点时停止执行，单击此按钮程序继续执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/PUSajEkaQpuzG8dC1HHi3w/zh-cn_image_0000002838446969.png)
   | 
单步跳过
   | 
F8
   | 
在单步调试时，直接前进到下一行（如果函数中存在子函数，不会进入子函数内单步执行，而是将整个子函数当作一步执行）。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/KyEwENKaSOS6Ep61Pk5T2g/zh-cn_image_0000002810327036.png)
   | 
单步执行
   | 
F7
   | 
在单步调试时，遇到子函数后，进入子函数并继续单步执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/aUpbGnJsSZKxFwV3YB9YPw/zh-cn_image_0000002810167046.png)
   | 
单步停止
   | 
Shift+F8
   | 
在单步调试执行到子函数内时，单击单步停止会执行完子函数剩余部分，并跳出返回到上一层函数。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/PfN_zAJESpyel-m3XsAOUQ/zh-cn_image_0000002810327034.png)
   | 
停止
   | 
Ctrl+F2
   | 
停止调试任务。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/KxkIroHeSYqIoMHv5whPZw/zh-cn_image_0000002810167038.png)
   | 
运行到光标处
   | 
Alt+F6
   | 
断点执行到鼠标停留处。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/JcnSVB6UQ3qkI5jFhKmGGw/zh-cn_image_0000002838446977.png)
   | 
重启调试
   | 
Ctrl+F5
   | 
重新启动调试。
  
  
 
 
 
[]()[]()
#### [h2]继续

点击继续图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/IM3B5N4oQsStktczg7_WvQ/zh-cn_image_0000002838446975.png)，如果命中下一个断点，展示对应的堆栈和变量信息；如果未命中断点，设备上的应用正常运行，变量信息会消失。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/-yWhAYwpSSuCOIh9oskb2w/zh-cn_image_0000002838446979.png)
 
 
[]()[]()
#### [h2]单步跳过

点击单步跳过![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/JrtCIbclScWd2xZWfSAdOA/zh-cn_image_0000002810327030.png)，当前代码执行到下一行代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/NFDavbKuTHetp-cFqW_mnQ/zh-cn_image_0000002838366967.png)
 
 
[]()[]()
#### [h2]单步执行

点击单步执行![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/Xel2t2SuTDy6v9u8cAMlHQ/zh-cn_image_0000002838446971.png)，当前调试断点进入到方法内部。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/3XwJUw8ITraCXIN6iweMVQ/zh-cn_image_0000002838366959.png)
 
 
[]()[]()
#### [h2]单步停止

点击单步停止![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/ayQspzHgSL-JixPqQzaceQ/zh-cn_image_0000002838366961.png)，调试节点会从方法内部回到调用处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/EqFDSIz3RtqJtaFh19JGTw/zh-cn_image_0000002810167050.png)
 
 
[]()[]()
#### [h2]运行到光标处

点击运行到光标处![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/Hvc2_xcfTmyG9Pot-ottrg/zh-cn_image_0000002838446973.png)，代码停留在光标停留处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/nACg91-GS8yVO-xfRk8Whg/zh-cn_image_0000002810167048.png)
 
 
[]()[]()
#### [h2]重启调试

点击重启调试![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/5D49mSyFQc2StoELH3d6Ag/zh-cn_image_0000002810327032.png)，重新启动代码调试。
 
 
[]()[]()
#### 调试控制台窗格

用于展示已加载的ets/js。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/Mm0mA1CyQmKNjrzxKSgfzg/zh-cn_image_0000002838366963.png)
