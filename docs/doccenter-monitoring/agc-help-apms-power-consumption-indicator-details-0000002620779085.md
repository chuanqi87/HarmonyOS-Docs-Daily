[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-power-consumption-indicator-details-0000002620779085)

[]()[]()  
# 指标详情
 

终端用户使用鸿蒙应用的过程中，可能出现应用功耗的问题，这些问题会上报并呈现到功耗的指标详情页面。开发者可以在该页面查看应用器件耗电趋势、耗电速率与维度分布。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击“应用管理”。

- 在左上角的应用列表中选择对应HarmonyOS应用/元服务。

- 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面。

- 选择“功耗”页签，进入功耗指标详情页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/9XQnXLiWQfaPc20abDjK_g/zh-cn_image_0000002845334345.png)
 
以下为功耗指标图表对应的筛选条件说明：
  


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
设备类型，例如：phone
  
 
 | 
设备型号
   | 
设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro”
  
 
 | 
时间范围
   | 
筛选数据的时间段
  
  
 
 

 
[]()[]()
#### 趋势分析

功耗趋势分析呈现应用功耗数据的变化情况。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/l5cL2gbdQt-0XFC7DGycEQ/zh-cn_image_0000002845254365.png)
 

- 耗电趋势图表默认呈现前台耗电量关于版本的柱形趋势图，每个柱形内通过不同颜色呈现不同器件的耗电量。

- 左上角下拉筛选可以切换耗电趋势的指标计算方式，支持“前台”、“后台”。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/sSBBhA-nQr-E7JwxUHr27A/zh-cn_image_0000002817254610.png)
 

- 左图展示前台耗电速率与后台耗电速率随时间的变化趋势；右图展示前台使用时长、后台使用时长、总使用时长随时间的变化趋势。

- 左上角（右图-使用时长）下拉筛选可以切换使用时长趋势图标指标的计算方式，支持“分钟”、“小时”。

 
 
[]()[]()
#### 维度分布

应用功耗维度分布呈现应用功耗数据与应用版本等维度的集中分布关系。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/lhAh9wW3Q76FY44KgswF2Q/zh-cn_image_0000002817094638.png)
 

- 维度分布图表默认展示“前台耗电量”在“应用版本”、“系统版本”、“设备型号”三个维度上的Top 5分布情况，展示对应维度值的占比。

- 切换右上角下拉筛选可以更新维度分布的计算依据，支持“前台耗电量”、 “后台耗电量”、 “前台耗电速率”与 “后台耗电速率”。
