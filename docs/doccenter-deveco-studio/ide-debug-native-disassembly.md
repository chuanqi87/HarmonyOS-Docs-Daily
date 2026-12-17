[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-native-disassembly)

[]()[]()  
# 汇编调试
 

DevEco Studio支持查看汇编代码并进行调试，此外，当程序中断到没有源码的位置时（如step into到一个没有调试信息的函数中），DevEco Studio会打开汇编视图，让您了解程序当前停住的地址及对应的汇编代码。
 
[]()[]()
#### 汇编视图

在某一个堆栈处右键，在弹出菜单中选择“Disassemble Frame”，可以查看该栈帧对应的汇编代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/LV53May4QMez3oLZ9YcXIw/zh-cn_image_0000002792863772.png)
 
支持在汇编视图中展示源码、函数名，可以跳转到对应源代码，汇编视图如下：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/-eddy8cmQju1C5u-a2X3ag/zh-cn_image_0000002821743677.png)
 
 
[]()[]()
#### 汇编断点

可以在汇编视图设置断点，程序运行到对应地址时中断。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/vG3Cf4EfTyCZg7eovKhFSg/zh-cn_image_0000002792863774.png)
 
 
[]()[]()
#### 单步调试

汇编视图下，单步按钮默认以汇编指令级别进行单步调试。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/JKoccJRcT2-IiedYRnxMow/zh-cn_image_0000002793023732.png)
