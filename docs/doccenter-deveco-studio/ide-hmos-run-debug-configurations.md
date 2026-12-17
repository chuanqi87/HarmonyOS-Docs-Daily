[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-run-debug-configurations)

[]()[]()  
# 自定义运行/调试配置
 

[]()[]()
#### 配置应用可调试

应用是否支持调试，根据app.json5的debug字段和build-profile.json5的debuggable字段综合判断，app.json5的优先级高于build-profile.json5。
 

- 在app.json5中配置debug字段：

- true：应用支持调试。

- false：应用不支持调试。

 

- 如果没有配置debug字段，则根据build-profile.json5的debuggable字段判断应用是否支持调试。

- true：应用支持调试。当[构建模式](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-compilation-options-customizing-guide#section192461528194916)不是release时，debuggable的缺省值是true，即支持调试。

- false：应用不支持调试。当构建模式为release时，debuggable的缺省值是false，即不支持调试。

 

 
 
[]()[]()
#### 设置调试代码类型

点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/E8QiqPC5RhevlBq0a_0ngw/zh-cn_image_0000002820681195.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/nve7S_0RTXmqLr1IITIr5g/zh-cn_image_0000002820721199.png)按钮打开配置界面。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/hFLT2QaCT968JLOxtjkC0Q/zh-cn_image_0000002820721195.png)
 
在配置界面中点击调试器选项并设置调试类型。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/5xEUAVG7TsKCI2zYUCHXGA/zh-cn_image_0000002820721191.png)
 
工程调试类型默认为Detect Automatically，关于各调试类型的说明如下表所示：    

表1 调试类型配置项
 | 
调试类型
   | 
调试代码
  
  
 | 
Detect Automatically
   | 
新建工程默认调试器选项。根据工程模块及其依赖的模块涉及的编程语言，自动启动对应的调试器。
  
 
 | 
ArkTS/JS
   | 

- 调试ArkTS代码

- 调试JS代码

  
 
 | 
Native
   | 
仅调试C/C++代码
  
 
 | 
Dual(ArkTS/JS + Native)
   | 
调试C/C++工程的ArkTS/JS和C/C++代码
  
  
 
 
 
 
[]()[]()
#### 设置HAP安装方式

在调试阶段，HAP在设备上的安装方式有2种，可以根据实际需要进行设置。
 

- 安装方式一：先卸载应用/元服务后，再重新安装。该方式会清除设备上应用/元服务所有的缓存数据。
DevEco Studio支持当代码无变化时，不进行推包安装。即根据模块有无变化来判断是否重新推送安装模块包，在运行调试时仅将有变化的模块及依赖它的模块重新推送安装至设备上。如entry依赖了HSP模块，当HSP模块有变化，运行调试时将同时推送安装HSP模块和entry模块。
 

- 安装方式二：采用覆盖安装方式，不卸载应用/元服务，该方式会保留应用/元服务的缓存数据。

 
设置方法如下：
 
点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/PxujyRs7SDeCODl7tzkcnA/zh-cn_image_0000002820681193.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/LPuFu945ReyvxOTGyOCe-Q/zh-cn_image_0000002792001234.png)按钮打开配置界面。在配置界面通用中设置指定模块的HAP安装方式，勾选保留应用数据，则表示采用覆盖安装方式，保留应用/元服务缓存数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/VQ-KLsErSKiG-xaxEx07cw/zh-cn_image_0000002791841256.png)
 
 
[]()[]()
#### [h2]配置自定义调试参数

如果未进行自定义，将按默认配置安装和运行应用。如果开发者需要对应用安装、运行等流程增加参数配置，可在安装参数和启动参数下进行配置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/IDehv3EZS7S2yTD1nVwB2w/zh-cn_image_0000002792001230.png)
 

- 安装参数

