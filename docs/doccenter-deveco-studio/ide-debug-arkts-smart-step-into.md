[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-smart-step-into)

[]()[]()  
# 智能步入
 

当代码行存在多个函数嵌套或调用时，开发者可以通过Smart Step Into的能力来步入到想要调试的函数内，如果在调试时想跳过某些文件，也可以自定义需要跳过的文件列表。
 
[]()[]()
#### 智能步入


- 启动调试，如果断点所在的一行内存在多个方法调用，可以通过点击调试窗口的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/FHLMviJxTf-dzzXJOSP2dg/zh-cn_image_0000002810432244.png)按钮或快捷键Shift + F7高亮展示可步入的函数。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/_drcuEGBT_e54VrKpvI8sg/zh-cn_image_0000002838712171.png)
 



- 点击其中一个函数即可步入。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/zbwNhIJnTQOUHH_01Exlag/zh-cn_image_0000002838592155.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/EdLuPP4HQmqGi22qdw8WEA/zh-cn_image_0000002810432242.png)
 



 
 
[]()[]()
#### 过滤脚本文件


- 点击File > Settings（macOS为DevEco Studio > Preferences/Settings） > Build, Execution, Deployment > Debugger > Stepping，勾选Do not step into ArkTS scripts， 可在调试时禁止智能步入某些脚本。使用工具栏按钮管理要跳过的脚本列表。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/E2Iqimu3TPatzN334CwcQQ/zh-cn_image_0000002810592238.png)
 



- 单击 + 按钮可添加新的脚本过滤器。在打开的对话框中，输入要跳过的文件名称或使用通配符。例如，如果要始终跳过 JavaScript文件，请输入 *.js。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/_Wm2f5CcRMWiV9zUDZUKng/zh-cn_image_0000002838712173.png)
