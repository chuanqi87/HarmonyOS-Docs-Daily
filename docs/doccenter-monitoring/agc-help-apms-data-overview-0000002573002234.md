[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-data-overview-0000002573002234)

[]()[]()  
# 数据总览
 

数据总览页面集中展示了应用在多个故障维度的核心指标与图表，为开发者提供全面的故障态势感知，帮助快速定位和聚焦当前应用的主要故障维度。
 
[]()[]()
#### 故障维度总结


- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击“应用管理”。

- 在左上角的应用列表中选择对应HarmonyOS应用/元服务。

- 左侧导航栏选择“质量和运维 > APMS > 数据总览”，进入数据总览主界面。

- 通过“数据总览”标题下方的故障维度总结，可以快速获知各故障维度（异常闪退、崩溃、资源泄漏、OOM、应用冻屏）最近7天环比上一周期的质量变化情况。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/NGA25JHtRX6mvQ9fZREZPA/zh-cn_image_0000002808112002.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/jKwZJIw6R2iD3yT47r1-sw/note_3.0-zh-cn.png) 


- 质量提升超出5%，则展示为优化方面；质量降低超出5%，则展示为劣化方面；否则，则展示为持平方面。

- 指标统计方式：

- 异常闪退次数：非用户行为导致的前台PROCESS_KILL次数。

- 异常闪退率：异常闪退次数 / 启动次数。

 

 

 

 
 
[]()[]()
#### 各故障维度指标图表

以最近30天的数据作为时间范围，展示各故障维度的指标图表。崩溃、应用冻屏等故障维度支持指标切换，支持跳转到对应的指标详情页面。
 
 
[]()[]()
#### [h2]异常闪退

应用异常闪退是指一个正在运行的应用程序主动终止运行，或被操作系统的进程管理机制结束运行。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/HEFoApIUQPKh9VpBCoW_TA/zh-cn_image_0000002836191995.png)
 
如需查看“异常闪退”数据的变化趋势，将鼠标悬停在图表上时可以展示当天的数据以及“日环比”数据，右上角展示“周环比”数据。
 
 
[]()[]()
#### [h2]崩溃

应用崩溃是应用进程在运行过程中发生了不可恢复的异常，导致进程非预期退出。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/AODs3cuHTy2dbo4rzkrQaw/zh-cn_image_0000002808111998.png)
 

 

- 如需查看“崩溃”数据的变化趋势，将鼠标悬停在图表上时可以展示当天的数据以及“日环比”数据，右上角展示 “周环比”数据。

- 通过左上角下拉选择可以切换崩溃指标的计算方式，支持“崩溃率”、“崩溃次数”、“崩溃设备数”。

- 如需查看该质量维度更详细的信息，可以点击右上角的“故障指标”进行跳转查看。

 
 
[]()[]()
#### [h2]应用冻屏

用户在使用应用时，如果出现点击无反应或应用无响应等情况，并且持续时间超过一定限制，就会被定义为应用冻屏（AppFreeze），即应用无响应或卡死。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/THVolWQIRFCjMkPGg-iO3Q/zh-cn_image_0000002808272024.png)
 

 

- 如需查看“应用冻屏”数据的变化趋势，将鼠标悬停在图表上时可以展示当天的数据以及“日环比”数据，右上角展示 “周环比”数据。

- 通过左上角下拉选择可以切换应用冻屏指标的计算方式，支持“应用冻屏率”、“应用冻屏次数”、“应用冻屏设备数”。

- 如需查看该质量维度更详细的信息，可以点击右上角的“故障指标”进行跳转查看。

 
 
[]()[]()
#### [h2]资源泄漏

资源泄漏是指句柄、线程或内存等资源，在应用运行过程中没有被正确释放，导致资源被长期占用且无法被其他应用使用，如果某一类资源耗尽，系统或应用可能出现卡死或重启等异常情况。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/nb1cAvVGREWlfVK3u9zsWw/zh-cn_image_0000002808272022.png)
 

 

- 如需查看“资源泄漏”数据的变化趋势，鼠标悬停在图表上时可以展示当天的数据以及“日环比”数据，右上角展示 “周环比”数据。

- 通过左上角下拉选择可以切换资源泄漏指标的计算方式，支持“资源泄漏率”、“泄漏次数”、“泄漏设备数”。

- 如需查看该质量维度更详细的信息，可以点击右上角的“故障指标”进行跳转查看。

 
 
[]()[]()
#### [h2]OOM

OOM（Out Of Memory）是指应用系统中使用的内存过多，最终使得程序运行要用到的内存大于能提供的最大内存，而导致应用异常退出。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/cf4DC0dWQKis7jQDgbROog/zh-cn_image_0000002836312005.png)
 

 

- 如需查看“OOM”数据的变化趋势，鼠标悬停在图表上时可以展示当天的数据以及“日环比”数据，右上角展示 “周环比”数据。

- 通过左上角下拉选择可以切换OOM指标的计算方式，支持“OOM率”、“OOM设备数”、“OOM次数”。

- 如需查看该质量维度更详细的信息，可以点击右上角的“故障指标”进行跳转查看。
