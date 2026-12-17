[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/appointment-content-0000002625212312)

[]()[]()  
# 内容预约
 


 
[]()[]()
#### 概述

您的应用在鸿蒙应用市场上发布之后，您可以通过内容预约服务，在活动上线前向用户推广您应用内的相关活动，高效触达目标用户，提高用户活跃度。
 
如果您的鸿蒙应用使用内容预约服务，首先需要在[开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home)上架应用，再在[应用推广引擎](https://developer.huawei.com/consumer/cn/service/apcs/aggrowth/chassis/resources/scheduledService/mgt)使用内容预约服务，以便在应用市场推广您应用内的活动。
 
内容预约审核通过后，应用市场将出现对应的内容预约卡片，用户可以通过点击卡片查看对应活动并体验您的应用，如果用户没有下载，将引导用户下载应用；如果用户已经安装应用，则可以在活动上线时进行提示并跳转至应用内对应页面。
 
 

 
[]()[]()
#### 前提条件


- 您的鸿蒙应用已在鸿蒙应用市场发布上架。

- 若未在[开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home)创建鸿蒙应用，请参考[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)，开始创建并提交应用上架。

- 登录应用推广引擎时，使用有对应权限的账号。

 
 

 

 
[]()[]()
#### 账号授权

若您登录的是账号持有者账号，则无需授权。若您登录的是协作者账号，请根据以下步骤让持有者给您授权。
 

- 账号持有者账号登录[应用推广引擎](https://developer.huawei.com/consumer/cn/service/apcs/aggrowth/chassis/workbench)。

- 点击右上角-账号管理-新增按钮。若您的账号已被账号持有者授予过其他权限，请找到对应的华为账号，编辑权限即可。![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/U5fEQzN5Sc2NSO_TJfW0WA/zh-cn_image_0000002658513729.png)

- 填写需增加协作者对应权限的账号id（手机号/邮箱），勾选内容推广，预约宣发权限，选择授权应用，并保存。

 
 

 
[]()[]()
#### 内容预约操作指引

进入内容预约页面创建任务，根据指引填写相关信息。
 
入口：[预约发布服务](https://developer.huawei.com/consumer/cn/service/apcs/aggrowth/chassis/resources/scheduledService/mgt)。
 

- 进入内容预约服务页面：
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/LCgzKtBFRBSUJM_wrGVdVQ/zh-cn_image_0000002628434348.png)
 

- 点击“新增发布”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/Evyul3k9S5CQLglBaPMZtw/zh-cn_image_0000002658633673.png)
 

- 选择内容预约。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/ebWyusKuSjiGl86AdL_ocw/zh-cn_image_0000002628274446.png)
 

- 选择已上架应用创建任务，填写相关信息。

- 提交项目，待审核通过后，即可根据上线时间开始投放。审核一般在7个工作日内完成，请根据投放计划提前预留时间。

 

 

 
 

 
[]()[]()
#### 预约内容填写说明
 


 | 
内容预约任务设置项
   | 
说明
  
 
 | 
应用名称
   | 
必填项，读取开发者在开发者中心已上架的鸿蒙应用。
  
 
 | 
任务名称
   | 
必填项，系统自动初始化名称，支持手动修改。
  
 
 | 
预计上线时间
   | 
必填项，内容活动上线时间，仅支持选择当前时间及以后的时间。
  
 
 | 
内容名称
   | 
必填项，内容的自定义名称，该名称不会在应用市场展示。
  
 
 | 
内容标题
   | 
必填项，内容在内容卡片及内容详情页展示的标题。
  
 
 | 
简短描述
   | 
必填项，内容在内容卡片及内容详情页展示的简短描述。
  
 
 | 
详细描述
   | 
必填项，内容在内容详情页展示的详细描述。
  
 
 | 
封面图片
   | 
必填项，用于在内容卡片上展示。
 
支持上传PNG、JPEG、JPG格式文件，大小不超过 500 KB，尺寸 1920*1080像素（请确保宽高比16:9）。
 
 说明： 

输出样式：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/HSdeFBLnRqqn_EfMiWmurw/zh-cn_image_0000002657355197.png)
 

 
设计规范要求：
 
应用页/游戏页：
 
①黄色区域为图片的重心。
 
②红色区域为标题和内容介绍放置区域，系统会自动生成蒙层+模糊效果。
 
