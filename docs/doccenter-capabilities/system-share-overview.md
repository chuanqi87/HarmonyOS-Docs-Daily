[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/system-share-overview)

[]()[]()  
# 概述
 
 
[]()[]()
#### 场景介绍

在手机设备中，分享框通过模态弹窗方式被拉起，效果如下图所示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/a1I9KrU4SPuBqwC3y9pGnQ/zh-cn_image_0000002834386397.png)
 
在2in1设备上分享框通过Popup形式展示，效果如图所示：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/JKeoRBcpT9-jdwHmQNU3NQ/zh-cn_image_0000002805986708.png)
 

- 
宿主应用可以分享一段文本、一个文件或一条备忘录到其他应用。
  

- 
宿主应用可以分享多个内容，如文本、图片等到其他应用。
  

 
  
[]()[]()
#### 业务流程

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/KAcAw7LARvGkulQU43V_EQ/zh-cn_image_0000002834466391.png)
 
流程说明：
 

- 
宿主应用构造分享数据、构造ShareController以及注册分享面板状态监听（可选）。
  

- 
宿主应用拉起系统分享面板。
  

- 
用户可选择目标设备或者应用。
  

- 
目标应用处理分享数据，并关闭系统分享面板。
  

 
  
[]()[]()
#### 设计规范

宿主应用接入系统分享时，根据不同的内容类型，应选择恰当的分享方式。详细参见：[系统分享设计指南](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/share-0000001957076313)。
