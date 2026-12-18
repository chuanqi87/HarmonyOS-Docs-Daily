[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/calendar-service)

[]()[]()  
# 注册并管理一键服务日程
 
 
[]()[]()
#### 场景介绍

Calendar Kit提供日程一键服务功能，比如一键入会、一键追剧、一键购物、一键查看等。注册日程一键服务后，用户可通过点击对应按钮拉起跳转链接，一步直达服务落地页，方便快捷。
 
  
[]()[]()
#### 服务器注册（配置一键服务跳转链接）

若需使用“日程一键服务”功能，需要按照以下步骤完成注册。
 

- 
进入[开发者管理中心](https://developer.huawei.com/consumer/cn/console/overview)，登录[企业账号](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/store-attribution-config-agc)（暂不支持个人开发者）。企业主账号无需手动添加权限；若使用团队成员账号，请确保使用企业主账号为其添加“小艺开放平台”的管理员权限，具体添加可见下图。
  
选择团队账号，点击编辑，为对应的账号添加权限。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/vbKIvFwBRo6RmcUH39XXQg/zh-cn_image_0000002838484715.png)
  
确认对应的信息后，点击下一步。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/ywNdDh17Slm0Q1SuUzueqQ/zh-cn_image_0000002810364788.png)
  
勾选小艺开放平台管理员，选择下一步。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/zAV2aMhMRKG03foDOOrk0w/zh-cn_image_0000002838524685.png)
  

- 
登录成功后，在侧边栏菜单中生态服务下选择智慧服务，点击进入小艺开放平台。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/6VQOk4mtQ0eGafGCbxyE7A/zh-cn_image_0000002810524784.png)
  

- 
进入页面后，选择右侧资源管理，点击选择其他服务。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/BHIH6Iy8Q0aGohRlW7N54g/zh-cn_image_0000002838484717.png)
  

- 
进入页面后，点击右侧创建服务按钮。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/48gu-1mpQ-OqMN5F6D7pAg/zh-cn_image_0000002810364790.png)
  

- 
选择服务模型。
  
选择自定义模型，填写服务名称、服务分类、默认语言，点击创建按钮。
  
服务名称：可由用户自定义，推荐使用“应用名+日历一键服务”的组合命名形式。
  
服务分类：开发者根据实际业务类型自行选择。
  
默认语言：由开发者根据业务选择配置。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/Jt-QLxQaQcGkgSzybcN79Q/zh-cn_image_0000002838524687.png)
  

- 
创建完成后，填写服务的基本信息，点击保存按钮。
  
服务分类：选择实用工具/日历。
  
服务版本号和版本描述可由开发者自定义，平台审核不关注此信息。
  
服务分级：由开发者根据业务选择配置。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/o_iswF0ITdOLbEI86IaG8w/zh-cn_image_0000002810524786.png)
  

- 
填写服务呈现信息，点击保存按钮。
  
此页面必填字段均由开发者根据业务选择配置。建议在服务预览处上传用户界面示意图。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/rGZB1po8TyO-N9VgC2OUyw/zh-cn_image_0000002838484719.png)
  

- 
进入配置，选择新增用户意图。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/sFrhgskMS_W5OopWtaqyzA/zh-cn_image_0000002810364792.png)
  

- 
配置意图。
  

- 设置意图标识、意图名称和意图分类，勾选一键服务。意图分类选择“查日历”。

- 勾选一键服务之后，选择服务类型（请与Calendar Kit提供的日程服务类型[ServiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-calendarmanager#servicetype)一致），点击添加关联按钮，输入app包名及app名称（请确保app包名及app名称准确匹配，否则一键服务无法生效）。

  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/KvQN32cfTCWeYUR5qluqlA/zh-cn_image_0000002838524689.png)
  

- 
配置意图的实现类型，选择APK/RPK/FA/H5 link，选择新增实现，点击配置按钮。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/6shJyev_Q2y93Sy-STaRnQ/zh-cn_image_0000002810524788.png)
  

- 
进入新增实现页面，填写基本信息和配置方式后，选择保存。
  

- 
填写基本信息。实现名称由开发者根据业务自定义，推荐使用“应用名+一键服务类型”命名。
  

- 
选择配置方式，勾选HAP LINK。
  
填写准确的App名称（若下拉菜单中无匹配项，可直接输入）和App包名。
  
