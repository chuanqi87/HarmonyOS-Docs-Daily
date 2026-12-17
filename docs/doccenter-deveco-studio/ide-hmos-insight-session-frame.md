[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-insight-session-frame)

[]()[]()  
# Frame分析
 

[]()[]()
#### 功能介绍

开发应用或元服务过程中，如果发现有表单滑动不顺畅、页面交互延迟、动效不流畅等卡顿现象时，可以使用DevEco Profiler提供的Frame场景分析能力，录制卡顿过程中的关键数据并进行分析，从而识别出导致卡顿丢帧的原因。
 
 
Frame模板支持的泳道包括：Frame、Callstack、CPU Core、Process。本文介绍Frame、CPU Core、Process泳道，Callstack泳道的介绍请参考[基础耗时分析：Time分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-insight-session-time)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/5cYyF5DATG23K_j2Q_12-w/note_3.0-zh-cn.png) 

卡顿丢帧分析前，需创建Frame分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-deep-recording)，或在会话区点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/2IYxAUSuRPmeEUquWNjZxg/zh-cn_image_0000002791841194.png)图标，导入历史数据。
 

 
[]()[]()
#### 查看GPU使用情况

Frame泳道显示当前设备的GPU的使用率，将其展开，子泳道显示渲染服务（Render Service）侧帧数据和App侧帧数据。
 
在带有RS Frame和App Frame标签的泳道中，正常完成渲染的帧显示为绿色，出现卡顿的帧显示为红色。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/BMqTlW0qSTi3SjzdK9elWA/note_3.0-zh-cn.png) 


- 一帧的绘制，一般需要由App侧提交渲染到Render Service侧，然后Render Service侧再提交给硬件进行合成渲染，因此App侧的帧和Render Service侧的帧存在关联的情况。并且可能多个APP侧的帧/同一APP侧的多个帧提交到同一个Render Service侧帧上，出现帧之间的一对多的关联情况。

- 一帧绘制的期望耗时，与fps的大小有关，一般情况下fps为60，对应的Vsync周期为16.6ms，即App侧/Render Service侧的帧耗时，一般需要在16.6ms以内。App侧帧/Render Service侧帧判断卡顿的标准为帧的实际结束时间晚于帧的期望结束时间。

 

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/hGU2_SkLQvWjGuYp_LtOqw/zh-cn_image_0000002820721137.png)
 
 
[]()[]()
#### 查看指定时间段内所有进程的Frame数据统计信息


- 在时间轴上拖拽鼠标选定要查看的时间段。

- 框选Frame主泳道。
窗口下方的Statistics区域中会以进程为维度对选定时间段内的Frame信息进行统计，包括卡顿率、卡顿次数、最大连续卡顿次数、最大卡顿耗时、平均卡顿耗时以及平均正常耗时等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/AeQwX4aPSxujbA5pJISniA/zh-cn_image_0000002791841196.png)
 

- 点击Statistics列表中任一进程的跳转按钮，在Frame List区域将展现该进程对应的Frame列表。体现各帧的起始时间、总耗时、GPU耗时以及卡顿丢帧类型。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/L8s9OpUpRhCQzZ9ruytzLg/zh-cn_image_0000002820681133.png)
 

- 单击Frame List列表中任意一帧，右侧的More区域中会显示该帧更多关键信息。在获取该帧的预期起始时间、预期持续时间之外，您可以单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/DwzDQtHGREaldRGatFgdZw/zh-cn_image_0000002792001168.png)跳转至关联的切片。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/nLMDjMrYTKyyjgxe6u6o6A/zh-cn_image_0000002792001170.png)
 

 
 
[]()[]()
#### 查看指定时间段内指定进程的Frame数据统计信息


- 在时间轴上拖拽鼠标选定要查看的时间段。

- 展开Frame主泳道，选择要观察的带App Frame或带RS Frame标签的子泳道。


窗口下方的Details区域中会显示选定时间段内的RS帧统计信息列表，体现各帧的起始时间、总耗时、GPU耗时以及卡顿丢帧类型。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/yxf3udrwRXiJKLtNPnzQYQ/zh-cn_image_0000002820721125.png)
 



- 单击列表中任意一帧，右侧的More区域中会显示该帧更多关键信息。在获取该帧的预期起始时间、预期持续时间之外，您可以单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/S4bMUHSjTuie2V8zLhcfeg/zh-cn_image_0000002820681127.png)跳转至关联的切片。

 
 
[]()[]()
#### 查看指定Frame信息

展开Frame主泳道，选择带App Frame或带RS Frame标签的子泳道，该泳道图区域上方是耗时最长的非UI函数，下方是UI主线程泳道。将鼠标悬浮在任意帧上，会冒泡显示该帧的Jank信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/B4BR8RKpRlqR3ck8681OuQ/zh-cn_image_0000002792001172.png)
 
窗口下方的Frame区域中会显示选定帧的关键信息，如VSync编号、开始时间、App应用侧持续时间、App应用侧业务逻辑耗时、Render Service侧持续时间、GPU持续时间、总持续时间、卡顿丢帧类型以及可能出现卡顿的原因等。在带App Frame标签的子泳道中，Non UI区域中会显示非UI耗时最大的函数，如开始时间、结束时间、持续时间，函数名等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/Dg9e9yxVSeC74_G1bwBNkA/note_3.0-zh-cn.png) 


- 在选定观察对象后，DevEco Profiler会自动关联与其相关的切片，用箭头连接。

- 如果该帧是由于超出期望结束时间引起的，则显示两条线，对应期望开始时间（Expected Start）和期望结束时间（Expected End），用于关联分析同一时刻Trace或者函数采样信息。

