[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-profiler-data)

[]()[]()  
# 数据区
 

在数据区域，DevEco Profiler提供了对性能数据的可视化呈现结果。由于每个场景化模板所提供的可视化能力各不相同，本章节对所有模板的通用能力展开介绍。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/hrJYCikMTTqbYI5p7-y8rQ/zh-cn_image_0000002791840880.png)
 
整个数据区可以分为五个区域：
 
① 工具控制栏：提供收藏、离线符号导入、泳道过滤和数据全量展示等辅助功能的管理能力。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/UlL_1gghSEWRSs23pazCAw/zh-cn_image_0000002820680817.png)：离线符号导入按钮。点击后可以导入带有调试符号表的Native库，对应的Native函数栈符号将被还原。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/iqCzl-DsRy2jzSQCpPO3YA/zh-cn_image_0000002820720841.png)：收藏泳道的隐藏/折叠按钮。激活后会隐藏/折叠收藏的泳道，高亮时展示收藏的泳道。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/XJDsaqc7QQ-MXXWUpVbC0g/zh-cn_image_0000002820680827.png)：泳道筛选按钮。点击可选择泳道进行过滤。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/5Yn1C1DPQbySEu0WkniNnQ/zh-cn_image_0000002791840896.png)：数据全量展示按钮。点击后时间轴尺度自动调整，将展示会话完整时间范围内的数据。
 
② 时间轴：提供横向时间轴，用于显示数据时间戳。
 
③ 标记栏：用于放置标记，能够帮助开发者标记时间点或时间段。
 
④ 泳道区：泳道图区域。每个场景化模板都会预置一系列泳道单元（例如上图的Memory便是一个泳道单元）。泳道单元是整个DevEco Profiler工具内，数据组织的最小独立单元，用于剖析应用某一特定维度的运行数据，每个场景化模板均是由一系列泳道单元组成，每个泳道单元都会呈现某一维度的性能数据。开发者可以查看数据随时间变化的特征，发现数据异常的时间段，支持框选时间段后在详情面板查看对应的细节。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/m1KUS06nQTyiqND7RtoIIg/note_3.0-zh-cn.png) 


- 每个场景化模板的泳道单元，遵循Top-Down分析原则，越接近顶部的泳道单元，所观测的性能维度越抽象，越顶层；越底部的泳道单元观测的性能维度则越接近于系统底层，建议按照自顶而下的顺序去分析泳道单元呈现的数据内容。

- 同一个泳道单元中，泳道区中主要展示时间维度的性能变化，帮助开发者首先定位出有问题的时间段；进而通过详情区查看该时段各维度的详细数据，分析具体影响性能的参数或属性。

 

 
⑤ 详情区：展示详细的数据细节。开发者在泳道区域选择数据之后，以各类表格的形式呈现该时间段内各项详细数据。More面板将对左侧详情区中选中数据进行补充描述。
 
[]()[]()
#### 基本操作

 
[]()[]()
#### [h2]开启/关闭会话控制

可以开启和结束会话的录制，点击工具栏的首个按钮即可，如下图所示分别对应开启录制、结束录制功能。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/CeCvPfupRGGMmD9ezC6rfQ/zh-cn_image_0000002791840882.png)
 
 
[]()[]()
#### [h2]时间轴控制

DevEco Profiler工具提供了各种丰富的时间轴操作功能：
 

- 点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/ih9RPAOmQROwUvX1bAttIw/zh-cn_image_0000002792000868.png)按钮展示全量数据，时间轴尺度会自动调整，展示会话完整时间范围内的数据。

- 鼠标单击右侧泳道数据区后，使用快捷键A/D或使用Shift+鼠标滚轮，可以调整时间轴所示的时间范围；通过快捷键W/S或使用Ctrl+鼠标滚轮，可以调整时间轴所示的时间范围的大小。

- 拖动泳道右侧滑条或者滑动鼠标滚轮，可以控制泳道上下滚动。

 
更多快捷键使用方式请参见[快捷键](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-shortcut-key)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/ly4hymdnSJu6UDYpATqlHg/zh-cn_image_0000002791840898.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/lvDfjF41RuaYrXDjEZO_Lw/note_3.0-zh-cn.png) 

