[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-app-freeze-in-operation)

[]()[]()  
# 运维态高效处理应用冻屏
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/kuwj7MziThue98p_2hBfwA/note_3.0-en-us.png) 
 
本文章依赖的应用质量管理服务（APMS）仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。
  

  
[]()[]()
#### 概述

应用冻屏是影响应用性能的重要问题。本文介绍在运维态下如何通过APMS（Application Performance Management Service，应用质量管理）平台（详见[业务介绍](https://developer.huawei.com/consumer/cn/doc/app/agc-help-apms-0000002235870062)）对应用冻屏事件进行标准化排查、分析、定位和修复的闭环流程。
 
  
[]()[]()
#### 运维态应用冻屏分析流程

  
[]()[]()
#### [h2]标准化排查流程

排查流程如下图所示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/thaIqUEVTX-sEpSehFdxiA/en-us_image_0000003600201920.png)
 
排查步骤
 

- 
在APMS平台配置应用冻屏监控告警规则，按需设置监控时段、采集频率及告警触发条件。
  

- 
依托APMS故障指标与故障分析页面，筛选冻屏类问题，查看冻屏趋势、TOP问题列表及TOP耗时函数。
  

- 
分析故障所属模块、发生频次、受影响设备量等核心指标，识别高优先级问题；进入问题详情页，结合AI分析结论、证据链、现场上下文及采样栈日志，深入分析冻屏根因。
  

- 
参考修复建议完成代码优化，验证修复效果，实现问题闭环管理。
  

 
  
[]()[]()
#### [h2]指标监控与关键信息提取

应用冻屏监控信息详情
 
在故障分析页面中，开发者可查看应用的TOP问题列表，结合业务场景对问题进行描述，标记优先级与问题状态，优先处理未修复的高优先级问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/1MFnPtTsSiqY7JHuXfLBXw/en-us_image_0000003600082432.png)
 
页面也展示应用的TOP耗时函数，开发者可重点关注问题高发的函数并结合业务优先级进行修改优化。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/gxK7H6F6RxK23Zr5vO1Aqw/en-us_image_0000003600142379.png)
 
关键指标说明
 

- 
故障模块：发生冻屏的模块或组件，用于定位问题范围。
  

- 
发生次数（占比）：冻屏问题发生的频率，帮助判断问题严重程度。
  

- 
影响设备数（占比）：受影响的设备数量，评估问题影响面。
  

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/v55v5gCDQYqCsfx6pWXvrg/en-us_image_0000003600201921.png)
 
关键信息提取
 
开发者在分析冻屏问题时，需要重点关注问题详情页的以下信息。
 

- 冻屏趋势图表：在问题详情页下钻分析可设置筛选条件，查看冻屏在不同时间、不同版本、不同设备维度的发生频率。例如，某次版本更新后该类冻屏量激增，通常表明新引入的问题。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/byL3l1Z2S4eHsXjjJNiZDg/en-us_image_0000003600082433.png)
 

- 环境上下文：包括设备信息、系统版本、应用版本、前后台状态等，帮助判断冻屏发生的具体环境。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/LSnFYKswS82hTXueHLK9vA/en-us_image_0000003600142380.png)
 

- 证据链：证据链可查看堆栈信息，问题堆栈会有红色高亮显示，可查看问题发生的业务代码位置。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/B2pci2qDSzCmj5X9hmI_zg/en-us_image_0000003600201922.png)
 
  
[]()[]()
#### APMS平台应用冻屏问题分析案例

  
[]()[]()
#### [h2]APMS故障预警

可以在APMS平台的告警规则页面创建告警。根据实际的业务情况，选择合适监控时段、监控频率、告警触发条件等，应用冻屏的指标类型为APP_FREEZE。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/qLQtAiXyRVWGym8u8PkSqw/en-us_image_0000003600082434.png)
 
配置告警规则后，当应用触发冻屏事件，设备会上报故障信息。APMS平台会开始收集后台数据，当满足告警触发条件后，APMS平台会触发预警。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/8SHbz92mTqSOsbzui5r7RA/en-us_image_0000003600142381.png)
 
