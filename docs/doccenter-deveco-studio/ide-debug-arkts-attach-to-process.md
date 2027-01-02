[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-attach-to-process)

[]()[]()  
# 等待调试
 

开发者可以通过将某个应用设置为“等待调试模式”，需要调试时拉起应用，即可快速进入调试状态。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/rvKsokpPQYGla1VASufLfQ/note_3.0-zh-cn.png) 


- 应用设置为“等待调试模式”后，此时如果启动debug调试，将会取消当前的等待调试模式。

- 设置“等待调试模式”前，需要将应用安装到设备上。

 

 
[]()[]()
#### 操作步骤


- 在设备选择框中选择调试的设备，并点击Run > Attach to Process by Name。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/CyBSV8lRTWWnZ5FYfPEj1g/zh-cn_image_0000002821743883.png)
 



- 选择需要设置为“等待调试模式”的应用（默认为当前工程），选择调试类型，点击Attach，即可将该应用设置为“等待调试模式”。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/vBY11gQ8SFyO5t5hqR2EnA/zh-cn_image_0000002821823887.png)
 
此时DevEco Studio底部会显示一个等待进度条，在应用被拉起之前，一直处于等待状态。可通过进度条右侧的取消按钮进行取消。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/61xYZsgUTLq8UM0hsCElgw/zh-cn_image_0000002792863980.png)
 



- 拉起设备端应用，此时将会进入调试。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/XUaiq7iiRv-zplZ0S98qJw/zh-cn_image_0000002793023942.png)
