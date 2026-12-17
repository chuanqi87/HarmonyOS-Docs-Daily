[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-native-leak-in-operation)

[]()[]()  
# 运维态高效处理Native泄漏
 
 
[]()[]()
#### 概述

Native内存泄漏是一种常见的泄漏类型。本文档主要介绍在运维态下如何利用应用质量管理（APMS）平台（[业务介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-introduction-0000002236333914)）完成Native内存泄漏的监控、分析、定位及修复全流程。
 
  
[]()[]()
#### 运维态Native泄漏分析流程

  
[]()[]()
#### [h2]标准化排查流程

排查流程如下图所示：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/ISfoAJ32RnaVQAVX5_UHmA/zh-cn_image_0000002835662797.png)
 
排查步骤
 

- 
APMS故障预警配置：在APMS平台配置Native泄漏监控告警规则，设置监控时段、频率和触发条件。
  

- 
问题查看与聚类：通过故障预警或主动分析页面，筛选PSS_MEMORY和RSS_LEAK类型的泄漏问题，查看Native泄漏趋势与TOP问题列表。
  

- 
根因定位与分析：分析故障模块、发生次数、影响设备数等关键信息，定位高优先级问题。查看问题详情，通过证据链、分配栈信息和符号表还原堆栈，深入分析泄漏原因。
  

- 
修复与验证闭环：根据修复建议优化代码，并验证修复效果，形成闭环。
  

 
具体排查操作步骤可参考：[APMS平台Native泄漏分析案例](#apms平台native泄漏分析案例)。
 
  
[]()[]()
#### [h2]指标监控与关键信息提取

Native泄漏监控信息详情
 
在故障分析页面中，APMS基于堆栈关键行对同类异常进行精准汇聚，将具有相同泄漏根因和主泄漏方法的异常报告自动聚合成同一类问题，并按照发生占比排序。开发者可查看应用的TOP问题列表，结合业务对问题进行描述，标记优先级与问题状态，高优先处理未修复的高优先级问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/fSaxDtkXSE2A2P9B2L_EoA/zh-cn_image_0000002835942799.png)
 
关键指标说明
 

- 
故障模块：发生泄漏的模块或组件，用于定位问题范围。
  

- 
发生次数（占比）：泄漏问题发生的频率，帮助判断问题严重程度。
  

- 
影响设备数（占比）：受影响的设备数量，评估问题影响面。
  

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/Jxszdc2KSUOGYYEJJn0cLA/zh-cn_image_0000002807502806.png)
 
故障详情页关键信息提取
 
故障详情页面可以通过证据链和堆栈信息进一步分析泄漏的原因。
 

- 
证据链
 
根据泄漏堆块的分配内存大小区分主次泄漏堆块。展示主次可疑泄漏方法详情以及对应的修复建议。排查优先从主泄漏堆块切入，核查主泄漏方法是否存在异常。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/8JfhUI_VQOGMJLXXXedZYw/zh-cn_image_0000002807782798.png)
  

- 
分配栈信息
 
展示当前选中的泄漏堆块和泄漏方法对应的堆栈信息。通过堆栈分配详情、堆栈树分配和火焰树三种不同的形式展现，以便开发者更直观更便捷地查看分配栈信息。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/Hy9Sunu0QjKRYg9MWYA3XQ/zh-cn_image_0000002835662799.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/lMENtWfdRtOk_51Y2QZfUQ/zh-cn_image_0000002835942801.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/HEHZa8QZTSS29t-RKh92QQ/zh-cn_image_0000002807502808.png)
  

- 
还原堆栈（符号表上传）
 
通过上传SourceMap或.so符号表文件，可将混淆后的堆栈地址还原为可读的代码行号与函数名。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/SnoUBaC7Q0mRzukO689_4Q/zh-cn_image_0000002807782800.png)
  

 
  
[]()[]()
#### APMS平台Native泄漏分析案例

  
[]()[]()
#### [h2]灰度任务创建

