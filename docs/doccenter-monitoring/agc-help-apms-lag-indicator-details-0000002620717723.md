[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-lag-indicator-details-0000002620717723)

[]()[]()  
# 指标详情
 

终端用户使用鸿蒙应用的过程中，可能出现滑动丢帧的卡顿问题，这些问题会上报并呈现到卡顿指标详情页面。开发者可以在该页面查看丢帧趋势、丢帧分布与TOP问题页面。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击“应用管理”。

- 在左上角的应用列表中选择对应HarmonyOS应用/元服务。

- 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面。

- 选择“卡顿”页签，进入卡顿指标主页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/97qwkCZnQGeLnRf2ZYyaDg/zh-cn_image_0000002845211871.png)
 
以下为卡顿指标图表对应的筛选条件说明：
  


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
设备类型，例如：“phone”
  
 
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

  
  
 
 

 
[]()[]()
#### 丢帧趋势

丢帧趋势呈现滑动丢帧数据随时间的变化情况。
 
丢帧趋势展示每小时丢帧数趋势（左图）与卡顿影响设备数趋势（右图）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/MhtxCm6XRpyKrugXeNdYCA/zh-cn_image_0000002817092174.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/xxXa-YygTDeCw-KuuJ7G9Q/note_3.0-zh-cn.png) 

每小时丢帧数：滑动过程丢帧数量 / 滑动时长。卡顿影响设备数：滑动过程中最大应用单帧耗时 > 33.3ms的设备数量。
 

 
 
[]()[]()
#### 维度分布

卡顿维度分布呈现卡顿数据与应用版本等维度的集中分布关系。
 
维度分布图表默认展示卡顿影响设备数在“应用版本”、“系统版本”、“设备型号”三个维度上的TOP5分布情况，展示对应维度值的占比。计算逻辑为当前TOP5数据TOP5数据中的占比。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/4MxW_11YRne3bzppn4WAaQ/zh-cn_image_0000002845251899.png)
 
 
[]()[]()
#### TOP问题页面

TOP问题页面是呈现卡顿问题出现频率最高的页面集合。
 
点击操作栏的“查看”，可以跳转“问题页面详情”，查看指定问题页面的卡顿情况。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/7PbOOuFhShCjeT-ZYqW9OQ/note_3.0-zh-cn.png) 

问题页面是基于Ability名称、页面URL、页面名称三者标识。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/WbKNVoNpSvm5cC076L_2qA/zh-cn_image_0000002817252128.png)
  


 | 
参数
   | 
说明
  
 
 | 
Ability名称
   | 
Ability组件的名称
  
 
 | 
页面URL
   | 
标识页面位置的唯一路径字符串
  
 
 | 
页面名称
   | 
页面本身的标识符，通常是页面文件的名称
  
 
 | 
每小时丢帧数
   | 
此页面每小时丢帧数量情况
  
 
 | 
卡顿影响设备数
   | 
此页面发生卡顿所影响的设备总数
  
  
 
 
 
[]()[]()
#### 问题页面详情

问题页面详情主要呈现某个问题页面的“丢帧趋势”与“维度分布”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/WHBVSLASTAScI7xdP8gdng/zh-cn_image_0000002845211905.png)
 
该页面呈现的“丢帧趋势”、“维度分布”与卡顿指标主页面相同。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/FtYcBwJ0TGSoNhGOYn4FAw/zh-cn_image_0000002817092210.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/DTy4GsGkSQuUySq5D85P9A/zh-cn_image_0000002845251935.png)
