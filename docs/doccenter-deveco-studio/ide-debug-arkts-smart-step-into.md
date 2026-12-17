[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-smart-step-into)

[]()[]()  
# 智能步入
 

当代码行存在多个函数嵌套或调用时，开发者可以通过Smart Step Into的能力来步入到想要调试的函数内，如果在调试时想跳过某些文件，也可以自定义需要跳过的文件列表。
 
[]()[]()
#### 智能步入


- 启动调试，如果断点所在的一行内存在多个方法调用，可以通过点击调试窗口的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/kplhVNx7QnOW2EJFC1i0dQ/zh-cn_image_0000002793023848.png)按钮或快捷键Shift + F7高亮展示可步入的函数。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/ZlvRHDutQW23JBnEI2-2gg/zh-cn_image_0000002793023850.png)
 



- 点击其中一个函数即可步入。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/FrKwxcF9SQ6TNvR-eD36rA/zh-cn_image_0000002821743789.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/GGhwYWIoT3mAPr4yP72v8Q/zh-cn_image_0000002792863890.png)
 



 
 
[]()[]()
#### 过滤脚本文件


- 点击File > Settings（macOS为DevEco Studio > Preferences/Settings） > Build, Execution, Deployment > Debugger > Stepping，勾选Do not step into ArkTS scripts， 可在调试时禁止智能步入某些脚本。使用工具栏按钮管理要跳过的脚本列表。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/SWu6kqMfQdm0sCKUNi19EQ/zh-cn_image_0000002821823797.png)
 



- 单击 + 按钮可添加新的脚本过滤器。在打开的对话框中，输入要跳过的文件名称或使用通配符。例如，如果要始终跳过 JavaScript文件，请输入 *.js。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/A9cLSHV-TSGwyfDknHh1SA/zh-cn_image_0000002821823801.png)
