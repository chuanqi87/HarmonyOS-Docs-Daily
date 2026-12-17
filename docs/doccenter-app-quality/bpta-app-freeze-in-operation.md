[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-app-freeze-in-operation)

[]()[]()  
# 运维态高效处理应用冻屏
 

[]()[]()
#### 概述

应用冻屏是应用性能优化的重要问题，本文介绍在运维态下如何通过应用质量管理（APMS）平台（[业务介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-introduction-0000002236333914)）对应用冻屏事件进行标准化排查、分析、定位和修复的闭环流程。
 
 
[]()[]()
#### 运维态应用冻屏分析流程

 
[]()[]()
#### [h2]标准化排查流程

排查流程如下图所示：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/UglTHk46Qwy5cYuJ-Z7x6Q/zh-cn_image_0000002644931542.png)
 
 
排查步骤
 

- 在APMS平台配置应用冻屏监控告警规则，设置监控时段、频率和触发条件。

- 通过APMS故障指标、APMS故障分析页面，可筛选冻屏类型问题，查看冻屏趋势、TOP问题列表与TOP耗时函数。

- 分析故障模块、发生次数、影响设备数等关键信息，定位高优问题。查看问题详情，通过AI分析、证据链、现场数据、采样栈数据，深入分析冻屏原因。

- 根据修复建议优化代码，并验证修复效果，形成闭环。

 
[]()[]()
#### [h2]指标监控与关键信息提取

1、应用冻屏监控信息详情
 
在故障分析页面中，开发者可查看应用的TOP问题列表，结合业务对问题进行描述，标记优先级与问题状态，优先处理未修复的高优先级问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/2XMpRcsRSF2eNAir_oTNfw/zh-cn_image_0000002675091251.png)
 
页面也展示应用的TOP耗时函数，开发者可重点关注问题高发的函数并结合业务优先级进行修改优化。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/3GnH_x2LSh-KTO9FZQycwQ/zh-cn_image_0000002675011409.png)
 
2、关键指标说明
 

- 故障模块：发生冻屏的模块或组件，用于定位问题范围。

- 发生次数（占比）：冻屏问题发生的频率，帮助判断问题严重程度。

- 影响设备数（占比）：受影响的设备数量，评估问题影响面。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/esqd2CadQDae0lb1wYc-xQ/zh-cn_image_0000002645091456.png)
 
3、关键信息提取
 
开发者在分析冻屏问题时，需要重点关注问题详情页的以下信息：
 

- 冻屏趋势图表
在问题详情页下钻分析可设置筛选条件，查看冻屏在不同时间、不同版本、不同设备维度的发生频率。例如，某次版本更新后该类冻屏量激增，通常表明新引入的问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/XHQLS_tsSsmeOacDw6n_xg/zh-cn_image_0000002644931544.png)
 

- 环境上下文
包括设备信息、系统版本、应用版本、前后台状态等，帮助判断冻屏发生的具体环境。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/ZC-wHe8cS1Co7Gd5YRsS8Q/zh-cn_image_0000002675091253.png)
 

- 证据链
证据链可查看堆栈信息，问题堆栈会有红色高亮显示，可查看问题发生的业务代码位置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/niKy6wbcStO6XBjQF9YUhg/zh-cn_image_0000002675011411.png)
 

 
 
[]()[]()
#### APMS平台应用冻屏问题分析案例

 
[]()[]()
#### [h2]APMS故障预警

可以在故障预警平台的告警规则页面创建告警。根据实际的业务情况，选择合适监控时段、监控频率、告警触发条件等，应用冻屏的指标类型是属于APP_FREEZE。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/1nN6iKSzTo-TQlkBNlEibQ/zh-cn_image_0000002645091458.png)
 
配置告警规则后，当应用触发冻屏事件，设备会上报故障信息。系统会开始收集后台数据，当满足告警触发条件后，会触发预警。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/3ob3DDIuR7GHD_DEig7MQA/zh-cn_image_0000002644931546.png)
 
收到预警后，可以点击查看进入故障指标页面。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/BEMvNUMeTRSRc4t8yoQYjA/zh-cn_image_0000002675091255.png)
 
页面包含趋势分析、维度分布和问题列表。开发者可在界面上设置不同的筛选条件，对冻屏问题进行个性化分析。点击TOP问题列表中的“查看”，可进入详情页查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/38GN2Jy5QJqRyiiw2W_C7A/zh-cn_image_0000002675011413.png)
 
