[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-travel-accommodation)

[]()[]()  
# 多设备旅行订票界面
 

[]()[]()
#### 概述

本文从目前流行的垂类市场中，选择旅行订票垂类作为典型案例详细介绍“一多”在实际开发中的应用。本文选择首页、时间选择页、查询车票页、填写购票信息页、提交订单页等11个典型页面进行开发，遵从多设备的“差异性”、“一致性”、“灵活性”和“兼容性”，能够让开发者快速高效地掌握“一多”能力并实现旅行订票应用的相关功能。
 
旅行订票应用在垂类核心功能上进行了独特设计：
 

- [首页](#section1576042964012)支持沉浸式浏览，将整个页面设置背景图，同时设置全屏显示，使用户阅读时有更加沉浸的体验。

- [时间选择页](#section147288193403)及[低价日历页](#section8503123314815)根据设备不同有更好的体验效果，手机支持页面跳转，其他大屏设备支持日历弹窗。

- [查询车票页](#section1359152704212)支持车票筛选功能，方便用户快速定位目标车票。

- [查询车票上滑](#section052546194213)支持沉浸式浏览，隐藏日期筛选等信息，方便用户获取更多信息。

- [酒店详情页](#section185431244812)支持顶部banner根据设备不同有不同的展示效果，使用户在不同设备上有更好的体验。

 
当前系统的产品形态包括直板机、双折叠（Mate X系列）、平板三种。下文的具体实践将围绕这些产品形态展开，并从UX设计、架构设计和页面开发三个角度提供符合“一多”原则的参考样例，介绍“一多”旅行订票应用在开发过程中的最佳实践。
 

- [UX设计](#section896911343456)章节介绍旅行订票应用的交互逻辑和通用的设计要点，对于类似的设计要点，开发者可以直接拿来使用。

- [架构设计](#section35961357151114)章节推荐“一多”应用使用目录结构更清晰的三层架构，具体包括：数据层、逻辑层和展示层。

- [页面开发](#section183977201404)章节会将页面划分为不同区域，按照区域的开发顺序，介绍如何使用自适应布局和响应式布局实现不同的UI效果，具体区域包括：头部、内容区和底部。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/1X2haMuiTwaM88S1CTLFxQ/note_3.0-zh-cn.png) 

阅读本文前，开发者需熟悉[ArkUI（方舟UI框架）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkui)和页面开发的“一多”能力（参考[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)）。下文将详细介绍它们在“一多”开发实践中如何使用。
 

 
 
[]()[]()
#### UX设计

[旅游住宿类](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/tourist-accommodation-0000001957241545)的多设备响应式设计指南可参考如上链接。
 
 
[]()[]()
#### 架构设计

HarmonyOS的分层架构包括产品定制层、基础特性层和公共能力层，为开发者提供了一个清晰、高效、可扩展的设计架构。详细信息请参考[分层架构设计](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)的逻辑设计。
 
 
[]()[]()
#### 页面开发

本章介绍旅行订票应用中如何使用“一套代码、多端适配”的布局能力，完成页面层级的开发。下文将从不同页面展开，详细介绍每个页面区域使用的具体布局能力，帮助开发者从零开始进行旅行订票应用的开发。
 
 
[]()[]()
#### [h2]首页

 
旅行订票应用首页提供买票窗口，解决用户订票和预约酒店需求。首页内容围绕这一功能设计。
 

- 将首页划分为以下6个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/dM4AhdNzR9iF6gOCw-u0aQ/zh-cn_image_0000002193850540.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/AjUhS-l1RPKQ0Pba-c3a7A/zh-cn_image_0000002193850524.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/mQRLOj5JTPiWFpLf0z2odQ/zh-cn_image_0000002229450349.png)
  
  
 
 

- 分析各个区域的一多能力，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
底部/侧边栏
   | 
借助[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545)监听断点变化改变位置。
  
 
 | 
2
   | 
顶部控件
   | 
[Select](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-select)和[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)中间增加[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)，实现拉伸能力。
  
 
 | 
3
   | 
火车票选择
   | 
使用Tabs组件实现拉伸能力。
  
 
 | 
4
   | 
功能入口
   | 
使用[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)，设置在不同断点下的displayCount属性来实现自适应布局的延伸能力。
  
 
 | 
5
   | 
热门资讯
   | 
利用响应式布局的[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545)，结合[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)和[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)，设置aspectRatio属性实现缩放能力。
  
 
 | 
6
   | 
酒店预订
   | 
利用响应式布局的栅格布局，结合Stack组件和Grid组件，设置aspectRatio属性实现缩放能力。
  
  
 
 

 
[]()[]()
#### [h2]时间选择页

旅行订票时间选择页的主要功能是提供出行时间的选择，帮助用户快速确定出行日期，并筛选出相应日期的车票。
 

- 将时间选择页划分为两个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/FQK2SL7qQUm_d0oh6QMIog/zh-cn_image_0000002229335941.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/1ogotSVBTnS5wWMPBuKyjw/zh-cn_image_0000002193850532.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/ke2v7cl6TUawrGzap2o68Q/zh-cn_image_0000002229335933.png)
  
  
 
 

- 对各区域使用的多种能力进行分析，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
日期
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。
  
  
 
 

 
 
[]()[]()
#### [h2]查询车票页

旅行订票查询车票页面主要用于筛选车票，帮助用户根据日期、始发站筛选车票，并支持按出发时间、价格和总时长对车票进行排序。
 

- 将查询车票划分为四个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/B8-N_79_TyuvuRmn4Sv_gA/zh-cn_image_0000002229335901.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/L7YBfy73T2SzSs9YwS7SLw/zh-cn_image_0000002229450301.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/VitROMiURlGG689dPAWh5Q/zh-cn_image_0000002194010068.png)
  
  
 
 

- 对各区域使用的多种能力进行分析，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
日期选择
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。
  
 
 | 
3
   | 
车票列表
   | 
List组件实现延伸能力，layoutWeight实现拉伸能力。
  
 
 | 
4
   | 
功能入口
   | 
List组件实现延伸能力。
  
  
 
 

 
 
[]()[]()
#### [h2]查询车票上滑

旅行订票查询车票时，上滑动效的主要功能是隐藏筛选信息，以便用户更专注地浏览，获取更多信息。
 

- 将查询车票上滑动效划分为两个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/wcdQKpKnR-OqYXJcg89cAQ/zh-cn_image_0000002194010044.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/fTYsZKSGScO7JczF9or-_w/zh-cn_image_0000002194010028.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/ZUUrnvpeRGiM8Mvm7kFpQw/zh-cn_image_0000002229335877.png)
  
  
 
 

- 对各个区域使用的多种能力进行分析，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
车票列表
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。
  
  
 
 

 
 
[]()[]()
#### [h2]填写购票信息页

旅行订票的填写购票信息页提供订单确认和选择乘车人的功能，方便购票。
 

- 将填写购票信息页划分为六个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/TaVZOPpMTyCr47EvEyE5_Q/zh-cn_image_0000002194010032.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/AF9gsfU_Ry2A9zjbzXhnVg/zh-cn_image_0000002194010040.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/gMXpbAAtTQaTn-YKvKVBGQ/zh-cn_image_0000002194010112.png)
  
  
 
 

- 对其中的各个区域分析使用的能力，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
日期栏
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)实现日期与按钮的拉伸自适应。
  
 
 | 
3
   | 
火车票信息
   | 
使用栅格断点能力，设置在不同断点下实现拉伸能力。
  
 
 | 
4
   | 
选择乘车人
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)实现选择乘车人卡片拉伸自适应。
  
 
 | 
5
   | 
协议条款
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现挪移布局。
  
 
 | 
6
   | 
提交按钮
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现挪移布局。
  
  
 
 

 
 
[]()[]()
#### [h2]提交订单页

旅行订票提交订单页主要展示车票和乘车人信息，方便用户确认订单的正确性。
 

- 将提交订单划分为五个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/Y-sublU6RjG0VeLLjQH-Gg/zh-cn_image_0000002194010092.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/dT5Da3uCRs2l_yC1yen2zg/zh-cn_image_0000002229335921.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/vpDoDttMS5-VmgWc9bD4qQ/zh-cn_image_0000002193850512.png)
  
  
 
 