- 启用源码行跳转：勾选启用源码行跳转表示在构建产物中系统组件增加debugline属性，用于开启[ArkUI 界面检查器源码跳转功能](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-arkui-inspector#section44774145517)。

- 安装标志：输入bm install命令相关的选项，请参见[bm install 参数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bm-tool#安装命令install)。如设置"-w 360"，表示将超时等待时间设置为360秒。

 

- 启动参数

- 启动：指定在安装应用后启动的Ability。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/G_4yC0FqSZCqiXnxfMs7mA/zh-cn_image_0000002791841260.png)
 

- 空：只安装不启动任何Ability。

- 默认 Ability：默认的EntryAbility，即module.json5文件中配置了“skills”属性的第一个ability；若无配置“skills”属性的ability，则取“mainElement”指定的ability（该ability需存在于“abilities”数组内）；若“mainElement”未指定，则取“abilities”数组内的第一个ability。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/qjA_roV1RDG_OT3F3_aTSg/zh-cn_image_0000002792001236.png)
 

- 指定 Ability：工程中的UIAbility或ExtensionAbility。
可以在工程中添加UIAbility或ExtensionAbility，详细请参阅[UIAbility开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability)或[ExtensionAbility开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/extensionability-overview)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/fSdDPmySScSXiXjP0tFpMg/zh-cn_image_0000002820681189.png)
 

 

- 启动标志：输入aa start命令相关的选项，请参见[aa start 参数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/aa-tool)。

 

 
 
[]()[]()
#### [h2]配置环境变量

如果开发者需要配置和管理应用开发环境，以及控制应用程序的行为，可配置环境变量。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/nZQbhyF0R2-SukabbVekew/zh-cn_image_0000002820721201.png)
 
点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/msireUfeRXeKSyC0aQqGbg/zh-cn_image_0000002820681197.png)按钮，新增一行配置项。当前支持以下配置项：
 

- ASAN_OPTIONS：在运行时配置ASan的行为，包括设置检测级别、输出格式、内存错误报告的详细程度等，具体可配置的value请参见[配置参数](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-asan-detection#section1496994494018)。若开发者未配置log_exe_name、abort_on_error，DevEco Studio将自动填充。ASAN_OPTIONS是应用级别的，只在entry和feature模块中配置生效，HAR/HSP模块配置不生效。

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/1P0lukRpQhSakOMaV8HrCg/note_3.0-zh-cn.png) 

当配置环境变量后，保留应用数据覆盖安装不生效。
 

 
环境变量配置完成后，需确保环境变量已勾选。
 
[]()[]()
#### 多模块调试

 
[]()[]()
#### [h2]安装多个模块

如果一个工程中同一个设备存在多个模块（如存在entry和feature模块），且存在模块间的调用时，在调试阶段需要同时安装多个模块的Hap包到设备中。此时，需要在多包推送中选择多个模块，启动调试时，DevEco Studio会将所有的模块都安装到设备上。
 
设置方法如下：
 
点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/XioSv9owSl21pWkFZzcDRA/zh-cn_image_0000002820681199.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/8CzM5jGaRfuUiMLxRQYZRg/zh-cn_image_0000002820721205.png)按钮打开配置界面。在配置界面通用中，勾选多包推送，选择多个模块。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/ML8E9OZjQeW3p0cwYi-gTg/zh-cn_image_0000002791841250.png)
 
 
[]()[]()
#### [h2]自动安装依赖

如果一个工程中entry/feature/HSP模块直接依赖其他HAR/HSP模块（如entry模块依赖HSP模块）及间接依赖其他模块（如entry模块依赖HAR模块，HAR又依赖HSP模块），在调试阶段需要同时安装模块包及其所有依赖模块的包到设备中，此时，可以设置自动依赖，启动调试时会自动将所有依赖的模块都安装到设备上。
 
设置方法如下：
 
点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/CF82e3DxRPGUPVUnqXSbiQ/zh-cn_image_0000002820721207.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/JrSip5STS-ukuOyELDNYFg/zh-cn_image_0000002791841258.png)按钮打开配置界面。在配置界面通用中，勾选自动依赖。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/tBcej0l4Sy-aIuN10W71tw/zh-cn_image_0000002791841262.png)
 
在前置任务中，可以点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/GiSqJnlCQTq93gJhd1tvdQ/zh-cn_image_0000002792001232.png)添加应用启动前的任务，也可以点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/O0l8xLT_TsmoLcNiSNDQ6Q/zh-cn_image_0000002792001238.png)移除任务。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/pwmb2pjjQi-mpcuhLCAXVw/zh-cn_image_0000002791841264.png)
 
在勾选自动依赖后，可以同时勾选多包推送，从而达到推送所有包的效果。
