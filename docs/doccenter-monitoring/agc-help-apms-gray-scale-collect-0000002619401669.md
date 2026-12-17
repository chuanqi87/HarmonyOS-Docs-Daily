[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-gray-scale-collect-0000002619401669)

[]()[]()  
# 灰度采集
 

灰度采集支持圈选故障设备，精准采集故障日志，帮助开发者定位线上问题，适用于需要获取详细故障信息的场景。页面提供创建任务、查看进度和分析故障日志的能力。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击“应用管理”。

- 在左上角的应用列表中选择对应应用/元服务。

- 左侧导航栏选择“质量和运维 > APMS >配置管理”，进入配置管理主界面。

- 选择“灰度采集”页签，进入灰度采集管理页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/IY9QGL9FQh2zSj3XTFJnCA/zh-cn_image_0000002815547987.png)
 
以下为灰度采集页面对应的筛选条件说明：
  


 | 
参数
   | 
说明
  
 
 | 
故障类型
   | 
支持采集的故障类型，包括：
 

- RSS_LEAK：RSS内存泄漏故障

- JS_LEAK：ArkTs OOM故障

- FD_LEAK：FD内存泄漏故障

- GPU_LEAK：GPU内存泄漏故障

- ION_LEAK：ION内存泄漏故障

  
 
 | 
应用版本
   | 
应用的版本号
  
 
 | 
设备型号
   | 
设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro”
  
 
 | 
系统版本
   | 
系统软件版本标识
  
 
 | 
开始时间
   | 
灰度采集任务的创建时间
  
 
 | 
结束时间
   | 
灰度采集任务的结束时间
  
 
 | 
计划采集数据
   | 
计划采集的故障日志数量
  
 
 | 
已采集数量
   | 
当前已经采集到的故障日志数量
  
 
 | 
状态
   | 
灰度采集任务执行状态，包括：
 

- 已创建：灰度采集任务已经创建成功，等待下发到故障设备

- 已停止：开发者手动停止灰度任务

- 采集中：灰度采集任务已经下发到故障设备

- 采集成功：灰度采集任务已采集到预期故障日志份数，自动停止任务

- 采集失败：灰度采集任务未采集到预期故障日志份数，自动停止任务

  
 
 | 
操作
   | 
可以对灰度采集任务执行的动作，包括：
 

- 终止：主动停止灰度采集任务

- 智能分析：查看故障日志分析结论

  
  
 
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/j9GUdUbyTTivejnet1W5ew/note_3.0-zh-cn.png) 

使用灰度采集功能，需要开发者提前在应用中适配并启用灰度功能，具体配置方法请参见“[性能分析服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/performance-analysis-kit)”。
 

 
[]()[]()
#### 创建灰度采集任务


- 点击右上角的“创建任务”按钮，创建新的灰度采集任务。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/mEfk7awDTBSS0AxnWMWRFw/zh-cn_image_0000002815539459.png)
 

- 选择需要分析的“故障类型”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/VJrBzjshSYeflZ2SU4nGww/zh-cn_image_0000002786340418.png)
 

- 如需精准的圈选故障设备，可以补充“应用版本”、“系统版本”、“设备型号”信息。

- 故障日志默认采集10份，支持调整采集日志份数，最大允许采集20份故障日志。

- 通过“采集时间”设置灰度采集任务的生效时间，最长时间7天。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/UtlFlg3ARJ25VFhZUUGhiQ/note_3.0-zh-cn.png) 


- 每个应用只允许有一个灰度采集任务在运行中，如果新建灰度采集任务，需要确保历史灰度采集任务已经结束。

- 每个应用每周最多允许下发3次灰度采集任务，超过3次会创建失败。

 

 
 
[]()[]()
#### 查看灰度采集任务状态

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/IwIxWgtYS46gWBSnQSu5hw/zh-cn_image_0000002814362531.png)
 

- 在列表中可以查看灰度采集任务执行进度。

- 点击“刷新”按钮，可以刷新任务进度，查看采集故障日志的份数。

- 点击操作栏的“终止”按钮可以提前终止当前灰度采集任务。

- 如已采集到故障日志，点击操作栏的“智能分析”按钮可以查看故障日志分析结果。

 
 
[]()[]()
#### 分析灰度采集任务故障日志

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/8b1LaGuaRliooEdnyWD4kg/zh-cn_image_0000002785125822.png)
 
点击操作栏的“智能分析”按钮可以查看详细故障日志分析结果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/gMaJPdG0RSyaBFSonktyuw/note_3.0-zh-cn.png) 

详细的故障分析请参见“[故障分析](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-resourceleak-fault-analysis-0000002577660984)”介绍。
 

 
 
[]()[]()
#### 创建灰度采集调试任务

调试任务仅在灰度采集特性的调试阶段使用，无法在商用环境中使用。
 

- 点击右上角的“创建调试任务”按钮，创建灰度采集调试任务。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/TBtGdndLTne8QWZLAZ_dog/zh-cn_image_0000002786348892.png)
 

- 选择需要分析的“故障类型”。

- 如需精准的圈选调试设备，可以补充“应用版本”、“系统版本”、“设备型号”信息。

- 调试任务故障日志默认仅采集1份日志。

- 通过“采集时间”设置灰度采集调试任务的生效时间，最长时间7天。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/eIRVfIdqTqeg8CXjVf4Uxg/zh-cn_image_0000002815377517.png)
 

- 提交创建调试任务后，可以查看参与调试设备总数，以及符合当前调试任务被圈选的设备数量。以此判断是否有调试设备被选中。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/TB7X3jbvTAGhdAyODVAaBQ/zh-cn_image_0000002786507346.png)
 

- 预览确认后，可以查看调试任务的执行状态，并能够提前终止调试任务，或查看已完成调试任务的故障日志。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/3lTqMfbYQDKik2KbD1dKmA/zh-cn_image_0000002815386893.png)
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/A1FeTZ9LRuaJhvPKeHYCKw/note_3.0-zh-cn.png) 


- 应用侧集成灰度采集特性，针对[HiRetrievalConfig](https://gitcode.com/openharmony/docs/blob/1a67e0bced017a479497fc9519a44a258db06f2f/zh-cn/application-dev/reference/apis-performance-analysis-kit/js-apis-hiretrieval.md#hiretrievalconfig)的参数userType，只有设置为“DEBUG”时应用调试设备才会被选中，作为被下发应用灰度调试任务的设备。

- 按照调试设备参与执行先后顺序，应用灰度调试任务只会圈选符合条件的最近5台调试设备。

- 如果3个月内[HiRetrievalConfig](https://gitcode.com/openharmony/docs/blob/1a67e0bced017a479497fc9519a44a258db06f2f/zh-cn/application-dev/reference/apis-performance-analysis-kit/js-apis-hiretrieval.md#hiretrievalconfig)的参数userType设置成“DEBUG”的调试设备绝对数量大于100台，则任务会创建失败。通过修改userType值或是退出应用灰度，可以减少注册的调试设备数量。
