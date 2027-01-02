[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-crash-fault-analysis-0000002577659252)

[]()[]()  
# 故障分析
 

崩溃涵盖CPP CRASH、JS ERROR两类问题，主页面提供问题列表及趋势分析等功能；问题列表页面提供全方位的故障筛选能力，支持应用版本、系统版本、机型、时间等维度过滤能力；同时提供崩溃率、崩溃次数、崩溃设备数、设备总数的趋势分析能力；Top问题列表基于故障特征进行聚合，提供多个维度的聚合列表，默认基于故障发生次数排序，方便开发者聚焦头部问题快速提升应用质量。
 
[]()[]()
#### 问题筛选

在崩溃的问题列表中支持多维度的问题筛选能力，支持以下过滤条件：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/Ws5mJMBhQaqg36i1kWkQuw/zh-cn_image_0000002819229958.png)
 
以下为崩溃故障图表对应的筛选条件说明：
  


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
崩溃的类型，可选值为：CPP_CRASH、JS_ERROR、GWP_ASAN、FDSAN
  
 
 | 
故障指纹
   | 
系统侧基于故障特征生成的ID，非唯一主键，可以用于辅助查询相似问题。
  
  
 
 
 
[]()[]()
#### 趋势分析

提供崩溃率、崩溃次数、崩溃设备数、设备总数的趋势分析能力，鼠标移动到折线时展示对应时间的故障数据。当前支持按天粒度查看数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/DKsA2cBQT0ueVeGZMZRoog/zh-cn_image_0000002819070100.png)
 
 
[]()[]()
#### 崩溃信息详情

 
[]()[]()
#### [h2]AppRunningID

应用程序的运行唯一标识符，可以通过查询AppRunningID来查询指定运行时的崩溃信息
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/nM9gWe9rQxOvuqJGWuijfg/zh-cn_image_0000002843781247.png)
 
 
[]()[]()
#### [h2]TOP问题列表

在时间范围与筛选维度的条件下，所有崩溃日志按照崩溃摘要进行聚合，展示了故障特征ID、问题定界、故障类型、错误类型、故障模块、发生次数(占比)、影响设备(占比)，同时支持查看问题详情、支持翻页每页10条聚合故障，聚合结果展示内容具体说明如下：
 

- 问题特征ID：基于故障类型、错误类型、故障模块维度信息进行哈希生成特征ID，用于问题聚合。

- 问题定界：基于故障模块及专家规则分析给出问题定界结论，初步定界为应用问题或系统问题。

- 崩溃类型：崩溃类问题包含JS_ERROR、CPP_CRASH、GWP-ASAN、FDSAN几类异常。

- 故障模块：给出问题的关键堆栈或问题原因，一般为应用的业务堆栈。

- 发生次数(占比)：指定筛选条件下同一聚合根因的问题出现的次数及占比。

- 影响设备(占比)：指定筛选条件下同一聚合根因的问题出现的设备数及占比。

- 起止版本：给出该问题最早出现的版本及最后出现的版本，方便开发者识别是否为新增问题。

- 问题状态：用户可以给聚合的问题设置处理状态，包括“未处理”，“已忽略”，“处理中”，“已修复”。

- 优先级：设置问题的优先级，包括“高”，“中”，“低”。

- 问题备注：针对问题进行备注描述。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/Fy1icqRbQfO_SML5DQh88g/zh-cn_image_0000002847184139.png)
 
 
[]()[]()
#### [h2]操作

点击查看快速跳转到故障详情，点击处理快速跳转到处理页面对故障进行处理。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/Maeey39AQ3mMJ7IPyfdSuQ/zh-cn_image_0000002843866055.png)
 
 
[]()[]()
#### 问题详情

 
[]()[]()
#### [h2]问题概要

给出该类问题的聚合信息，包括问题特征ID、[错误类型](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cppcrash-guidelines#系统处理的崩溃信号)、异常描述和故障模块
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/tza4i03hR6ypq1uHxZNukg/zh-cn_image_0000002847789785.png)
 
[]()[]()
#### [h2]问题信息

用户可以给聚合的问题设置处理状态、设置问题的优先级，针对问题进行备注描述。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/d1LKIPRNTUCasbUsKlqcuA/zh-cn_image_0000002815590054.png)
 
 
[]()[]()
#### [h2]筛选条件

问题详情页面支持与故障分析页面相同的过滤筛选能力，用户点击聚合列表查看问题时，默认携带父页面的过滤条件；同时支持在详情页面进行条件修改(基于问题特征ID为必要条件)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/27gTs1bIQ_ebWYGoRdU3TA/zh-cn_image_0000002847270237.png)
 
 
[]()[]()
#### [h2]问题列表