应用灰度特性是一种运维态功能，用于精准采集故障日志。开发者在端侧集成[应用灰度采集](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hiretrieval-intro)功能后，该应用可参与应用灰度活动。通过云端平台进行[灰度采集](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-gray-scale-collect-0000002619401669)，可圈选部分设备开启故障日志精准采集，帮助开发者快速定位故障。
 
  
[]()[]()
#### [h2]APMS故障预警

可以在故障预警平台的告警规则页面，新建告警任务。结合实际业务场景，选择合适的监控时段、监控频率、告警触发条件及其他告警指标，其中Native泄漏对应的指标类型为MEMORY_LEAK。
 
建议配置以下告警规则：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/j_e-tpidR2OdJkxwYqul2Q/zh-cn_image_0000002835662801.png)
 
配置告警规则后，当应用触发Native泄漏事件，设备会上报故障信息。系统开始收集后台数据，满足告警触发条件后，系统将发出预警。可参照下图步骤查看故障告警：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/hQXVRoWZT_Ow_LpJ4MG7Mg/zh-cn_image_0000002835942803.png)
 
收到预警后，可点击“查看”进入故障指标页面。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/Jdg_o0gjQlCNUlpZuRQTjg/zh-cn_image_0000002807502810.png)
 
故障指标页面包含趋势分析、维度分布和TOP问题列表。开发者可以在界面设置不同的筛选条件对冻屏问题进行个性化分析。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/HozhuKoXQhWHm2bsKJVhsw/zh-cn_image_0000002807782802.png)
 
点击TOP问题列表中的查看，可以进入问题详情页查看问题详情，进一步分析。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/LOfgG8aEQ7-lIscfPk3IIw/zh-cn_image_0000002835662803.png)
 
开发者也可直接点击故障分析页面，通过条件筛选查看具体的TOP问题列表，点击查询按钮进入问题详情页进行进一步分析。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/Nps5I9SWR16rAjjqSz7Pyg/zh-cn_image_0000002835942805.png)
 
  
[]()[]()
#### [h2]问题查看与聚类

聚类规则说明
 
平台根据以下规则进行问题聚类：
 

- 相同特征ID：将具有相同特征ID的问题聚合在一起。

 
TOP根因聚类
 
在问题列表中，每个问题都是同一类问题的汇总。APMS基于堆栈关键行进行准确的同类异常汇聚，将具有相同或相似泄漏堆栈的异常报告自动聚合成一个问题。开发者可点击“查看”进入问题详情页查看详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/Z07vebA-QIim-dMiefY14A/zh-cn_image_0000002807502812.png)
 
  
[]()[]()
#### [h2]根因定位与分析

基础信息定位
 
点击问题列表中的某个问题进入详情页后，APMS 将提供以下核心分析信息，帮助开发者高效定位根因。
 
问题概要：展示问题的核心身份信息，包括故障类型、故障模块，帮助开发者快速判断崩溃的基本属性。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/xaIgA__zQhuoyhjVJgNLGA/zh-cn_image_0000002807782804.png)
 
聚类数据：基于堆栈关键行和过滤筛选跳转聚类同类故障，帮助开发者评估问题的影响范围与严重程度。
 
分析报告：提供问题发生时的完整上下文，包括环境信息（设备型号、系统版本、ROM版本、前后台状态等）、堆栈信息、日志文件，并基于分析结果给出修复建议，辅助开发者高效完成问题排查与闭环。此处demo展示的故障模块是leak_thread。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/pX4DvdwJTj6iOxn6FD50DQ/zh-cn_image_0000002835662805.png)
 
证据链分析
 
证据链展示主泄漏和次泄漏具体方法位置。开发者可根据平台解析出的泄漏堆栈和故障原因，参照优化建议定位问题代码，完成修复与验证。
 
根据故障详情分析得出：可以看出规格为4096B的堆块为核心泄漏堆块，libanon.so为核心泄漏库，leak_thread为核心泄漏方法。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/W5UOJV3wQWWE0S_oawUNXw/zh-cn_image_0000002835942807.png)
 
堆栈信息分析：三种形式（堆栈分配详情、堆栈树分配和火焰树）用于查看方法调用关系和疑似泄漏故障处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/Xaf4ESpxSyKgWch5p3RqBQ/zh-cn_image_0000002807502814.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/8o5lrmtMQxy0AAfA5H64cA/zh-cn_image_0000002807782806.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/GHskdNgDRBaln5XlAKeAFQ/zh-cn_image_0000002835662807.png)
 