- 对各区域使用的多种能力进行分析，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
日期栏
   | 
使用拉伸能力实现日期与按钮的拉伸自适应。
  
 
 | 
3
   | 
车票信息及乘车人信息
   | 
使用拉伸能力实现模块内部的拉伸自适应。
  
 
 | 
4
   | 
协议条款
   | 
使用栅格断点能力，设置在不同断点下实现挪移布局。
  
 
 | 
5
   | 
提交按钮
   | 
使用栅格断点能力，设置在不同断点下实现挪移布局。
  
  
 
 

 
 
[]()[]()
#### [h2]订单信息页

旅行订票订单信息页面展示订单服务详情和车票卡片信息，便于用户查看。
 

- 将订单信息页面划分为五个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/NZBy2kEHTuKz5D1Bz48m4Q/zh-cn_image_0000002194010080.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/yqn9djduT2ObPUv70rM3nQ/zh-cn_image_0000002229450361.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/RcCvv0qpSriEtgqExjTspA/zh-cn_image_0000002193850488.png)
  
  
 
 

- 对各个区域使用的多种能力进行分析，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
火车票订单信息
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。
  
 
 | 
3
   | 
订单信息卡片
   | 
Tabs组件实现延伸能力。
  
 
 | 
4
   | 
服务列表
   | 
