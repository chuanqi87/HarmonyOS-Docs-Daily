[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-smooth-for-transition-0414)

[]()[]()  
# 转场操作流畅
 

[]()[]()
#### 规则详情

应用内转场过程卡顿率≤0ms/s；滑动过程卡顿率：动效时间内累计丢帧时间/动效时长。
 
 
[]()[]()
#### 检测逻辑


- 开始时间：以ABILITY_OR_PAGE_SWITCH转场泳道为例，泳道的起点（如图标记1）。

- 结束时间：以ABILITY_OR_PAGE_SWITCH转场泳道为例，泳道的终点（如图标记2）。
其他转场泳道标记如下：
 
H:APP_TRANSITION_FROM_OTHER_APP
 
H:APP_TRANSITION_TO_OTHER_APP
 
H:APP_SWIPER_NO_ANIMATION_SWITCH
 
H:APP_TABS_NO_ANIMATION_SWITCH
 
H:APP_TABS_FLING
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/_JvUFKNhQ6-PFqEOOBMNyg/zh-cn_image_0000002792863232.png)
 

- 总时长(s)：【最后一个“H:Waiting for Present Fence xxxx” 时间（如图标记2）】 - 【第一个“H:Waiting for Present Fence xxxx” 时间（如图标记1）】。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/x79XnhV2QVunbYnQGZ7ocg/zh-cn_image_0000002793023198.png)
 

 

- 每帧时长(ms)：1000ms / 刷新率。

- 刷新率：在泳道范围内查找关键词H:RSHardwareThread::CommitAndReleaseLayers rate，如下图：
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/uJZQ_zbQTH6kJwhXB2XqTA/zh-cn_image_0000002821823143.png)
 

 

- 每帧渲染实际耗时(ms)：【下一个H:Waiting for Present Fence xxxx的起始时间】 - 【当前H:Waiting for Present Fence xxxx的起始时间】如下图 【标记2 - 标记1】。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/hp8jKCJEQ8-Z3EaM_ljT0g/zh-cn_image_0000002821823147.png)
 

 

- 每帧丢帧时间(ms)：max（【每帧渲染实际耗时(ms)】- 【每帧时长(ms)】 * 1.5, 0）；即每帧耗时大于标准耗时1.5倍时则判定为丢帧。

 
 
[]()[]()
#### 计算逻辑

卡顿率=所有【每帧丢帧时间(ms)】/ 总时长(s)，卡顿率小于等于0ms/s。
