[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-debugger)

[]()[]()  
# 使用调试器
 

Debug界面有三个tab页，分别是“entry”、“entry(PandaDebugger)”和“entry(Native)”。
 
通常第一个tab页“entry”用于展示推包安装过程。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/_D3G_QN1S2aGW-HczegtKw/zh-cn_image_0000002821743897.png)
 
第二个tab页“entry(PandaDebugger)”和第三个tab页“entry(Native)”是调试器，用于调试Debugger功能，其中“entry(Native)”仅在涉及Native调试时才会拉起。调试器包含两个窗格，[Debugger](#section1437520119316)和[Console](#section327153017314)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/9zat-bpvQM-GvR2OCtJD_g/zh-cn_image_0000002821823905.png)
 
[]()[]()
#### Debugger窗格

Debugger显示两个独立的窗格：
 

- 左侧区域是Frames，当应用调试到某个断点时，Frames区会显示当前代码所引用的代码位置。

- 右侧区域是Variables，用于展示当前变量。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/MyMf9_QfSZmy7ycMYw3e1A/zh-cn_image_0000002821823889.png)
 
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
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/ymLwMlq1T52zChoDY1LVlQ/zh-cn_image_0000002821743903.png)
   | 
Resume Program
   | 
F9（macOS为Option+Command+R）
   | 
当程序执行到断点时停止执行，单击此按钮程序继续执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/9FXyiw6ZRAuvdMe7jfOz3A/zh-cn_image_0000002821823899.png)
   | 
Step Over
   | 
F8（macOS为F8）
   | 
在单步调试时，直接前进到下一行（如果在函数中存在子函数时，不会进入子函数内单步执行，而是将整个子函数当作一步执行）。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/KGKrbNrdSoiIHtUZYMl2Fw/zh-cn_image_0000002792863988.png)
   | 
Step Into
   | 
F7（macOS为F7）
   | 
在单步调试时，遇到子函数后，进入子函数并继续单步执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/A8K9yDz1Q4S2tbYGhtwGRw/zh-cn_image_0000002793023944.png)
   | 
Smart Step Into
   | 
Shift+F7（macOS为Shift+F7）
   | 
代码行存在多个函数嵌套或调用时，可以智能步入选择想进入的方法。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/88BqTfVvQKu_10-VVaQ7_w/zh-cn_image_0000002821823893.png)
   | 
Step Out
   | 
Shift+F8（macOS为Shift+F8）
   | 
在单步调试执行到子函数内时，单击Step Out会执行完子函数剩余部分，并跳出返回到上一层函数。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/AR5qJ_l0SAuiKk6SF63EsA/zh-cn_image_0000002792863984.png)
   | 
Stop
   | 
Ctrl+F2（macOS为Command+F2）
   | 
停止调试任务。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/SwlkFKwwRkWEG-j9RsNR1g/zh-cn_image_0000002821743885.png)
   | 
Run To Cursor
   | 
Alt+F9（macOS为Option+F9）
   | 
断点执行到鼠标停留处。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/1p5q6jWsRgiut-hEZkUdSQ/zh-cn_image_0000002792863996.png)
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

点击Resume Program图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/GDGF4I2rT1aIVDlZyOXAaQ/zh-cn_image_0000002821823901.png)，如果存在断点，命中下一个断点，并展示对应的Frames和Variables信息；如果不存在断点，设备上的应用正常运行，Frames和Variables信息会消失。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/4EfbdrUkRYKsa_IdQfu_Tw/zh-cn_image_0000002792863982.png)
 
 
[]()[]()
#### [h2]Pause Program

点击Pause Program图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/LjxH_rovQDKIsBLTecALqg/zh-cn_image_0000002792863990.png)，存在对应源代码时，应用会暂停。
 
 
[]()[]()
#### [h2]Step Over

点击Step Over![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/ecKC_GrnSHyI0x23TX4xAA/zh-cn_image_0000002793023952.png)，当前代码执行到下一行代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/wjPojOvwRpmcHu70AjjRig/zh-cn_image_0000002793023954.png)
 
 
[]()[]()
#### [h2]Step Into

点击Step Into![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/4z7cqweVQb25bV2m4yaFZg/zh-cn_image_0000002821823907.png)，当前代码进入到方法内部。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/XKARk4lzRT-tm4MTNi7vpw/zh-cn_image_0000002821743887.png)
 
例如代码进入add方法的定义处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/HDjxkB5rTJOFXUYcp71BbA/zh-cn_image_0000002821823895.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/df2-KpkjT_iITKxzQpqeZw/zh-cn_image_0000002821823891.png)
 
 
[]()[]()
#### [h2]Step Out

点击Step Out![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/D_5rNa4sTpWtBVDKHFTl0A/zh-cn_image_0000002793023946.png)，代码会从方法内部回到调用处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/JlN24GcXQsadl97dtMFjRA/zh-cn_image_0000002821743891.png)
 
 
[]()[]()
#### [h2]Run to Cursor

点击Run to Cursor![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/BNc2dlEbTW6h4pj7QKaDHQ/zh-cn_image_0000002793023948.png)，代码停留在鼠标停留处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/QDOSS83lQn-lXeTs3OH8XA/zh-cn_image_0000002792863986.png)
 
 
[]()[]()
#### [h2]JSVM Debug Port

点击JSVM Debug Port![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/qdskWlU9SriVuMTyM5xkOw/zh-cn_image_0000002793023960.png)，弹出输入转发端口的面板，输入端口并点击OK后会开始转发，转发成功后会有弹窗提示，根据提示对JS代码进行调试。具体的调试方法请参考[JSVM-API调试&定位](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/jsvm-debugger-cpuprofiler-heapsnapshot)。
 
该功能从DevEco Studio 5.1.0 Release版本开始支持。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/erxGLLNqSZW5koJJxGdHFw/zh-cn_image_0000002792863998.png)          ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/Bb5-aGnGSIe8wcPOBfy2DA/zh-cn_image_0000002821743893.png)
 
 
[]()[]()
#### Console窗格

Console窗格用于展示已加载的ets、js或so。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/Ht5cT4-FTD2GMi_MkzrsQw/zh-cn_image_0000002821743889.png)