收到预警后，可以单击“查看”进入故障指标页面。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/1YiuG5_XR7S-X10a4FCd7A/en-us_image_0000003600201923.png)
 
页面包含趋势分析、维度分布和问题列表。开发者可在界面上设置不同的筛选条件，对冻屏问题进行个性化分析。单击TOP问题列表中的“查看”，可进入详情页查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/zhgvbkzlTZi0iFu2jCVcaQ/en-us_image_0000003600082435.png)
 
开发者也可以直接单击故障分析页面，经过条件筛选后可查看具体的TOP问题列表，单击“查看”可进入问题详情页进一步分析。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/sXZeHzhGToqFFU_qAfCHKg/en-us_image_0000003600142382.png)
 
  
[]()[]()
#### [h2]问题查看与聚类

聚类规则说明
 
平台根据以下规则进行问题聚类。
 

- 
相同特征ID：将具有相同特征ID的问题聚合在一起。
  

- 
相同函数名：平台将同一函数发生的冻屏问题聚合在一起。
  

 
TOP问题查看
 
进入故障分析页面，可以设置不同的筛选条件对冻屏问题进行个性化分析。筛选条件设置完成后单击“查询”，即可查看指定时间范围和条件下的三类指标数据的变化趋势，包括冻屏率、冻屏次数、冻屏设备数。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/M2BfihwkTo2l2PWCL9fT4Q/en-us_image_0000003600201924.png)
 
TOP根因聚类
 
完成筛选后，开发者可进一步查看TOP问题列表。在问题列表中，每个问题都是同一类问题的汇总。APMS平台会将具有相同特征ID的问题聚合成一条记录，并按照发生次数进行排序，开发者可高优先级处理TOP问题。单击“查看”进入问题详情页，进一步查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/3s7X9WQWSqy2SQdVglzImA/en-us_image_0000003600082436.png)
 
开发者也可以查看TOP耗时函数。APMS会根据函数名，将相同函数发生的问题聚类成一个记录，并按照故障出现次数进行排序，开发者可根据函数名排查业务逻辑。单击“查看”进入问题详情页，进一步查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/prPcdYQMTiKpHN2vfQV6gA/en-us_image_0000003600142383.png)
 
  
[]()[]()
#### [h2]根因定位与分析

基础定位信息
 
单击应用冻屏信息详情列表某个问题进入详情页后，APMS将提供以下核心分析信息，帮助开发者定位根因。
 

- 问题概要：展示问题的核心身份信息，包括问题特征ID、故障原因、故障模块，帮助开发者快速判断冻屏的基本属性。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/hv83Y7zOSV6nSRa_54FcvA/en-us_image_0000003600201925.png)
 

- 聚类数据：基于堆栈关键行和过滤条件，筛选同类故障并进行聚类，从而帮助开发者评估问题的影响范围与严重程度。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/lf1viv6yTiqmkhAXaK2cIQ/en-us_image_0000003600082437.png)
 

- 分析报告：提供问题发生时的完整上下文，包括环境信息（设备型号、系统版本、ROM版本、前后台状态等）、堆栈信息和日志文件。平台基于分析结果给出修复建议，辅助开发者高效完成问题排查与闭环。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/7qLbCmOsT5GR4J3jZbeUtA/en-us_image_0000003600142384.png)
 

- 故障详情：可根据平台解析出的故障原因，参照修复建议定位代码问题，完成问题修复与验证。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/VljQoz8nSDyR-myI4wt7ng/en-us_image_0000003600201926.png)
 

- 证据链：证据链会展示问题发生的堆栈并标出故障处，同时会说明问题根因的判断依据。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/ucfek1FpRwiydQ12dhHwNg/en-us_image_0000003600082438.png)
 