③蓝色区域会出现截断。
 

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/xVHL1itMRI6bK7zRGijYWw/zh-cn_image_0000002671495828.png)
 

 
上线效果：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/buba8uVnSreI4MzzSyEcmA/zh-cn_image_0000002627155852.png)
 

 
应用详情页：
 
①黄色区域为图片的重心。
 
②红黑色区域为标题和内容介绍放置区域，系统会自动生成蒙层+模糊效果。
 
③蓝色区域为图片的辅助区域，左/右上角出现截断。
 

 

 
上线效果：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/qb9hdRV6QdixVcSNLp5RMQ/zh-cn_image_0000002626995942.png)
 

 

 

  
 
 | 
详情页图片
   | 
必填项，用于在内容详情页上展示。
 
支持上传PNG、JPEG、JPG格式文件，大小不超过 500 KB，尺寸1080*1920像素（请确保宽高比9:16）。
 
 说明： 

输出样式：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/A__OExJ9S8-d8m9EoYqURA/zh-cn_image_0000002657355199.png)
 

 
设计规范要求：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/QC6aL_PFTl67VehaOVf8yA/zh-cn_image_0000002657235251.png)
 
①蓝色区域为图片的辅助区域，会出现截断。
 
②黄色区域为图片的重心。
 
③红色区域作为底部区域一般会有标题或者应用列表，系统会自动生成蒙层+模糊效果，文字应避开该区域。
 

 
上线效果：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/SU-L1uzVT86jnVqGQ5wRSg/zh-cn_image_0000002627155854.png)
 

 
 
 

  
 
 | 
内容deeplink
   | 
必填项，跳转至应用内的对应内容界面。
  
  
 
 
 
[]()[]()
#### 管理内容预约任务

在预约发布服务管理台，可以对预约任务进行管理。
 
 
[]()[]()
#### [h2]修改内容预约任务

在预约发布管理台处，找到想要修改的内容预约任务，点击"编辑"。
 

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/CDW8os9LSPa7vez3Lmxe1Q/zh-cn_image_0000002754506787.png)
 

 
[]()[]()
#### [h2]查看内容预约任务

在内容预约管理台处，找到想要查看的内容预约任务，点击任务名称即可。
 

 
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/UeD2BY_qTjSJWju6WtFTAg/zh-cn_image_0000002754467505.png)
 
[]()[]()
#### [h2]暂停内容预约任务

在内容预约管理台处，找到想要暂停的预约发布任务，点击任务左侧按钮置灰即可。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/ANfBloB0Q-WkIlfJfxbRqw/zh-cn_image_0000002657235253.png)
 
 

 

 
[]()[]()
#### [h2]重启内容预约任务

在内容预约管理台处，找到想要重启的预约发布任务，点击任务左侧按钮变蓝即可。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/QH97SOSVSpqROEH_6Fdzdg/zh-cn_image_0000002627155856.png)
 
 

 
[]()[]()
#### [h2]查看内容预约驳回原因

在预约发布管理台处，找到被驳回的内容预约项目，最右侧操作栏有【查看报告】按钮。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/z93t1bHTRtyoKrVHwBTL7w/zh-cn_image_0000002724953240.png)
 
点击查看报告即可查看驳回原因。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/t9HNAntVQbeRQZRgc2oElw/zh-cn_image_0000002754672989.png)
 
 
[]()[]()
 

 
[]()[]()
#### [h2]删除预约发布任务

在预约发布管理台处，找到想要删除的预约发布项目，点击“删除”即可。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/fqmSHF91Ro-IL23SLNvzDg/zh-cn_image_0000002626995948.png)
 
 

 
[]()[]()
#### 数据分析

您可以在[数据分析](https://developer.huawei.com/consumer/cn/service/apcs/aggrowth/chassis/resources/scheduledService/analysis)页面，对已创建的预约发布任务进行数据分析和导出。当前支持应用、日期、任务维度的检索，查询预约量、展示量、取消预约量以及预约率的数据和趋势。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/VkgtVFhFTyCu7tYtI-taBA/zh-cn_image_0000002657355203.png)
 
 

 
[]()[]()
#### FAQ

1.为什么创建内容预约任务时选不到我的应用？
 
开发者您好，一般有两种情况：1.您的应用在[开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home)状态异常，请确认应用是已经正常上架的状态。2.您登录应用推广引擎的开发者账号没有权限，请用主账号或有授权的账号创建内容预约任务。
