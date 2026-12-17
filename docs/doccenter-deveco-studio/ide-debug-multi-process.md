[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-multi-process)

[]()[]()  
# 多进程调试
 

部分设备上，UIAbility支持以独立进程的方式运行并调试，详细请参考[动态指定进程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/isolation-process-development-guideline#动态指定进程)，可按照以下步骤对UIAbility进行调试。
 
[]()[]()
#### 编译构建配置


- 新建一个Ability，该Ability继承AbilityStage，作为独立进程的入口。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/CnoK9abySpOgus6sDlwL_A/zh-cn_image_0000002808766249.png)
 



- 右键ets目录，新建其它需要作为独立进程启动的UIAbility。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/N0DwijgUT5CtBmtMgVuOig/zh-cn_image_0000002808886329.png)
 



- 修改module.json5配置文件，增加独立进程入口及isolationProcess配置项。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/gsSWosISQjC6F99zQFnP1w/zh-cn_image_0000002808766245.png)
 



 
 
[]()[]()
#### 调试


- 编写跳转UIAbility的代码。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/NMO0HlxXSbOMgrTpPAQg9w/zh-cn_image_0000002808886323.png)
 



- 在跳转的UIAbility中或独立进程入口处设置断点，启动调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/M0uSx6ERQ7-48Y3Wl6XUBA/zh-cn_image_0000002779566662.png)
 
跳转到以独立进程启动的UIAbility时将会新启动一个调试会话窗口。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/zdVa6H5zTZG_kWXDKe6uDg/zh-cn_image_0000002808886331.png)
