[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-arkts-debugger)

[]()[]()  
# 使用调试器
 

调试界面有两个窗格，分别是“调试器”和“调试器控制台”。第一个窗格“调试器”，用于调试功能；第二个窗格“调试器控制台”用于展示已加载的ets/js。
 
[]()[]()
#### 调试器窗格

调试器面板显示三个独立的窗格：
 

- 左侧区域是堆栈：当应用暂停时，堆栈区会显示当前代码所引用的代码位置。

- 右侧区域是变量：显示当前运行位置上下文变量，开发者可以在此窗口添加需要监控的变量或表达式。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/Xf2k-R99QJGKSnA4N2-yGQ/zh-cn_image_0000002820681207.png)
 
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
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/gi_qJnUtQyiQpcEEKh47fA/zh-cn_image_0000002791841268.png)
   | 
继续
   | 
F9
   | 
当程序执行到断点时停止执行，单击此按钮程序继续执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/AjHiLgzMSRmmsHlhLQsyIQ/zh-cn_image_0000002792001242.png)
   | 
单步跳过
   | 
F8
   | 
在单步调试时，直接前进到下一行（如果函数中存在子函数，不会进入子函数内单步执行，而是将整个子函数当作一步执行）。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/PEI7mklUTjieWDB-V6Darg/zh-cn_image_0000002820681213.png)
   | 
单步执行
   | 
F7
   | 
在单步调试时，遇到子函数后，进入子函数并继续单步执行。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/-o_BpFfQRsm1SCk4gwrPvw/zh-cn_image_0000002820721209.png)
   | 
单步停止
   | 
Shift+F8
   | 
在单步调试执行到子函数内时，单击单步停止会执行完子函数剩余部分，并跳出返回到上一层函数。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/BHoa7ocKTJacZhV-qjmUwA/zh-cn_image_0000002820681203.png)
   | 
停止
   | 
Ctrl+F2
   | 
停止调试任务。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/X2EzyEpnRviuoaIBm7dyWg/zh-cn_image_0000002792001248.png)
   | 
运行到光标处
   | 
Alt+F6
   | 
断点执行到鼠标停留处。
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/B3J_bgKjSTuBs2t5PqBD5w/zh-cn_image_0000002792001246.png)
   | 
重启调试
   | 
Ctrl+F5
   | 
重新启动调试。
  
  
 
 
 
[]()[]()
#### [h2]继续

点击继续图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/_vk6excATM23xEHUzEIk0A/zh-cn_image_0000002820681219.png)，如果命中下一个断点，展示对应的堆栈和变量信息；如果未命中断点，设备上的应用正常运行，变量信息会消失。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/GoJ7Zm4qRbG2k0fCX34SLg/zh-cn_image_0000002791841274.png)
 
 
[]()[]()
#### [h2]单步跳过

点击单步跳过![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/CbhgyANRR2iQ45S4OqgKOw/zh-cn_image_0000002792001258.png)，当前代码执行到下一行代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/QAnboIiZQtSExfNUsOOKfw/zh-cn_image_0000002820721213.png)
 
 
[]()[]()
#### [h2]单步执行

点击单步执行![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/5yjOuG8XSoadWLsUU7Syiw/zh-cn_image_0000002791841266.png)，当前调试断点进入到方法内部。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/mQhf_mRWQiyThmYBI1liuQ/zh-cn_image_0000002820721223.png)
 
 
[]()[]()
#### [h2]单步停止

点击单步停止![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/O6C7DIEhRJKoM33ash2n4Q/zh-cn_image_0000002791841278.png)，调试节点会从方法内部回到调用处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/9rN7SoUBSxeDuoYsh7_SGA/zh-cn_image_0000002792001244.png)
 
 
[]()[]()
#### [h2]运行到光标处

点击运行到光标处![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/SIgw3MWsSK6zldKXv2Su2w/zh-cn_image_0000002820681205.png)，代码停留在光标停留处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/ypRysIyLRpq-qogeyttjzA/zh-cn_image_0000002791841272.png)
 
 
[]()[]()
#### [h2]重启调试

点击重启调试![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/RlU6hdu2Qs-6Mu8IDk4IJg/zh-cn_image_0000002792001252.png)，重新启动代码调试。
 
 
[]()[]()
#### 调试控制台窗格

用于展示已加载的ets/js。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/X3-dWr1GRke-7JV9Hm4yVg/zh-cn_image_0000002791841270.png)
