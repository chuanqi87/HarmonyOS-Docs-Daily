[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-cross-language-debugging)

[]()[]()  
# 跨语言调试
 

DevEco Studio支持C++和ArkTS的跨语言调试，可以同时调试这两种语言。整体操作体验与单一语言调试一致，无需额外在对应语言添加断点，提升了使用两种语言混合开发的调试效率。
 

- 将DevEco Studio与设备进行连接。如果使用真机设备，请先对应用/元服务进行签名，具体请参考[为应用/元服务进行签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing)。

- 在菜单栏单击Run > Edit Configurations，选择Application下的模块名（如entry），然后在右侧窗口中选择Debugger，将Debug type设置为“Dual(ArkTS/JS + Native)”。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/9HaHdmozTnWBPfvLxTVa3A/zh-cn_image_0000002821823677.png)
 



- 代码调试执行到ArkTS调用C++方法处，点击Step Into可以进入到对应的C++方法的第一行代码处。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/GZ0aggMlQWqWkRZRDPiBdg/zh-cn_image_0000002793023728.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/NgZGjZf6Rzq7xhnlwpehHw/zh-cn_image_0000002793023724.png)
 



- 进入到C++代码后，可以从左下角Frames区域查看C++的调用栈，如需查看对应的ArkTS调用栈，在Frames区域中单击鼠标右键，勾选Show ArkTS Stack Frame。点击调用栈可以跳转到对应的代码行。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/n6R7O9ZfSfau6ylWKL2DQg/note_3.0-zh-cn.png) 

从DevEco Studio 6.0.0 Beta3版本开始，支持查看ArkTS变量，其他变量相关的操作暂不支持。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/B7pH3tiLSnOJIJn697TKdw/zh-cn_image_0000002792863766.png)
 



- ArkTS调用C++方法之后的代码存在断点时，点击Resume可以回到下一个ArkTS断点处，继续进行ArkTS代码调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/BGvSrOOhQoOMkEC02_6xng/zh-cn_image_0000002821823675.png)