Grid组件配合Swiper组件，实现延伸能力与均分能力。
  
 
 | 
5
   | 
底部/侧边导航
   | 
使用栅格断点能力，设置在不同断点下Tabs组件的BarPosition属性。
  
  
 
 

 
 
[]()[]()
#### [h2]已支付订单信息页

旅行订票应用的已支付订单信息页主要用于查看和确认订单信息。
 

- 将已支付订单页划分为三个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/PC-gLDyCRvudYrF6AN-6OQ/zh-cn_image_0000002229335937.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/x3Qtk-HjTPmDFtoltASi3A/zh-cn_image_0000002193850528.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/WfYyrwf7RH2aLeaBtneWCQ/zh-cn_image_0000002229335849.png)
  
  
 
 

- 对其中各个区域的分析使用的能力及实现方案如下表所示： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
订单类型选择
   | 
Tabs组件实现延伸能力。
  
 
 | 
3
   | 
订单信息列表
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。
  
  
 
 

 
 
[]()[]()
#### [h2]酒店首页

旅行订票酒店首页主要提供酒店预订服务，满足用户预约酒店的需求。
 

- 将酒店首页划分为四个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/dGLiOcLkQwykQbXNDGRh_w/zh-cn_image_0000002194010052.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/OfxeOuY-RZ6DlSyxENmNKQ/zh-cn_image_0000002194010116.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/7qZjbgkjTBeEPrTs-bx-3w/zh-cn_image_0000002194010036.png)
  
  
 
 

- 对各个区域使用的多项能力进行分析，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
卡片banner
   | 
Swiper组件实现，设置displayCount属性为auto。
  
 
 | 
3
   | 
酒店推荐
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。
  
 
 | 
4
   | 
底部/侧边导航
   | 
使用栅格断点能力，设置在不同断点下Tabs组件的BarPosition属性。
  
  
 
 

 
 
[]()[]()
#### [h2]酒店排行榜页面

酒店排行榜页展示酒店排名，方便用户选择。
 

- 将酒店排行榜页划分为三个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/ymsr4WRIT2-mNly9-DdTYw/zh-cn_image_0000002194010108.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/-zQMBr-rR5W_3Zvcs0dQ1A/zh-cn_image_0000002194010104.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/x92qcfLRS_iE8v2OmOiK0w/zh-cn_image_0000002194010060.png)
  
  
 
 

- 对各个区域使用的多种能力进行分析，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
酒店类型选择
   | 
Tabs组件实现延伸能力。
  
 
 | 
3
   | 
酒店排行
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。
  
  
 
 

 
 
[]()[]()
#### [h2]酒店详情页

旅行订票酒店详情页提供酒店的详细信息，包括预览图、房间类型和价格，方便用户选择和预订酒店房间。
 

- 将酒店详情页划分为四个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/Sz5D-uWLTbKwxb_KcKEURg/zh-cn_image_0000002193850500.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/48bP7ZA2SyOLEzk_h2Fb2A/zh-cn_image_0000002229335889.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/UdEp-y8PTH2PDmYsS8dwtg/zh-cn_image_0000002194010056.png)
  
  
 
 

- 对各个区域使用的多种能力进行分析，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
酒店卡片
   | 
