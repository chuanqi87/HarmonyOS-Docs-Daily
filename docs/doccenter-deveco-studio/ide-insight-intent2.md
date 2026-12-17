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
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/LRkCk3mrR8eRjJueVCaScA/zh-cn_image_0000002821823203.png)
 

- 在class头部或内部位置，右键选择 CodeGenie > Insight Intent > Link Insight Intent。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/gZtuKT7kRJSUlP6CKckH5g/zh-cn_image_0000002792863288.png)
 

- 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/WiHnXasRRKehAdUqNpE49A/zh-cn_image_0000002821823195.png)
 

- 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入生成的代码。开发者可基于结果微调，实现意图调用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/pFDJbOrSSPWfRobw9pfzng/zh-cn_image_0000002821823201.png)
 

 
 
[]()[]()
#### [h2]@InsightIntentPage装饰器

基于组件导航（Navigation）的子页面使用，@Component和struct需成对出现。
 

- 在@Component头部\struct结构体内部\选中整个结构体区域，点击右键 > CodeGenie > Insight Intent > Page Insight Intent。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/lfc1CBknQySRgo4moVr2Dg/zh-cn_image_0000002821743211.png)
 

- 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/24N5e1PMRiu5PiHLZdlKhg/zh-cn_image_0000002793023260.png)
 

- 生成结果后，点击对话框中生成代码块右上方的插入按钮，在@Entry上方插入生成的代码。开发者可基于结果微调，实现意图调用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/YyS50jWLR_u7HZ6zZpBKnw/zh-cn_image_0000002792863302.png)
 

 
 
[]()[]()
#### [h2]@InsightIntentFunction装饰器


- 在类中静态方法区域，右键选择  CodeGenie > Insight Intent > Function Insight Intent。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/1kCPCM_hSYSi3ejMdynDRA/zh-cn_image_0000002792863300.png)
 

- 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/pP4dg1-pRpWm5t5hFoTF0w/zh-cn_image_0000002793023246.png)
 

- 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入@InsightIntentFunction，在class内部插入@InsightIntentFunctionMethod生成内容。开发者可基于结果微调，实现意图调用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/60_Kq-LiTtyJL7NRfCXrLw/zh-cn_image_0000002821743195.png)
 

 
 
[]()[]()
#### [h2]@InsightIntentForm装饰器


- 基于FormExtensionAbility使用，在继承FormExtensionAbility的class头部或内部，右键选择CodeGenie >  Insight Intent  > Form Insight Intent。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/66pFNzOaThK6w5HTj99BGw/zh-cn_image_0000002792863290.png)
 

- 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/9Ad54Y-cRw6ACrnQh-tppQ/zh-cn_image_0000002821743205.png)
 

- 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入生成的代码，开发者可基于结果微调，实现意图调用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/3IAzVbJ1QOSgyrU9j_RG5w/zh-cn_image_0000002821743213.png)
 

 
 
[]()[]()
#### [h2]@InsightIntentEntry装饰器


- 基于InsightIntentEntryExecutor使用，在直接继承InsightIntentEntryExecutor的class头部或内部，右键选择CodeGenie > Insight Intent  > Entry Insight Intent。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/f1FftM66SpqhtcY6sl92MA/zh-cn_image_0000002821743197.png)
 

- 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/UpM0jyBOTGmrCJAMPc-8WA/zh-cn_image_0000002793023254.png)
 

- 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入生成的代码，开发者可基于结果微调，实现意图调用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/JToZuYvPSCyZEM3sJNcJXg/zh-cn_image_0000002792863306.png)
 

 
 
[]()[]()
#### 生成意图插件和创建小艺智能体

 

- 点击DevEco Studio右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/U5LawUFAS3K4y0RdcONzKw/zh-cn_image_0000002793023258.png)图标登录个人账号，再切换至个人所在的团队账号。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/gst7z298Rz-2K6YvRltnCQ/note_3.0-zh-cn.png) 


- 个人账号需要完成实名认证。

- 如下企业开发者账号为某团队账号名称，仅供参考。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/4L3AgpFxSaiEAEMCCn91OA/zh-cn_image_0000002821743215.png)
 

- 在意图注解代码块内部任意位置，右键选择CodeGenie > Add Intent Plugin，生成的意图注解插件将注册到小艺智能平台中。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/7w8uO2r-S0mRHc8tEqFfkA/zh-cn_image_0000002821823209.png)
 

- 在DevEco Studio菜单栏点击View > Tool Windows >  Application Agent ，打开内嵌的小艺智能平台新建智能体和添加插件。
