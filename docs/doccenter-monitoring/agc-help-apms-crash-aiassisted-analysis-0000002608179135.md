[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-crash-aiassisted-analysis-0000002608179135)

[]()[]()  
# AI辅助分析
 

AI分析与传统日志分析的核心区别在于传统分析是基于规则和模式匹配的方式给出问题分析结果及定界，而AI辅助分析利用大模型的推理能力，引用历史故障知识库和业界通用知识库，对故障日志进行推理和分析，将使用者从繁重、重复的日志筛选中解放出来，精力聚焦于问题的解决方案上。
 

- 应用崩溃是高频的问题，大部分问题可能基于崩溃栈就能直接定位，但遇到类似空指针、地址越界、多线程及调用系统接口异常等问题往往无很好的方案定位，目前崩溃类问题中CPP_CRASH问题提供了AI分析能力，可以通过点击故障中的“AI分析”按钮在右侧弹出会话窗口获取到相应的分析结果。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/mz4mOZzkS3OdkeYjr-g9FA/zh-cn_image_0000002844006827.png)
 

- 以流式方式持续输出AI分析的结果，由浅到深逐步分析故障的根因给出相关的分析结果，包含【故障基本信息】、【根因分析】、【三级根因定位】、【证据链】、【根本原因】、【根因模块】、【修复建议】分析模块，使用者可以逐步掌握该类型的分析过程及关键点。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/kp_M9uyrRJ6q8ZVcVLnwIA/zh-cn_image_0000002808272636.png)
 

- AI分析会结合鸿蒙系统的故障知识库给出对应的故障根因、根因模块和修复建议，使用者可以根据修复建议结合自身工程源码进行问题修复。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/oDs5zTQhTaaNiUs-JNm5Og/zh-cn_image_0000002808112612.png)
 

- 可以点击重试重新进行分析
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/vLYMVW_QSYuXIlc0to02Lg/zh-cn_image_0000002819231150.png)
 

- 使用结束后，通过点击空白处或右侧的“x”按钮能够关闭该对话框。
