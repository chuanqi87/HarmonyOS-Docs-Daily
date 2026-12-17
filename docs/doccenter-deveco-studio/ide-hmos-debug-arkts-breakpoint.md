[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-arkts-breakpoint)

[]()[]()  
# 使用断点
 

鸿蒙电脑DevEco Studio ArkTS代码调试支持行断点、日志断点等多种不同类型的断点，这些断点可以触发不同的操作。
 
[]()[]()
#### 行断点

行断点是最常见的类型，用于在指定的代码行暂停应用的执行。在暂停时，可以检查变量，对表达式求值。然后逐行执行，以确定运行时错误的原因。
 
如需添加行断点，请按以下步骤操作：
 

- 找到需要暂停执行的代码行。

- 点击该代码行的左侧边线。当设置断点后，相应的代码行旁会出现断点图标，如图。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/UzTAoVYWQVmyVWcR5uCPtQ/zh-cn_image_0000002820681095.png)
 
在设置的断点红点处，鼠标右键选择编辑断点，在表达式输入框中设置表达式作为条件。此类断点仅在满足特定条件时暂停应用。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/jwLawRaCTkG2cwuVv_b2Mg/zh-cn_image_0000002820721101.png)
 

- 点击调试图标 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/Gk7m1_h1TyCXCoa9huMfTg/zh-cn_image_0000002791841160.png)，开始调试。如果应用已经在运行，请点击附加调试图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/ptww4XO9Qg22K_fcNU3xKA/zh-cn_image_0000002820681099.png)。
当应用运行到断点处，会在断点处停住，并高亮显示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/o5tRjaXjRhuPFblKcaWuDQ/zh-cn_image_0000002792001140.png)
 

 
 
[]()[]()
#### 日志断点

日志断点可以帮助开发者减少在业务代码中添加额外的日志代码。在编辑器行号侧边栏单击鼠标右键，选择添加记录点设置日志断点。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/RMeogRltRfW_GhwDg11MBQ/zh-cn_image_0000002791841162.png)
 
在日志消息输入框中添加需要记录的模板字符串表达式。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/YZjI5a_fTBiO8POcVBzc5w/zh-cn_image_0000002820721105.png)
 
 
[]()[]()
#### 临时断点

临时断点允许开发者在光标停留处设置断点，点击调试器![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/BkcsnURXRTKTc5mc0aTIvw/zh-cn_image_0000002820681093.png)图标，断点运行至光标停留处。该断点只生效一次，生效后该断点会被删除。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/NsptYThVQ_SxkNaovOTndw/zh-cn_image_0000002791841158.gif)
 
 
[]()[]()
#### 命中数断点

命中数断点允许开发者设置断点命中次数，当达到命中次数时才会触发断点。在编辑器行号侧边栏单击鼠标右键，选择添加命中数断点，在输入框中输入命中次数。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/C7edw9p8QbOjdeR0ORw5pg/zh-cn_image_0000002791841164.png)
 
 
[]()[]()
#### 异常断点

异常断点会在应用执行时发生异常的地方暂停应用。在[断点管理](#section168791742202819)中，勾选Caught Exceptions/Uncaught Exceptions，开启异常断点。
 

- Caught Exceptions："caught" 表示已被捕获的异常。当程序执行到已捕获的异常时，它会被捕获并由catch语句块进行处理，程序可以继续执行。

- Uncaught Exceptions："uncaught" 表示未捕获的异常，当程序执行到未捕获的异常时，它会停止运行并抛出错误。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/gXjdAk-JT5C2a3rnXODoZw/zh-cn_image_0000002792001136.png)
 
 
[]()[]()
#### 断点管理

点击编辑器左侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/ZXQEVAnESB6FI2hrlVSoFw/zh-cn_image_0000002820681101.png)图标，打开断点管理界面进行断点管理。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/CeyxPkLyQtmdu05N0JM9Ew/zh-cn_image_0000002792001134.png)
 

 
 
[]()[]()
#### [h2]批量操作断点

在断点管理窗口中，Ctrl + 鼠标左键可以选择多个断点。选中后点击鼠标右键，选择全部禁用、全部启用或全部删除可对断点批量禁用、使能或移除。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/Isk0w9x3Tiyl0Am62jS08g/zh-cn_image_0000002792001132.png)
