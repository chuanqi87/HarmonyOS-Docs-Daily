[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-resourceleak-fault-analysis-0000002577660984)

[]()[]()  
# 故障分析
 

资源泄漏目前支持ArkTS内存泄漏，Native内存泄漏、FD泄漏及GPU泄漏，系统检测出内存超过一定阈值进而导致的异常退出，并上报事件及对应的日志。
 
主页面提供问题列表及趋势分析等功能；问题列表页面提供全方位的故障筛选能力，支持应用版本、系统版本、机型、时间等维度过滤能力；同时提供泄漏率、泄漏次数、泄漏设备数、设备总数的趋势分析能力；Top问题列表基于故障特征进行聚合，提供多个维度的聚合列表，默认基于故障发生次数排序，方便开发者聚焦头部问题快速提升应用质量。
 
[]()[]()
#### 问题筛选

在资源泄漏问题列表中支持多个维度问题筛选能力，主要如下：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/3rdlMXAZQjK11UkKQTxM5A/zh-cn_image_0000002836191487.png)
 
以下为资源泄漏故障图表对应的筛选条件说明：
  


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
泄漏类型
   | 
泄漏的分类类型，候选值如下：
 

- MEMORY_LEAK：内存泄漏

- PSS_MEMORY：Native内存泄漏

- JS_LEAK： JS内存泄漏

- RSS_LEAK：进程实际占用物理内存泄漏

- GPU_LEAK：GPU内存泄漏

- ION_LEAK：ION内存泄漏

- ASHMEM_LEAK：ASHMEM内存泄漏

 

- FD_LEAK：句柄泄漏

- THREAD_LEAK：线程泄漏

  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/4RumbdM2Tqe-54Z-MgsWxg/note_3.0-zh-cn.png) 


- 当前只支持ArkTS泄漏、Native泄漏、GPU泄漏及FD泄漏的问题分析。

- 由于泄漏问题依赖对应日志分析，但端侧日志上报存在限制，可能可分析的故障数少于故障事件数。

 

 
 
[]()[]()
#### 趋势分析

提供泄漏率、泄漏次数、泄漏设备数、设备总数的趋势分析能力，鼠标移动到折线时展示对应时间的故障数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/f3xucWgCR6mfa7VDF3_AdQ/zh-cn_image_0000002847313831.png)
 
 
[]()[]()
#### 资源泄漏信息详情

 
[]()[]()
#### [h2]AppRunningID

应用程序的运行唯一标识符，可以通过查询AppRunningID来查询指定运行时的泄漏信息
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/DMWznMGoTFWGWOqm-JPZSg/zh-cn_image_0000002843923577.png)
 
 
[]()[]()
#### [h2]TOP问题列表

在时间范围与筛选维度的条件下，所有泄漏日志按照问题特征进行聚合，展示了问题特征ID、问题定界、泄漏类型、故障模块、发生次数(占比)、影响设备(占比)，最大泄漏数，同时支持查看问题详情，问题备注及状态处理，默认每页10条翻页，聚合结果展示内容具体说明如下：
 

- 问题特征ID：基于故障类型、错误类型、故障模块维度信息进行哈希生成特征ID，用于问题聚合。

- 问题定界：基于故障模块及专家规则分析给出问题定界结论，初步定界为应用问题或系统问题。

- 泄漏类型：泄漏问题的分类类型，包括MEMORY_LEAK、THREAD_LEAK和FD_LEAK。

- 故障模块：给出问题的关键堆栈或问题原因，一般为应用的业务堆栈。

- 发生次数（占比）：指定筛选条件下同一聚合根因的问题出现的次数及占比。

- 影响设备（占比）：指定筛选条件下同一聚合根因的问题出现的设备数及占比。

- 最大泄漏数：该类问题最大的泄漏数量，MEMORY_LEAK为内存申请大小，FD_LEAK为文件句柄数，THREAD_LEAK为线程数。

- 问题状态：用户可以给聚合的问题设置处理状态，包括“未处理”，“已忽略”，“处理中”，“已修复”。

- 优先级：设置问题的优先级，包括“高”，“中”，“低”。

- 问题备注：针对问题进行备注描述。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/9z0_YtpPTdCIDqL8QS9SHA/zh-cn_image_0000002836191471.png)
 
 
[]()[]()
#### [h2]操作

点击查看快速跳转到故障详情，点击处理快速跳转到处理页面对故障进行处理。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/EhxzvIu-SMadmAB9LtH-8Q/zh-cn_image_0000002844005455.png)
 
 
[]()[]()
#### 问题详情

 
[]()[]()
#### [h2]问题概要

给出该类问题的聚合信息，包括问题特征ID、泄漏类型和故障模块。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/v7Af6hgrSwCn4MEpXz2uUQ/zh-cn_image_0000002836311493.png)
 
 
[]()[]()
#### [h2]筛选条件