使用W/A/S/D等纯键盘的快捷键操作，仅在已激活的泳道区域生效。泳道区域中存在亮蓝色的选中边框即为激活状态。
 

 
 
[]()[]()
#### [h2]添加/编辑时间标记

为了便于开发者记录分析出的关键时间点，DevEco Profiler工具提供了两种时间标记功能供开发者使用。
 

- 方式一：单点时间标记。单击需要关注的时间点，添加的时间标记显示为![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/-psXGWaLT3-7_az8wNrxMw/zh-cn_image_0000002820680821.png)（快捷键为M，颜色可自定义）。

- 方式二：时间段时间标记。鼠标框选要关注的时间段，单击该时间段右上角的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/BwLcggKOQ4qR8bl4tQ2Atg/zh-cn_image_0000002791840888.png)添加时间段起始标记（快捷键为Shift+M，颜色可自定义），如下图所示。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/1ccXGqjPSTyosyfwOJ_lLg/zh-cn_image_0000002792000866.png)
 
标记放置完成后，支持使用Ctrl+，向前选中单个标记，Ctrl+. 向后选中单个标记；Ctrl+[向前选中时间段的标记，Ctrl+]向后选中时间段时间标记。同时，支持通过单击鼠标右键点击编辑标记，在弹出的标记属性框中修改标记的描述和颜色信息，或者删除标记。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/P10VGhDORg-JJiFR5vav5Q/zh-cn_image_0000002820680831.png)
 
 
[]()[]()
#### [h2]收藏泳道单元

在使用工具分析，可能会遇到泳道单元过多，导致想分析的泳道单元间隔过远、分析低效的情况，使用收藏功能，可以帮助开发者将关注的泳道单元提拉到泳道区域的顶端。将鼠标悬停在想要收藏的泳道单元之上，出现收藏图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/M284aWzWQiqcTQdFohWMMA/zh-cn_image_0000002820680823.png)，点击该按钮即可完成收藏，再次点击该按钮则取消收藏。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/vQCpmEy3Ti6WLwLFQ0Uv4g/zh-cn_image_0000002791840890.png)
 
此外，由于顶部区域空间有限，工具还提供了压缩泳道的能力，点击泳道中![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/CnsNrGepTQOoqTL3cJemcQ/zh-cn_image_0000002820720831.png)图标，可以将收藏的泳道单元进行折叠。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/x4rQaB74RaSRFUCrAhQIOQ/zh-cn_image_0000002791840902.png)
 
如果收藏的是父泳道，且泳道标题展示不完整，当鼠标悬浮到泳道标题区，会提示该泳道的泳道标题信息。
 
如果收藏的是子泳道，当鼠标悬浮到收藏的子泳道标题区，会提示该泳道的父泳道和子泳道标题信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/FnYlNX1LSxek-FckQ1ZGZQ/zh-cn_image_0000002820680833.png)
 
 
[]()[]()
#### [h2]离线符号解析

为便于开发者分析Native的函数热点，工具提供了符号导入的能力，开发者可以点击工具控制栏的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/1a2XVm1ZSl6H_d3FdfrEUg/zh-cn_image_0000002792000864.png)按钮，选择带有调试信息的so库导入，之后工具会利用此信息，将采集到的函数偏移信息转换为对应的源码符号（包括系统so库、用户自编译的so库、三方库）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/eHjbiVmBT--8VTvNOugLSQ/zh-cn_image_0000002820720829.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/0FxVXgcbQkWtDR8LZ_b2wQ/note_3.0-zh-cn.png) 


- 离线导入携带符号表信息的so库，需要严格保证与release版本的so库保持同一优化等级（如-O1, -O2, -O3等），可以在CMakeLists.txt文件中查看或配置编译优化等级。

- 离线导入携带符号表信息的so库，需要尽可能与release版本的so库编译选项保持一致，防止so库起始地址不一致，影响解析正确性。