开发者也可以直接点击故障分析页面，经过条件筛选后可查看具体的TOP问题列表，点击查看可进入问题详情页进一步分析。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/b7SEhV4_S7uTbJjNW847rA/zh-cn_image_0000002645091462.png)
 
 
[]()[]()
#### [h2]问题查看与聚类

聚类规则说明
 
平台根据以下规则进行问题聚类：
 

- 相同特征ID：将具有相同特征ID的问题聚合在一起。

- 相同函数名：同一函数发生的冻屏问题会被聚合在一起。

 
TOP问题查看
 
进入故障分析界面，筛选冻屏问题范围：
 
在界面可以设置不同的筛选条件对冻屏问题进行个性化分析。筛选条件设置完成后点击“查询”，即可查看指定时间范围和条件下的三类指标数据的变化趋势，包括冻屏率、冻屏次数、冻屏设备数。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/LNmQb7NOSYOgaeRiuTg53Q/zh-cn_image_0000002644931548.png)
 
TOP根因聚类
 
完成筛选后，开发者可进一步查看TOP问题列表，在问题列表中，每个问题都是同一类问题的汇总。APMS平台会将具有相同特征ID的问题聚合成一条记录，并按照发生次数进行排序，开发者可高优处理TOP问题。点击“查看”进入问题详情页，进一步查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/1DKR6oSES9qosC_E6uhPtA/zh-cn_image_0000002675091259.png)
 
开发者也可以查看TOP耗时函数，APMS会根据函数名，将相同函数发生的问题聚类成一个记录，并按照故障出现次数进行排序，开发者可根据函数名排查自己的业务逻辑。点击“查看”进入问题详情页，进一步查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/JpzFRLvfQe-oaKAva2SiBA/zh-cn_image_0000002675011415.png)
 
 
[]()[]()
#### [h2]根因定位与分析

基础定位信息
 
点击应用冻屏信息详情列表某个问题进入详情页后，APMS将提供以下核心分析信息，帮助开发者定位根因。
 

- 问题概要：展示问题的核心身份信息，包括问题特征ID、故障原因、故障模块，帮助开发者快速判断冻屏的基本属性。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/TkZiodZ-Qoa2_TBe6UMOnw/zh-cn_image_0000002645091464.png)
 

- 聚类数据：基于堆栈关键行和过滤条件，筛选同类故障并进行聚类，从而帮助开发者评估问题的影响范围与严重程度。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/iyNLEktyT8CoPl4lTh4Pyg/zh-cn_image_0000002644931550.png)
 

- 分析报告：提供问题发生时的完整上下文，包括环境信息（设备型号、系统版本、ROM 版本、前后台状态等）、堆栈信息、日志文件，并基于分析结果给出修复建议，辅助开发者高效完成问题排查与闭环。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/8lY0MFcTQ3uY-9lu8iT3uA/zh-cn_image_0000002675091261.png)
 

- 故障详情：可根据平台解析出的故障原因，参照修复建议定位代码问题，完成问题修复与验证。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/oZp0MV6GSDyB-vQgSpa3kQ/zh-cn_image_0000002675011417.png)
 

- 证据链：证据链会展示问题发生的堆栈并标出故障处，同时会说明问题根因的判断依据。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/HqY9DJB8Q3KJ0f4cIAQrEQ/zh-cn_image_0000002645091466.png)
 

- 现场数据：现场数据为开发者提供冻屏时刻的完整运行上下文（包含堆栈信息、页面导航轨迹、CPU信息、内存信息与热档位等），便于精准还原用户操作路径与触发场景。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/lzvmK5HnQBOa8iQSruFLfQ/zh-cn_image_0000002644931552.png)
 

- 采样栈还原堆栈：通过上传SourceMap或.so符号表文件，可将混淆后的堆栈地址还原为可读的代码行号与函数名。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/3w8lGqCmSJCvhLa1YyGlqA/zh-cn_image_0000002675091263.png)
 

 
下钻分析
 
下钻分析的核心逻辑是：从一个汇总的指标或表象问题出发，将其拆分为多个组成部分，然后挑出最关键的线索继续向下拆分。重复这一过程，直至定位到具体的根因。平台会根据聚类id或pathname（函数/so路径名称）进行聚类并筛选TOP应用版本、系统版本以及设备型号。开发者可根据此重点关注问题高发的版本及设备，更精确的定位问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/UyWM9goaT-WXv9qoFfZngg/zh-cn_image_0000002675011419.png)
 
