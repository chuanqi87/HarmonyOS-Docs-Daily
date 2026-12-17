[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-smart-step-into)

[]()[]()  
# 智能步入
 

当代码行存在多个函数嵌套或调用时，开发者可以通过Smart Step Into的能力来步入到想要调试的函数内，如果在调试时想跳过某些文件，也可以自定义需要跳过的文件列表。
 
[]()[]()
#### 智能步入


- 启动调试，如果断点所在的一行内存在多个方法调用，可以通过点击调试窗口的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/xWvgXP5USnG6retq9httkA/zh-cn_image_0000002808887071.png)按钮或快捷键Shift + F7高亮展示可步入的函数。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/sYmBl7lHRTqhy2FV2z_UaA/zh-cn_image_0000002808766987.png)
 



- 点击其中一个函数即可步入。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/dY0SFjGaSUudNknwCeRGSg/zh-cn_image_0000002808766993.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/AVRuhP1rRBO9yifCyoJtoQ/zh-cn_image_0000002779567408.png)
 



 
 
[]()[]()
#### 过滤脚本文件


- 点击File > Settings（macOS为DevEco Studio > Preferences/Settings） > Build, Execution, Deployment > Debugger > Stepping，勾选Do not step into ArkTS scripts， 可在调试时禁止智能步入某些脚本。使用工具栏按钮管理要跳过的脚本列表。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/yNG4SjXZT6S7NJeATtAPWQ/zh-cn_image_0000002779407434.png)
 



- 单击 + 按钮可添加新的脚本过滤器。在打开的对话框中，输入要跳过的文件名称或使用通配符。例如，如果要始终跳过 JavaScript文件，请输入 *.js。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/M1J8WsVcRrq2CGO94rNYYA/zh-cn_image_0000002779567414.png)
