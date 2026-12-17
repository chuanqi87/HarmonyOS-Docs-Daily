[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-cpu)

[]()[]()  
# CPU活动分析
 

[]()[]()
#### 功能介绍

 
开发者可使用DevEco Profiler的CPU场景调优分析，在应用或元服务运行时，实时显示CPU使用率和线程的运行状态，了解指定时间段内的CPU资源消耗情况，查看系统的关键打点（例如图形系统打点、应用服务框架打点等），进行更具针对性的优化。
 
CPU模板支持的泳道包括：Energy、CPU Core、Process。本文介绍CPU Core、Process泳道，Energy泳道的详细信息请参考[能耗诊断：Energy分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-energy)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/ry2V1TmxSOaAem7mrHlNQA/note_3.0-zh-cn.png) 

任务分析前，需创建CPU分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)，或在[会话区](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-session)选择Open File，导入历史数据。
 

 
[]()[]()
#### 查看各CPU使用情况


- CPU Core泳道显示当前选择调优应用或元服务的CPU的使用率，在泳道右侧options下拉列表中选择显示内容：



- Slice and Frequency：每个子泳道包含时间片和频率两部分，时间片显示占用该CPU核心的进程、线程。

- Usage and Frequency：每个子泳道包含CPU核心使用率和频率两部分。

 
框选主泳道，可对所选时间段内的CPU使用情况进行汇总统计，可查询多时间片的进程维度统计信息、线程维度状态统计信息、线程状态统计信息、状态分类统计信息，以及所有时间片的数据统计信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/XEXjeGAoSpix5rLBDyHIHQ/zh-cn_image_0000002808766625.png)
 



- 将其展开，子泳道显示各CPU核心调度信息、各CPU核心频率信息以及各CPU核心使用率信息。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/Fb3y57K2TlKQxuVqgPoCyA/note_3.0-zh-cn.png) 

将鼠标悬浮在某时间片上时，能够置灰非同进程时间片，通过此方法可以确定时间片的关联性。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/W436Tnf1TRGTVYGkB5I_SQ/zh-cn_image_0000002779567040.png)
 

 



- 指定时间片，查看统计信息。



- 单击某个运行状态的时间片，可查询这个时间片的基本运行信息及调度时延信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/HWeL8fMkT3uQlFfNHKsXlg/zh-cn_image_0000002779407068.png)
 

- 框选多个时间片，则可查询多时间片的进程维度统计信息以及所有时间片的数据统计信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/5EHVP-UyTqG1qhaSjy_qXg/zh-cn_image_0000002808886707.png)
 

- 开启"View Integrated Scheduling Chain"后，点击CPU时间片泳道的节点可以查看某一个CPU运行线程的完整唤醒调度链。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/LEbKvbzkQwGTNJP5gzw-Fw/zh-cn_image_0000002808886705.png)
 

 

 



 
 
[]()[]()
#### 查询进程详情

单击工具控制栏中的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/Tmn_d7DZT3Svg-wLhCV2yw/zh-cn_image_0000002808766629.png)按钮，可以设置是否为精简模式。精简模式下，trace数据量将大幅减少，主要采集当前进程、大桌面进程和render_service进程的trace数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/NIC-DpxNSLCL3Jb5Ab-8nw/zh-cn_image_0000002808886709.png)
 
进程泳道显示进程对各CPU核心的占用情况。展开进程泳道，显示进程下的线程列表以及线程的运行状态。

- 单击运行状态的时间片，显示线程在该片段的运行详情，包括起始时间、持续时长、运行状态、频率、线程优先级、所属进程、所属线程、上一运行状态、下一运行状态、唤醒线程，支持跳转到上个或者下个线程运行状态，支持跳转到唤醒线程状态等。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/j0bXjboJQoCNflUOTelsyA/zh-cn_image_0000002808766623.png)
 

- 框选Thread泳道中多个运行状态的时间片，可查看此时间段内的不同运行状态的线程的统计信息，包括总耗时时长、最大耗时、最小耗时、平均耗时、处于当前状态的线程数量以及线程中的中载和重载数据统计。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/B__laklORkGCUojxhpegCw/note_3.0-zh-cn.png) 

中载、重载数据每100ms做一次统计，24ms < Running时长 ≤ 48ms 记为中载，Running时长大于48ms记为重载。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/xLTBF7HTRYG3lsRnlg3NtQ/zh-cn_image_0000002779567048.png)
 

- 框选应用进程Process主泳道，可查看此时间段内该进程下的线程并行度统计信息。并行度数据每100ms做一次统计，可以查看100ms内运行的总线程数量、各线程并行的总时间和并行度。点选某一行，可以查看对应线程编号和运行时间段。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/e4Zye70FRBOmUIYZu2dxuw/note_3.0-zh-cn.png) 

并行度（Parallelism）取值范围是[1,CPU核数]，数值越小代表并行度越低。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/akW1YoimSd6P8d-Fo-QU7w/zh-cn_image_0000002808766627.png)
 

 
 
 
[]()[]()
#### 查看Trace详情

当存在Trace任务时，可在对应的线程泳道查看到当前线程已触发的Trace任务层叠图。选择待查询的Trace。

- 点选泳道中的Trace片段，可查看单个Trace详情，包括名称、所属进程、所属线程、起始时间、持续时长、深度等。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/_scWff7SSv2TS89HbhE4gg/note_3.0-zh-cn.png) 


- 如果用户对线程进行了自定义打点，在此处亦可查看到对应的User Trace打点信息。

- 从所在线程名称可分辨当前Trace的类型，系统Trace对应的线程名称为“线程名+线程号”，User Trace对应的线程名称为“打点任务名”。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/95UzE_dWSmKtaZkRnoV-VQ/zh-cn_image_0000002808886703.png)
 

- 框选多个Trace片段，可查看到Trace统计信息列表，包括Trace名称、此类Trace的总耗时、单个Trace的平均耗时、以及该时间段内该类Trace的触发次数等。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/8YI-XbmzQuW7VtX8oNV5SQ/zh-cn_image_0000002808766621.png)
