[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/knock-share-pc-phones-overview)

[]()[]()  
# 概述
 
 
[]()[]()
#### 场景介绍

Share Kit支持Phone和PC/2in1之间的碰一碰分享。利用PC/2in1设备的屏幕感知能力，识别Phone轻碰屏幕的动作及位置，实现PC/2in1窗口级的交互。
 
从6.1.0(23)版本开始，支持Phone与Tablet设备之间的碰一碰分享。支持机型的产品型号也可以参考[社区问答贴](https://developer.huawei.com/consumer/cn/forum/topic/0204230812498813456?fid=0104164651529951067)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/QgX_nFdZQ1y7pSE-yh4rjg/zh-cn_image_0000002843859045.gif)
 
  
[]()[]()
#### 业务流程


- 
PC/2in1设备作为数据接收端
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/tlGGKmN1TQ6_f8owgsU0yg/zh-cn_image_0000002843779077.png)
  

- 
PC/2in1设备作为数据发送端
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/VuBHrylkSvmBVoKsEktmEw/zh-cn_image_0000002815739286.png)
  

 
  
[]()[]()
#### 双向分享限制

从6.0.0(20) Beta5版本开始，手机与PC/2in1设备之间不支持双向分享。遵循以下机制：
 

- 
当手机前台有可分享内容时，无论PC/2in1设备前台窗口是否有可分享内容，优先将手机作为发送端，PC/2in1设备作为接收端。
  

- 
当手机前台无可分享内容且PC/2in1设备前台窗口有可分享内容时，PC/2in1设备作为发送端，手机作为接收端。
  

- 
当手机前台和PC/2in1设备前台窗口均无可分享内容时，遵循无内容分享逻辑。
  

 
对于6.0.0(20) Beta3及之前的版本，当手机前台和PC/2in1设备前台窗口均有可分享内容时，支持双向分享（发送分享内容的同时也可接收到分享内容）。
 
  
[]()[]()
#### 使用约束


- 
手机与PC/2in1设备间碰一碰分享需登录相同的华为账号。
  

- 
仅支持直板手机或折叠手机直板态与PC/2in1屏幕碰一碰分享。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/hFTc5LoyQIiQFe6c9Wfa_w/zh-cn_image_0000002815579316.png)
  

- 
轻碰屏幕交互约束：
  

- 
手机与PC/2in1屏幕俯视夹角应≤5°。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/SOCUtosyRWGdOA7qrqYCjg/zh-cn_image_0000002843859059.png)
  

- 
手机与PC/2in1屏幕侧视夹角应＞35°。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/M35LL4_zSqirgPf2HeIWbA/zh-cn_image_0000002843779079.png)
  

- 
手机与PC/2in1屏幕正视夹角应≤25°。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/71HSoHTCRQ2D4-qBCbWZjQ/zh-cn_image_0000002815739288.png)
  

- 
手机不能超出PC/2in1设备屏幕。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/npiEbb0IRTSTy3D0ZRV6AA/zh-cn_image_0000002815579318.png)
  

  

- 
支持官方手机保护壳，不支持过厚的手机外壳。
  

 
  
[]()[]()
#### 环境要求


- 
支持的PC/2in1系统：[HarmonyOS 6.0.0 Beta1](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/overview-600#section1836613212578)及以上版本。
  

- 
集成开发环境：[DevEco Studio 6.0.0 Beta1](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/overview-600#section1836613212578)及以上版本。
  

 
  
[]()[]()
#### 代码示例


- 
PC/2in1作为发送端接入参考：[发送分享数据](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/knock-share-between-phones-content#发送分享数据)
  

- 
PC/2in1作为接收端接入参考：[分享内容直达应用界面](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/knock-share-pc-phones-sandbox)
