[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-pages-indicator-details-0000002590413472)

[]()[]()  
# 指标详情
 

终端用户使用鸿蒙应用的过程中，可能出现应用页面切换慢的问题，这些问题会上报并呈现到页面切换的指标详情页面。开发者可以在该页面查看页面切换趋势、页面切换分布与TOP问题页面。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击“应用管理”。

- 在左上角的应用列表中选择对应HarmonyOS应用/元服务。

- 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面。

- 选择“页面”页签，点击“Ability页面切换”，进入页面切换指标主页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/tWTKL3CkSoaACVcSJCdqhQ/zh-cn_image_0000002845212737.png)
 
以下为页面指标图表对应的筛选条件说明：
  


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
设备型号
   | 
设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro”
  
 
 | 
慢切换阈值
   | 
超过阈值的页面切换视为慢切换
  
 
 | 
时间范围
   | 
筛选数据的时间段，支持以下数据聚合粒度：
 

- 天：最长跨度30天，时间支持按天调整

- 小时：最长跨度7天，时间支持按小时调整

  
  
 
 

- 点击“慢切换阈值”右侧的齿轮，可以为当前选中的设备型号（如未选择则是全部设备型号）配置“慢切换”阈值。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/4pT_KKzUSmmmuHDUGK34EA/zh-cn_image_0000002817093036.png)
 

 
[]()[]()
#### 趋势分析

页面切换趋势分析呈现页面切换数据随时间的变化情况。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/xBTJmJnCRWWGyET4nLuoeQ/zh-cn_image_0000002845252777.png)
 

- 页面切换的趋势分析默认展示“切换耗时”的平均值与P50、P75、P95、P99分位值随时间的趋势变化。

- 点击左上角的“切换耗时”、“慢切换次数”、“慢切换影响设备数”按钮，可以切换页面切换数据的指标计算方式。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/QDNMjuoCReKKetS5Rc30AQ/note_3.0-zh-cn.png) 

指标统计方式：

- P50分位数：指的是一组数据按升序排列后，处于第50%位置对应的值。P75、P90、P99同理。

- 切换耗时：如果开发者有调用reportDrawnCompleted()，则采用reportDrawnCompleted()的被调用时间 - 转场动效的开始时间；否则采用转场动效时长，即：转场动效的结束时间 - 转场动效的开始时间。

- 慢切换次数：切换耗时超过慢切换阈值的次数。

- 慢切换影响设备数：慢切换次数按照设备标识符（系统升级后会重置）去重。

 
 

 
 
[]()[]()
#### 维度分布

页面切换维度分布呈现页面切换数据与应用版本等维度的集中分布关系。
 
切换右上角下拉筛选可以更新维度分布的计算依据，支持“切换耗时”、“慢切换次数”、“慢切换影响设备数”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/tgmAq4saRpq3b9WBYaFdkg/zh-cn_image_0000002817253002.png)
 
 
[]()[]()
#### TOP问题页面

TOP问题页面呈现的是页面切换慢问题出现频率最高的页面集合。
 
点击操作栏的“查看”，可以跳转“问题页面详情”，查看指定问题页面的切换情况。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/_jZhIjpXStSQb7d-MXtXZg/note_3.0-zh-cn.png) 

问题页面是基于Ability名称、页面URL、页面名称三者标识的。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/Ctaa-B_1SQGgwYXtOyz_wg/zh-cn_image_0000002845212745.png)
  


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
发生次数
   | 
此页面发生慢切换的次数
  
 
 | 
平均
   | 
此页面切换耗时的平均值
  
 
 | 
P50、P75、P95、P99
   | 
此页面切换耗时的P50、P75、P95、P99分位值
  
  
 
 
 
[]()[]()
#### 问题页面详情

问题页面详情呈现的是某个问题页面的页面切换趋势与维度分布。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/jtfV5lC7S5iUHAfRm6jsAA/zh-cn_image_0000002817093042.png)
 
该页面呈现的“趋势分析”包含“慢切换率”和“慢切换次数”两个折线图，“慢切换次数”与页面切换指标主页相同；
 
慢切换率：慢切换次数占总切换次数的百分比
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/BEBwY93PSMiJFQi8KosiDQ/zh-cn_image_0000002845252783.png)“维度分布”与页面切换指标主页相同。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/30tNTR8rTq2DJHeVYP62TQ/zh-cn_image_0000002817253006.png)
