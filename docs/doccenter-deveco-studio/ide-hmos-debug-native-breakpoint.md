[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-breakpoint)

[]()[]()  
# 使用断点
 

点击编辑器左侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/v_IHDMs1SaKZOiNG0V6QCw/zh-cn_image_0000002820720955.png)图标，打开断点管理界面进行断点管理。
 

- 勾选复选框，启用该断点。

- 取消勾选复选框，禁用该断点。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/W2BfN1DGTOuIR-nNIqE4bQ/zh-cn_image_0000002791841014.png)
 
[]()[]()
#### 条件断点

在编辑器行号侧边栏单击鼠标右键，选择添加条件断点并在输入框中设置表达式作为条件，使程序运行到断点且满足设置的条件时才会中断进程。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/uGaOklgKS82qoW-kr9PFwA/zh-cn_image_0000002792000990.png)
 
 
[]()[]()
#### 日志断点

在编辑器行号侧边栏单击鼠标右键，选择添加记录点设置日志断点，在输入框中添加表达式，可以使进程运行到断点时在console窗口打印相应日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/RrT9sGcrS4C3Q5mipwREfg/zh-cn_image_0000002791841020.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/LIE0Is5JSJuLxfnP8pJs4w/note_3.0-zh-cn.png) 

未勾选启用的断点不会打印日志。
 

 
 
[]()[]()
#### 临时断点

临时断点允许开发者在光标停留处设置断点，点击调试器![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/EYKhwPwjR6eMbDzJrRu9GA/zh-cn_image_0000002791841012.png)图标，断点运行至光标停留处。该断点只生效一次，生效后该断点会被删除。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/rpqWIsIdTNKpax4dDLzdcA/zh-cn_image_0000002820680949.gif)
 
 
[]()[]()
#### 函数断点

也称为方法断点或符号断点，使用函数名设置断点，当程序运行到对应函数时，中断进程。
 
在断点管理界面中点击“+”，在弹出窗口中填写函数名，添加函数断点。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/1JPgdIVnSSuEhG1Ew90zEA/zh-cn_image_0000002792000986.png)
 
 
[]()[]()
#### 异常断点

异常断点可以使程序运行到抛异常或捕获异常的代码处停住。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/BRaJZxuqR-OzvPyfSR2lZw/note_3.0-zh-cn.png) 

其他系统异常，如SIGSEGV等信号量异常会默认捕获并中断进程。
 

 
在断点管理界面中勾选catch catch和catch throw。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/y30Kt0u5SWOzOUdXPvIWYQ/zh-cn_image_0000002820680947.png)
 
 
[]()[]()
#### 数据断点

支持三种类型的数据断点，即变量被读、被写、被读写时中断进程。
 
在变量列表中对某一个变量右键，在菜单中选择添加数据断点。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/vovWm2C9T6Ou298hKSlaiQ/zh-cn_image_0000002791841016.png)
 
在断点管理界面进行查看和禁用/启用。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/sCoMQ2PuTQirDp0CgIKqyg/zh-cn_image_0000002820680951.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/bQ6DiaY_Q1qXKVLXMLdjJQ/note_3.0-zh-cn.png) 


- 数据断点支持的类型受硬件限制，支持设置数据断点的变量类型size不能超过硬件支持的范围；

- 受硬件限制，最多同时设置2个数据断点；

- 对局部变量设置的数据断点，需要在离开作用域时手动删除，否则会由于变量地址被重用导致进程中断。
