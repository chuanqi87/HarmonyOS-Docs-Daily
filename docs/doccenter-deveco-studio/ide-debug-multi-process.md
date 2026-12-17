[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-multi-process)

[]()[]()  
# 多进程调试
 

部分设备上，UIAbility支持以独立进程的方式运行并调试，详细请参考[动态指定进程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/isolation-process-development-guideline#动态指定进程)，可按照以下步骤对UIAbility进行调试。
 
[]()[]()
#### 编译构建配置


- 新建一个Ability，该Ability继承AbilityStage，作为独立进程的入口。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/Eh5lkADiSdmrcn9C8BYJjQ/zh-cn_image_0000002821742625.png)
 



- 右键ets目录，新建其它需要作为独立进程启动的UIAbility。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/MWV7c9uoSNibbegA_kLOsA/zh-cn_image_0000002792862712.png)
 



- 修改module.json5配置文件，增加独立进程入口及isolationProcess配置项。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/5d0KNNY4Toye_fCIB0IW3g/zh-cn_image_0000002793022676.png)
 



 
 
[]()[]()
#### 调试


- 编写跳转UIAbility的代码。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/5vrftqhmRjGJp-oJqsQfzg/zh-cn_image_0000002821742619.png)
 



- 在跳转的UIAbility中或独立进程入口处设置断点，启动调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/pAYMuVznTkOVji-NL-wmIw/zh-cn_image_0000002793022682.png)
 
跳转到以独立进程启动的UIAbility时将会新启动一个调试会话窗口。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/edptcXP7SoGY3As06EQ3Dg/zh-cn_image_0000002821822615.png)
