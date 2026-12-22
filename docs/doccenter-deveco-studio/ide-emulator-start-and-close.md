[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-start-and-close)

[]()[]()  
# 启动和关闭模拟器
 

在设备管理器页面，单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/VhtUU6bpQcW-iTYsj14QfQ/zh-cn_image_0000002838709789.png)即可启动模拟器。模拟器启动时会默认携带之前运行时的用户数据，包括用户上传的文件，安装的应用等。如果是新创建的模拟器，则不会携带用户数据。如果想清除之前运行时的用户数据，点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/NOsUm3jBRZaIacpUJTTNQQ/zh-cn_image_0000002838709779.png) > Wipe User Data。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/IA5WTk0UTU-IKOijXxXR4w/zh-cn_image_0000002838589779.png)
 

 
从DevEco Studio 6.1.0 Beta1版本开始，如果创建模拟器时选择热启动，则启动模拟器时会加载上次关闭时保存的快照，启动后会恢复至上次关闭时的状态。热启动后，多屏状态会恢复为单屏状态。
 
从26.0.0版本开始，如果热启动后出现异常，可点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/XI4zeTmNS4CTCOB8nQZjtw/zh-cn_image_0000002838709801.png) > Cold Boot，本次将以冷启动方式启动模拟器，并且会保留之前的用户数据，关闭模拟器时仍会保存快照。
 
例如推包运行后关闭模拟器，再次启动时会显示在上次运行的界面。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/iojIcuBzQLm03kvwLgyU4Q/zh-cn_image_0000002838709795.png)
 
在模拟器运行期间，可以点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/pZ_Vq1W3QYOKVWQZSJfYAg/zh-cn_image_0000002838709797.png) > Show on Disk显示模拟器在本地生成的用户数据。点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/DV4AiiRrTDuOUgEWD344zA/zh-cn_image_0000002838589785.png) > Generate logs可以生成模拟器自启动到此刻的所有日志信息。想要关闭运行中的模拟器，可以在设备管理器页面点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/G3B06fVDRUWWjXfhtaIVaA/zh-cn_image_0000002838589751.png)，或者点击模拟器工具栏上的关闭按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/BM6EcUrjQbW4yss2rB72bg/zh-cn_image_0000002838709767.png)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/kt4j-Z7US4SptKlvJSvh6g/zh-cn_image_0000002838589781.png)
 
模拟器关闭后，点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/yoFpKwVyReer1bdRet0txA/zh-cn_image_0000002810429846.png) > Delete可以删除模拟器，并清除模拟器的用户数据和配置信息。
