[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-variables)

[]()[]()  
# 检查变量
 

调试时，在“变量”页面查看变量，支持查看全局/静态变量、寄存器变量和局部变量。
 
[]()[]()
#### 查看全局/静态变量

点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/7D-mNX2yTiO9Lr5q3QHs9g/zh-cn_image_0000002838446995.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/zKA7mjqTQzuxuUeoKj37-Q/zh-cn_image_0000002810327050.png)按钮打开配置界面。在调试器中勾选在变量面板中显示静态/全局变量，调试过程中变量列表会展示静态/全局变量。
 
 
[]()[]()
#### 变量监视/表达式求值

通过在变量页面的输入框输入需要监控的变量或变量表达式，在每次程序停住之后会计算表达式的值。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/VpSAVOYJQVeZSUdrm0nwww/zh-cn_image_0000002838366981.png)
 
 
[]()[]()
#### 查看函数返回值

当使用“Step Out”从一个函数内步出后，变量列表中的“ReturnValues”会展示所步出函数的返回值。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/kdwrRezMTIqL7ti7gQ6EMw/zh-cn_image_0000002838446993.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/zY-jwh9eQ6eBDNPjIaUeJw/note_3.0-zh-cn.png) 


- 不支持查看长度超过64位的数据结构；

- 不支持查看引用类型返回值。
