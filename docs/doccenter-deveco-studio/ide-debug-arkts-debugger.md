[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-debugger)

[]()[]()  
# 使用调试器
 

Debug界面有三个tab页，分别是“entry”、“entry(PandaDebugger)”和“entry(Native)”。
 
通常第一个tab页“entry”用于展示推包安装过程。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/UM2A811ATqe2jDOzR5LCGQ/zh-cn_image_0000002838591027.png)
 
第二个tab页“entry(PandaDebugger)”和第三个tab页“entry(Native)”是调试器，用于调试Debugger功能，其中“entry(Native)”仅在涉及Native调试时才会拉起。调试器包含两个窗格，[Debugger](#section1437520119316)和[Console](#section327153017314)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/pLwQVM5VTqGjtGT3asnOPQ/zh-cn_image_0000002838711047.png)
 
[]()[]()
#### Debugger窗格

Debugger显示两个独立的窗格：
 

- 左侧区域是Frames，当应用调试到某个断点时，Frames区会显示当前代码所引用的代码位置。

- 右侧区域是Variables，用于展示当前变量。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/CMP9i4NpTg64NfAbkBz5ig/zh-cn_image_0000002838711057.png)
 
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
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/0YpWuTwDTrespi999Z5Stg/zh-cn_image_0000002838591035.png)
   | 
Resume Program
   | 
F9（macOS为Option+Command+R）
   | 
当程序执行到断点时停止执行，单击此按钮程序继续执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/4RPCGbhCTZy6ZyZeY-EJCg/zh-cn_image_0000002810591118.png)
   | 
Step Over
   | 
F8（macOS为F8）
   | 
在单步调试时，直接前进到下一行（如果在函数中存在子函数时，不会进入子函数内单步执行，而是将整个子函数当作一步执行）。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/BbJ1-LhZTFe-W0tEhMu2eQ/zh-cn_image_0000002810431122.png)
   | 
Step Into
   | 
F7（macOS为F7）
   | 
在单步调试时，遇到子函数后，进入子函数并继续单步执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/uGau6RXrTHmIhAkD-IIbIA/zh-cn_image_0000002838591045.png)
   | 
Smart Step Into
   | 
Shift+F7（macOS为Shift+F7）
   | 
代码行存在多个函数嵌套或调用时，可以智能步入选择想进入的方法。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/codGWVUdTa2tyB9nkSum9Q/zh-cn_image_0000002838711039.png)
   | 
Step Out
   | 
Shift+F8（macOS为Shift+F8）
   | 
在单步调试执行到子函数内时，单击Step Out会执行完子函数剩余部分，并跳出返回到上一层函数。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/G4WIs8zoRUyg8PeHs8I_Hw/zh-cn_image_0000002838711031.png)
   | 
Stop
   | 
Ctrl+F2（macOS为Command+F2）
   | 
停止调试任务。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/iqj6mwuwSCuKL_wY37J_WA/zh-cn_image_0000002810431130.png)
   | 
Run To Cursor
   | 
Alt+F9（macOS为Option+F9）
   | 
断点执行到鼠标停留处。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/MmLtn1dTS2CJn0TvGgJZ8g/zh-cn_image_0000002810431134.png)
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

点击Resume Program图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/f2n1Uu5pToqia2eS3zNGSg/zh-cn_image_0000002810591128.png)，如果存在断点，命中下一个断点，并展示对应的Frames和Variables信息；如果不存在断点，设备上的应用正常运行，Frames和Variables信息会消失。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/YFKwSMzURmK0i4ntCi5sJw/zh-cn_image_0000002838591021.png)
 
 
[]()[]()
#### [h2]Pause Program

点击Pause Program图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/6zC26i6qSjyMZUQipwDOCg/zh-cn_image_0000002810591124.png)，存在对应源代码时，应用会暂停。
 
 
[]()[]()
#### [h2]Step Over

点击Step Over![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/68wmiUnGSg2vngYKY3z8uw/zh-cn_image_0000002838711051.png)，当前代码执行到下一行代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/VSvAhLfNSIuSK2Rgf-zg5Q/zh-cn_image_0000002810431128.png)
 
 
[]()[]()
#### [h2]Step Into

点击Step Into![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/3M4VGYFIQbS5XymuQTBchA/zh-cn_image_0000002810431124.png)，当前代码进入到方法内部。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/F9jJbc6qTDSHFEpWatWmwg/zh-cn_image_0000002838591039.png)
 
例如代码进入add方法的定义处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/eurABHUPSyiAQscAaO2dBg/zh-cn_image_0000002838711045.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/Cx75HxQ3RzutqhlpoNTNiA/zh-cn_image_0000002810431118.png)
 
 
[]()[]()
#### [h2]Step Out

点击Step Out![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/DY14cWlnRBqNf5U1pVbo7Q/zh-cn_image_0000002838711061.png)，代码会从方法内部回到调用处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/n74ER7hYQl-kfrhKCrgqVQ/zh-cn_image_0000002810591110.png)
 
 
[]()[]()
#### [h2]Run to Cursor

点击Run to Cursor![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/Tr836qh0R12mSIBO0ZPkbQ/zh-cn_image_0000002810591132.png)，代码停留在鼠标停留处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/R3Usc3ipTIqFHXV9ag7Mbw/zh-cn_image_0000002838591033.png)
 
 
[]()[]()
#### [h2]JSVM Debug Port

点击JSVM Debug Port![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/rQOvEOuETE-nC1r5NeR9lQ/zh-cn_image_0000002838591029.png)，弹出输入转发端口的面板，输入端口并点击OK后会开始转发，转发成功后会有弹窗提示，根据提示对JS代码进行调试。具体的调试方法请参考[JSVM-API调试&定位](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/jsvm-debugger-cpuprofiler-heapsnapshot)。
 
该功能从DevEco Studio 5.1.0 Release版本开始支持。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/YXPOmtU9RHCyEVkBvt-Zqw/zh-cn_image_0000002838591041.png)          ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/JcvQJd1RSkaq7SiAjEgkjw/zh-cn_image_0000002838711033.png)
 
 
[]()[]()
#### Console窗格

Console窗格用于展示已加载的ets、js或so。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/zUCSCtfrSBG47yZcQfACYA/zh-cn_image_0000002810591122.png)
