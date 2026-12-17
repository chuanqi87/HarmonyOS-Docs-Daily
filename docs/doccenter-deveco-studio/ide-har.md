[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-har)

[]()[]()  
# 开发静态共享包
 

[HAR（Harmony Archive）](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/har-package)是静态共享包，可以包含代码、C++库、资源和配置文件。通过HAR可以实现多个模块或工程共享ArkUI组件、资源等相关代码。HAR不同于HAP，不能独立安装运行在设备上，只能作为应用模块的依赖项被引用。本文将介绍如何创建HAR模块、如何编译共享包。
 
HAR模块的工程结构如下图所示：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/tSAQKwiLQ0Wvk6O53vKqrg/zh-cn_image_0000002821743337.png)
 
相关字段的描述如下，其余字段与Entry或Feature模块相关字段相同，可参考[工程介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-project-overview)。
 

- libs：用于存放.so文件。

- src > main > cpp > types：用于存放C++ API描述文件，子目录按照so维度进行划分。

- src > main > cpp > types > liblibrary > Index.d.ts：描述C++接口的方法名、入参、返回参数等信息。

- src > main > cpp > types > liblibrary > oh-package.json5：描述so三方包声明文件入口和so包名信息。

- src > main > cpp > CMakeLists.txt：CMake配置文件，提供CMake构建脚本。

- src > main > cpp > napi_init.cpp：共享包C++代码源文件。

- Index.ets：共享包导出声明的入口。

 
从DevEco Studio 6.0.1 Beta1开始，创建HAR模块时支持选择C++版本。
 
[]()[]()
#### 创建HAR模块


- 鼠标移到工程目录顶部，单击右键，选择New > Module，在工程中添加模块。

- 在Choose Your Ability Template界面中，选择Static Library，并单击Next。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/-idk9BM_S2yHkKm7v9LpZA/zh-cn_image_0000002821823341.png)
 



- 在Configure New Module界面中，设置新添加的模块信息，设置完成后，单击Finish完成创建。



- Module name：新增模块的名称。

- Device type：支持的设备类型。

- Enable native：创建用于调用C++代码的模块。

- C++ Standard：C++标准库，取值包括：Toolchain Default、C++11、C++14，仅打开Enable native时需要配置。从DevEco Studio 6.0.1 Beta1开始支持。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/AfCbAdTXSGeV7Nv_6Q-W9Q/zh-cn_image_0000002792863422.png)
 
创建完成后，会在工程目录中生成HAR模块及相关文件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/OhbuqFq7SdqYFnCTjK7HfQ/zh-cn_image_0000002821743329.png)
 



 
 
[]()[]()
#### 编译HAR模块

开发完HAR模块后，选中模块名，然后通过DevEco Studio菜单栏的Build > Make Module ${libraryName}进行编译构建，生成HAR。HAR可供工程其他模块引用，或将HAR上传至ohpm仓库，供其他开发者下载使用。更多使用说明请参考[构建HAR](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-har)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/qVgRrg4vSRqV2c3_vvJJqw/zh-cn_image_0000002793023388.png)
 
编译构建的HAR可在模块下的build目录下获取，包格式为*.har。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/NOPtEcSFTqm4X_sm5B5t6w/zh-cn_image_0000002793023390.png)
 
在编译构建HAR时，请注意以下事项：
 

- 编译构建HAR的过程中，不会将模块中的C++代码直接打包进.har文件中，而是将C++代码编译成动态依赖库.so文件放置在.har文件中的libs目录下。

- 在编译构建HAR的过程中，会生成资源文件ResourceTable.txt，以便编辑器可以对HAR中的资源文件进行联想。因此，如果不使用DevEco Studio对HAR进行构建，则DevEco Studio的编辑器会无法联想HAR中的资源。
