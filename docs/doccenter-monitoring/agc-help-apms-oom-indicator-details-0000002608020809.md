[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-oom-indicator-details-0000002608020809)

[]()[]()  
# 指标详情
 

OOM（Out Of Memory）指应用系统中使用的内存过多，最终使得程序运行要用到的内存大于能提供的最大内存，而导致的应用退出情况。终端用户使用鸿蒙应用的过程中出现的OOM问题，会上报并呈现到OOM指标页面。开发者可以在该页面查看应用OOM次数、OOM率等趋势、维度分布与Top OOM问题。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击“应用管理”。

- 在左上角的应用列表中选择对应HarmonyOS应用/元服务。

- 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面

- 选择“OOM”页签，进入OOM页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/-_M47hz_RNmiPkwotAzm8g/zh-cn_image_0000002845251099.png)
 
以下为OOM指标图表对应的筛选条件说明：
  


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
设备类型
   | 
设备类型，例如：“phone”
  
 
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
应用适配的系统版本
  
 
 | 
崩溃类型
   | 
OOM问题的故障原因分类
  
 
 | 
进程名称
   | 
应用的运行时的进程名称
  
 
 | 
应用在前台
   | 
故障发生时，应用是否处于前台
  
 
 | 
故障指纹
   | 
系统侧基于故障特征生成的ID，非唯一主键，可以用于辅助查询相似问题。
  
  
 
 

- 点击右下角“展开”按钮可以展开全部的条件筛选区，点击“收起”按钮则将条件筛选区折叠为两行。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/7DtPaC-cSOelcF7fLKu0Uw/zh-cn_image_0000002817251344.png)
 

 
[]()[]()
#### OOM趋势分析

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/HR20x1nkSdSO7yrGKe7AYA/zh-cn_image_0000002845251255.png)
 

- 点击左上角的“OOM率”、“OOM次数”、“OOM设备数”、“设备总数”按钮，可以切换OOM数据的指标计算方式。

- 点击右上角的“↓”，可以下载当前趋势图表的指标数据。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/m8h3MShbR8u5IsyLPIPHRA/note_3.0-zh-cn.png) 


- 指标统计方式：

- OOM率：OM次数 / 启动次数。

- OOM次数：因OOM而导致的JS_ERROR、CPP_CRASH故障次数。

- OOM设备数：OOM次数基于设备标识符（系统升级会重置）去重得到。

- 设备总数：所有设备数量。

 

 

 

 
 
[]()[]()
#### 版本对比

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/sRr5F5I6RrmUU6cruBBxJw/zh-cn_image_0000002817251500.png)
 

- 趋势图表默认开启版本对比功能，使用该功能可以对比当前版本与对比版本间的崩溃趋势变化。鼠标悬停在趋势图上时，会展示当前位置的对应时间段的对比数据与优劣化百分比。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/AEaRQWA9RNWPkJThPGMq-Q/note_3.0-zh-cn.png) 

当前版本为筛选区指定的应用版本，若筛选区未选择，则为全部版本。
 

 

- 通过选择 “对比版本”与“对比时间”，可以指定所需对比的应用版本与时间段，点击“开始对比”按钮，则应用该对比条件并更新图表数据。

- 如暂不需要该功能，可点击 “退出对比”按钮，退出版本对比功能。

 
 
[]()[]()
#### 维度分布

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/6yek1i77Sm2t_KO3-Swg0w/zh-cn_image_0000002845211235.png)
 

- 维度分布图表默认展示OOM的“发生次数”在“应用版本”、“系统版本”、“设备型号”三个维度上的Top5分布情况，展示对应维度值与占比。计算逻辑为当前TOP5数据TOP5数据中的占比。

- 切换右上角下拉筛选可以更新维度分布的计算依据，支持“发生次数”与“影响设备数”。

 
 
[]()[]()
#### TOP问题

OOM Top问题呈现的是出现频率最高、最具代表性的故障问题集合。其展示了问题的特征ID、发生次数等基础信息，并且支持跳转查看问题分析报告。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/466CknDzSB6OOa4YkHbWFg/note_3.0-zh-cn.png) 

OOM问题是将同类故障及其上报的日志文件进行聚合分析，从而形成统一的问题记录。但是，OOM日志文件上报策略为半小时聚合上报一次。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/Gb6jmPSFSuGAG5xp-oDXMw/zh-cn_image_0000002817091546.png)
 

- 点击某一问题右侧操作栏的“查看”，可以跳转“故障分析”，查看当前问题的故障分析报告。

- 如需查看全量问题，可通过点击左下角的“查看更多”，跳转“故障分析”菜单，查看完整的问题列表。

  


 | 
参数
   | 
说明
  
 
 | 
问题特征ID
   | 
基于故障类型、错误类型、故障模块维度信息进行哈希生成特征ID，用于问题聚合
  
 
 | 
故障模块
   | 
给出问题的关键堆栈或问题原因，一般为应用的业务堆栈
  
 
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
发生过此类崩溃问题的开始与结束App版本
