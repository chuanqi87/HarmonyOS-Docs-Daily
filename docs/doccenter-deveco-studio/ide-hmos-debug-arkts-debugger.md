[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-arkts-debugger)

[]()[]()  
# 使用调试器
 

调试界面有两个窗格，分别是“调试器”和“调试器控制台”。第一个窗格“调试器”，用于调试功能；第二个窗格“调试器控制台”用于展示已加载的ets/js。
 
[]()[]()
#### 调试器窗格

调试器面板显示三个独立的窗格：
 

- 左侧区域是堆栈：当应用暂停时，堆栈区会显示当前代码所引用的代码位置。

- 右侧区域是变量：显示当前运行位置上下文变量，开发者可以在此窗口添加需要监控的变量或表达式。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/kJNyxU5dQrO35wHEKJiFaQ/zh-cn_image_0000002827031059.png)
 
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
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/pe07WFIAQVSQU6n9C9z3gA/zh-cn_image_0000002827031063.png)
   | 
继续
   | 
F9
   | 
当程序执行到断点时停止执行，单击此按钮程序继续执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/EI64zpfKTBun_qcUbpPgVA/zh-cn_image_0000002827031061.png)
   | 
单步跳过
   | 
F8
   | 
在单步调试时，直接前进到下一行（如果函数中存在子函数，不会进入子函数内单步执行，而是将整个子函数当作一步执行）。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/7f8PUsGiRs-mp4GZRWuwuA/zh-cn_image_0000002827031065.png)
   | 
单步执行
   | 
F7
   | 
在单步调试时，遇到子函数后，进入子函数并继续单步执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/qoIQZFvTRrK7mreOHPiHZA/zh-cn_image_0000002798591166.png)
   | 
单步停止
   | 
Shift+F8
   | 
在单步调试执行到子函数内时，单击单步停止会执行完子函数剩余部分，并跳出返回到上一层函数。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/bWp-4C_ySSiUNXSfx5bT_w/zh-cn_image_0000002798751080.png)
   | 
停止
   | 
Ctrl+F2
   | 
停止调试任务。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/VjF-3_riTwGHI7jKmahkNA/zh-cn_image_0000002798591174.png)
   | 
运行到光标处
   | 
Alt+F6
   | 
断点执行到鼠标停留处。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/Lr_Ba8tCQ5WxrYVeKoT3Wg/zh-cn_image_0000002827031057.png)
   | 
重启调试
   | 
Ctrl+F5
   | 
重新启动调试。
  
  
 
 
 
[]()[]()
#### [h2]继续

点击继续图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/z2oIl5TjT2SO7HiBdqJWtQ/zh-cn_image_0000002798591176.png)，如果命中下一个断点，展示对应的堆栈和变量信息；如果未命中断点，设备上的应用正常运行，变量信息会消失。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/vxNhP_XuSFm3gNsotBMJmQ/zh-cn_image_0000002798751088.png)
 
 
[]()[]()
#### [h2]单步跳过

点击单步跳过![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/gP3j0LheTbiS5IfSBsVRqA/zh-cn_image_0000002798591162.png)，当前代码执行到下一行代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/3RiQXTuMSXGhRPKBHZkqUQ/zh-cn_image_0000002798591178.png)
 
 
[]()[]()
#### [h2]单步执行

点击单步执行![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/ZBYRziJRQzmbskZm2JmSJQ/zh-cn_image_0000002798591170.png)，当前调试断点进入到方法内部。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/Z_jTP_VKR5iotkdNku9pCw/zh-cn_image_0000002827031055.png)
 
 
[]()[]()
#### [h2]单步停止

点击单步停止![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/ofjwpgV-TtWMv6TJuEesKg/zh-cn_image_0000002827191007.png)，调试节点会从方法内部回到调用处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/sJLKgFrqSjKeZLjsW9IY_g/zh-cn_image_0000002798591168.png)
 
 
[]()[]()
#### [h2]运行到光标处

点击运行到光标处![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/kUC912b8S7SfvH2mVPLGcQ/zh-cn_image_0000002827031053.png)，代码停留在光标停留处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/tXNevHK2Speyge3z86w9TQ/zh-cn_image_0000002798751082.png)
 
 
[]()[]()
#### [h2]重启调试

点击重启调试![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/Pfz0-MK-R4GxDCueDufdfw/zh-cn_image_0000002827191005.png)，重新启动代码调试。
 
 
[]()[]()
#### 调试控制台窗格

用于展示已加载的ets/js。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/vBLt8dcfQv6F_97HL3YKJQ/zh-cn_image_0000002827031051.png)
