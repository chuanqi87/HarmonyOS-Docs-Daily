[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-appfreeze-fault-analysis-0000002608180245)

[]()[]()  
# 故障分析
 

应用冻屏涵盖应用主线程卡死超时、用户输入处理超时、生命周期卡死超时等三类问题，主页面提供问题列表及趋势分析等功能；问题列表页面提供全方位的故障筛选能力，支持应用版本、系统版本、机型、时间等维度过滤能力；同时提供应用冻屏率、应用冻屏次数、应用冻屏设备数、设备总数的趋势分析能力；Top问题列表基于故障特征进行聚合，默认基于故障发生次数排序；TOP耗时函数通过采样栈日志聚合出高频业务函数，方便开发者聚焦头部问题快速提升应用质量。
 
[]()[]()
#### 问题筛选

在应用冻屏的问题列表中支持多维度的筛选能力，主要支持以下过滤功能：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/r_x54u0TQ0WP6DbRWPsD9Q/zh-cn_image_0000002819073114.png)
 
以下为应用冻屏故障图表对应的筛选条件说明：
  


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
设备终端当前运行的操作系统固件版本
  
 
 | 
故障原因
   | 
应用冻屏的故障原因分类
  
 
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
用于识别和汇聚同类应用冻屏问题的唯一标识
  
  
 
 
 
[]()[]()
#### 趋势分析

提供应用冻屏率、应用冻屏次数、应用冻屏设备数、设备总数的趋势分析能力，鼠标移动到折线时展示对应时间的故障数据，当前支持天级数据查看。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/-Q0fg77SRZ6cPdvzuGxaOg/zh-cn_image_0000002847273023.png)
 
 
[]()[]()
#### 应用冻屏信息详情

 
[]()[]()
#### [h2]AppRunningID

应用程序的运行唯一标识符，可以通过查询AppRunningID来查询指定运行时的应用冻屏信息
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/5CU3UvNJTE6oZKzY9iaKgw/zh-cn_image_0000002815587328.png)
 
 
[]()[]()
#### [h2]TOP问题列表

在时间范围与筛选维度的条件下，所有应用冻屏日志按照问题摘要进行聚合，展示了故障特征ID、问题定界、故障模块、冻屏类型、发生次数(占比)、影响设备(占比)、起止版本、问题状态、优先级、问题备注，同时支持查看问题详情；支持翻页每页10条聚合故障，聚合结果展示内容具体说明如下：
 

- 问题特征ID：基于故障类型、错误类型、故障模块维度信息进行哈希生成特征ID，用于问题聚合。

- 问题定界：基于故障模块及专家规则分析给出问题定界结论，初步定界为应用问题或系统问题。

- 冻屏类型：目前支持应用主线程卡死超时、用户输入处理超时、生命周期卡死超时三类问题。

- 故障模块：给出问题的关键堆栈或问题原因，一般为应用的业务堆栈。

- 发生次数(占比)：指定筛选条件下同一聚合根因的问题出现的次数及占比。

- 影响设备(占比)：指定筛选条件下同一聚合根因的问题出现的设备数及占比。

- 起止版本：给出该问题最早出现的版本及最后出现的版本，方便开发者识别是否为新增问题。

- 问题状态：用户可以给聚合的问题设置处理状态，包括“未处理”，“已忽略”，“处理中”，“已修复”。

- 优先级：设置问题的优先级，包括“高”，“中”，“低”。

- 问题备注：针对问题进行备注描述。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/TxQJltmGSNG2NqlxuiNrtA/zh-cn_image_0000002847183503.png)
 
 
[]()[]()
#### [h2]TOP耗时函数

通过采样栈聚合出耗时业务函数，开发者针对该函数进行性能优化可以减少整体卡死问题的出现概率，快速降低故障数；展示了耗时函数的函数名(文件名)、故障出现次数、采样栈调用次数、总耗时、最大耗时等信息，同时支持查看对应的问题列表。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/omXlRlaAQAabwidzygqcUA/zh-cn_image_0000002836312507.png)
 
 
[]()[]()
#### [h2]操作

点击查看快速跳转到故障详情，点击处理快速跳转到处理页面对故障进行处理。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/vPpaNps0T8qZqn5fRC8Cpw/zh-cn_image_0000002843867073.png)
 
 
[]()[]()
#### 问题详情

 
[]()[]()
#### [h2]问题概要

给出该类问题的聚合信息，包括问题特征ID、错误类型和故障模块。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/fdT91XhPSY2Zag5vhhDxzQ/zh-cn_image_0000002836192507.png)
 
 
[]()[]()
#### [h2]问题信息

用户可以给聚合的问题设置处理状态、设置问题的优先级，针对问题进行备注描述。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/jN6wNAi7Tu6YIvdhNfNCPA/zh-cn_image_0000002815576876.png)
 
 
[]()[]()
#### [h2]筛选条件