问题详情页面支持与故障分析页面相同的过滤筛选能力，用户点击聚合列表查看问题时，默认携带父页面的过滤条件；同时支持在详情页面进行条件修改(基于问题特征ID为必要条件)，同时支持灰度任务ID过滤。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/z8oZea3cSxCzijQg9LyayA/zh-cn_image_0000002836311499.png)
 
 
[]()[]()
#### [h2]问题信息

用户可以给聚合的问题设置处理状态、设置问题的优先级，针对问题进行备注描述。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/4WY4lt5LQ4Wkh_XtHYlFGQ/zh-cn_image_0000002815808936.png)
 
 
[]()[]()
#### [h2]问题列表

聚合问题列表按时间排序(最近)，包含故障发生时间、应用版本、ROM版本信息，点击该问题右侧展示问题的详细信息，每页展示10条数据，支持翻页功能。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/tiJtbg7tQ1iDVAslu_w72g/zh-cn_image_0000002808111474.png)
 
 
[]()[]()
#### [h2]分析报告

分析报告展示该问题的基础信息，包括故障时间、应用版本、系统版本、设备型号等，同时给出故障详情，故障详情中包含泄漏原因、修复建议、堆栈信息及现场数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/bqTQS-QGQTO9hFH5pY1msg/zh-cn_image_0000002836311491.png)
 
 
[]()[]()
#### [h2]点赞点踩

对当前故障分析原因进行评价
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/1I-ku8ZqS3STk1VwPFeB-g/zh-cn_image_0000002844008111.png)
 
 
[]()[]()
#### 证据链

 
[]()[]()
#### [h2]ArkTS内存泄漏

泄漏对象：分析平台分析出最有可能泄漏的对象，这些对象往往RetainedSize异常的大，或者数量异常的多。点击不同的泄漏对象卡片可切换查看不同的内容。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/vq7JMvzKR26RyPMYOI0cLQ/zh-cn_image_0000002836191473.png)
 
持有链分布：泄漏对象可能被不同的对象持有在不同的路径中，分析平台按照路径聚类泄漏对象持有链。点击不同的持有链卡片可切换查看不同的内容。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/Copr4y_lTPy_2hqjaY8bkw/zh-cn_image_0000002836191479.png)
 

 
泄漏说明：针对每个根据聚类的持有链，标注关键对象对泄漏对象的持有关系。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/JJk5d-4eSDuO1OzCT-Vxpg/zh-cn_image_0000002836311481.png)
 

 
修复建议：结合专家经验和官网指南，根据当前样例的根因总结归纳出的问题排查或修复方向。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/orqkCJgmSMWqW18Ucvuv1w/zh-cn_image_0000002836311487.png)
 

 
持有链分布：根据对象名称和分类各自聚类快照中的各种对象，展示每种对象各自的数量和RetainedSize等信息。点击某个对象实体，可以查看其关联对象。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/sKxjenMRQ6edyNy1nbiFYg/zh-cn_image_0000002808271506.png)
 
关联对象：关联对象列表展示内存快照间的对象持有关系，体现泄漏对象被哪些对象持有。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/qFWKc7C4R0SNEx3JR2l0PQ/zh-cn_image_0000002808111480.png)
 
 
[]()[]()
#### [h2]Native泄漏

Native泄漏基于堆块分配大小进行聚合，通过累计堆块分配的内存从大到小排序，超越指定阈值后识别为疑似泄漏对象，可能存在多个疑似泄漏对象。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/ZyIsYeWXRQqY8NBdb_f4Dw/zh-cn_image_0000002836191483.png)
 

 
点击泄漏对象后默认给出主泄漏方法，由于基于30分钟的采样分配堆栈，故可能存在期间无新增分配调用。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/X7URrS9VTACl8J26R3FjRg/zh-cn_image_0000002808271512.png)
 

 
分配栈信息给出了完整的调用链，方便开发者查看，支持以堆栈分配详情、堆栈树分配、火焰图三种方式展示：

- 堆栈分配详情
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/KAaT_PBfQxGMr1huAJPwJw/zh-cn_image_0000002819234382.png)
 

- 还原堆栈
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/6FTE-1LiStawZxkmR1GQgg/zh-cn_image_0000002847274155.png)
 

- 堆栈树分配
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/yyww_cDES7Cnv40J9vk5Pg/zh-cn_image_0000002808111486.png)
 

- 火焰图
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/amn5oaWiRhKNKHx5v9ymAg/zh-cn_image_0000002808111472.png)
 

 
 
 
[]()[]()
#### 现场数据

现场数据会通过饼图和列表的形式显示各动态库和函数申请Native堆内存的占比情况，初始展示为动态库的内存申请大小和次数占比，点击饼图或列表可以查看对应动态库内部函数的内存申请大小和次数占比。
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/pnQv45c3TXe5Q8LIXfWONA/zh-cn_image_0000002847314129.png)
