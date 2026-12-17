[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-profiler-session)

[]()[]()  
# 会话区
 

DevEco Profiler左侧为会话区，分为两个部分：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/0KPFPZa3TrGHMwwxOOoWSw/zh-cn_image_0000002798751172.png)
 
① 调优目标选择区域：选择被调优的设备、应用包及应用进程作为后续调优会话的分析对象。
 
② 会话列表区域：记录当前已创建的调优分析会话，每一个会话都会包含：会话的名称、会话当前状态、会话对应的录制时长信息。单击列表中的会话后，界面右侧数据区将显示其数据内容。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/TV2kHDlgQSa0anKpIOguYg/note_3.0-zh-cn.png) 

会话录制完成出现![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/mnS_6d7iTqOXYNaaom9nOQ/zh-cn_image_0000002827191097.png)图标，表示数据处于解析状态，请耐心等待解析完成。
 

 

- 创建会话：点击会话列表![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/XOXaW1UcTbeCs13BqWpJJQ/zh-cn_image_0000002827031143.png)图标，在弹窗中选中任意模板，点击下方新建会话按钮，即可创建出一个全新的会话。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/Zf6CelD8Sl6Lwgbg9_Iebw/zh-cn_image_0000002827191103.png)
 

- 数据导入：单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/X3ELvZ9HSW-xj5uxZ_uDfg/zh-cn_image_0000002798751174.png)图标选择.insight文件，即可导入历史数据。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/uuGyPAsIQYuIGCVsz4svBw/zh-cn_image_0000002827191101.png)
 

- 数据导出：待数据解析完成后，会话便会进入数据展示状态，将数据可视化展示到右侧的数据区中。此时可以点击会话面板中出现的数据导出按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/f-cQai4MR12k7Fv02JPIXg/zh-cn_image_0000002827191099.png)，将录制到的数据导出到本地进行保存，借助这个能力，开发者可以方便地在团队内共享录制到的性能数据，也可以防止采集到的性能数据丢失。
