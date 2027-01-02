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
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/m-OXVVzQTP-X9LLQcsPCYg/zh-cn_image_0000002821823431.png)
 

 
 
[]()[]()
#### 操作步骤


- 在工具栏中，选择调试的设备，并单击Attach Debugger to Process![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/gufYOL7sQv6bY_t-XRsJEg/zh-cn_image_0000002793023490.png)启动调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/cVLiFNTpTkav_-tBcD9wmA/zh-cn_image_0000002792863520.png)
 



- 选择要调试的应用进程，若应用bundleName与当前工程不一致，则需勾选Show all processes。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/Q3nr8yD0R2yJweaVi6mjUA/zh-cn_image_0000002821823437.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/P0k4drzlSAiKpdXLLWWFVA/note_3.0-zh-cn.png) 

正常情况下，attach调试仅支持debug签名的应用，从DevEco Studio 6.0.2 Beta1版本开始，PC/2in1上的应用，如果使用了release签名并且配置了ohos.permission.kernel.ALLOW_DEBUG权限，也支持被attach调试。
 

 



- 选择需要使用的调试配置，或者使用默认配置。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/gb_onF2kSX6UbEwO5RzYtg/zh-cn_image_0000002821743419.png)
 



- 选择需要调试的Debug type，若选择已创建的Run/Debug configuration进行attach调试，此时Debug type不可改变，只可在Run/Debug configuration界面修改。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/DECdQsWcR_K3qTaI_l7V_Q/zh-cn_image_0000002793023476.png)
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/QTByeeNKT-yepgiPSzj1dA/zh-cn_image_0000002821743421.png)
 



- 点击OK开始attach调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/AE_Cy550RrSq_Duh29nHFA/zh-cn_image_0000002821823429.png)
