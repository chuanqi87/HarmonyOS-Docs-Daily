[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-insight-session-frame)

[]()[]()  
# Frame分析
 

[]()[]()
#### 功能介绍

开发应用或元服务过程中，如果发现有表单滑动不顺畅、页面交互延迟、动效不流畅等卡顿现象时，可以使用DevEco Profiler提供的Frame场景分析能力，录制卡顿过程中的关键数据并进行分析，从而识别出导致卡顿丢帧的原因。
 
 
Frame模板支持的泳道包括：User Events、Frame、ArkTS Callstack、Callstack、CPU Core、Process。本文介绍User Events、Frame、CPU Core、Process泳道，ArkTS Callstack、Callstack泳道的介绍请参考[基础耗时分析：Time分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-insight-session-time)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/Q8RFAzD0SXGL-TQNM6YJvQ/note_3.0-zh-cn.png) 

卡顿丢帧分析前，需创建Frame分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-deep-recording)，或在会话区点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/5bzJ08ExQcCkF_38oWgnpg/zh-cn_image_0000002810167094.png)图标，导入历史数据。
 

 
[]()[]()
#### 查看GPU使用情况

Frame泳道显示当前设备的GPU的使用率，将其展开，子泳道显示渲染服务（Render Service）侧帧数据和App侧帧数据。
 
在带有RS Frame和App Frame标签的泳道中，正常完成渲染的帧显示为绿色，出现卡顿的帧显示为红色。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/g2nmtKeITS2WpGNybv-TXg/note_3.0-zh-cn.png) 


- 一帧的绘制，一般需要由App侧提交渲染到Render Service侧，然后Render Service侧再提交给硬件进行合成渲染，因此App侧的帧和Render Service侧的帧存在关联的情况。并且可能多个APP侧的帧/同一APP侧的多个帧提交到同一个Render Service侧帧上，出现帧之间的一对多的关联情况。

- 一帧绘制的期望耗时，与fps的大小有关，一般情况下fps为60，对应的Vsync周期为16.6ms，即App侧/Render Service侧的帧耗时，一般需要在16.6ms以内。App侧帧/Render Service侧帧判断卡顿的标准为帧的实际结束时间晚于帧的期望结束时间。

 

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/7F1XXC9aTZisH0tsCv_z-w/zh-cn_image_0000002810167114.png)
 
 
[]()[]()
#### 查看指定时间段内所有进程的Frame数据统计信息


- 在时间轴上拖拽鼠标选定要查看的时间段。

- 框选Frame主泳道。
窗口下方的Statistics区域中会以进程为维度对选定时间段内的Frame信息进行统计，包括卡顿率、卡顿次数、最大连续卡顿次数、最大卡顿耗时、平均卡顿耗时以及平均正常耗时等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/8c4CB4nrSha0Rd01nTzEFg/zh-cn_image_0000002810327086.png)
 

- 点击Statistics列表中任一进程的跳转按钮，在Frame List区域将展现该进程对应的Frame列表。体现各帧的起始时间、总耗时、GPU耗时以及卡顿丢帧类型。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/w6OG73jdQDmV3LikPTxGOQ/zh-cn_image_0000002838367031.png)
 

- 单击Frame List列表中任意一帧，右侧的More区域中会显示该帧更多关键信息。在获取该帧的预期起始时间、预期持续时间之外，您可以单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/FCZCGOGQTN6FdOoiyK0nvA/zh-cn_image_0000002838447059.png)跳转至关联的切片。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/ykqQNHJ9RIKKtskiTPUUOw/zh-cn_image_0000002838447043.png)
 

 
 
[]()[]()
#### 查看指定时间段内指定进程的Frame数据统计信息


- 在时间轴上拖拽鼠标选定要查看的时间段。

- 展开Frame主泳道，选择要观察的带App Frame或带RS Frame标签的子泳道。


窗口下方的Details区域中会显示选定时间段内的RS帧统计信息列表，体现各帧的起始时间、总耗时、GPU耗时以及卡顿丢帧类型。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/n2ACg3XESTWgBDDXMIUUaQ/zh-cn_image_0000002810167096.png)
 



- 单击列表中任意一帧，右侧的More区域中会显示该帧更多关键信息。在获取该帧的预期起始时间、预期持续时间之外，您可以单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/pb-o8lNjRlWSHFLAAWlBCA/zh-cn_image_0000002838367037.png)跳转至关联的切片。

 
 
