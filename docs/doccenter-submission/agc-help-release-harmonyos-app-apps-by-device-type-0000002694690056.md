[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-harmonyos-app-apps-by-device-type-0000002694690056)

[]()[]()  
# 发布HarmonyOS应用（按设备类型上架）
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/YqXofs2ORHmjRoIqQVUAwg/caution_3.0-zh-cn.png) 

我们正在逐步为各个应用开放发布HarmonyOS应用（按设备类型上架）。如果您希望体验此能力，但您的应用尚未被覆盖，可以通过[在线工单系统](https://developer.huawei.com/consumer/cn/support/feedback/#/?channel=ICS0000)与我们联系。
 
工单“问题分类”请选择“上架与运营-应用市场-应用发布”，并在“问题描述”中提供您的开发者名称、开发者ID、应用名称、APP ID。
 

 
如果您已经具备该能力，您可以直接[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506?docScope=all)，此时您就可以按设备类型提交多版本应用。
 
按设备类型解耦上架应用时，支持设备从module.json5的deviceTypes字段处获取，如需修改支持设备，请修改包体该字段并重新提交。
 
版本信息页面新增版本支持设备图标展示。
 
[]()[]()
#### 版本信息列表

新增设备类型图标
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/hApbbeL8T_27M3OQwMTp-A/zh-cn_image_0000002806677422.png)手机；![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/MvKPa-u2Q5Stm5s3mz5q8g/zh-cn_image_0000002806517486.png) 平板；![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/62BwKkLYTVu3N81aLZTyxw/zh-cn_image_0000002806677424.png) 大屏；![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/JKw2EuPOROq9B_cREQwT7A/zh-cn_image_0000002806517468.png)PC/2in1；![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/4tWyYY7EQS6gnH_8YysP4A/zh-cn_image_0000002806517494.png) 智能表；![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/CCzHLLLCRkS_TL1Y-Tz59w/zh-cn_image_0000002806677400.png) 车机
 

- 版本信息仅显示各个设备端当前在架版本和新提交版本；

- 单个设备类型下同一时刻仅有一个待提交版本；

- 新上架版本号一定高于已发布版本号；

- 版本号后跟随显示该版本支持的设备类型；

- 当新版本支持设备多于或等同于历史版本支持设备时，新版本审核通过，历史版本自动下架；

- 版本1.0.0
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/_KIZoWU3QUGHEIz28pwMmQ/zh-cn_image_0000002819064686.png)
 

 

- 版本1.0.1
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/arEiYvAeQPWy_Gl6VokLCw/zh-cn_image_0000002847264383.png)
 

 

- 设备类型包含运动手表的应用暂不支持，请等待后续开放；

- 当新版本支持设备与历史版本支持设备无交集时，新版本审核通过后，历史版本与新版本均在架。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/t4nq4aPsTimrUR2ENPsBmA/zh-cn_image_0000002834877127.png)
 

- 当新版本支持设备与历史版本支持设备有交集但未完全覆盖时，新版本审核通过后，历史版本与新版本均在架。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/_YsHr1qKTQyevw18VCUaTw/zh-cn_image_0000002834877131.png)
 

 
 
[]()[]()
#### 软件版本


- 软件版本选取列表页面新增支持设备展示，展示您的版本包支持设备图标（支持设备从module.json5的deviceTypes字段处获取）。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/MVhFjGIkT-WG6_7fv_pITQ/zh-cn_image_0000002806677418.png)
 

- 软件版本列表会展示选取版本包的支持设备图标。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/EHTP4vtNQPKYo6sYgzLhlQ/zh-cn_image_0000002834877137.png)
 

 
 
[]()[]()
#### 分阶段发布（七天内自动更新）

分阶段发布（7天内自动更新）支持发布HarmonyOS应用（按设备类型灵活发布），您可以正常提交[分阶段发布（7天内自动更新）](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-phased-release-7day-0000002279615726?docScope=all)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/FWfpY1tVR2WRXLIaeK7ADA/zh-cn_image_0000002834877133.png)
 
FAQ
 

- 待提交的新版本和已经存在的分阶段发布（7天内自动更新）版本有设备交集，拦截该版本，提示：“xx，xx设备类型下存在尚未全网发布的分阶段版本，提交新的分阶段发布版本会覆盖分阶段版本，是否继续提交？”。您可以选择忽略并继续提交，已存在的分阶段发布（7天内自动更新）版本会被新版本覆盖下架；您可以选择取消回到版本提交页面重新配置。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/GdbdhBgxR0qPyu7l9ZdaYg/zh-cn_image_0000002834837157.png)
 

- 待提交的新版本所支持的设备类型包含已经存在的分阶段发布（7天内自动更新）版本所有设备类型，版本可以提交。

- 待提交的新版本和已经存在的分阶段发布（7天内自动更新）版本无设备交集，版本可以提交。

 
 
[]()[]()
#### 非公开发布

非公开发布支持发布HarmonyOS应用（按设备类型上架），您可以正常提交[非公开发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-non-public-release-0000002278016482?docScope=all)。
 
FAQ
 
非公开发布转公开发布的校验：
 

- 如果您需要全网转非公开发布，会弹出以下提示框。允许全网版本转非公开，但全网版本转非公开后，历史版本不可恢复，具体提示文案如下: “全网在架应用转非公开发布后，已安装用户将不再能够恢复历史兼容版本，是否继续？”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/ydX7TG0ARhuPjA3aaCq6eQ/zh-cn_image_0000002834837165.png)
 

- 全网发布转非公开发布时，新版本需全量覆盖历史在架版本的设备类型。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/Zze7gDgyQViPjwjiyE_Etg/zh-cn_image_0000002834877141.png)
 

 
 
[]()[]()
#### 测试版本列表

 
[]()[]()
#### [h2]邀请测试

邀请测试支持发布HarmonyOS应用（按设备类型上架），您可以正常提交[邀请测试](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-invite-test-overview-0000002287701773?docScope=all)。
 
FAQ
 

- 邀请测试版本提交时，包体支持的设备类型范围，不能超出“应用信息” 中的“支持设备”所勾选的范围和邀请测试版本本身包体支持的设备类型（手机/平板/PC/智能表）的交集。如果超出，版本提交校验不通过。
[]()[]()如果包体设备类型不超出“手机/平板/PC/智能表”，但未在应用信息中勾选，选包后下方提示：“邀请测试软件包中支持的设备类型应不超出应用信息中“支持设备" 选中的设备类型。如因业务需要，在包体中新增设备类型，请在应用信息页同步选中新增的设备类型”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/N0_JfTCCTOOzbtZkKpw6yQ/zh-cn_image_0000002834877145.png)
 

- 测试版本的“语言”，“应用图标”会按照您全网版本中对应最新设备的版本继承。

 
 
[]()[]()
#### [h2]公开测试

公开测试支持发布HarmonyOS应用（按设备类型上架），您可以正常提交[公开测试](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-public-test-overview-0000002259136294?docScope=all)。
 
FAQ
 

- 存在公开测试版本， 发布正式版本选包，审核通过并上架后系统会对公开测试版本进行下架。
[]()[]()提示： 此软件包与发布中的公开测试包版本相同或者版本更高，目支持设备类型重合，此版本上架后，系统将自动下架公开测试版本1.0.0（1000000）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/nzENQE6URLu7HNWZ5YgmSQ/zh-cn_image_0000002834837171.png)
 

- 公开测试素材“应用介绍截图”，“推荐图片”，“应用图标”会按照您全网版本中对应最新设备的版本继承。