问题详情页面支持与故障分析页面相同的过滤筛选能力，用户点击聚合列表查看问题时，默认携带父页面的过滤条件；同时支持在详情页面进行条件修改(基于问题特征ID为必要条件)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/fz6cmdquR02eMARCEgizmg/zh-cn_image_0000002819632096.png)
 
 
[]()[]()
#### [h2]问题列表

聚合问题列表按时间排序(最近)，包含故障发生时间、应用版本、ROM版本信息，点击该问题右侧展示问题的详细信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/zygkCob4SeazBVrhdpRCcQ/zh-cn_image_0000002808272540.png)
 
 
[]()[]()
#### [h2]分析报告

分析报告展示该问题的基础信息，包括故障时间、应用版本、系统版本、设备型号等，同时给出故障详情，故障详情中包含分析概要、证据链、现场数据及采样栈日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/4cheRnqUQaWQ4wTd_CKAmw/zh-cn_image_0000002836192511.png)
 
 
[]()[]()
#### [h2]点赞点踩

对当前故障分析原因进行评价
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/lXarsMggTuKT2_97PsgvQQ/zh-cn_image_0000002843806185.png)
 
 
[]()[]()
#### [h2]下载日志

下载日志可以下载当前故障原始日志
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Ct_oGZghRR62zOXSChYgXA/zh-cn_image_0000002815593604.png)
 
 
[]()[]()
#### [h2]证据链

证据链综合展示故障卡死的相关信息，如可用内存异常、执行任务耗时长等内容，点击“查看详情”可快速跳转查看更多信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/aLYSKKJzS8ycbUrECcpKhA/zh-cn_image_0000002808112514.png)
 
 
[]()[]()
#### 现场数据

 
[]()[]()
#### [h2]堆栈信息

堆栈信息默认展示应用主进程的堆栈，如果有通信链，点击通信链上的进程可以切换查看不同进程的堆栈。对除故障线程和主线程外的其他线程，按同名或同类型统计聚类了线程，默认收起点击后可展开。
 
堆栈默认展示原始堆栈，点击还原堆栈根据提示上传符号表后，即可看到还原后的堆栈。默认只展开第一个线程的堆栈，通过展开堆栈可以快速展开和收起当前页的堆栈。默认收起系统堆栈，点击展开系统堆栈可以快速展开和收起当前页的系统堆栈。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/74RWkTmiSw2xQeD7m7GpWg/zh-cn_image_0000002836192503.png)
 
 
[]()[]()
#### [h2]还原堆栈

还原堆栈可以对应用栈进行还原，还原依赖应用上传的符号表。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/0hcMyQ8GSqmCxFJIiKk1HQ/zh-cn_image_0000002843805289.png)
 
 
[]()[]()
#### [h2]页面跟踪

页面跟踪给出应用崩溃前用户页面操作的流程，默认保留前条记录，开发者可通过“[调用SDK接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#appcrashpolicy24)”实现所有页面切换的记录。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/LHbyH629Teqq-jE_mQMJYA/zh-cn_image_0000002836312509.png)
 
 
[]()[]()
#### 采样栈日志

 
[]()[]()
#### [h2]火焰图

为了让用户高效聚焦到采样栈日志特征，平台对采集到的原始日志进行聚合处理，即从根节点开始统计每一层栈出现的次数，并生成了火焰图，由于调用栈采集的为连续时间内的执行情况，因此按照栈底往上，将相邻相同的帧进行合并，便可以将调用栈作为调用树，其中每个节点表示对应方法的执行耗时。默认展示原始堆栈，并通过颜色可以方便的区分系统函数及应用函数，用户重点查看红色标识的出错函数。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/CKzrmqCqSCOUbO2oGSF71A/zh-cn_image_0000002836312513.png)
 
 
[]()[]()
#### [h2]符号表

支持自动识别当前问题对应的应用版本，用户可针对该版本上传符号表（如 SourceMap、debug SO、namecache 等）。系统默认展示已上传的符号表信息，并支持下载与删除。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/UadHJNIRRO6W7-CV3U2ehQ/zh-cn_image_0000002843873579.png)
 
点击“上传符号表”按钮可上传其他符号表，限json,so,map,zip文件，单个文件不能大于3G。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/EqpyAVqTSnqsKNMkH6CpZg/zh-cn_image_0000002815765164.png)
 
 
[]()[]()
#### [h2]下钻分析

包括应用冻屏次数、应用冻屏设备数趋势图以及应用版本TOP5、系统版本TOP5和设备型号TOP5等数据
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/0jqUhHy9S3iQfhMCRSwHKA/zh-cn_image_0000002819233706.png)