[]()[]()
#### 查看指定Frame信息

展开Frame主泳道，选择带App Frame或带RS Frame标签的子泳道，该泳道图区域上方是耗时最长的非UI函数，下方是UI主线程泳道。将鼠标悬浮在任意帧上，会冒泡显示该帧的Jank信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/o6XXqPiWSkq_FHLgkWxV9A/zh-cn_image_0000002838447029.png)
 
窗口下方的Frame区域中会显示选定帧的关键信息，如VSync编号、开始时间、App应用侧持续时间、App应用侧业务逻辑耗时、Render Service侧持续时间、GPU持续时间、总持续时间、卡顿丢帧类型以及可能出现卡顿的原因等。在带App Frame标签的子泳道中，Non UI区域中会显示非UI耗时最大的函数，如开始时间、结束时间、持续时间，函数名等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/V3Xl7vgnQQmMIHcmJb5O-g/note_3.0-zh-cn.png) 


- 在选定观察对象后，DevEco Profiler会自动关联与其相关的切片，用箭头连接。

- 如果该帧是由于超出期望结束时间引起的，则显示两条线，对应期望开始时间（Expected Start）和期望结束时间（Expected End），用于关联分析同一时刻Trace或者函数采样信息。

- 卡顿丢帧类型（Jank Type）：No Jank（不卡顿）、AppDeadlineMissed（App侧的卡顿）、RenderDeadlineMissed（Render Service侧的卡顿）。

 

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/gpzaK1zDSy6jhJQdBss-fQ/zh-cn_image_0000002810327094.png)
 
[]()[]()
#### 查看帧率统计信息


- 展开Frame泳道，框选一段数据。

- 带App Frame和RS Frame标签的子泳道会出现FPS标记，展示当前框选范围内的帧率统计信息。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/8wSvqwgDTR6PRWOhj2BKhQ/zh-cn_image_0000002838447021.jpg)
 



- 在带RS Frame标签的子泳道中打开筛选出ArkWeb数据开关，筛选过滤出包含ArkWeb帧的数据。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/9AdsV6ntTRu_XZe0zwfXlA/zh-cn_image_0000002838367043.jpg)
 



 
 
[]()[]()
#### 查看屏幕帧率动态变化场景下丢帧和卡顿信息

Frame泳道下新增Lost Frames和Hitch Time子泳道，用于识别和优化卡顿和丢帧问题。
 

- Lost Frames子泳道：展示当前时间段内丢帧数。Lost Frames计算出的结果，六舍七入统计取整。

- Hitch Time子泳道：展示当前时间段内卡顿时长。计算方式为渲染前后两帧的间隔减去单帧耗时，若计算结果大于单帧耗时*70%，则视为出现卡顿现象。

 

- 创建Frame模板并录制会话，如存在卡顿和丢帧现象，会在Lost Frames和Hitch Time子泳道对应时间显示矩形图。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/26OlrOuaR5Si4OZsMdnHLA/zh-cn_image_0000002838367013.jpg)
 

- 鼠标悬浮到泳道图区域某一时间点，提示信息会显示该点所属时间段内的丢帧数以及卡顿时间。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/rcORRaplRC6yFmDdMXkg0g/zh-cn_image_0000002810327074.png)
 

 
 
[]()[]()
#### 查看用户事件耗时

开发者在卡顿丢帧场景可通过User Events泳道查看用户事件，可查看用户事件开始时间、应用开始处理时间以及应用处理耗时等情况。
 

- 选择User Events泳道，在时间轴上拖拽鼠标选定要查看的时间段。

- 详情区列表给出录制时间段内用户事件详情，包括用户事件ID、事件开始时间Input Time、应用开始处理时间Processing Start、应用处理耗时Duration和事件类型User Event Type。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/b99dDlo0QnKFTbh3XbWb3w/zh-cn_image_0000002838367045.jpg)
 

- 点选User Events泳道中的条块，Slice Detail区域展示该事件的详情信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/lsepsxxZQ8WccaiTd3kv7g/zh-cn_image_0000002838447025.jpg)
 

 
 
[]()[]()
#### 查看各CPU使用情况


- CPU Core泳道显示当前选择调优应用或元服务的CPU的使用率，在泳道右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/i7FGIYI1SuiKTMNp49pX1Q/zh-cn_image_0000002838367023.png)图标下拉列表中选择显示内容：

- Slice and Frequency：每个子泳道包含时间片和频率两部分，时间片显示占用该CPU核心的进程、线程。

