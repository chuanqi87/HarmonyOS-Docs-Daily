[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-service-create-project)

[]()[]()  
# 创建元服务工程
 


- 
[]()[]()若首次打开DevEco Studio，请选择Create Project开始创建一个新工程。如果已经打开了一个工程，请在菜单栏选择File > New > Create Project来创建一个新工程。选择Atomic Service元服务开发，选择模板，单击Next进行下一步配置。
 
当前元服务支持的模板类型：
 

- Empty Ability：用于Phone、Tablet、Car设备的模板，展示基础的Hello World功能。

- [CloudDev]Empty Ability：端云一体化开发通用模板。更多信息请参见[端云一体化开发](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-create-faproject)。

- Embeddable Ability：用于开发支持被其他应用嵌入式运行的元服务的工程模板。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/ZWtmUye0TfOHSU77NOdJdQ/zh-cn_image_0000002714364584.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/Vt9VoE4rToWzhokTlYpkmw/note_3.0-zh-cn.png) 

元服务不支持native开发方式，无法选择native工程模板开发元服务。
 

 

- 点击Sign In登录华为开发者账号进行开发，或选择访客模式体验。访客模式无需登录华为账号。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/cwuscW01QiyMayosgSKPUg/note_3.0-zh-cn.png) 

访客模式仅用于体验元服务开发功能。如需将访客模式下开发的元服务工程或历史元服务工程在真机上运行并安装，需在AppScope > app.json5文件中补充当前开发者账号下已在AppGallery注册且真实存在的包名。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/ZRlgVRj-RwSfiHKhDL5q1Q/zh-cn_image_0000002744123459.png)
 

- 在弹出的网页界面中点击允许，完成访问账号授权。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/B7iTnZzVSviWgbTDFwmJ1Q/zh-cn_image_0000002714524556.png)
 

- 选择已登录账号下的APP ID。如您未在AppGallery中注册元服务应用，点击Register APP ID注册新的APP ID。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/3dvwd8PxRLaJgd1HnEXftA/note_3.0-zh-cn.png) 

仅元服务应用的APP ID将在当前界面展示。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/6dZw5jjOTyaWzj7eE-sl-g/zh-cn_image_0000002743963493.png)
 

- 点击Register APP ID，在弹窗中填写元服务的基本信息后点击OK。

- Project：项目名称。可以输入一个新项目名称，或在下拉框中选择已有项目。

- App type：应用类型为AtomicService元服务。此处不支持修改。

- App name：元服务在华为应用市场详情页展示的名称。关于元服务名称要求请参考[为元服务创建APP ID](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-atomic-service-0000002247795706)。

- App category：应用分类。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/JzaKsBrsQh29oYhymSd_gw/zh-cn_image_0000002714364588.png)
 

- 完成注册后，回到DevEco Studio界面，将自动选择新生成的APP ID，点击Next。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/Zgs7BEGwQ6GZrEsR4gByGA/zh-cn_image_0000002743963489.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/mU0tx5rsR8aO9JPDcZ3RIw/caution_3.0-zh-cn.png) 

元服务的Bundle name采用固定前缀和appid组合方式（com.atomicservice.[appid]）命名，Bundle name为自动生成，开发者无法手动修改。不符合命名规范的包名无法在APP ID下拉列表中展示。
 

 

- 
[]()[]()进入配置工程界面，填写Project name，其他参数保持默认设置即可。从DevEco Studio 6.0.0 Beta5版本开始支持Car设备。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/QuiVyfISRcqUE4zq75VJyA/zh-cn_image_0000002744123465.png)
 

- 
[]()[]()单击Finish，工具会自动生成示例代码和相关资源，等待工程创建完成。
 
元服务工程目录结构如下。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/oSVDR80cTjaavLYQjElm8g/zh-cn_image_0000002744123461.png)
 

 

- AppScope > app.json5：元服务的全局配置信息。

- entry：HarmonyOS工程模块，编译构建生成一个HAP。

- src > main > ets：用于存放ArkTS源码。

- src > main > ets > entryability：元服务的入口。

- src > main > ets > pages：元服务包含的页面。

- src > main > resources：用于存放元服务所用到的资源文件，如图形、多媒体、字符串、布局文件等。关于资源文件，详见[资源分类与访问](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/resource-categories-and-access)。

- src > main > module.json5：模块配置文件。主要包含HAP的配置信息、元服务在具体设备上的配置信息以及元服务的全局配置信息。具体的配置文件说明，详见[module.json5](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)。

- build-profile.json5：当前的模块信息 、编译信息配置项，包括buildOption、targets配置等。

- hvigorfile.ts：模块级编译构建任务脚本，开发者可以自定义相关任务和代码实现。

 

- oh_modules：用于存放三方库依赖包信息。

- build-profile.json5：元服务级配置信息，包括签名signingConfigs、产品配置products等。

- hvigorfile.ts：元服务级编译构建任务脚本。
