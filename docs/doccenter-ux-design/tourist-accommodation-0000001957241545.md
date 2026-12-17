[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/tourist-accommodation-0000001957241545)

[]()[]()  
# 旅游住宿类
 

旅游住宿、订票类场景通常包含火车/飞机订票，订酒店，查询票务信息等核心功能，围绕此核心功能，此类场景旨在让用户拥有流畅沉浸的用户体验，提供更轻便高效的交互体验。
 
[]()[]()
#### 购票

 
[]()[]()
#### [h2]首页

 
首页通常主要展示查询车票的入口、入口图标区、热门资讯和酒店预订等信息。
 
平板上充分利用宽屏优势，采用挪移布局，左侧查询车票的入口、入口图标区、热门资讯固定，右侧酒店卡片可以纵向滑动。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/lNv5fQx0TZGz6S4Oe0epng/zh-cn_image_0000002594617952.png)
 
[]()[]()
#### [h2]时间选择

 
选择查询车票的时间，折叠屏、平板和电脑通过系统的半模态控件，拉起日历控件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/wp7zhNo2Rqyw1IRTDwC49g/zh-cn_image_0000002330764850.png)
 
本场景的开发指南，请参阅[一多开发实例（旅行订票)-时间选择页。](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-travel-accommodation#section147288193403)
 
[]()[]()
#### [h2]车票查询

 
查询车票结果页面展示查询日期当日的车次卡片，在折叠屏上保持原有布局，在平板、电脑上使用分栏布局提高效率。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/TC8boddgR6CDScxxOBymQQ/zh-cn_image_0000002330924650.png)
 

 
上滑之后日期上移至标题栏，收起上方子页签、操作块等元素和下方工具栏，以展示更多车次内容。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/GrPgxg3mSlKu4weIYdDdzw/zh-cn_image_0000002330924662.png)
 
本场景的开发指南，请参阅[一多开发实例（旅行订票)-查询车票上滑](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-travel-accommodation#section052546194213)。
 
[]()[]()
#### [h2]信息填写

 
在平板、电脑上使用分栏布局提高效率，左边选择车次，右边填写用户信息。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/6lWg-KxgTQuDeK17vQZbwg/zh-cn_image_0000002330764842.png)
 
本场景的开发指南，请参阅[一多开发实例（旅行订票)-填写购票信息页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-travel-accommodation#section3911202734415)。
 
[]()[]()
#### [h2]提交订单

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/vxrKUjq5SJCN6NQ6EGN9tw/zh-cn_image_0000002330764858.png)
 
[]()[]()
#### 订单

 
[]()[]()
#### [h2]查看订单

 
手机上使用列表布局，折叠屏、平板和电脑使用宫格布局。手机和折叠屏订单页直接露出待支付或已经预定的车票信息。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/ST-rtJI1TOyhCCT5SekF7A/zh-cn_image_0000002364803097.png)
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Hpy6cLfPRQCriuZuN3lz3Q/zh-cn_image_0000002330764834.png)
 
本场景的开发指南，请参阅[一多开发实例（旅行订票)-订单信息页。](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-travel-accommodation#section755015294519)
 
[]()[]()
#### [h2]已支付订单

 
在平板、电脑上使用分栏布局查看订单提高效率，左边订单列表，右边订单详情。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/LV5ahw2dSLqfMUkNL-iiIw/zh-cn_image_0000002364842989.png)
 
[]()[]()
#### 实况通知

 
实况通知是一种帮助用户聚焦进行中任务、方便快速查看和即时处理的消息提醒，包含胶囊态、卡片态。在购票出行等场景中十分实用：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/iXwsQN6WTe-qOiuzX3uAHg/zh-cn_image_0000002330924654.png)
 
[]()[]()
#### 酒店

 
[]()[]()
#### [h2]酒店首页

 
使用卡片样式的广告图，在宽屏设备上广告卡片延伸布局，同时结合设备的物理尺寸适当进行广告卡片的形变，广告图内容自适应裁剪。需要确保卡片样式的广告图在多端都有较好的显示效果
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/YiT2sBzqRsCXgty_PQDwWg/zh-cn_image_0000002330764854.png)
 

 
本场景的开发指南，请参阅[一多开发实例（旅行订票)-酒店首页。](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-travel-accommodation#section41871019476)
 
[]()[]()
#### [h2]酒店排行榜

 
手机、折叠屏上使用沉浸式banner，平板、电脑上采用左大右小的布局。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/PZ1zHUZ1RS-cL7Kz7C6mhQ/zh-cn_image_0000002330764846.png)
 
本场景的开发指南，请参阅[一多开发实例（旅行订票)-酒店排行榜页面。](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-travel-accommodation#section159523974711)
 
[]()[]()
#### [h2]酒店详情

 
手机上使用可以左右滑动的上面酒店图片，下面酒店详情的布局。宽屏上使用左图右详情布局
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/21_M4UkVTVesMmzj_aK86w/zh-cn_image_0000002330764830.png)
 
本场景的开发指南，请参阅[一多开发实例（旅行订票)-酒店详情页。](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-travel-accommodation#section185431244812)
