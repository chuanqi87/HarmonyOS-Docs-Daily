[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-extension)

[]()[]()  
# extension调试
 

开发者可通过两种方式对[Extension Ability](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/extensionability-overview)生命周期函数进行调试。
 

- 应用安装到设备上后，通过等待调试方式进行调试。

- 修改运行调试配置项，指定当前运行或调试的Ability为Extension Ability。

 
[]()[]()
#### 等待调试方式


- 参考[等待调试](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-attach-to-process)对当前调试工程进行调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/qOxtBjX0RfK9q6M1JHwXaA/zh-cn_image_0000002808887191.png)
 



- 在Extension Ability生命周期内设置断点。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/Os5B6Q7NTrKRJI2dSwT0Eg/zh-cn_image_0000002808887189.png)
 



- 等待Extension Ability生命周期函数代码调用从而命中断点。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/kyQIrhZURzGrdJ3szpQz2w/zh-cn_image_0000002779407550.png)
 



 
 
[]()[]()
#### 修改运行配置方式


- 在运行调试窗口，运行配置项Launch Options选择Specified Ability。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/gGkbE_7oQpmxkiJeEfJp1g/zh-cn_image_0000002779407548.png)
 



- 选择需要进行调试的Extension Ability。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/KrkcpE3tTmC3mazl9fipTw/zh-cn_image_0000002808767105.png)
 



- 点击OK保存配置后，点击调试按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/fpJs5jfBRCKkrToceYKh3Q/zh-cn_image_0000002779567526.png)，启动调试即可命中 Extension Ability 中的生命周期函数断点。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/U7MX-KYHSy2eXT1Q5nPATg/zh-cn_image_0000002808767103.png)