聚合问题列表按时间排序(最近)，包含故障发生时间、应用版本、ROM版本信息，点击该问题右侧展示问题的详细信息，每页展示10条数据，支持翻页功能。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/C3R5T2URSzaYcKK_JD5Xyg/zh-cn_image_0000002847310567.png)
 
 
[]()[]()
#### [h2]分析报告

分析报告展示故障问题的基础信息，涵盖故障时间、应用版本、系统版本、设备型号等内容；同时提供故障详情，包含崩溃原因、修复建议、堆栈信息及现场数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/30Cd3ybrR96Tq1_S4s38Ug/zh-cn_image_0000002836192245.png)
 
 
[]()[]()
#### [h2]点赞点踩

对当前故障分析原因进行评价
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/TiXh3K9eS2qSO_9kCV6PGA/zh-cn_image_0000002843886077.png)
 
 
[]()[]()
#### [h2]下载日志

下载日志可以下载当前故障原始日志
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/PuOTFidXRxq22tnAh7zElA/zh-cn_image_0000002819178342.png)
 
 
[]()[]()
#### [h2]堆栈信息

堆栈信息详细展示当前崩溃问题的调用堆栈，是分析和解决崩溃问题最直接的依据。原始堆栈经过结构化处理，对 FFRT 等相似线程做聚合处理；同时支持各线程堆栈的展开与收起，方便开发者聚焦故障线程堆栈进行分析定位。页面通过颜色标识应用函数与系统函数，支持按线程名称、Tid、函数名进行搜索。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/4TBxatX8QT-_k7xR7gMKLg/zh-cn_image_0000002836312259.png)
 
 
[]()[]()
#### [h2]还原堆栈

还原堆栈可以对应用栈进行还原，还原依赖应用上传的符号表。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/egH6Lib6RzWZC9seaWhUBQ/zh-cn_image_0000002815765004.png)
 
 
[]()[]()
#### 现场数据

 
[]()[]()
#### [h2]栈地址空间

程序运行时，操作系统会在计算机内存中为其分配独立内存空间，并将该空间划分为代码区、数据区、堆区、栈区等不同区域。栈地址空间可展示栈相关内存分配信息，点击展开即可查看完整详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/zErFzFQJQNOVGG_ivnw21Q/zh-cn_image_0000002808272262.png)
 
 
[]()[]()
#### [h2]寄存器信息

寄存器信息展示故障崩溃时的寄存器现场内容，包含寄存器、寄存器地址、寄存器内存值、附近地址内存值、内存段文件名等信息，可用于分析空指针及对象异常类问题；支持按寄存器地址、内存段文件名过滤数据，每页展示 10 条信息并支持翻页操作。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/RJqsILgjTKeTmSZmqyCRvA/zh-cn_image_0000002808272256.png)
 
 
[]()[]()
#### [h2]FD信息

FD信息展示崩溃发生时的FD使用状态，包含当前已使用 FD 数、当前未使用 FD 数、单进程最大可使用FD数，并按照FD类型、数量、占比进行分类。FD 详情中展示具体被打开的FD资源路径，同时在尾部标识指向该路径的FD个数。开发者可利用FD信息辅助排查问题，识别崩溃发生时打开数量过多的FD类型，便于针对性优化整改。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/UzgfSOzrSa-i6A3BOwxC3g/zh-cn_image_0000002808272258.png)
 
 
[]()[]()
#### [h2]页面跟踪

页面跟踪可还原应用崩溃前的用户页面操作链路，默认保留最近 20 条操作记录；开发者可通过“[调用SDK接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#appcrashpolicy24)” ，实现全量页面切换行为的完整记录。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/iaGzSQOSRfmfZ7b8rIGuLw/zh-cn_image_0000002836312253.png)
 
 
[]()[]()
#### [h2]符号表

支持自动识别当前问题对应的应用版本，用户可针对该版本上传符号表（如SourceMap、debug SO、namecache等）。系统默认展示已上传的符号表信息，并支持下载与删除。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/IeEQIF3HRqudwPPehHnZXg/zh-cn_image_0000002836312255.png)
 
点击“上传符号表”按钮可上传其他符号表，限json、so、map、zip文件，单个文件不能大于3G。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/1hOxxtQKS1KyKLo_i4pWYw/zh-cn_image_0000002808112240.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/EF3X5btOTJmpQX1upX2dWQ/note_3.0-zh-cn.png) 

符号表上传失败请先参考“[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-faq-0000002271373129#section181581949184719)”自排查。
 

 
 
[]()[]()
#### [h2]下钻分析

包括崩溃次数、崩溃设备数趋势图以及应用版本TOP5、系统版本TOP5和设备型号TOP5等数据
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/3RT_YY_XQB2dGFpXomAf-g/zh-cn_image_0000002847270829.png)
