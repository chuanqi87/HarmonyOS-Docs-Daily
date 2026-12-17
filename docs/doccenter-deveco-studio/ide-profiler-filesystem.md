[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-filesystem)

[]()[]()  
# IO耗时：FileSystem分析
 

[]()[]()
#### 功能介绍

应用在开发过程中，可能因为线程频繁切换、磁盘负载高等情况导致文件系统IO耗时问题。从26.0.0版本开始，DevEco Profiler新增FileSystem模板，可以结合应用逻辑IO和物理IO的读写耗时、整机（设备上所有应用）逻辑IO和物理IO的读写耗时等情况，定位IO耗时问题。
 
FileSystem模板支持的泳道包括：APP Name IO、File System IO、Callstack、Frame。本文介绍APP Name IO、File System IO泳道，其他泳道的详细信息请参考对应模板内容。
 

- Callstack泳道的介绍请参考[基础耗时：Time分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-time)。

- Frame泳道的介绍请参考[Frame分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-frame)。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/tSD6paxNSNWGJPWLDfoy_g/note_3.0-zh-cn.png) 


- 任务分析前，需创建FileSystem分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)，或在[会话区](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-session)选择Open File，导入历史数据。

- 仅应用触发逻辑IO读写时，Callstack泳道才会采集数据。

 

 
 
[]()[]()
#### 约束与限制

仅支持2in1设备。
 
 
[]()[]()
#### 查看应用IO耗时

APP Name IO泳道显示调测应用的逻辑读、逻辑写、物理读写的累计次数和字节数，具体统计项如下。默认显示所有的统计项，如需取消查看某项数据，可在APP Name IO泳道的右上角取消勾选。
 

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/X6Zjvz5CSeOQyAyhfYhO3w/zh-cn_image_0000002779406854.png)Logical Write Bytes：逻辑写的累计次数和字节数。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/iEsKe4RzSzmOSOgfweq5sQ/zh-cn_image_0000002808766421.png)Logical Read Bytes：逻辑读的累计次数及字节数。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/AuEqwjX8TdGmOOTcPOIUdQ/zh-cn_image_0000002808766415.png)Physical Write/Read Bytes：物理读写的累计次数和字节数。

 

 
框选APP Name IO主泳道，通过Statistics区域和Details区域查看选定时间段内的统计数据。

- Statistics区域：以进程维度展示了选定时间段内IO的统计数据，包括进程信息、IO类型、累计次数、累计字节数、最小时延、最大时延、平均时延、平均方差时延。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/k-HqQmHrR9SPSe9NgrJ-HA/zh-cn_image_0000002808886497.png)
 

- Details区域：展示详细的IO数据，包括开始时间、进程信息、线程信息、IO类型、单次时延、单次字节数。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/8Q11FThHTbCvkfzGwfzkjQ/zh-cn_image_0000002779566830.png)
 

 
 

 
主泳道包括Logical Writes、Logical Reads、Physical Writes/Reads三条子泳道。Logical Writes展示应用逻辑写的详细数据，Logical Reads展示应用逻辑读的详细数据，Physical Writes/Reads用于展示应用物理读写的详细数据。通过点选子泳道中的条块或框选子泳道，查看特定的统计数据。
 

- 点选子泳道中的条块，Slice Detail区域展示详情数据，包括IO的开始时间、所属进程、所属线程、类型、单次时延、单次字节数。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/IJs_X7k9TiiRtIzmsDEj9w/zh-cn_image_0000002808886505.png)
 

 

- 框选子泳道，Details详情区查看选定时间段内的详细数据，包括IO的开始时间、进程信息、线程信息、类型、单次时延、单次字节数。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/vuGs1Ws8SZmFOtrGSyUV2w/zh-cn_image_0000002808766419.png)
 

 
 
[]()[]()
#### 查看整机IO耗时

File System IO泳道显示整机的逻辑读、逻辑写、物理读写累计次数和字节数，具体统计项如下。默认显示所有的统计项，如需取消查看某项数据，可在File System IO泳道的右上角取消勾选。
 

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/Vh1lv6aGSw2xdz0Q6J4ESA/zh-cn_image_0000002808886501.png)Logical Write Bytes：逻辑写的累计次数和字节数。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/TCcNrl4_RKCtYD0aKO1rpQ/zh-cn_image_0000002779406860.png)Logical Read Bytes：逻辑读的累计次数和字节数。

- ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/4-4UZI4gQvukkimo75rs2g/zh-cn_image_0000002779406852.png)Physical Write/Read Bytes：物理读写的累计次数和字节数。

 
主泳道包括Logical Writes、Logical Reads、Physical Writes/Reads三条子泳道。Logical Writes子泳道展示整机逻辑写的详细数据，Logical Reads子泳道展示整机逻辑读的详细数据，Physical Writes/Reads子泳道展示整机物理读写的详细数据。
 

 
框选File System IO主泳道或子泳道，Statistics区域以进程维度展示选定时间段内的IO统计数据，包括进程信息、IO类型、次数、字节数、最小时延、最大时延、平均时延、平均方差时延。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/u_uTYS2oTPWbx2ws0-KwuA/zh-cn_image_0000002808766417.png)
 

 
单击主泳道或子泳道的Statistics区域中任意一行，右侧More区域中会显示详情数据，包括IO的开始时间、线程信息、单次时延、单次字节数。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/mNsTF_e-RLKJoz_0FkMkNw/zh-cn_image_0000002808886499.png)
 

 
点选子泳道中的条块，展示条块对应时间区域的整机IO聚合数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/5xpXp3BdSUyJZpZTXLsiqA/zh-cn_image_0000002779566840.png)
