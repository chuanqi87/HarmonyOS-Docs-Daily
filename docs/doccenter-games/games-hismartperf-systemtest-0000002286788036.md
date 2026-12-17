[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-systemtest-0000002286788036)

[]()[]()  
# 整机测试
 

[RS树可视化展示](#section182307571364)、[多应用内存测试](#section11284462518)和[设备日志查看](#section51161733666)功能，可帮助您进一步进行整机测试，定位图形渲染、内存占用等问题。
 
[]()[]()
#### 可视化展示RS树

RS树可视化展示功能，可以帮助您直观地了解渲染树结构以及各节点属性，方便您进行问题定位与应用调试。
 

- 在主界面左侧选择“整机测试 > RS树可视化展示”，进入RS树可视化展示页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/g5TQqVXNTaW-A5sVtIKE6g/zh-cn_image_0000002780675870.png)
 

- 根据可视化展示需要，执行对应操作。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/XTNh1da3S923kFjkIS9Nsw/zh-cn_image_0000002348294376.png)
 

 
 
[]()[]()
#### 采集多应用内存数据


- 在设备中分别打开对应的应用，同时确保打开的多个应用可以在后台稳定地运行。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/h46FoZyGTOCsOEJTb2rcRg/note_3.0-zh-cn.png) 

建议单次测试内存的手机应用不超过5个。
 

 

- 打开性能调优工具，在主界面左侧菜单选择“整机测试 > 多应用内存测试”。

- 在左侧框中填写手机中已打开的应用包名，完成后点击中间的“开始测试”。测试过程中，您可以有针对性的操作应用的使用场景，例如常用功能模块，典型游戏场景。若想停止测试，点击中间的“停止测试”。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/NzKd26DyQdyWin5Y2xckDw/note_3.0-zh-cn.png) 

建议内存测试时间不超过30分钟。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/xf-kTunFT5W4YKcULWUoIg/zh-cn_image_0000002810115459.png)
 

- 停止测试后，您可在右侧框中查看应用内存的使用概况。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/YGsXjNODTr-yas4E_Fxc1w/zh-cn_image_0000002348294392.png)
 

 
 
[]()[]()
#### 查看设备日志

您可以在HiSmartPerf-Editor工具中查看到已连接设备的日志信息，包含系统日志、Crash日志以及Anr信息。
 

- 在主界面左侧选择“整机测试 > 设备日志”进入日志列表页面，点击右上角“获取最新日志”，获取设备最新日志数据。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/s0GP6Vx-Q46ecXzkw5xz7g/zh-cn_image_0000002780835836.png)
 

- 在左侧列表中，您可查看已获取的“系统日志”、“Crash日志”及“Anr信息”相关文件。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/BAiH_TJzSyeaWOBdTBS9Hw/zh-cn_image_0000002348294380.png)
