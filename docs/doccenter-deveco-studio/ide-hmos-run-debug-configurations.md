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

点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/QdXImFJfQMqe_XjmwfW7ig/zh-cn_image_0000002798591116.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/s_CuJEDgQK6-cYdIz8FSuA/zh-cn_image_0000002798591118.png)按钮打开配置界面。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/hR9d7_GAQiCrlR-rPoewjA/zh-cn_image_0000002798751040.png)
 
在配置界面中点击调试器选项并设置调试类型。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/wrEoAFKhRXK7LTQ_S_lQBg/zh-cn_image_0000002827190963.png)
 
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
 
点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/5VVwPYt6TL-PvOpAyapA5w/zh-cn_image_0000002827030997.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/icHMAkhDRIyYC_8M9khEYA/zh-cn_image_0000002798591124.png)按钮打开配置界面。在配置界面通用中设置指定模块的HAP安装方式，勾选保留应用数据，则表示采用覆盖安装方式，保留应用/元服务缓存数据。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/T5B6o_5PQjCZuv_HPHHzMg/zh-cn_image_0000002798591108.png)
 
 
[]()[]()
#### [h2]配置自定义调试参数

如果未进行自定义，将按默认配置安装和运行应用。如果开发者需要对应用安装、运行等流程增加参数配置，可在安装参数和启动参数下进行配置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/4AsslJb9TPKAUFuR5TkRyg/zh-cn_image_0000002798751038.png)
 

- 安装参数

- 启用源码行跳转：勾选启用源码行跳转表示在构建产物中系统组件增加debugline属性，用于开启[ArkUI 界面检查器源码跳转功能](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-arkui-inspector#section44774145517)。

- 安装标志：输入bm install命令相关的选项，请参见[bm install 参数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bm-tool#安装命令install)。如设置"-w 360"，表示将超时等待时间设置为360秒。

 

- 启动参数

- 启动：指定在安装应用后启动的Ability。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/XAukIVi8QqGNj8UMOsQxmw/zh-cn_image_0000002798591110.png)
 

- 空：只安装不启动任何Ability。

- 默认 Ability：默认的EntryAbility，即module.json5文件中配置了“skills”属性的第一个ability；若无配置“skills”属性的ability，则取“mainElement”指定的ability（该ability需存在于“abilities”数组内）；若“mainElement”未指定，则取“abilities”数组内的第一个ability。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/nDhsLqk6R1uLUCOVvju0aQ/zh-cn_image_0000002827031003.png)
 

- 指定 Ability：工程中的UIAbility或ExtensionAbility。
可以在工程中添加UIAbility或ExtensionAbility，详细请参阅[UIAbility开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability)或[ExtensionAbility开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/extensionability-overview)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/iNBvyepqT3aHmZelYWJSbw/zh-cn_image_0000002798751028.png)
 

 

- 启动标志：输入aa start命令相关的选项，请参见[aa start 参数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/aa-tool)。

 

 
 
[]()[]()
#### [h2]配置环境变量

如果开发者需要配置和管理应用开发环境，以及控制应用程序的行为，可配置环境变量。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/uFlnIud8RRm3OijTA9hIug/zh-cn_image_0000002827031007.png)
 
点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/BnGggU-3Sny4GQmlMoJSEQ/zh-cn_image_0000002827031009.png)按钮，新增一行配置项。当前支持以下配置项：
 

- ASAN_OPTIONS：在运行时配置ASan的行为，包括设置检测级别、输出格式、内存错误报告的详细程度等，具体可配置的value请参见[配置参数](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-asan-detection#section1496994494018)。若开发者未配置log_exe_name、abort_on_error，DevEco Studio将自动填充。ASAN_OPTIONS是应用级别的，只在entry和feature模块中配置生效，HAR/HSP模块配置不生效。

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/VJm0aUmMTDafbyCgo43FAw/note_3.0-zh-cn.png) 

当配置环境变量后，保留应用数据覆盖安装不生效。
 

 
环境变量配置完成后，需确保环境变量已勾选。
 
[]()[]()
#### 多模块调试

 
[]()[]()
#### [h2]安装多个模块

如果一个工程中同一个设备存在多个模块（如存在entry和feature模块），且存在模块间的调用时，在调试阶段需要同时安装多个模块的Hap包到设备中。此时，需要在多包推送中选择多个模块，启动调试时，DevEco Studio会将所有的模块都安装到设备上。
 
设置方法如下：
 
点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/LoBF9Q-sSqKZ-gNVlIzKaA/zh-cn_image_0000002798591120.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/mPFADEE-SOuMNS1has5LRw/zh-cn_image_0000002798751030.png)按钮打开配置界面。在配置界面通用中，勾选多包推送，选择多个模块。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/s2X8zVKsSay5you0W8nWNg/zh-cn_image_0000002827190953.png)
 
 
[]()[]()
#### [h2]自动安装依赖

如果一个工程中entry/feature/HSP模块直接依赖其他HAR/HSP模块（如entry模块依赖HSP模块）及间接依赖其他模块（如entry模块依赖HAR模块，HAR又依赖HSP模块），在调试阶段需要同时安装模块包及其所有依赖模块的包到设备中，此时，可以设置自动依赖，启动调试时会自动将所有依赖的模块都安装到设备上。
 
设置方法如下：
 
点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/DcHfjeShRdC9y_OWbd3_qQ/zh-cn_image_0000002827190965.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/Gp2gJtmtTo-rQpSY5zw7hA/zh-cn_image_0000002827030999.png)按钮打开配置界面。在配置界面通用中，勾选自动依赖。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/umaslWwGRoy2ncw-tgfJMA/zh-cn_image_0000002798751026.png)
 
在前置任务中，可以点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/MGmpkcE6RMmqkQmFTZVFyw/zh-cn_image_0000002827190959.png)添加应用启动前的任务，也可以点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/682y_IcUSvCSIvlD-04kug/zh-cn_image_0000002827031011.png)移除任务。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/1Cbj5XYlSEyNy7ruH3048Q/zh-cn_image_0000002798751034.png)
 
在勾选自动依赖后，可以同时勾选多包推送，从而达到推送所有包的效果。