- 卡顿丢帧类型（Jank Type）：No Jank（不卡顿）、AppDeadlineMissed（App侧的卡顿）、RenderDeadlineMissed（Render Service侧的卡顿）。

 

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/uy-ehQ_2RJ-fF0UkFL2efQ/zh-cn_image_0000002820681129.png)
 
[]()[]()
#### 查看帧率统计信息


- 展开Frame泳道，框选一段数据。

- 带App Frame和RS Frame标签的子泳道会出现FPS标记，展示当前框选范围内的帧率统计信息。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/Pn-aMvQdT0CGiyafW8bhqQ/zh-cn_image_0000002820681131.png)
 



- 在带RS Frame标签的子泳道中打开筛选出ArkWeb数据开关，筛选过滤出包含ArkWeb帧的数据。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/OrEBOlUCTzmI-AQdM1jQnw/zh-cn_image_0000002791841184.png)
 



 
 
[]()[]()
#### 查看各CPU使用情况


- CPU Core泳道显示当前选择调优应用或元服务的CPU的使用率，在泳道右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/ZpobH36iTz2x7QBxkm1iRw/zh-cn_image_0000002820681123.png)图标下拉列表中选择显示内容：

- Slice and Frequency：每个子泳道包含时间片和频率两部分，时间片显示占用该CPU核心的进程、线程。

- Usage and Frequency：每个子泳道包含CPU核心使用率和频率两部分。

 
框选主泳道，可对所选时间段内的CPU使用情况进行汇总统计，可查询多时间片的进程维度统计信息、线程维度状态统计信息、线程状态统计信息、状态分类统计信息，以及所有时间片的数据统计信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/bTsTtPWXQhWRT4Ra81Q9qQ/zh-cn_image_0000002820721135.png)
 

- 将其展开，子泳道显示各CPU核心调度信息、各CPU核心频率信息以及各CPU核心使用率信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/aom1Y7lZSp--H-zpSz5Ecw/note_3.0-zh-cn.png) 

将鼠标悬浮在某时间片上时，能够置灰非同进程时间片，通过此方法可以确定时间片的关联性。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/GTFnG-zJRZ2Q3meZdBr3HA/zh-cn_image_0000002791841190.png)
 

- 指定时间片，查看统计信息。

- 单击某个运行状态的时间片，可查询这个时间片的基本运行信息及调度时延信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/IFEWiXe-QNWibk4dkZzRGA/zh-cn_image_0000002791841188.png)
 

- 框选多个时间片，则可查询多时间片的进程维度统计信息以及所有时间片的数据统计信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/9ZacPFJZT7mW-IcGdqrKzA/zh-cn_image_0000002820681125.png)
 

- 开启查看完整调度链后，点击CPU时间片泳道的节点可以查看某一个CPU运行线程的完整唤醒调度链。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/Q1U71wA4SW6XExeF1VqkKw/zh-cn_image_0000002820721133.png)
 

 

 
 
[]()[]()
#### 查询进程详情

 
进程泳道显示进程对各CPU核心的占用情况。展开进程泳道，显示进程下的线程列表以及线程的运行状态。
 

- 单击运行状态的时间片，显示线程在该片段的运行详情，包括起始时间、持续时长、运行状态、所属进程，支持跳转到上个或者下个线程运行状态，支持跳转到唤醒线程状态等。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/cdLZ_v2XSMSQUhow6TFUVg/zh-cn_image_0000002791841192.png)
 

- 框选Thread泳道中多个运行状态的时间片，可查看此时间段内的不同运行状态的线程的统计信息，包括总耗时时长、最大耗时、最小耗时、平均耗时、处于当前状态的线程数量以及线程中的中载和重载数据统计。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/qu-QWvA9RzSASqJx1ycwrQ/note_3.0-zh-cn.png) 

中载、重载数据每100ms做一次统计，24ms < Running时长 ≤ 48ms 记为中载，Running时长大于48ms记为重载。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/hlmHiTldT36LD7jAhGcwTQ/zh-cn_image_0000002820681137.png)
 

- 框选应用进程Process主泳道，可查看此时间段内该进程下的线程并行度统计信息。并行度数据每100ms做一次统计，可以查看100ms内运行的总线程数量、各线程数并行的总时间和并行度。点选某一行，可以查看对应线程编号和运行时间段。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/S7a8t6_WR6qPBnynsnD8jQ/note_3.0-zh-cn.png) 

并行度（Parallelism）取值范围是[1, cpu核数]，数值越小代表并行度越低。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/FKQ_gRAgTR-Q-RneSd3R3A/zh-cn_image_0000002792001158.png)
 

 
[]()[]()
#### 查看Trace详情

当存在Trace任务时，可在对应的线程泳道查看到当前线程已触发的Trace任务层叠图。选择待查询的Trace。
 

- 点选泳道中的Trace片段，可查看单个Trace详情，包括名称、起始时间、持续时长、深度等。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/qGndKosBT4iuZwysJXr-9g/note_3.0-zh-cn.png) 


- 如果用户对线程进行了自定义打点，在此处亦可查看到对应的User Trace打点信息。

- 从所在线程名称可分辨当前Trace的类型，系统Trace对应的线程名称为“线程名+线程号”，User Trace对应的线程名称为“打点任务名”。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/223Xc3tJSkOze1_ZEzjJWA/zh-cn_image_0000002792001166.png)
 

- 框选多个Trace片段，可查看到Trace统计信息列表，包括Trace名称、此类Trace的总耗时、单个Trace的平均耗时、以及该时间段内该类Trace的触发次数等。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/TZwK84juRF6uvjxibQNeUQ/zh-cn_image_0000002820721139.png)
