[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-native-breakpoint)

[]()[]()  
# 使用断点
 

点击View Breakpoints 图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/FDHMSycBS02QPFW5Uvo9GQ/zh-cn_image_0000002821742715.png)可以打开断点管理界面，您可以在断点管理界面查看或更改您的断点。
 

- 勾选 Enable ，使能该断点。

- 勾选 Suspend execution ，使程序运行到断点时中断。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/ucnECK0oQ92z2fMy5T_f2Q/zh-cn_image_0000002792862800.png)
 
[]()[]()
#### 条件断点

在某个断点的配置中，勾选Condition，并设置表达式作为条件，使程序运行到断点且满足设置的条件时才会中断进程。
 
 
[]()[]()
#### 日志断点

在某个断点的配置中，勾选以下类型的log，可以使进程运行到断点时在 console 窗口打印相应 log。
 

- 勾选“Breakpoint hit”message，程序运行到断点时，打印“Breakpoint reached”。

- 勾选 Stack trace，程序运行到断点时，打印当前线程的堆栈。

- 勾选 Evaluate and log，并添加表达式，程序运行到断点时，打印表达式的值。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/QWD82pvYRceqVs84Yr4f7g/note_3.0-zh-cn.png) 

未勾选 Enable 的断点不会打印日志，未勾选 Suspend execution 的断点会打印日志，不满足所设置的 Condition 的断点不会打印日志。
 

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/0TnylUr4R_mBKOl6oixivw/zh-cn_image_0000002792862810.png)
 
[]()[]()
#### 临时断点

在某个断点的配置中，勾选 Remove once hit，该断点只生效一次，生效后该断点会被删除。
 
 
[]()[]()
#### 函数断点

也叫方法断点或符号断点，使用函数名设置断点，当程序运行到对应函数时，中断进程。
 
在断点管理界面中点击“+”->“Cpp Symbolic Breakpoints”，在弹出窗口中填写函数名和模块名（模块名可缺省），添加函数断点。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/aevfMvAeTaKzGDggBFZHBQ/zh-cn_image_0000002821822715.png)
 
 
[]()[]()
#### 异常断点

异常断点可以使程序运行到抛异常或捕获异常的代码处停住。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/hSiyzkTJSPOCANfkyoKBIw/note_3.0-zh-cn.png) 

其他系统异常，如 SIGSEGV 等信号异常会默认捕获并中断进程。
 

 
在断点管理界面中点选 “Cpp Exception Breakpoints” 下的 “Any exception”，勾选 Enable 使能异常断点。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/liiBRtwvTaeiCYfnZaAwRw/zh-cn_image_0000002792862802.png)
 
 
[]()[]()
#### 数据断点

支持三种类型的数据断点，即变量被读、被写、被读写时中断进程。
 
在变量列表中对某一个变量右键，在菜单中选择添加数据断点。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/xytZnS-ER2a99YjORbXAzg/zh-cn_image_0000002792862806.png)
 
在断点管理界面进行查看和修改。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/H9COISZQQJq2BynsWOHF8w/zh-cn_image_0000002821742707.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/MUUj6KBETWaJZPS8qbBPNg/note_3.0-zh-cn.png) 


- 数据断点支持的类型受硬件限制，支持设置数据断点的变量类型 size 不能超过硬件支持的范围；

- 受硬件限制，最多同时设置 2 个数据断点；

- 对局部变量设置的数据断点，需要在离开作用域时手动删除，否则会由于变量地址被重用导致进程中断。
