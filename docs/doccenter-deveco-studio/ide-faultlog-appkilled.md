[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-faultlog-appkilled)

[]()[]()  
# 查看App Killed（应用终止）日志
 

从DevEco Studio 6.0.2 Beta1版本开始，提供AppKilled窗口，用于查看设备上应用终止的相关信息，包括应用异常退出的时间、进程名、是否前台应用、异常退出原因，点击recordId可以查看详细的FaultLog信息。
 
如需对问题进行排查处理，请参考[App Killed（应用终止）检测](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/appkilled-guidelines)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/gdVSMD-nTratQIj5kotc7Q/note_3.0-zh-cn.png) 

2in1、Tablet设备不支持查看APP_INPUT_BLOCK和THREAD_BLOCK_6S类型的数据。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/m_XJUJWzS26u0h2ESZZMVA/zh-cn_image_0000002821743511.png)
 
支持按设备、应用和异常原因对信息进行过滤。从26.0.1版本开始，新增按类型批量过滤和按时间范围过滤。将不同的异常退出原因分为三大类，用户主动行为类、系统管理类和应用异常/崩溃类，点击大类名称可以全选该类别下的所有类型，默认会选择系统管理类和应用异常/崩溃类。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/tQQo71cFRFKyLrhDL_Rtdw/zh-cn_image_0000002792863608.png)
 
当设备产生新的异常退出记录时，DevEco Studio会弹出消息提示框，点击Jump to Log即可跳转至AppKilled窗口查看。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/u-B0nPaDQX2MXBY73KbcaA/zh-cn_image_0000002821743515.png)
