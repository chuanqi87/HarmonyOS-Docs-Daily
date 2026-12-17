[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-collection-0000002321404205)

[]()[]()  
# 采集性能数据
 

[]()[]()
#### 前提条件

游戏性能调优工具已[设置采集要求](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-setting-0000002321517289)。
 
 
[]()[]()
#### 操作步骤


- 在HiSmartPerf-Editor主界面左侧导航点击“游戏性能测试”。

- 工具识别到手机设备上安装的应用后，您可以在搜索框内搜索或下拉选择待采集数据的游戏。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/0LjltRraQWKf0t4yFAW0Wg/note_3.0-zh-cn.png) 


- 若工具未识别手机安装的游戏，建议点击右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/Kv1HnSg2Sbi-0ogOPNu1FA/zh-cn_image_0000002348453780.png)实时刷新。

- 设备支持点击右下方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/o5fVxrNiSWiz3U7N12QAfQ/zh-cn_image_0000002382174181.png)开启手机投屏。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/lOsx37NEQD2dLGZNfmr7EA/zh-cn_image_0000002780650596.png)
 

- 点击“启动”，手机自动启动对应的游戏后，您可以手动进入到特定的游戏场景。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/BTjaAM9OS4OFbtIknFjGlw/zh-cn_image_0000002487500885.png)
 

- 确保启动状态为“测试中”，点击“![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/Z0DgxdcHS2icXl1ERTSVtA/zh-cn_image_0000002348294012.png)记录数据”即可开始采集游戏数据。如需采集当前运行的不同进程的性能数据，点击进程下拉框，选择不同进程（默认为Main process）即可切换。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/aZUYoZSjTn2VxebfUk1VRA/note_3.0-zh-cn.png) 


- 测试过程中如需抓帧，点击“抓帧”按钮即可开始抓取，显示抓帧完成后，可点击“查看帧文件”进行查看及分析。

- 查看帧文件需[测试设备连接Graphics Profiler工具](https://developer.huawei.com/consumer/cn/doc/Tools-Guides/frame-capture-0000001050701440#section53031221124)。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/atSA0tbtTeiWPubQcbrAqA/zh-cn_image_0000002454421146.png)
 

- 采集数据的过程中，您需在手机上进行游戏操作。若想停止采集，请手动点击“![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/HYr9Xuv-RJW9Zx5nuLXUjQ/zh-cn_image_0000002382174205.png)保存数据”结束。若想结束测试，请手动点击“测试中”结束。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/h1vV2w-lQBqsJvhIOyXUNQ/note_3.0-zh-cn.png) 


- 在生成测试报告的过程中请保持手机和工具的连接顺畅，否则报告可能会生成失败。

- 建议单次采集时长不超过30分钟，否则可能因为数据量过大造成报告生成失败。

- 采集实时数据的过程中可监控数据变化，采集后台数据的过程中则无法查看数据变化及其测试报告。

- 在测试过程中，您可以随时点击记录数据和保存数据来生成测试报告。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/7gKyZ_yLQQew2fitmPWZjg/zh-cn_image_0000002487420857.png)
 

- 若[通用设置](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-setting-0000002321517289#section54291923471)的测试报告保存设置为自动保存/自动上传，采集到的数据项和游戏截图将自动保存至本地并自动上传至云端。若设置为询问保存/询问上传，您可以在弹出的“保存设置”窗口中决策是否保存至本地或上传至云端。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/1KLiiyJlS-anlBrkDZhh-A/zh-cn_image_0000002382174189.png)
