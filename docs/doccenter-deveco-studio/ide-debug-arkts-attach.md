[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-attach)

[]()[]()  
# attach启动调试
 

开发者也可以通过将调试程序attach到已运行的应用进行调试。
 
Attach Debugger和Debug的区别在于，Attach Debugger to Process可以先运行应用/元服务，然后再启动调试，或者直接启动设备上已安装的应用/元服务进行调试；而Debug是直接运行应用/元服务后立即启动调试。
 
[]()[]()
#### 前提条件

当前设备上被attach的应用代码和本地代码一致，且已提前构建生成必要的sourceMap文件。
 
 
[]()[]()
#### 使用约束

attach不支持的场景：
 

- 本地无源码。

- bundleName不匹配，将出现提示“The selected process does not match the bundlename of the current project!”，但不阻塞调试过程。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/MZ2kPRxjTnCuanuxTJMN4w/zh-cn_image_0000002810592208.png)
 

 
 
[]()[]()
#### 操作步骤


- 在工具栏中，选择调试的设备，并单击Attach Debugger to Process![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/ewzdsHE4Tm2gGsbO7i7B9A/zh-cn_image_0000002810432216.png)启动调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/4bwv7rssRii1zaIQdHONxg/zh-cn_image_0000002810592206.png)
 



- 选择要调试的应用进程，若应用bundleName与当前工程不一致，则需勾选Show all processes。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/CKt1Z1OvSRi9kbNFAH3vyg/zh-cn_image_0000002838592127.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/OQmdzK7sSa6naiTTZxrbdg/note_3.0-zh-cn.png) 

正常情况下，attach调试仅支持debug签名的应用，从DevEco Studio 6.0.2 Beta1版本开始，PC/2in1上的应用，如果使用了release签名并且配置了ohos.permission.kernel.ALLOW_DEBUG权限，也支持被attach调试。
 

 



- 选择需要使用的调试配置，或者使用默认配置。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/UDxShHnlQWOeTdYdqybIkA/zh-cn_image_0000002838592129.png)
 



- 选择需要调试的Debug type，若选择已创建的Run/Debug configuration进行attach调试，此时Debug type不可改变，只可在Run/Debug configuration界面修改。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/pQf_530YTRSIhK2GKTKOZQ/zh-cn_image_0000002838712143.png)
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/ttQXGxwZR5uoyLXoNvpbUQ/zh-cn_image_0000002838712139.png)
 



- 点击OK开始attach调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/RXNvOt9WRkajW6-iuC2Jcg/zh-cn_image_0000002838712141.png)