- 现场数据：现场数据为开发者提供冻屏时刻的完整运行上下文（包含堆栈信息、页面导航轨迹、CPU信息、内存信息与热档位等），便于精准还原用户操作路径与触发场景。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/S9yeO9XfTjK3SxnZsba6WQ/en-us_image_0000003600142385.png)
 

- 采样栈日志：通过上传符号表文件（.so/.map/.json），可将混淆后的堆栈地址还原为可读的代码行号与函数名。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/uyXIlLKAT1mCYd7fBmuHPg/en-us_image_0000003600201927.png)
 
下钻分析
 
下钻分析的核心逻辑是：从一个汇总的指标或表象问题出发，将其拆分为多个组成部分；然后挑出最关键的线索继续向下拆分。重复这一过程，直至定位到具体的根因。平台会根据聚类ID或pathname（函数/so路径名称）进行聚类并筛选TOP应用版本、系统版本以及设备型号。开发者可根据此重点关注问题高发的版本及设备，定位问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/L9oVKQbrQ7mdhaFvJ89M6w/en-us_image_0000003600082439.png)
 
AI分析
 
平台提供了AI分析日志的功能，会解析问题堆栈，并给出问题根因以及修复建议，协助开发者处理问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/rKaAmGMkS86we71UZ4YGBw/en-us_image_0000003600142386.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/Ssl_ZnFJR7OHuPSDgLAC-Q/en-us_image_0000003600201928.png)
 
  
[]()[]()
#### [h2]修复建议与问题闭环

修复建议
 
故障详情页面会提供修复建议，开发者可以参考建议内容优化代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/--DwCmbMSPaI1hLuZMtSOQ/en-us_image_0000003600082440.png)
 
问题闭环
 

- 
修改问题之后，可以在分析页面的问题列表中，将对应的问题标记为已修复，并关注新版本的冻屏数据。
  

- 
对比修复前后的问题发生率，确认修复是否有效。
  

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/q6ZFN8DoTz-gvrOaHxtatA/en-us_image_0000003600142387.png)
 
故障模式库
 
故障模式库收录常见的应用冻屏事件，针对不同的冻屏事件提供最佳实践和修复方案；同时提供案例库收录冻屏问题案例和解决过程。开发者可以根据故障匹配到对应的案例，优化问题。
 
  
[]()[]()
#### 基于Operation Analyzer平台分析

Operation Analyzer平台是指DevEco Studio的Operation Analyzer插件。在DevEco Studio上可以通过此插件查看到应用对应的故障数据，数据和APMS平台一致。
 
  
[]()[]()
#### [h2]Operation Analyzer平台入口

打开DevEco Studio后，在左侧可看到Operation Analyzer图标，单击后选择应用，再单击应用冻屏即可查看该类故障数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/3njJ0uL6TFOn9mfGcXz9Eg/en-us_image_0000003600201929.png)
 
如果左侧没有出现Operation Analyzer平台图标，也可通过上方导航栏的视图窗口进入。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/nk9Hvk7ZSiWRaaVGtIDFqg/en-us_image_0000003600082441.png)
 
  
[]()[]()
#### [h2]问题分析

Operation Analyzer平台问题查看
 
开发者可自定义筛选条件筛选需要查看的问题，可单击问题列表中具体的问题进一步查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/cxdLsmG9R_eIpC6pFUGfnQ/en-us_image_0000003600142388.png)
 
开发者也可以单击耗时函数列表，然后单击具体的耗时函数，进一步查看问题详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/4Nqj_M5oQ0-AvC0_vNyC4A/en-us_image_0000003600201930.png)
 
Operation Analyzer平台问题详情
 
平台的问题详情页同APMS平台功能相同，开发者可查看故障分析与修复建议排查问题。如果修复建议不足以解决问题，可进一步查看证据链、现场数据、采样栈日志进行具体分析。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/kCh1UJLVQT2uM2Nkmd_a5A/en-us_image_0000003600082442.png)
 
开发者也可以查看问题分布图表，定位问题高发的应用版本、设备型号与系统版本，辅助进一步分析。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/ZLQ2z1XbSfSJ64PfTKoXzw/en-us_image_0000003600142389.png)
 
