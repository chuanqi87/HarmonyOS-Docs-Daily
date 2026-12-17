[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-harmonyoslabel-atomic-0000002349175960)

[]()[]()  
# 创建标签
 

[]()[]()
#### 前提条件


- 您已开通[近场服务权限](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-location-sense-apply-permission-0000002382902149#section1337155051819)。

- 您的应用/元服务已成功[创建应用链接](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-by-harmonyoslabel-scan-createlink-0000002444072089#section82191942376)/[创建元服务链接](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-by-harmonyoslabel-scan-createlink-0000002444072089#section8416539123614)。

 
 
[]()[]()
#### 创建应用标签


- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console#/)，进入“应用管理”页面。

- 选择目标应用后，左侧导航栏选择“推广运营 > 增长运营 > 近场服务 > 标签服务”。

- 在标签服务主界面，点击“新建”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/hWR34PfzRIuyXF1buT9Xvw/zh-cn_image_0000002748529439.png)
 

- 进入“新建标签”页面，选择“扫一扫”标签类型。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/UOBLuWw7QYykni2tSCmSBw/zh-cn_image_0000002748529449.png) 


 | 
模块
   | 
配置项
   | 
填写说明
  
  
 | 
基本信息
   | 
标签名称
   | 
填写应用标签的名称，长度为0~128个字符。
  
 
 | 
选择链接名称
   | 

- 您可以选择在App Linking中已成功发布且关联本应用的应用链接。如果链接数量较多，您可以输入关键词进行模糊筛选。

- 如果您还没有成功发布应用链接，可点击页面的“去创建”跳转至“App Linking > 应用链接”页面，[创建应用链接](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-linking-startupapp#在agc为应用创建关联的网址域名)。

  
 
 | 
域名
   | 
当您选中具体的应用链接名称后，系统会自动显示该链接的域名。
  
 
 | 
服务路径
   | 
如果您需要实现碰一碰该标签，打开应用内指定页面，可以在此输入自定义域名路径，长度为0~256个字符。
 
例如：/path1/path2/path3
  
 
 | 
自定义参数
   | 
如果您需要实现碰一碰该标签，打开应用内指定页面，可以在此输入自定义参数，长度为0~256个字符。
 
需要按key=value的键值对形式输入，多个键值对之间以“&”分隔。
 
例如：key1=value1&key2=value2&key3=value3
  
 
 | 
跳转链接预览
   | 

- 当您录入域名、服务路径、自定义参数时，系统会实时拼接完整的跳转链接，服务路径与自定义参数间以“?”相连。

- 您可以点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/wA2HLlOqRxeMkJwYkULHlw/zh-cn_image_0000002748529445.png)，复制完整的跳转链接。

  
 
 | 
标签类型
   | 
请选择“扫一扫”类型。
  
 
 | 
标签信息
   | 
标签预览
   | 
当您选中具体的应用链接名称后，标签信息会自动显示该应用的Logo。
  
  
 
 
 

- 配置完成后，点击页面顶部的“提交”后等待审核。可在标签服务列表中查看已创建的标签状态。
[]()[]()若审核通过，标签状态会由“审核中”变更为“已生效”；若审核未通过，标签状态会由“审核中”变更为“驳回”，请检查服务卡片配置是否完整、有效，重新点击“提交”等待审核。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/nJ72fQ5jQ8GM9WXzOkcJSg/zh-cn_image_0000002748609513.png)
 

 
 
[]()[]()
#### 创建元服务标签


- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console#/)，进入“应用管理”页面。

- 选择目标元服务后，左侧导航栏选择“基础服务 > 近场服务 > 标签服务”。

- 在标签服务主界面，点击“新建”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/RFCeFQEsR3W-FlPmdnolWQ/zh-cn_image_0000002735779558.png)
 

- 进入“新建标签”页面，选择“扫一扫”标签类型。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/QH8-97bGQFyVRdkbiYBv-Q/zh-cn_image_0000002718929614.png)
  


 | 
模块
   | 
配置项
   | 
填写说明
  
  
 | 
基本信息
   | 
标签名称
   | 
填写元服务标签的名称，长度为0~128个字符。
  
 
 | 
选择链接名称
   | 

- 您可以选择在App Linking中已生效且关联本元服务的元服务链接。如果链接数量较多，您可以输入关键词进行模糊筛选。

- 如果您还没有成功发布元服务链接，可点击页面的“去创建”跳转至“基础服务 > 元服务链接”页面，[创建元服务链接](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-applinking#section48651523147)。

  
 
 | 
自定义参数
   | 
当您选中具体的元服务链接名称后，系统会自动显示您在创建元服务链接时[设置的自定义参数](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-applinking#section125451919568)。
 
以key=value的键值对形式展示，多个键值对之间以“&”分隔。
 
例如：key1=value1&key2=value2&key3=value3
  
 
 | 
跳转链接预览
   | 

- 您可以点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/iNFc9pq-TWiv5PnCOD7hEQ/zh-cn_image_0000002718929622.png)，复制跳转链接。

- 新增元服务标签成功后，元服务链接的有效期将变更为长期有效。

  
 
 | 
标签类型
   | 
请选择“扫一扫”类型。
  
 
 | 
标签信息
   | 
标签预览
   | 
当您选中具体的元服务链接名称后，标签信息会自动显示该元服务的Logo。
  
  
 
 

- 配置完成后，点击页面顶部的“提交”后等待审核。可在标签服务列表中查看已创建的标签状态。
[]()[]()若审核通过，标签状态会由“审核中”变更为“已生效”；若审核未通过，标签状态会由“审核中”变更为“驳回”，请检查服务卡片配置是否完整、有效，重新点击“提交”等待审核。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/MzM46ZZXQu2FcOyovW3PjQ/zh-cn_image_0000002718929616.png)
