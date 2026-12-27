[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-stage-releasing-0000002660168713)

[]()[]()  
# 分阶段发布（仅支持应用市场）
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/myeTThXMT6Kxd0EVSZJybA/caution_3.0-zh-cn.png) 

本文档所述功能即将下线，当前页面仅作历史存档。新功能请参考[《分阶段发布（7天内自动更新）》](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-phased-release-7day-0000002279615726)。
 

 
在当前上架版本为全网发布时，您可以采用分阶段发布的方式进行应用升级。采用分阶段发布，您可以先向一定比例的用户发布更新的版本，然后再逐步提升用户比例，最终实现全网发布。通过小范围的版本更新，您可以快速获取用户对新版本的反馈意见，降低全网发布后版本出现问题的风险。
 
[]()[]()
#### 前提条件


- 分阶段发布的应用/元服务必须存在全网在架的版本。

- 元服务仅支持在中国大陆地区进行分阶段发布。

- 分阶段发布支持的设备类型为：手机、平板、PC/2in1、智慧屏、运动手表、智能手表。

 
 
[]()[]()
#### 提交分阶段发布申请


- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击“应用管理”。

- 在应用列表选择待升级应用或者元服务，进入应用详情页面。



- 选择“应用上架 > 版本信息”，在页面右上角点击“升级”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/RVbSLdKASyuCBIZldmHyfQ/zh-cn_image_0000002806678152.png)
 

- 左侧导航栏新增“新版本-准备提交”页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/7AaNNm_uSW2sM--6-FSNIA/zh-cn_image_0000002806518216.png)
 



- 如需修改应用信息，点击左侧导航栏“应用信息”或者右侧“应用信息”进行编辑，完成后点击“下一步”，将再次跳转至“新版本-准备提交”页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/3QGtB8DITN6Nd65iWnV7pQ/zh-cn_image_0000002806678156.png)
 



- 在“软件版本”区域点击“去选择”，在弹出的窗口中上传或者选取软件包。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/Zprw6hQ9Qf6odHV45tIYyg/zh-cn_image_0000002834837907.png)
 

- 如需更新软件包，您可以点击“上传新版本”，上传本地软件包。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/-szZCscNTByEx9ZkIKIVNA/zh-cn_image_0000002834837915.png)
 

- 若无需更新软件包，您可以直接在软件包列表中选择，点击“确认选取”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/AfgslfKOQJOa-k0iDJcf_g/zh-cn_image_0000002834837909.png)
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/ENCF4h7USjyHkz9Q-lw4Lg/caution_3.0-zh-cn.png) 

请确保您上传的软件包versionCode不低于当前在架版本的versionCode，否则将无法选择使用，您可点击“上传”重新提交正确的软件包。
 

 
 

 



- 在“发布类型”区域下设置相关参数。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/rGreb5pbSs6LGMIXTpMOpQ/zh-cn_image_0000002806518240.png)
  


 | 
参数
   | 
说明
  
  
 | 
发布类型
   | 
选择“分阶段发布”。
  
 
 | 
生效时间
   | 
分阶段发布的生效周期。
 
分阶段发布开始时间不得早于当前时间，结束时间必须大于开始时间，生效周期最大365天。达到生效结束时间后，分阶段发布版本将自动转全网发布。暂停状态下，不会自动转全网发布。
  
 
 | 
发布百分比
   | 
版本发布后可获取该版本的设备数占总数的比例。设置完成，在版本生效时间开始时立即按此比例进行随机分配。例如设置为50%，那么在版本生效时间段内，始终只能在50%的设备上获取该版本，该比例不会发生变化。
 
请输入整数或小数，数值必须大于0且小于100。如果输入小数，则最多保留小数点后两位。对于同一个分阶段发布版本，每修改一次发布范围的百分比，建议大于上一次的百分比数值。
  
 
 | 
分阶段发布说明
   | 
填写您本次分阶段发布的备注信息，如发布特性等，要求1-500字符。
 
此说明不对用户或华为审核人员展示，仅展示在版本信息页面，供您自己参考。
  
  
 
 



