[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-analysis)

[]()[]()  
# ArkUI分析
 

[]()[]()
#### 功能介绍

ArkUI模板用于定位由于组件耗时、页面布局、状态变量更新导致的卡顿问题。常见场景包含：布局嵌套过多引起的性能问题；数据结构设计不合理，应用使用一个较大的Object，在更新时，只更新某些属性，导致其他没变化的属性也会更新，产生冗余刷新；父组件中的子组件重复绑定同一个状态变量进行更新；未正确使用装饰器，如错误使用@Prop传递一个大的对象进行深度拷贝等。
 
ArkUI模板支持的泳道包括：APP Frame、ArkUI Component、ArkUI State、ArkTS Callstack、Callstack、CPU Core、Process。本文介绍ArkUI Component、ArkUI State泳道，其他泳道的详细信息请参考对应模板内容。
 

- APP Frame泳道的介绍请参考[Frame分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-frame)。

- ArkTS Callstack、Callstack泳道的介绍请参考[基础耗时：Time分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-time)。

- CPU Core、Process泳道的介绍请参考[CPU活动分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-cpu)。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/995ygZF9TY-YlhCChgzmsQ/note_3.0-zh-cn.png) 

任务分析前，需创建ArkUI分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)，或在[会话区](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-session)选择Open File，导入历史数据。
 

 
 
[]()[]()
#### 查看组件绘制耗时

开发者通过ArkUI Component泳道可以直观感知组件绘制频率、耗时等统计情况。
 

- 在时间轴上拖拽鼠标选定要查看的时间段。

- Summary区域展示录制时段内自定义组件以及系统组件的绘制统计情况，包括绘制次数、总耗时、最小耗时、平均耗时、最大耗时、耗时标准差。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/Iv26qZbGR-uHquOKQo5QNg/zh-cn_image_0000002808766123.png)
 



- Details详情区域可以查看按照时间线排序的组件详情，同时More区域展示以该组件为根节点的组件树信息。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/hjMOzGktSIqWNKdeKyZLhg/zh-cn_image_0000002808766115.png)
 



- 点选ArkUI Component泳道中的条块，会打开Slice Detail区域，点击Slice Detail中的Name支持跳转至对应Process子泳道并选中trace信息，More区域展示以该组件为根节点的组件树信息。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/NY7VtnJVTJKgmB4QW_jdxA/zh-cn_image_0000002779406558.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/2dLlEXgPRhOSG91AlqidBQ/note_3.0-zh-cn.png) 

由于隐私安全政策，已上架应用市场的应用不支持录制ArkUI Component泳道。
 

 



 
 
[]()[]()
#### 查看状态变量变化


- 点击ArkUI State泳道，可在下方数据区查看录制过程中发生的状态变量变化。



- Summary区域可查看状态变量名称、变化次数、状态变量类型、所属组件和所属类。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/BMhCcki3Sh-vEFPkpVwfdQ/zh-cn_image_0000002808886203.png)
 

- Current Value区域以时间顺序展示状态变量变化，Current Values列展示变化后的值。选择Current Value中某一个数据，泳道区域将以虚线展示其时间位置，右侧More区域展示该状态变量影响的组件关联关系。打开页面下方的Delivery Chain开关，该状态变量影响的组件关联关系将以图形展示。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/Jxre0TOpQEeEKtQoiuiIZw/zh-cn_image_0000002779406562.png)
 

 



- 定位到可能造成卡顿的状态变量变化时间点，框选对应时间段，选择ArkUI Component泳道查看对应组件刷新时间。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/nTgBpnboQO-jQ5sjJwDiPA/zh-cn_image_0000002779566538.png)
 



 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/hzWULakGT4Wl9iqs1q7o3Q/note_3.0-zh-cn.png) 


- 由于隐私安全政策，已上架应用市场的应用不支持录制ArkUI State泳道。
