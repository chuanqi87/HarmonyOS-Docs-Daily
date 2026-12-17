[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-prompts)

[]()[]()  
# 自定义提示词库（Prompts）配置
 

[]()[]()
#### 功能介绍

从DevEco Studio 6.1.0 Beta2开始，CodeGenie支持添加和管理提示词库。如果经常针对不同的文件或代码使用某个提示词向AI提问，可以将提示词添加到常用提示词库中，在需要时通过菜单栏快速触发，从而提高开发效率。
 
 
[]()[]()
#### 操作步骤


- 点击页面右侧菜单栏CodeGenie图标完成登录后，可以通过如下两种方式打开Prompts配置界面：



- 点击界面右上方Settings![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/xFmfHkIfQg-TNNsn_G_9Pw/zh-cn_image_0000002779407062.png)按钮，选择Prompts。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/5Ue49Qg_RSaIfAjhrlIfkw/zh-cn_image_0000002779567044.png)
 

- 在代码编辑区右键唤醒菜单栏，点击CodeGenie > Add New Prompts。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/gYR-bxFFQc2u_OQG5EM7MQ/zh-cn_image_0000002779407066.png)
 

 



- 点击Add Now进入Prompts配置页面。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/SZ_Jk8yCTDqpq6zHhIXTBw/zh-cn_image_0000002779407064.png)
 



- 填写提示词名称、提示词内容等，点击Save进行保存。



- Title：提示词名称，长度不超过20个字符。

- Prompt：提示词的具体内容，长度不超过5000个字符。

- Auto-reference selected code for context：是否自动引用所选代码作为上下文，勾选该选项后，会将选中代码和提示词一并发送给CodeGenie。

- Auto send prompts to AI：是否自动发送给CodeGenie，不勾选该选项时需手动点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/1cyStRDvSkKz0kHaBIJnqg/zh-cn_image_0000002779567042.png)发送。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/9qalU8OcSSKmnKpgxxY9mw/zh-cn_image_0000002808886701.png)
 
将鼠标悬浮在自定义Prompts上，可出现编辑和删除按钮，方便开发者编辑或删除。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/iPpkl0tkTvWI1ZDrTYTYUg/zh-cn_image_0000002779407060.png)
 



- 选中代码片或在编辑区空白位置右键，点击CodeGenie下的提示词（如安全检查），发送提示词后等待AI解析回复。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/VWjDI8i8Ssy5PMhv5qz8QQ/zh-cn_image_0000002808766619.png)