- 完善其他相关信息后，点击“提交审核”，确认版本号无误后点击“确认”。提交成功后，应用版本状态更新为“正在审核”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/mqsDCAl6QCaJhNhW2b2wKA/zh-cn_image_0000002834877883.png)
 

 
 
[]()[]()
#### 分阶段发布申请审核通过

分阶段发布审核通过但尚未达到生效时间：
 

- 左侧导航栏的“版本信息”变更为“待上架”状态。

- “版本信息”页面右上角显示“[更新分阶段发布](#section14611832111112)”和“[取消分阶段发布](#section1798894281212)”按钮。

- “版本信息”页面的“发布类型”区域显示“分阶段发布中”状态。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/m9JVxOXpRZKOSrhfBXtdnw/zh-cn_image_0000002806518214.png)
 
在分阶段发布生效期间：
 

- 左侧导航栏的“版本信息”变更为“已上架”状态。

- “版本信息”页面右上角显示“[更新分阶段发布](#section14611832111112)”、“[暂停分阶段发布](#section891645219919)”、“[取消分阶段发布](#section1798894281212)”和“升级”按钮。

- “版本信息”页面的“发布类型”区域显示“分阶段发布中”状态。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/ShfrA-k_QW-RRWt7fmclvw/zh-cn_image_0000002834877897.png)
 
 
[]()[]()
#### 暂停分阶段发布

在分阶段发布生效期间，您可以执行如下操作暂停分阶段发布：
 

- 在“版本信息”页面右上角，点击“暂停分阶段发布”。

- 认真阅读弹出的提示框内容后，点击“确认”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/a-mP-cxZRHGPNxaEbjTc5g/zh-cn_image_0000002806678158.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/Tu804JbZRSCDATOgY0Wn4w/zh-cn_image_0000002806678160.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/vGml7Z1SS9OHQW4zzta8ag/note_3.0-zh-cn.png) 


- 暂停分阶段发布的申请无需人工审核。

- 暂停分阶段发布后，发布范围内的所有用户均无法在华为应用市场搜索到该版本的应用。

 

 

 
 
[]()[]()
#### 恢复分阶段发布

暂停分阶段发布后，您可以执行如下操作恢复分阶段发布：
 

- 在“版本信息”页面右上角，点击“恢复分阶段发布”。

- 在弹出的对话框中修改参数后，点击“确认”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/hUEda0t9TIqatLr-GPvjjw/zh-cn_image_0000002834877881.png)
  


 | 
恢复分阶段发布参数
   | 
说明
  
  
 | 
发布类型
   | 
您可以选择如下任一类型：
 

- “全网发布”：根据发布国家或地区全网发布应用。完成选择后，后面三个参数不显示。

- “分阶段发布”：继续以分阶段发布的方式上架应用。

  
 
 | 
生效时间
   | 

- 起始时间：不支持修改。

- 结束时间：支持修改。您需要保证整个分阶段发布的生效周期不超过365天。

  
 
 | 
发布百分比
   | 
支持修改。对于同一个分阶段发布版本，每修改一次发布范围的百分比，建议大于上一次的百分比数值。
  
 
 | 
分阶段发布说明
   | 
支持修改。要求1-500个字符。
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/pot4qZ1bTVyMD5B0pz4HUw/note_3.0-zh-cn.png) 


- 恢复分阶段发布的申请无需人工审核。

- 恢复分阶段发布后，发布范围内的用户可以在华为应用市场搜索到该版本的应用。

 

 

 
 
[]()[]()
#### 更新分阶段发布

 
[]()[]()
#### [h2]适用场景

您可以在如下场景中更新分阶段发布：
 

- 分阶段发布的申请审核通过但尚未达到生效时间。

- 在分阶段发布生效期间。

 
 
[]()[]()
#### [h2]操作步骤

您可以执行如下操作更新分阶段发布：
 

- 在“版本信息”页面右上角，点击“更新分阶段发布”。

