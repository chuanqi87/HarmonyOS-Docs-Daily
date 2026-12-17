[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-profiler-session)

[]()[]()  
# 会话区
 

DevEco Profiler左侧为会话区，分为两个部分：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/AdpwH8bzTXa2rdu0dARhQQ/zh-cn_image_0000002820680955.png)
 
① 调优目标选择区域：选择被调优的设备、应用包及应用进程作为后续调优会话的分析对象。
 
② 会话列表区域：记录当前已创建的调优分析会话，每一个会话都会包含：会话的名称、会话当前状态、会话对应的录制时长信息。单击列表中的会话后，界面右侧数据区将显示其数据内容。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/6rhhBU66RkG7I4fyjEszgA/note_3.0-zh-cn.png) 

会话录制完成出现![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/HGoevLLRQXOre2T_C3w3fg/zh-cn_image_0000002820720959.png)图标，表示数据处于解析状态，请耐心等待解析完成。
 

 

- 创建会话：点击会话列表![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/oQkFWH1SSRmhNCpzpeR1xQ/zh-cn_image_0000002791841022.png)图标，在弹窗中选中任意模板，点击下方新建会话按钮，即可创建出一个全新的会话。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/P9JIR4bgQnGB5LFOWCJKxw/zh-cn_image_0000002820720957.png)
 

- 数据导入：单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/L1FycM3aS9GbvmVh9fTQ7g/zh-cn_image_0000002792000996.png)图标选择.insight文件，即可导入历史数据。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/Rwe11qHbSuazHqv7gKcrgQ/zh-cn_image_0000002820720961.png)
 

- 数据导出：待数据解析完成后，会话便会进入数据展示状态，将数据可视化展示到右侧的数据区中。此时可以点击会话面板中出现的数据导出按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/ePmYQrmpTkeb18bho_z2AA/zh-cn_image_0000002792000992.png)，将录制到的数据导出到本地进行保存，借助这个能力，开发者可以方便地在团队内共享录制到的性能数据，也可以防止采集到的性能数据丢失。
