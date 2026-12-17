[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-start-and-close)

[]()[]()  
# 启动和关闭模拟器
 

在设备管理器页面，单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/ugQ0a7joSmqO2O79_LXv6w/zh-cn_image_0000002793022068.png)即可启动模拟器。模拟器启动时会默认携带之前运行时的用户数据，包括用户上传的文件，安装的应用等。如果是新创建的模拟器，则不会携带用户数据。如果想清除之前运行时的用户数据，点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/HGpL66uKTCu5WJ3E10GQYw/zh-cn_image_0000002821741961.png) > Wipe User Data。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/N3aM8UchQF-2_RqifDPg4w/zh-cn_image_0000002821741971.png)
 

 
从DevEco Studio 6.1.0 Beta1版本开始，如果创建模拟器时选择热启动，则启动模拟器时会加载上次关闭时保存的快照，启动后会恢复至上次关闭时的状态。热启动后，多屏状态会恢复为单屏状态。
 
从26.0.0版本开始，如果热启动后出现异常，可点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/L-CoGeW8Rn68qLWwa9kVyw/zh-cn_image_0000002792862060.png) > Cold Boot，本次将以冷启动方式启动模拟器，并且会保留之前的用户数据，关闭模拟器时仍会保存快照。
 
例如推包运行后关闭模拟器，再次启动时会显示在上次运行的界面。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/vtCG2cHLRuGKCR7gajLH2A/zh-cn_image_0000002821741993.png)
 
在模拟器运行期间，可以点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/j-FmiFvdSLmLPuBPW8yobw/zh-cn_image_0000002793022030.png) > Show on Disk显示模拟器在本地生成的用户数据。点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/9U4CdvhISE66LvusjHPpKQ/zh-cn_image_0000002821822015.png) > Generate logs可以生成模拟器自启动到此刻的所有日志信息。想要关闭运行中的模拟器，可以在设备管理器页面点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/RKcB3g4RS7WaaCK1NHyUFA/zh-cn_image_0000002821742001.png)，或者点击模拟器工具栏上的关闭按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/bomNXpa2SD6FxsduIvv3MQ/zh-cn_image_0000002793022048.png)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/eodj2UhqSVa11YPfWh61Xg/zh-cn_image_0000002792862098.png)
 
模拟器关闭后，点击Actions > ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/H4w7p4iZQw6X81h-juoIEQ/zh-cn_image_0000002792862146.png) > Delete可以删除模拟器，并清除模拟器的用户数据和配置信息。