- 在弹出的对话框中修改参数后，点击“确认”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/ARFTJJRoT9CJYOdRYFkHGw/zh-cn_image_0000002834877899.png)
  


 | 
更新分阶段发布参数
   | 
说明
  
  
 | 
发布类型
   | 
您可以选择如下任一类型：
 

- “全网发布”：根据发布国家或地区全网发布应用。完成选择后，后面三个参数不显示。

- “分阶段发布”：继续以分阶段发布的方式上架应用。

  
 
 | 
生效时间
   | 

- 起始时间：

- 若起始时间已生效，则不支持修改，置灰显示。

- 若起始时间未生效，则支持修改。您需要保证整个分阶段发布的生效周期不超过365天。

 

- 结束时间：支持修改。您需要保证整个分阶段发布的生效周期不超过365天。

  
 
 | 
发布百分比
   | 
支持修改。对于同一个分阶段发布版本，要求发布百分比数值逐渐变大。
  
 
 | 
分阶段发布说明
   | 
支持修改。要求1-500个字符。
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/98Hbt-z7QXi-4ldk7U8XpQ/note_3.0-zh-cn.png) 


- 更新分阶段发布的申请无需人工审核。

- 更新分阶段发布后，在发布范围内新增的用户也可以在华为应用市场搜索到该版本的应用。

 

 

 
 
[]()[]()
#### 取消分阶段发布

分阶段发布审核通过后，您可以执行如下操作取消分阶段发布：
 

- 在“版本信息”页面右上角点击“取消分阶段发布”。

- 认真阅读弹出的提示框内容后，点击“确认”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/Di8Yj9DQQ0ajdIoXYEF2gQ/zh-cn_image_0000002806678172.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/Q44LaqntT8mOxm59iwj6dQ/note_3.0-zh-cn.png) 


- 取消分阶段发布的申请无需人工审核。

- 取消分阶段发布后，发布范围内的所有用户均无法在华为应用市场搜索到该版本的应用。

 

 

 
 
[]()[]()
#### 查看分阶段发布历史操作记录

您可以在“发布类型”区域下查看“分阶段发布历史记录”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/qAHxDmoCTA6Z36otq8Jlzg/zh-cn_image_0000002806678176.png)
 
 
[]()[]()
#### 分阶段发布版本转全网版本

 
[]()[]()
#### [h2]自动转全网版本

分阶段发布的生效周期结束后，将自动转全网发布版本。
 
 
[]()[]()
#### [h2]手动转全网版本

点击“恢复分阶段发布”或“更新分阶段发布”，“发布类型”选择“全网发布”，即可将分阶段发布版本转为全网版本。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/i3FHfwLoTQqVUjH68qQhiQ/note_3.0-zh-cn.png) 

分阶段发布版本转为全网版本后，账号持有者、管理员和应用管理员会收到邮件和短信通知，海外开发者仅收到邮件通知。
 

 
 
[]()[]()
#### 升级分阶段发布版本

在分阶段发布版本页面中，您可以点击右上角的“升级”，进行分阶段版本的升级，请勿点击全网版本进行升级。“发布类型”区域下的信息填写与[提交分阶段发布申请](#section1252218167912)时一致。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/KVqIIUqhQtuqP7UlRjT8Cw/zh-cn_image_0000002806678154.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/45AvBeGBSKymNouWwNzYmQ/caution_3.0-zh-cn.png) 


- 一个应用只能有一个在架的分阶段发布版本。

- “分阶段发布”版本只能升级为更高的“分阶段发布”版本。“全网发布”版本可以升级为更高的“分阶段发布”版本或“全网发布”版本。

- 如需升级全网版本，请先将当前在架的分阶段版本提前全网发布，或取消分阶段发布。

 

 
 
[]()[]()
#### 回退分阶段发布版本

分阶段发布版本不支持回退功能。
 
 
[]()[]()
#### 下架分阶段发布版本


- 取消分阶段发布后，分阶段发布版本会立即下架，无需人工审核。

 

- 全网版本下架审核通过后，分阶段发布版本也将随之下架。
