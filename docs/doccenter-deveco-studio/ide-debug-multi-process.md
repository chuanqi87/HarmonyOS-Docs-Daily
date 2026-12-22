[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-multi-process)

[]()[]()  
# 多进程调试
 

部分设备上，UIAbility支持以独立进程的方式运行并调试，详细请参考[动态指定进程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/isolation-process-development-guideline#动态指定进程)，可按照以下步骤对UIAbility进行调试。
 
[]()[]()
#### 编译构建配置


- 新建一个Ability，该Ability继承AbilityStage，作为独立进程的入口。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/zoD4vJh6QfWOIMGJy6ktUQ/zh-cn_image_0000002810431470.png)
 



- 右键ets目录，新建其它需要作为独立进程启动的UIAbility。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/Z2owV8PmQu6XbS7xOKLRtA/zh-cn_image_0000002810591470.png)
 



- 修改module.json5配置文件，增加独立进程入口及isolationProcess配置项。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/kRlLomGWSPy1WXCFJLDvCg/zh-cn_image_0000002810591464.png)
 



 
 
[]()[]()
#### 调试


- 编写跳转UIAbility的代码。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/IaJbu9emTa6A_x8eW4kYKg/zh-cn_image_0000002838591385.png)
 



- 在跳转的UIAbility中或独立进程入口处设置断点，启动调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/LGMr8zgXSbGBXKnIXUKhcg/zh-cn_image_0000002810431468.png)
 
跳转到以独立进程启动的UIAbility时将会新启动一个调试会话窗口。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/XnNL7fEJRCmrLklt8PxRcA/zh-cn_image_0000002838591381.png)
