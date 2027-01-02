[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-extension)

[]()[]()  
# extension调试
 

开发者可通过两种方式对[Extension Ability](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/extensionability-overview)生命周期函数进行调试。
 

- 应用安装到设备上后，通过等待调试方式进行调试。

- 修改运行调试配置项，指定当前运行或调试的Ability为Extension Ability。

 
[]()[]()
#### 等待调试方式


- 参考[等待调试](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-attach-to-process)对当前调试工程进行调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/9h6S0tVzRvm0EHTcQVyT8A/zh-cn_image_0000002821743603.png)
 



- 在Extension Ability生命周期内设置断点。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/aVVWAALiTimRwcMVOgbXKQ/zh-cn_image_0000002792863698.png)
 



- 等待Extension Ability生命周期函数代码调用从而命中断点。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/SycRM7yzTKKblw03nOYrOQ/zh-cn_image_0000002792863696.png)
 



 
 
[]()[]()
#### 修改运行配置方式


- 在运行调试窗口，运行配置项Launch Options选择Specified Ability。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/SqQB26bsSSuKNhjhnEYhLg/zh-cn_image_0000002821743609.png)
 



- 选择需要进行调试的Extension Ability。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/Xg3JBmsdSaGJa5o9NSwOTg/zh-cn_image_0000002821743607.png)
 



- 点击OK保存配置后，点击调试按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/6FVFqGmsR6uxi2YYTuQdjQ/zh-cn_image_0000002792863706.png)，启动调试即可命中 Extension Ability 中的生命周期函数断点。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/YQ7wMRNpRe2uG_JrjPktlg/zh-cn_image_0000002792863702.png)
