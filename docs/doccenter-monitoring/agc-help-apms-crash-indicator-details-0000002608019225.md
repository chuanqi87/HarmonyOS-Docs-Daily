[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-crash-indicator-details-0000002608019225)

[]()[]()  
# 指标详情
 

终端用户使用鸿蒙应用的过程中，可能出现JS ERROR、CPP CRASH问题导致应用崩溃。这些崩溃问题会上报并呈现到崩溃指标页面。开发者可以在该页面查看崩溃次数、崩溃率等趋势、维度分布与Top崩溃问题。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击“应用管理”。

- 在左上角的应用列表中选择对应应用/元服务。

- 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面

- 选择“崩溃”页签，进入崩溃页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/2FkfqKoFR9awc1hZyiAZBw/zh-cn_image_0000002738445126.png)
 
以下为崩溃指标图表对应的筛选条件说明： 


 | 
筛选条件
   | 
说明
  
  
 | 
应用版本
   | 
应用的版本号
  
 
 | 
系统版本
   | 
应用运行的系统版本
  
 
 | 
设备型号
   | 
设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro”
  
 
 | 
时间范围
   | 
筛选数据的时间段，支持以下数据聚合粒度：
 

- 天：最长跨度30天，时间支持按天调整

- 小时：最长跨度7天，时间支持按小时调整

- 分钟：最长跨度2天，时间支持按分钟调整

  
 
 | 
系统发布类型
   | 
鸿蒙OS系统的发布类型，候选值如下：
 

- Canary：早期预览版本

- Beta：公开发布的测试版本

- Release：正式发布版本

  
 
 | 
ROM版本
   | 
设备终端当前运行的操作系统固件版本
  
 
 | 
进程名称
   | 
应用的运行时的进程名称
  
 
 | 
应用在前台
   | 
故障发生时，应用是否处于前台
  
 
 | 
崩溃类型
   | 
崩溃的类型，可选值为：CPP_CRASH、JS_ERROR
  
 
 | 
故障指纹
   | 
系统侧基于故障特征生成的ID，非唯一主键，可以用于辅助查询相似问题。
  
  
 
 
 

- 点击右下角“展开”按钮可以展开全部的条件筛选区，点击“收起”按钮则将条件筛选区折叠为两行。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/l9BoOKGETiWCbjJK1497Hg/zh-cn_image_0000002738605174.png)
 

 
[]()[]()
#### 崩溃趋势分析

崩溃趋势分析呈现崩溃数据随时间的变化情况。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/fj7Jz4V7RGCAWlkEIRPB7A/zh-cn_image_0000002748530063.png)
 

- 点击左上角的“崩溃率”、“崩溃次数”、“崩溃设备数”按钮，可以切换崩溃数据的指标计算方式。

- 点击右上角的“↓”按钮，可以下载当前趋势图表的指标数据。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/sHnKxU_YQ3i_XyExJMLerg/note_3.0-zh-cn.png) 

指标统计方式：

- 崩溃率：崩溃次数 / 启动次数。

- 崩溃次数：剔除OOM后的JS_ERROR、CPP_CRASH故障次数。

- 崩溃设备数：崩溃次数基于设备标识符（系统升级会重置）去重得到。

 
 

 
 
[]()[]()
#### 版本对比

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/kwsYWzEtQ0K-6W1BBMijIQ/zh-cn_image_0000002748610141.png)
 

- 趋势图表默认开启版本对比功能，使用该功能可以对比当前版本与对比版本间的崩溃趋势变化。鼠标悬停在趋势图上时，会展示当前位置的对应时间段的对比数据与优劣化百分比。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/ahqr-oRGQCy88hzEDkredA/note_3.0-zh-cn.png) 

当前版本为筛选区指定的应用版本，若筛选区未选择，则为全部版本。
 

 

- 通过选择 “对比版本”，可以指定所需对比的应用版本与时间段，点击“开始对比”按钮，则以该对比条件更新应用图表数据。

- 如暂不需要该功能，可以点击 “退出对比”按钮，退出版本对比功能。

 
 
[]()[]()
#### 维度分布

崩溃维度分析呈现崩溃数据与应用版本等维度的集中分布关系。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/XP3dSVUASw2HdO_NDGy9nA/zh-cn_image_0000002748530059.png)
 

- 维度分布图表默认展示崩溃的“发生次数”在“应用版本”、“系统版本”、“设备型号”三个维度上的Top5分布情况，展示对应维度值与占比。

- 切换右上角下拉筛选可以更新维度分布的计算依据，支持“发生次数”与“影响设备数”。

 
 
[]()[]()
#### TOP问题

崩溃Top问题呈现的是出现频率最高、最具代表性的故障问题集合。其展示了问题的特征ID、发生次数等基础信息，并且支持跳转查看问题分析报告。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/FDh8Da5DSx-gkhPMJjk17A/note_3.0-zh-cn.png) 

崩溃问题是将同类故障及其上报的日志文件进行聚合分析，从而形成统一的问题记录。但是，应用崩溃日志文件上报策略为半小时聚合上报一次。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/YNPePhv2Qvaxq7u4QSSAHw/zh-cn_image_0000002718930236.png)
 

- 点击某一问题右侧操作栏的“查看”，可以跳转“故障分析”，查看当前问题的故障分析报告。

- 如需查看全量问题，可通过点击左下角的“查看更多”，跳转“故障分析”菜单，查看完整的问题列表。

  


 | 
参数
   | 
说明
  
 
 | 
问题特征ID
   | 
算法汇聚的某一类问题特征标识符
  
 
 | 
问题定界
   | 
问题定界为系统或者应用问题，该列支持APP、SYSTEM
  
 
 | 
崩溃类型
   | 
崩溃类型，当前支持CPP_CRASH、JS_ERROR
  
 
 | 
故障模块
   | 
故障根因所在的函数栈帧
  
 
 | 
发生次数(占比)
   | 
此类问题的发生次数与在全量发生次数中的占比
  
 
 | 
崩溃设备数(占比)
   | 
发生此类崩溃问题的设备数与在全量崩溃设备数中的占比
  
 
 | 
起止版本
   | 
发生过此类崩溃问题的开始与结束应用版本
