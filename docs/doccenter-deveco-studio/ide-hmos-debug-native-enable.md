[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-enable)

[]()[]()  
# 启动调试
 

支持debug模式启动调试，启动调试前选择对应的设备进行调试，可参考[debug启动调试](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-arkts-debug)。
 
在启动调试前，点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/QRDv0TzeQnyqVymsFoMCtA/zh-cn_image_0000002792001088.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/oPQrHdNSTUitne7MqhGT6w/zh-cn_image_0000002820721051.png)按钮打开配置界面。在调试器中选择调试类型为Dual (ArkTS/JS + Native) 、Native 或Detect Automatically，设置调试代码类型为C/C++。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/mWf3YpXLTFyE1WHdmWW7QQ/note_3.0-zh-cn.png) 

Detect Automatically类型会根据当前工程是否为Native工程判断是否启动Native调试。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/HHXwr1yZQAG6cZWJ_1GiWg/zh-cn_image_0000002792001086.png)
 
调试器中还支持自定义以下配置：
 

- 查看静态/全局变量：勾选在变量面板中显示静态/全局变量，调试过程中变量列表会展示静态/全局变量。

- 符号表路径：在符号目录页签，点击+，可以添加符号表路径，即带有调试信息的so库。例如，您可以先编译带有调试信息的so库，然后将其调试信息裁剪掉，在设备侧运行无调试信息的so库，调试时将带有调试信息的so库路径添加在这里，可以实现对该so库的调试。

- 
预设调试器命令：在LLDB启动命令页签和LLDB附加命令页签中预设lldb命令。在LLDB启动命令页签中的命令会在LLDB调试器启动之后立即执行，在LLDB附加命令页签中的命令会在LLDB调试器成功attach到进程之后执行。
 

- 日志通道：在日志目标通道中设置LLDB日志输出格式，以冒号分隔的条目列表，每个条目都以一个通道开头，后跟一个以空格分隔的类别列表。
