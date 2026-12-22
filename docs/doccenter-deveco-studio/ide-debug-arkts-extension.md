[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-extension)

[]()[]()  
# extension调试
 

开发者可通过两种方式对[Extension Ability](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/extensionability-overview)生命周期函数进行调试。
 

- 应用安装到设备上后，通过等待调试方式进行调试。

- 修改运行调试配置项，指定当前运行或调试的Ability为Extension Ability。

 
[]()[]()
#### 等待调试方式


- 参考[等待调试](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-attach-to-process)对当前调试工程进行调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/63vVYZFFQcyfNiPjPRTRzw/zh-cn_image_0000002810432282.png)
 



- 在Extension Ability生命周期内设置断点。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/gNSN6yM7RoKTygO8u3DERA/zh-cn_image_0000002810592276.png)
 



- 等待Extension Ability生命周期函数代码调用从而命中断点。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/C8NduxKNSHqElqqVykJ5mg/zh-cn_image_0000002838592193.png)
 



 
 
[]()[]()
#### 修改运行配置方式


- 在运行调试窗口，运行配置项Launch Options选择Specified Ability。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/8Gb5qLjuQm2QrEpUDYgdWw/zh-cn_image_0000002810592278.png)
 



- 选择需要进行调试的Extension Ability。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/AIJl7BaXRfWTd3OBI9aabg/zh-cn_image_0000002810592280.png)
 



- 点击OK保存配置后，点击调试按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/EZm4y6c4R6OOlWbgKADOkA/zh-cn_image_0000002838712211.png)，启动调试即可命中 Extension Ability 中的生命周期函数断点。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/E46blVglQhu-HJsS7T-4fA/zh-cn_image_0000002838712213.png)