- Usage and Frequency：每个子泳道包含CPU核心使用率和频率两部分。

 
框选主泳道，可对所选时间段内的CPU使用情况进行汇总统计，可查询多时间片的进程维度统计信息、线程维度状态统计信息、线程状态统计信息、状态分类统计信息，以及所有时间片的数据统计信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/DBXdFB8-TciImkaw5PSlkw/zh-cn_image_0000002838367015.jpg)
 

- 将其展开，子泳道显示各CPU核心调度信息、各CPU核心频率信息以及各CPU核心使用率信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/_DyKDgeBSF24FdR9QsMBMw/note_3.0-zh-cn.png) 

将鼠标悬浮在某时间片上时，能够置灰非同进程时间片，通过此方法可以确定时间片的关联性。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/ridsm3E6QMyszNFUw3H0dA/zh-cn_image_0000002810167122.jpg)
 

- 指定时间片，查看统计信息。

- 单击某个运行状态的时间片，可查询这个时间片的基本运行信息及调度时延信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/kscTtIsvT5uWXgbOY8uSug/zh-cn_image_0000002810327106.jpg)
 

- 框选多个时间片，则可查询多时间片的进程维度统计信息以及所有时间片的数据统计信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/Uw7558trR-S-bD8tuqQdYw/zh-cn_image_0000002838447057.jpg)
 

- 开启查看完整调度链后，点击CPU时间片泳道的节点可以查看某一个CPU运行线程的完整唤醒调度链。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/1ovdbUPfQ4GDqXwb4-k9qQ/zh-cn_image_0000002838367011.jpg)
 

 

 
 
[]()[]()
#### 查询进程详情

 
进程泳道显示进程对各CPU核心的占用情况。展开进程泳道，显示进程下的线程列表以及线程的运行状态。
 

- 单击运行状态的时间片，显示线程在该片段的运行详情，包括起始时间、持续时长、运行状态、所属进程，支持跳转到上个或者下个线程运行状态，支持跳转到唤醒线程状态等。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/gaExb3ZbQTm2zLqXkbj0bQ/zh-cn_image_0000002838367047.jpg)
 

- 框选Thread泳道中多个运行状态的时间片，可查看此时间段内的不同运行状态的线程的统计信息，包括总耗时时长、最大耗时、最小耗时、平均耗时、处于当前状态的线程数量以及线程中的中载和重载数据统计。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/9g_A08qGSIiRIqZ7ebUSCA/note_3.0-zh-cn.png) 

中载、重载数据每100ms做一次统计，24ms < Running时长 ≤ 48ms 记为中载，Running时长大于48ms记为重载。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/ujDKJPb-ST6IWb8lXpycsg/zh-cn_image_0000002838367009.jpg)
 

- 框选应用进程Process主泳道，可查看此时间段内该进程下的线程并行度统计信息。并行度数据每100ms做一次统计，可以查看100ms内运行的总线程数量、各线程数并行的总时间和并行度。点选某一行，可以查看对应线程编号和运行时间段。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/4vsHt6TqTumNGKwZuOhLQg/note_3.0-zh-cn.png) 

并行度（Parallelism）取值范围是[1, cpu核数]，数值越小代表并行度越低。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/g47Xkn_cQVSL6L1s7G7rjg/zh-cn_image_0000002838367041.jpg)
 

 
[]()[]()
#### 查看Trace详情

当存在Trace任务时，可在对应的线程泳道查看到当前线程已触发的Trace任务层叠图。选择待查询的Trace。
 

- 点选泳道中的Trace片段，可查看单个Trace详情，包括名称、起始时间、持续时长、深度等。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/11j0NcFwQd-YKLgHAWSEWA/note_3.0-zh-cn.png) 


- 如果用户对线程进行了自定义打点，在此处亦可查看到对应的User Trace打点信息。

- 从所在线程名称可分辨当前Trace的类型，系统Trace对应的线程名称为“线程名+线程号”，User Trace对应的线程名称为“打点任务名”。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/PuLk6m9FTlW612zC9-eBIg/zh-cn_image_0000002838367035.png)
 

- 框选多个Trace片段，可查看到Trace统计信息列表，包括Trace名称、此类Trace的总耗时、单个Trace的平均耗时、以及该时间段内该类Trace的触发次数等。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/0HpKCyyjTVWoPMg_DATZfQ/zh-cn_image_0000002810327082.png)