AI分析
 
平台提供了AI分析日志的功能，会解析问题堆栈，并给出问题根因以及修复建议，协助开发者处理问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/blQlt5fRQsSgE9fuvtdqIA/zh-cn_image_0000002645091468.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/jcjVRIZmQ4KoOFSSoYDl6Q/zh-cn_image_0000002644931554.png)
 
 
[]()[]()
#### [h2]修复建议与问题闭环

修复建议
 
故障详情页面会给到修复建议，开发者可以通过给出的建议优化代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/Q_tMLrPSSsGOY2fq0reSSQ/zh-cn_image_0000002675091265.png)
 
问题闭环
 

- 修改问题之后，可以在分析页面的问题列表中，将对应的问题处标记已修复，并关注新版本的冻屏数据。

- 对比修复前后的问题发生率，确认修复是否有效。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/wesjlQaWTE21BzJSeDG6JA/zh-cn_image_0000002675011421.png)
 
故障模式库
 
故障模式库中会收录常见的应用冻屏事件，针对不同的冻屏事件提供最佳实践和修复方案，并提供案例库，收录冻屏问题案例和解决过程。开发者可以根据故障匹配到对应的案例，更方便高效的优化问题。
 
 
[]()[]()
#### 基于Operation Analyzer平台分析

Operation Analyzer平台是指DevEco Studio的Operation Analyzer插件。在DevEco Studio上可以通过此插件查看到应用对应的故障数据，数据和APMS平台上一致。
 
 
[]()[]()
#### [h2]Operation Analyzer平台入口

打开DevEco Studio后，在左侧可看到Operation Analyzer图标，点击后选择应用，再点击应用冻屏即可查看该类故障数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/uwI7k09pRK6prMqThG-jbw/zh-cn_image_0000002645091470.png)
 
 
如果左侧没有出现Operation Analyzer平台图标，也可通过上方导航栏的视图窗口进入。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/5qSj-RK8SXavb0R7C2LIzw/zh-cn_image_0000002644931558.png)
 
[]()[]()
#### [h2]问题分析

Operation Analyzer平台问题查看
 
 
开发者可自定义筛选条件来筛选需要查看的问题，可点击功能列表下具体的问题进一步查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/WUKPTjZqR_e-z7YwuNl1qA/zh-cn_image_0000002675091269.png)
 
开发者也可以点击耗时函数列表，然后点击具体的耗时函数，进一步查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/KoCX7h8XT_2kaCSGwQCy5g/zh-cn_image_0000002675011423.png)
 
Operation Analyzer平台问题详情
 
平台的问题详情页同APMS平台功能相同，开发者可查看故障分析与修复建议排查问题。如果修复建议不能支撑解决问题，可进一步查看证据链、现场数据、采样栈日志进行具体分析。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/pYrkthj-T6q64nVL9-tL9g/zh-cn_image_0000002645091472.png)
 
开发者也可以查看问题分布图表，定位问题高发的应用版本、设备型号与系统版本，辅助进一步分析。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/M4777pvhQFGq1blSig6cgg/zh-cn_image_0000002644931560.png)
 
Operation Analyzer关联离线符号表
 
Operation Analyzer平台提供了堆栈还原的能力，可以通过上传符号表（.so/.map/.json文件）完成堆栈还原，辅助分析问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/-mtPpnh8Tk2jLvDAFidrRw/zh-cn_image_0000002675091271.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/ewy-X7wUTl-RS7fKU6rzsQ/zh-cn_image_0000002675011425.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/yLahylcIQpCAhiaxrcAlUg/zh-cn_image_0000002645091474.png)
 
Operation Analyzer关联代码
 
堆栈还原后，Operation Analyzer平台可将故障处与项目代码相关联。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/LrGYwshZTUSdGsj10clrmA/zh-cn_image_0000002644931562.png)
 
点击故障处可跳转到源码中对应的代码行，可辅助开发者更高效的定位问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/XI84G4CSRi-CvfAnnLFLSA/zh-cn_image_0000002675091273.png)
 
[]()[]()
#### [h2]问题修复

Operation Analyzer平台会给出故障分析与修复建议，开发者可根据修复建议修复问题代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/EXkKiN3bRemYRrK8KOO82Q/zh-cn_image_0000002675011427.png)
