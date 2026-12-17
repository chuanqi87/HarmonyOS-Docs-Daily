[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-start-and-close)

[]()[]()  
# 启动和关闭模拟器
 

在设备管理器页面，单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/g_iAUH25S82Uwbawd8EOnw/zh-cn_image_0000002779405122.png)即可启动模拟器。模拟器启动时会默认携带之前运行时的用户数据，包括用户上传的文件，安装的应用等。如果是新创建的模拟器，则不会携带用户数据。如果想清除之前运行时的用户数据，点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/o8RehMZHRSeP6Ybc8PTngw/zh-cn_image_0000002808764673.png) > Wipe User Data。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/yNnwgb-uRWyyFce-5W_lrQ/zh-cn_image_0000002779565078.png)
 

 
从DevEco Studio 6.1.0 Beta1版本开始，如果创建模拟器时选择热启动，则启动模拟器时会加载上次关闭时保存的快照，启动后会恢复至上次关闭时的状态。热启动后，多屏状态会恢复为单屏状态。
 
从26.0.0版本开始，如果热启动后出现异常，可点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/4qewquB5QXSJwAG5UsK-Jg/zh-cn_image_0000002779405132.png) > Cold Boot，本次将以冷启动方式启动模拟器，并且会保留之前的用户数据，关闭模拟器时仍会保存快照。
 
例如推包运行后关闭模拟器，再次启动时会显示在上次运行的界面。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/i24HZSrKRk6w1fIsHJftGg/zh-cn_image_0000002808884783.png)
 
在模拟器运行期间，可以点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/b5LUYioIQ3SrLt2gGO6fjw/zh-cn_image_0000002779565086.png) > Show on Disk显示模拟器在本地生成的用户数据。点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/4wDnt_J1SaelPFFGSh7h_w/zh-cn_image_0000002808764655.png) > Generate logs可以生成模拟器自启动到此刻的所有日志信息。想要关闭运行中的模拟器，可以在设备管理器页面点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/B-9bMwTUSNml1e6eW3FkDg/zh-cn_image_0000002779405144.png)，或者点击模拟器工具栏上的关闭按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/sQqSgZl4QFKl0BdcAnzpDQ/zh-cn_image_0000002779405130.png)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/q98d6i6CRqmbOEVp_8LLjA/zh-cn_image_0000002808884733.png)
 
模拟器关闭后，点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/jp6aXAyvRxa3RlBz55fRcA/zh-cn_image_0000002779405126.png) > Delete可以删除模拟器，并清除模拟器的用户数据和配置信息。