下钻分析
 
下钻分析的核心逻辑是从一个汇总的指标或表象问题出发，将其拆分成多个组成部分，然后挑出最关键的线索继续向下拆分，不断重复这个过程，直到定位到具体的根因。平台会根据故障特征ID进行聚类并筛选TOP应用版本、系统版本以及设备型号。开发者可根据此重点关注问题高发的版本及设备，更精确的定位问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/KkCKkpFbS8-wcqwjwa84Vg/zh-cn_image_0000002835942809.png)
 
  
[]()[]()
#### [h2]修复与验证闭环

修复建议
 
故障详情页面会提供修复建议，开发者可根据建议优化代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/rQOU2JmqTqWFIfNUPhvQnw/zh-cn_image_0000002807502816.png)
 
修复建议与闭环
 

- 
修改问题之后，可以在分析页面对应的泄漏对象标记已修改，并关注新版本的崩溃数据。
  

- 
对比修复前后的问题发生率，确认修复是否有效。
  

 
故障模式库
 
故障模式库中会收录常见的Native泄漏事件，针对不同的Native泄漏事件提供最佳实践和修复方案，并且还会提供案例库、收录Native泄漏问题案例和解决过程。开发者可以根据故障匹配到对应的案例，更方便高效的优化问题。
 
  
[]()[]()
#### 基于Operation Analyzer平台分析

Operation Analyzer是DevEco Studio的插件，通过该插件可查看应用故障数据，数据与APMS平台一致。
 
  
[]()[]()
#### [h2]Operation Analyzer平台入口

打开DevEco Studio后，在左侧可看到Operation Analyzer图标，点击后选择应用，再点击资源泄漏即可查看该类故障数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/JCTpzFcyTteVvNRDGen1Yg/zh-cn_image_0000002807782808.png)
 
  
[]()[]()
#### [h2]问题分析

Operation Analyzer平台问题查看
 
开发者可自定义筛选条件筛选需要查看的问题，可点击功能列表下具体的问题进一步查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/x-rUzBRMRbSsLupFR6GnMw/zh-cn_image_0000002835662809.png)
 
Operation Analyzer平台问题详情
 
平台的问题详情页同APMS平台功能相同，开发者可查看故障分析与修复建议排查问题。如果修复建议不能支撑解决问题，可进一步查看证据链、现场数据进行具体分析，符号表页签支持上传符号表，还原堆栈信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/pAPJjjrgQlS8XkDYwG_sgw/zh-cn_image_0000002835942811.png)
 
开发者也可以查看问题分布图表，定位问题高发的应用版本、设备型号与系统版本，辅助进一步分析。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/sacvL5M5Qj6od0njNAuzBw/zh-cn_image_0000002807502818.png)
 
Operation Analyzer关联离线符号表
 
Operation Analyzer平台提供了堆栈还原的能力，可以通过上传符号表（.so/.map/.json文件）完成堆栈还原，辅助分析问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/71Wi8_WkS96Qyo19TPmb1w/zh-cn_image_0000002807782810.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/GCAstPMSSoeTjC4g6Cz3Gg/zh-cn_image_0000002835662811.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/1iqVsMU_Rcq6JU44hvwc6w/zh-cn_image_0000002835942813.png)
 
Operation Analyzer关联代码
 
堆栈还原后，Operation Analyzer平台可将故障处与项目代码相关联，点击故障处可跳转到对应源码中，可辅助开发者更高效的定位问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/88FrMa8BQVyyWZLF_BfG4Q/zh-cn_image_0000002807502820.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/RD4A536XRDmEFfZG2nML8w/zh-cn_image_0000002807782812.png)
 
  
[]()[]()
#### [h2]问题修复

Operation Analyzer平台会给出泄漏堆块、泄漏函数与修复建议，开发者可根据修复建议修复问题代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/vad2LzL8Toif8XG9zZTkvA/zh-cn_image_0000002835662813.png)
