[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-native-breakpoint)

[]()[]()  
# 使用断点
 

点击View Breakpoints 图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/DNhjQSbLR5qWVVcVDjqj2Q/zh-cn_image_0000002838591409.png)可以打开断点管理界面，您可以在断点管理界面查看或更改您的断点。
 

- 勾选 Enable ，使能该断点。

- 勾选 Suspend execution ，使程序运行到断点时中断。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/7B9KNx7SSgCwNuyZ9SUYXg/zh-cn_image_0000002810591492.png)
 
[]()[]()
#### 条件断点

在某个断点的配置中，勾选Condition，并设置表达式作为条件，使程序运行到断点且满足设置的条件时才会中断进程。
 
 
[]()[]()
#### 日志断点

在某个断点的配置中，勾选以下类型的log，可以使进程运行到断点时在 console 窗口打印相应 log。
 

- 勾选“Breakpoint hit”message，程序运行到断点时，打印“Breakpoint reached”。

- 勾选 Stack trace，程序运行到断点时，打印当前线程的堆栈。

- 勾选 Evaluate and log，并添加表达式，程序运行到断点时，打印表达式的值。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/kyGGLUpDS6eeiu4yzcL_pA/note_3.0-zh-cn.png) 

未勾选 Enable 的断点不会打印日志，未勾选 Suspend execution 的断点会打印日志，不满足所设置的 Condition 的断点不会打印日志。
 

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/i_91s4X6SE-MHyM9eWnydw/zh-cn_image_0000002838711423.png)
 
[]()[]()
#### 临时断点

在某个断点的配置中，勾选 Remove once hit，该断点只生效一次，生效后该断点会被删除。
 
 
[]()[]()
#### 函数断点

也叫方法断点或符号断点，使用函数名设置断点，当程序运行到对应函数时，中断进程。
 
在断点管理界面中点击“+”->“Cpp Symbolic Breakpoints”，在弹出窗口中填写函数名和模块名（模块名可缺省），添加函数断点。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/m8Cx37y2SKixBg7RgHkD9Q/zh-cn_image_0000002810591486.png)
 
 
[]()[]()
#### 异常断点

异常断点可以使程序运行到抛异常或捕获异常的代码处停住。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/ZKDuKNC9S16WN6LRdhf9OA/note_3.0-zh-cn.png) 

其他系统异常，如 SIGSEGV 等信号异常会默认捕获并中断进程。
 

 
在断点管理界面中点选 “Cpp Exception Breakpoints” 下的 “Any exception”，勾选 Enable 使能异常断点。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/YPlBvEiDRrWRL9jtDAgtHQ/zh-cn_image_0000002810591488.png)
 
 
[]()[]()
#### 数据断点

支持三种类型的数据断点，即变量被读、被写、被读写时中断进程。
 
在变量列表中对某一个变量右键，在菜单中选择添加数据断点。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/2lNFiD31RV6lv8AdrRyGow/zh-cn_image_0000002838711415.png)
 
在断点管理界面进行查看和修改。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/gk60dMStTAelQ_SCwQPamA/zh-cn_image_0000002838711417.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/2fpAHaevSM6MAJIdhxjukA/note_3.0-zh-cn.png) 


- 数据断点支持的类型受硬件限制，支持设置数据断点的变量类型 size 不能超过硬件支持的范围；

- 受硬件限制，最多同时设置 2 个数据断点；

- 对局部变量设置的数据断点，需要在离开作用域时手动删除，否则会由于变量地址被重用导致进程中断。
