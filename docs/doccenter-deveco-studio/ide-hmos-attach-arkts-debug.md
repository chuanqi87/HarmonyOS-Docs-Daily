[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-attach-arkts-debug)

[]()[]()  
# attach启动调试
 

开发者也可以通过将调试程序附加到已运行的应用进行调试。
 
附加调试和调试的区别在于，附加调试可以先运行应用/元服务，然后再启动调试，或者直接启动设备上已安装的应用/元服务进行调试；而调试是直接运行应用/元服务后立即启动调试。
 
[]()[]()
#### 前提条件

当前设备上被附加调试的应用代码和本地代码一致，且已提前进行构建生成必要的sourceMap文件。
 
 
[]()[]()
#### 使用约束

附加调试不支持的场景：
 

- 本地无源码。

- 应用包名不匹配，将出现提示“所选进程与当前项目的包名不匹配！”，但不阻塞调试过程。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/NtfapgrbQZW62LTYPRGT_Q/zh-cn_image_0000002798751006.png)
 

 
 
[]()[]()
#### 操作步骤


- 在工具栏中，选择调试的设备，并单击附加调试。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/pXWqnWxQSwK9kvxkIh3xFw/zh-cn_image_0000002827190935.png)
 

- 选择要调试的应用进程，若应用包名与当前工程不一致，则需勾选显示所有进程。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/N0vDvNY_R1eyJTyeEJbW6A/zh-cn_image_0000002827190937.png)
 

- 选择需要使用的调试配置。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/EoaTH6-XRHq-LxUz7Ew84Q/zh-cn_image_0000002798591088.png)
 

- 选择好调试配置进行附加调试后，调试类型不可改变，只可在运行/调试配置界面修改。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/oKWqjtGbQcCT-JaTwaI-3A/zh-cn_image_0000002798751010.png)
 

- 点击确定开始附加调试。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/aGSlSEBlQDq6xakJKdBTJg/zh-cn_image_0000002798751008.png)
