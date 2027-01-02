[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-oom-fault-analysis-0000002577580848)

[]()[]()  
# 故障分析
 

OOM通常指应用向ArkTS虚拟机申请内存时，系统检测出内存超过一定阈值进而导致的异常退出。
 
主页面提供问题列表及趋势分析等功能；问题列表页面提供全方位的故障筛选能力，支持应用版本、系统版本、机型、时间等维度过滤能力；同时提供OOM率、OOM次数、OOM设备数、设备总数的趋势分析能力；Top问题列表基于故障特征进行聚合，提供多个维度的聚合列表，默认基于故障发生次数排序，方便开发者聚焦头部问题快速提升应用质量。
 
[]()[]()
#### 问题筛选

在OOM的问题列表中支持多维度的问题筛选能力，主要支持以下的条件过滤：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/ZHIOFFXNSZSC6Yjk9CGkYg/zh-cn_image_0000002819073838.png)
 
以下为OOM故障图表对应的筛选条件说明：
  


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
设备的类型
  
 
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
故障原因
   | 
应用故障原因分类
  
 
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
  
  
 
 
 
[]()[]()
#### 趋势分析

提供OOM率、OOM次数、OOM设备数、设备总数的趋势分析能力，鼠标移动到折线时展示对应时间的故障数据，当前支持天级数据查看。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/MDBQB087RvyiOB6SeH2jsg/zh-cn_image_0000002819074062.png)
 
 
[]()[]()
#### OOM信息详情

 
[]()[]()
#### [h2]AppRunningID

应用程序的运行唯一标识符，可以通过查询AppRunningID来查询指定运行时的OOM信息
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/-sfVfZpVT2e6aBG4R_yDRg/zh-cn_image_0000002815735308.png)
 
 
[]()[]()
#### [h2]TOP问题列表

在时间范围与筛选维度的条件下，所有崩溃日志按照崩溃摘要进行聚合，展示了故障特征ID、问题定界、故障模块、发生次数(占比)、影响设备(占比)，分配内存大小，同时支持查看问题详情，问题备注及状态处理，每页10条翻页，聚合结果展示内容具体说明如下：
 

- 问题特征ID：基于故障类型、错误类型、故障模块维度信息进行哈希生成特征ID，用于问题聚合。

- 问题定界：基于故障模块及专家规则分析给出问题定界结论，初步定界为应用问题或系统问题。

- 故障模块：给出问题的关键堆栈或问题原因，一般为应用的业务堆栈。

- 发生次数(占比)：指定筛选条件下同一聚合根因的问题出现的次数及占比。

- 影响设备数(占比)：指定筛选条件下同一聚合根因的问题出现的设备数及占比。

- 分配内存大小(KB)：基于根因聚合后提前最后分配的内存，取聚合后最大值作为该问题的分配内存，关注一次性分配内存较大的问题。

- 起止版本：给出该问题最早出现的版本及最后出现的版本，方便开发者识别是否为新增问题。

- 问题状态：用户可以给聚合的问题设置处理状态，包括“未处理”，“已忽略”，“处理中”，“已修复”。

- 优先级：设置问题的优先级，包括“高”，“中”，“低”。

- 问题备注：针对问题进行备注描述。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/QdoTMzu1RFivuGRDeWXWhA/zh-cn_image_0000002836191477.png)
 
 
[]()[]()
#### [h2]操作

点击查看快速跳转到故障详情，点击处理快速跳转到处理页面对OOM进行处理。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/29iBBetrTImiSPIf48wG1w/zh-cn_image_0000002815589924.png)
 
 
[]()[]()
#### 问题详情

 
[]()[]()
#### [h2]问题概要

给出该类问题的聚合信息，包括问题特征ID、错误类型、异常描述和故障模块。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/xOGmsRl6T2qikPeBDDunxg/zh-cn_image_0000002808111468.png)
 
 
[]()[]()
#### [h2]问题信息

用户可以给聚合的问题设置处理状态、设置问题的优先级，针对问题进行备注描述。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/TCF93FLsSrCzc4TsDPwCQw/zh-cn_image_0000002843869947.png)
 
 
[]()[]()
#### [h2]筛选条件

问题详情页面支持与故障分析页面相同的过滤筛选能力，用户点击聚合列表查看问题时，默认携带父页面的过滤条件；同时支持在详情页面进行条件修改(基于问题特征ID为必要条件)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/fnz8aTPrR22OzXIfE3t1Rw/zh-cn_image_0000002847273769.png)
 
 
[]()[]()
#### [h2]问题列表

聚合问题列表按时间排序(最近)，包含故障发生时间、应用版本、ROM版本信息，点击该问题右侧展示问题的详细信息，每页展示10条数据，支持翻页功能。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/LmehavGXQqigfLSrtODdPQ/zh-cn_image_0000002836311489.png)
 
 
[]()[]()
#### [h2]分析报告

分析报告展示该问题的基础信息，包括故障时间、应用版本、系统版本、设备型号等，同时给出故障详情，故障详情中包含OOM原因、修复建议、堆栈信息及现场数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/tg5TCTchS2qyFF75fTvACg/zh-cn_image_0000002808271492.png)
 
 
[]()[]()
#### [h2]点赞点踩

对当前故障分析原因进行评价
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/5Jqo0Gy0RmGOgl_qogGzXQ/zh-cn_image_0000002815766448.png)
 
 
[]()[]()
#### [h2]下载日志

下载日志可以下载当前故障原始日志
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/E1sN8PL4QjakNoixmumesw/zh-cn_image_0000002815596004.png)
 
 
[]()[]()
#### [h2]堆栈信息

堆栈信息详细展示当前崩溃问题堆栈，是分析解决崩溃问题最直接的信息。原始堆栈经过结构化处理，FFRT等相似线程进行聚合，同时支持对每个线程堆栈进行展开及收起，开发者聚焦在故障线程的堆栈进行分析定位；通过颜色标识应用函数及系统函数，同时支持线程名称、Tid、函数名搜索。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/C-yngAXmSxmtqSzhndSK5g/zh-cn_image_0000002819074638.png)
 
 
[]()[]()
#### [h2]还原堆栈

还原堆栈可以对应用栈进行还原，还原依赖应用上传的符号表。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/jQGl9Sc0RUqXCQgxu-BI_Q/zh-cn_image_0000002815765838.png)
 
 
[]()[]()
#### 现场数据

页面跟踪
 
页面跟踪给出了应用崩溃前用户页面操作的流程，默认保留前条记录，开发者可“[通过调用SDK接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#appcrashpolicy24)”实现所有页面切换的记录。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/5uiFjTwbRACHmzUBa0lsYA/zh-cn_image_0000002808271494.png)
 
 
[]()[]()
#### [h2]符号表

支持自动识别当前问题对应的应用版本，用户可针对该版本上传符号表（如 SourceMap、debug SO、namecache 等）。系统默认展示已上传的符号表信息，并支持下载与删除。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/iihWrL1SRQqhjazu-mNChg/zh-cn_image_0000002843856611.png)
 
点击“上传符号表”按钮可上传其他符号表，限json、so、map、zip文件，单个文件不能大于3G。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/jD2K1vMhTZO7x-JZcKFdIA/zh-cn_image_0000002843776617.png)
 
 
[]()[]()
#### [h2]下钻分析

包括OOM次数、OOM设备数趋势图以及应用版本TOP5、系统版本TOP5和设备型号TOP5等数据
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/liDCg2O-Sn2U50O1gqF-SA/zh-cn_image_0000002843795063.png)
