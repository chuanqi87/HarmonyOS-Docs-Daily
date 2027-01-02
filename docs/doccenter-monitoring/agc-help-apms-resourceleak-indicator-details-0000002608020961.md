[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-resourceleak-indicator-details-0000002608020961)

[]()[]()  
# 指标详情
 

资源泄漏是指句柄、线程或内存等资源，在应用运行过程中没有被正确释放，导致资源被长期占用且无法被其他应用使用，如果某一类资源耗尽，系统可能出现卡死或重启等异常情况。终端用户使用鸿蒙应用的过程中，出现的资源泄漏问题会上报并呈现到资源泄漏指标页面。开发者可以在该页面查看资源泄漏次数、资源泄漏率等趋势、维度分布与Top资源泄漏问题。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击“应用管理”。

- 在左上角的应用列表中选择对应HarmonyOS应用/元服务。

- 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面

- 选择“资源泄漏”页签，进入资源泄漏页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/8S52ErHlRbCjexe-1cylpQ/zh-cn_image_0000002845251339.png)
 
以下为资源泄漏指标图表对应的筛选条件说明：
  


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
设备终端当前运行的操作系统固件版本
  
 
 | 
泄漏类型
   | 
泄漏的分类类型，候选值如下：
 

- MEMORY_LEAK：内存泄漏

- PSS_MEMORY：Native内存泄漏

- JS_LEAK： JS内存泄漏

- RSS_LEAK：进程实际占用物理内存泄漏

- GPU_LEAK：GPU内存泄漏

- GPU_RSS_LEAK：RSS中GPU部分内存泄漏

- KERNEL_MEMORY：内核内存泄漏

 

- FD_LEAK：句柄泄漏

- THREAD_LEAK：线程泄漏

  
 
 | 
应用在前台
   | 
故障发生时，应用是否处于前台
  
  
 
 

- 点击右下角“展开”按钮可以展开全部的条件筛选区，点击“收起”按钮则将条件筛选区折叠为两行。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/kZc-k4WOQpC59Ik_oxTPPw/zh-cn_image_0000002817251572.png)
 

 
[]()[]()
#### 资源泄漏趋势分析

资源泄漏趋势分析呈现资源泄漏数据随时间的变化情况。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/iEM2arfjQ0mc9opdsfmxgA/zh-cn_image_0000002845211659.png)
 

- 点击左上角的“泄漏率”、“泄漏次数”、“泄漏设备数”、“设备总数”按钮，可以切换应用冻屏数据的指标计算方式。

- 点击右上角的“↓”，可以下载当前趋势图表的指标数据。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/acNxnMICSwGWqCRqGkf7eA/note_3.0-zh-cn.png) 


- 指标统计方式：

- 泄漏率：泄漏次数 / APP启动次数。

- 泄漏次数：导致闪退的MEMORY_LEAK、THREAD_LEAK、FD_LEAK故障次数。

- 泄漏设备数：泄漏次数基于设备标识符（系统升级会重置）去重得到。

- 设备总数： 全部设备数量。

 

 

 
 
[]()[]()
#### 版本对比

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/XzeMDUbWQVeqTmJVyZw1_A/zh-cn_image_0000002817091958.png)
 

- 趋势图表默认开启版本对比功能，使用该功能可以对比当前版本与对比版本间的崩溃趋势变化。鼠标悬停在趋势图上时，会展示当前位置的对应时间段的对比数据与优劣化百分比。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/JFPLll7TTxSKrTUYBbEu2Q/note_3.0-zh-cn.png) 

当前版本为筛选区指定的应用版本，若筛选区未选择，则为全部版本。
 

 

 

- 通过选择 “对比版本”与“对比时间”，可以指定所需对比的应用版本与时间段，点击“开始对比”按钮，则应用该对比条件并更新图表数据。

- 如暂不需要该功能，可点击 “退出对比”按钮，退出版本对比功能。

 
 
[]()[]()
#### 维度分布

资源泄漏维度分析呈现资源泄漏数据与应用版本等维度的集中分布关系。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/U51_8DsBSYKGjC_UytcTyg/zh-cn_image_0000002845251681.png)
 

- 维度分布图表默认展示资源泄漏的“发生次数”在“应用版本”、“系统版本”、“设备型号”三个维度上的Top5分布情况，展示对应维度值与占比。计算逻辑为当前TOP5数据TOP5数据中的占比。

- 切换右上角下拉筛选可以更新维度分布的计算依据，支持“发生次数”与“影响设备数”。

 
 
[]()[]()
#### TOP问题

资源泄漏Top问题呈现的是出现频率最高、最具代表性的故障问题集合。其展示了问题的特征ID、发生次数等基础信息，并且支持跳转查看问题分析报告。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/YBuoi8_7T3qH2mDlUYM4NA/note_3.0-zh-cn.png) 

资源泄漏问题是将同类故障及其上报的日志文件进行聚合分析，从而形成统一的问题记录。但是，资源泄漏日志文件上报策略为半小时聚合上报一次。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Yagx9NMJQoqH7nYc_p8nrg/zh-cn_image_0000002817251916.png)
 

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
问题定界
   | 
问题定界为系统或者应用问题，该列支持APP，SYSTEM
  
 
 | 
泄漏类型
   | 
泄漏问题的分类类型
  
 
 | 
故障模块
   | 
给出问题的关键堆栈或问题原因，一般为应用的业务堆栈
  
 
 | 
发生次数(占比)
   | 
此类问题的发生次数与在全量发生次数中的占比
  
 
 | 
影响设备数(占比)
   | 
发生此类泄漏问题的设备数与在全量泄漏设备数中的占比
  
 
 | 
最大泄漏数
   | 
该类问题最大的泄漏数量。每一类问题泄漏对象如下：
 

- MEMORY_LEAK：内存

- FD_LEAK：文件句柄

- THREAD_LEAK：线程

  
 
 | 
起止版本
   | 
发生过此类泄漏问题的开始与结束应用版本