使用[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)实现挪移布局。
  
 
 | 
3
   | 
订房优惠
   | 
使用拉伸能力实现文字与按钮的拉伸自适应。
  
 
 | 
4
   | 
房间详情
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。
  
  
 
 

- 顶部banner的具体实现

 
顶部横幅会根据不同的设备类型展示不同的效果。手机支持顶部横幅上滑，图片展开的动画效果。折叠屏设备支持使用Scroll组件展示小图，点击后更换为大图展示的效果。平板设备支持使用Swiper组件滑动切换视图的效果。
 
手机上滑展开、下滑收起，主要使用了Scroll组件的onReachStart属性和onWillScroll属性。
 
```typescript
Scroll(this.scroller) {
  HotelDetailsPictureView({ topLength: this.topLength })
}
.scrollBar(BarState.Off)
.width('100%')
.height('100%')
.onReachStart(() => {
  if (!this.isInitialization) {
    this.topLength = 225;
    this.isInitialization = true;
  } else {
    this.topLength = 460;
  }
})
.onWillScroll((xOffset: number, yOffset: number)=>{
  if (yOffset > 0) {
    this.topLength = 225;
  }
})
```
 
 
折叠屏的实现使用Scroll组件支持滚动。小图的点击效果会改变大图内容，点击后将索引值作为参数传递，以修改大图。
 
```typescript
Scroll() {
  Row() {
    ForEach(CommonConstants.HOTEL_PICTURE_MESSAGE, (item: Resource, index: number) => {
      Column() {
        Image(item)
          .width(CommonConstants.THIRTY_PERCENT)
          .borderRadius($r('app.float.hotel_grade_border'))
          .margin(index === CommonConstants.NUMBER_FOUR ? {} : { right: CommonConstants.FIVE_PERCENT })
          .onClick(() => {
            this.getMainPicture(index);
          })
      }
    }, (item: Resource) => JSON.stringify(item))
  }
}
.scrollBar(BarState.Off)
.margin({ top: $r('app.float.calendar_column_margin') })
.width(CommonConstants.NINETY_PERCENT)
.scrollable(ScrollDirection.Horizontal)
```
 
```typescript
getMainPicture(index: number) {
  this.mainPictureResource = CommonConstants.HOTEL_PICTURE_MESSAGE[index];
}
```
 
平板则使用Swiper组件，完成滚动切换视图的功能。
 
```typescript
Swiper() {
  ForEach(CommonConstants.HOTEL_PICTURE_MESSAGE, (item: Resource) => {
    Image(item)
      .width('100')
  }, (item: Resource) => JSON.stringify(item))
}
.width('40%')
.height('100%')
```
 
[]()[]()
#### [h2]低价日历页

旅行订票低价日历页提供预订房间的功能，帮助用户找到低价时段。
 

- 将低价日历划分为两个部分，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
效果图
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/mbzU4yn-RE-RB20CEurHBg/zh-cn_image_0000002194010064.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/oY0kVdyJTweagwq_Ap6Utw/zh-cn_image_0000002194010132.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/EqXZO7mzSAmWCfyHHa-e_w/zh-cn_image_0000002229450373.png)
  
  
 
 

- 对其中的各个区域分析使用的一多能力，实现方案如下表： 


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部控件
   | 
使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。
  
 
 | 
2
   | 
日期
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。
  
  
 
 

- 低价日历
根据栅格布局监听断点变化，根据断点不同实现不同的响应效果。
 
```typescript
getFoldStatus() {
  if (this.isShowingCalendar) {
    this.dialogController.open();
  } else {
    this.dialogController.close()
  }
}
```
 
```typescript
Column() {
  Image($r("app.media.cheap_day"))
    .width('15vp')
  Text(CommonConstants.ROOM_BUTTON_MESSAGES[5])
    .font({ size: '8fp', weight: 500 })
    .opacity(0.4)
}
.onClick(() => {
  if (this.breakPoint === 'sm') {
    this.pageInfos.pushPath(new NavPathInfo('LowPriceCalendarPage',[]));
  } else {
    this.isShowingCalendar = true;
  }
})
```
 

 
 
[]()[]()
#### 示例代码


- [多设备旅行订票界面](https://gitcode.com/harmonyos_samples/multi-travel-accommodation)