Operation Analyzer关联离线符号表
 
Operation Analyzer平台提供了堆栈还原的能力，可以通过上传符号表文件（.so/.map/.json）完成堆栈还原，辅助分析问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/r07LBqYORO2r3FN9HAfMfQ/en-us_image_0000003600201931.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/Ad7bPvH4Tp-QWV-I0YSF0Q/en-us_image_0000003600082443.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/VnspYzHIRgimFXaEk1DLkA/en-us_image_0000003600142390.png)
 
Operation Analyzer关联代码
 
堆栈还原后，Operation Analyzer平台可将故障处与项目代码相关联。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/AZMJM9P9Ta6REuzWTb2NLw/en-us_image_0000003600201932.png)
 
单击故障处可跳转到源码中对应的代码行，可辅助开发者定位问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/S55sHJM4TJu-A76DovsE2A/en-us_image_0000003600082444.png)
 
  
[]()[]()
#### [h2]问题修复

Operation Analyzer平台会给出故障分析与修复建议，开发者可根据修复建议修复问题代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/HhF-hXXBSu68Xaib3FpRdw/en-us_image_0000003600142391.png)
 
  
[]()[]()
#### 基于DevEco Code平台分析

  
[]()[]()
#### [h2]DevEco Code平台

DevEco Code支持通过npm包管理器进行分发，开发者可以在系统命令窗口或PowerShell中全局安装后，独立调用相关命令。同时，DevEco Code也支持在DevEco Studio的集成终端中直接使用，开发者无需额外配置即可在DevEco Studio终端调用相关命令。
 
DevEco Code平台的下载与安装方法请参见[快速入门](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-install)。
 
  
[]()[]()
#### [h2]案例分析

开发者定位流程
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/CWFS-kJIShKwi2cSsE-qlg/en-us_image_0000003600201933.png)
 
启动与登录
 
在源码工程目录下打开DevEco Code并且登录。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/TDLmuaoqSpKcCFGm2AD2SQ/en-us_image_0000003600082445.png)
 
关联DevEco Studio
 
在输入框中输入DevEco Studio的安装路径进行绑定。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/erVepCwsTa-kA2V7xcHH4A/en-us_image_0000003600142392.png)
 
获取冻屏日志文件
 
从APMS平台的故障详情页面下载冻屏日志文件，这里以APP_FREEZE日志为例，或者通过[示例代码](#示例代码)工程触发一个APP_FREEZE日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/CoWXNbxeQXmrQrxmGWITdA/en-us_image_0000003600201934.png)
 
下发提示词
 
在输入框中输入提示词：/analyze 帮我分析一个APP_FREEZE问题，日志文件路径为（APP_FREEZE日志文件的路径）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/0irXLfngRXeUiKI4kL2ooA/en-us_image_0000003600082446.png)
 
分析结果
 
DevEco Code可对日志内容进行分析，输出判别结果、问题根因、分析依据、问题代码行、修复建议，并生成HTML报告文件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/6j_ii2mCRMyfERV2bXXFBw/en-us_image_0000003600142393.png)
 
HTML报告文件
 
这份HTML报告是DevEco Code生成的APP_FREEZE分析报告，主要包含故障基本信息、根因分析、三级根因定位、采样栈热点函数分析、根因模块、修复建议。报告支持锚点跳转与打印。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/bOVj5gEuQ2qVDwSKgTyXcg/en-us_image_0000003600201935.png)
 
执行修复
 
开发者可查看故障分析信息，确认后在输入框中输入提示词：请修复。DevEco Code将自动完成问题修复和验证，并输出结果说明。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/OIi5o1osQbqv4CZGTuS7Bw/en-us_image_0000003600082447.png)
 
  
[]()[]()
#### [h2]示例代码

[AppFreeze问题分析](https://gitcode.com/HarmonyOS_Samples/BestPracticeSnippets/tree/master/AppFreezeCorruption)
