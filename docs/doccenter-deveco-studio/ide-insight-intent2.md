[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-intent2)

[]()[]()  
# 意图装饰器生成和小艺智能体创建
 

通过装饰类或方法可以将应用的功能定义为"意图"，然后将应用功能以"意图"形式集成至系统入口。用户通过系统入口（如语音助手、智能推荐卡片）触发意图执行，即可便捷使用应用提供的功能。
 
从DevEco Studio 6.0.0 Beta2开始，CodeGenie新增通过装饰器开发意图的功能，支持生成五类意图装饰器。同时，DevEco Studio新增Application Agent入口，通过该入口可完成意图插件注册、智能体创建等，提升开发效率。
 
[]()[]()
#### 使用约束


- 使用API 20及以上版本。

- 仅支持使用团队账号登录时，添加意图插件。

- 应用在AGC已注册，具体可参考[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506#section1772711713288)。

- 生成意图装饰器时使用HarmonyOS Ask智能体。

 
 
[]()[]()
#### 意图装饰器分类

CodeGenie提供了几类意图装饰器，开发者可根据业务场景进行选择，具体请参考[意图装饰器定义](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-insightintentdecorator)：
 

- @InsightIntentLink装饰器：在class头部或内部位置唤起意图装饰器，在class上方插入生成的代码。

- @InsightIntentPage装饰器：在@Component头部/struct结构体内部/选中整个结构体区域唤起意图装饰器，在@Entry上方插入生成的代码。

- @InsightIntentFunction装饰器：在类中静态方法区域唤起意图装饰器，在class上方插入@InsightIntentFunction，在class内部插入@InsightIntentFunctionMethod生成内容。

- @InsightIntentForm装饰器：在继承FormExtensionAbility的class头部或内部唤起意图装饰器，在class上方插入生成的代码。

- @InsightIntentEntry装饰器：在直接继承InsightIntentEntryExecutor的class头部或内部唤起意图装饰器，在class上方插入生成的代码。

 
 
[]()[]()
#### [h2]@InsightIntentLink装饰器


- 打开module.json5文件，配置abilities > skills > uris字段。uri格式要求请参考[应用链接说明](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-uri-config)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/sMC8JXg6S26BeS-qTJ_UVA/zh-cn_image_0000002838710851.png)
 

- 在class头部或内部位置，右键选择 CodeGenie > Insight Intent > Link Insight Intent。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/iUunpBXmQv6WfxzbN_C9nA/zh-cn_image_0000002838710837.png)
 

- 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/Jkv-SfOvR0iyVEi8L6rxbQ/zh-cn_image_0000002810430908.png)
 

- 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入生成的代码。开发者可基于结果微调，实现意图调用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/k5dMK9rDTgGcrdifa-wIrw/zh-cn_image_0000002838590839.png)
 

 
 
[]()[]()
#### [h2]@InsightIntentPage装饰器

基于组件导航（Navigation）的子页面使用，@Component和struct需成对出现。
 

- 在@Component头部\struct结构体内部\选中整个结构体区域，点击右键 > CodeGenie > Insight Intent > Page Insight Intent。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/p32-kKEJQwSeCb6nhyK5jA/zh-cn_image_0000002810590906.png)
 

- 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/69DpKkD3QhWiT8B6WD7lGg/zh-cn_image_0000002810430936.png)
 

- 生成结果后，点击对话框中生成代码块右上方的插入按钮，在@Entry上方插入生成的代码。开发者可基于结果微调，实现意图调用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/gwJ43XCXTX-dz7ElS88Utg/zh-cn_image_0000002838710835.png)
 

 
 
[]()[]()
#### [h2]@InsightIntentFunction装饰器


- 在类中静态方法区域，右键选择  CodeGenie > Insight Intent > Function Insight Intent。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/ANDE6T1DQ1-fPKvIqXlXRw/zh-cn_image_0000002810590910.png)
 

- 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/TK551dTWQ9Kyw-JJ0tQGHA/zh-cn_image_0000002810430924.png)
 

- 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入@InsightIntentFunction，在class内部插入@InsightIntentFunctionMethod生成内容。开发者可基于结果微调，实现意图调用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/bZC9_SnARlq75V0WtD0dJA/zh-cn_image_0000002838590849.png)
 

 
 
[]()[]()
#### [h2]@InsightIntentForm装饰器


- 基于FormExtensionAbility使用，在继承FormExtensionAbility的class头部或内部，右键选择CodeGenie >  Insight Intent  > Form Insight Intent。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/VbBKiTdaRuyVawspgK7ezA/zh-cn_image_0000002838710869.png)
 

- 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/yRv9RvA9RcO3nz05WszKGA/zh-cn_image_0000002838710839.png)
 

- 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入生成的代码，开发者可基于结果微调，实现意图调用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/j02McGKPTi66BhVBsFyP_g/zh-cn_image_0000002810590922.png)
 

 
 
[]()[]()
#### [h2]@InsightIntentEntry装饰器


- 基于InsightIntentEntryExecutor使用，在直接继承InsightIntentEntryExecutor的class头部或内部，右键选择CodeGenie > Insight Intent  > Entry Insight Intent。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/ke8UBAJfSJCOtj275-eWuA/zh-cn_image_0000002810430934.png)
 

- 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/hqit7XzDTciQTnHsn51s_A/zh-cn_image_0000002810590914.png)
 

- 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入生成的代码，开发者可基于结果微调，实现意图调用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/SO22fbOQSU2Q74MIbQFtpQ/zh-cn_image_0000002838590845.png)
 

 
 
[]()[]()
#### 生成意图插件和创建小艺智能体

 

- 点击DevEco Studio右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/al7Y2zH9QPG7AHoRojYG6A/zh-cn_image_0000002810590908.png)图标登录个人账号，再切换至个人所在的团队账号。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/USkZX6kbS2OYKiKTwi2t9A/note_3.0-zh-cn.png) 


- 个人账号需要完成实名认证。

- 如下企业开发者账号为某团队账号名称，仅供参考。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/eWci2y7yRxSz19-72uDzHA/zh-cn_image_0000002838590829.png)
 

- 在意图注解代码块内部任意位置，右键选择CodeGenie > Add Intent Plugin，生成的意图注解插件将注册到小艺智能平台中。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/o5AvdtXnQiKmFLuDzqHUhg/zh-cn_image_0000002810430942.png)
 

- 在DevEco Studio菜单栏点击View > Tool Windows >  Application Agent ，打开内嵌的小艺智能平台新建智能体和添加插件。