填写跳转链接，即用户在系统日历中点击一键服务按钮拉起的落地页；请勿打开跳转参数开关。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/WJ531iPYSMmmk-gLL3Hf8Q/note_3.0-zh-cn.png) 
 
跳转链接为链接模板，实际[EventService](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-calendarmanager#eventservice)填入的uri需遵循此模板。例如，若填写跳转链接为“demo://mobile/player?params=”，则对应可匹配的uri为“demo://mobile/player?params=AAAABBBBCCCCDDDD”，其中“=”及“=”之前的部分为强校验，“=”之后的部分可由业务方根据需要自定义。
  

  
其他必填字段，由开发者根据业务自行配置。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/nEVO_NMOTD6c_TPJg-dGgQ/zh-cn_image_0000002838484721.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/8UZZ1OTcSziBpNRa7i9DLw/zh-cn_image_0000002810364794.png)
  

  

- 
完成以上所有配置后，切换到发布模块，点击上架按钮，等待后台审核后，完成意图发布。
  

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/0JWB_qQISU24JvCfeQg9ug/note_3.0-zh-cn.png) 
 
若已完成上架的服务，支持根据上文步骤再次调整修改，修改完成后，点击升级。
  

 
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/_VMLMVmETe-jLc_lFTAq5A/zh-cn_image_0000002838524691.png)
 
  
[]()[]()
#### 客户端添加一键服务日程

一键服务注册成功后，即完成系统日历跳转链接配置（支持在系统日历界面显示对应功能按钮）；若想实现一键服务体验，还需在客户端进行相关配置。
 
配置步骤如下：
 

- 
在module.json5文件中，配置相关字段。
  
需配置"exported"字段为true。
  
并配置["skills"](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#skills标签)中的"actions"字段，"actions"标识能够接收的Action值集合，取值通常为系统预定义的action值，也允许自定义。actions不能为空，actions为空会造成目标方匹配失败，常见的action取值可见[action常数说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-ability-wantconstant#action)。
  
最后配置"uris"字段，"uris"需与注册时的链接模板相匹配。
  
比如，服务器端注册时填写的uri模板链接若为"demo://mobile/player?params="，则“=”前的内容为强校验，“=”后的内容为业务需要使用的参数列表，可在使用日历服务写入日程时根据各业务实际情况进行指定。参数列表中不得直接包含字符“=”或“&”，请注意使用decodeURI()/encodeURI()进行转换。
  
```json5
{
  "module": {
    "name": "xxx",
    "type": "xxx",
    // ...
    "abilities": [
      {
        "name": "xxxxxxx",
        // ...
        "exported": true,
        "skills": [
          {
            // ...
           "actions": [
             "ohos.want.action.viewData"
            ],
            "uris": [
              {
                "scheme":"demo",
                "host":"mobile",
                "pathStartWith": "player"
              }
            ],
          }
        ]
      }
    ],
  }
}
```
  

- 
在被拉起的落地页EntryAbility中的onCreate、onNewWant接口中的[want对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-want)内存在对应的拉起信息，开发者可通过对应参数实现对应跳转逻辑，本文不再赘述。
  

- 
调用[addEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-calendarmanager#addevent)接口添加日程数据，后续即可见日历内出现含一键服务按钮的日程，点击即可跳转至对应落地页。
  

 
  
[]()[]()
#### 约束限制


- 
普通日程（EventType.NORMAL）可以提供一键服务按钮的露出；重要日程（EventType.IMPORTANT）因数据结构和产品规格限制，即使配置正确也无法提供一键服务。
  

- 
该服务仅在用户设备联网下载对应协议后，开发者写入的日程才会显示对应按钮。
  

- 
一键服务按钮的展示规则为：日程详情内始终展示，月视图、桌面卡片在日程开始前15分钟展示。
  

- 
在服务器端注册的服务协议完成上架，审核通过后，设备恢复出厂设置，或待当天零点后，功能可正式生效。
  

- 
请确保服务器端填写的链接模版（[服务器注册（配置一键服务跳转链接）](#服务器注册配置一键服务跳转链接)）、设备端三方应用侧写入的Event.Service.uri、module.json5配置的"uris"字段信息（[客户端添加一键服务日程](#客户端添加一键服务日程)）相互匹配。
