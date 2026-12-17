[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-bitfun)

[]()[]()  
# ASCF DevEco Studio Plugin （鸿蒙电脑版 ）
 

ASCF DevEco Studio Plugin 推出了适配鸿蒙电脑版的版本，旨在为元服务（HarmonyOS元服务）开发者提供高效、便捷的一站式开发体验。该助手集成了项目创建、代码转换、热更新，调试等核心功能。
  
[]()[]()
#### 环境要求

为保证功能正常运行，PC系统及ASCF版本要求如下：
 

- 鸿蒙PC系统版本：HarmonyOS 6及以上。

- ASCF Toolkit：1.0.16及以上。

- ASCF助手：1.0.9及以上。

 
  
[]()[]()
#### 安装使用


- 
[]()[]()申请[鸿蒙电脑版DevEco Studio](https://developer.huawei.com/consumer/cn/activity/developerbeta/deveco-studio-preview)体验名额。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/k0rgBEdTSkGUI7D6B5R0JQ/note_3.0-zh-cn.png) 
 
当前鸿蒙电脑版DevEco Studio处于测试阶段，申请通过后即可下载体验。
  

  

- 
[]()[]()下载[ASCF助手](https://h5hosting-drcn.dbankcdn.cn/cch5/wallet/ascf-cn/ascf-plugin-bitfun/ascf-plugin-bitfun.bfx)。
  

- 
[]()[]()点击左侧面板中的插件面板，点击“+”号选择插件，选择下载的ASCF助手进行添加。
  

- 
[]()[]()在侧边栏出现元服务图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/WrVIIqyWSuesKmNevIlddg/zh-cn_image_0000002835422855.png)即安装成功。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/9ynyK4VMRYO8NvfjPcEAzg/zh-cn_image_0000002835582837.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/FMmnpRvRRMu9NAhIpg3fzQ/zh-cn_image_0000002807143192.png)
  

 
  
[]()[]()
#### 新建/导入项目

  
[]()[]()
#### [h2]新建项目


- 
[]()[]()点击新建项目按钮，打开新建项目页。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/5BOe_rNJQO-53mDvTeoL6A/zh-cn_image_0000002807303126.png)
  

- 
[]()[]()按提示配置项目信息并创建项目。
  
参考[ASCF助手配置项目信息](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#新建项目)。
  

- 
[]()[]()签名。
  
构建元服务需要先配置好签名，可以使用自动签名或手动方式完成签名，详情请参见[签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing)。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/4s5CFjsMS6qfaQdssloBuQ/zh-cn_image_0000002835422857.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/HtZj9K96SJiYoabuBO28Pw/zh-cn_image_0000002835582839.png)
  

 
  
[]()[]()
#### [h2]导入ASCF项目

参考[导入ASCF项目](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#导入ascf项目)。
 
  
[]()[]()
#### 转换小程序项目为ASCF项目


- 
[]()[]()打开新建的ASCF项目，删除其中的ascf/ascf_src目录。
  

- 
[]()[]()点击转换按钮，选择小程序项目。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/fX5-hDIjQ_KkQZ1oNDLzSA/zh-cn_image_0000002807143194.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/rQwCC4TAQUqxLYQSZmIrxw/zh-cn_image_0000002807303128.png)
  

 
  
[]()[]()
#### 开发指导

在开发过程中，ASCF开发助手支持以下特性，能够帮助开发者更便捷、高效地开发元服务。
 

- 
[]()[]()ASCF开发助手支持一键创建页面、组件。
  
通过在目录文件下右键，选择一键创建页面，即可快速生成页面所需的文件。
  

- 
[]()[]()一键生成元服务图标。
  
详细请参考[元服务图标生成工具](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#元服务图标生成工具)。
  

 
  
[]()[]()
#### 编译元服务

  
[]()[]()
#### [h2]预览器

鸿蒙电脑版DevEco Studio支持在PC上运行元服务，无需额外的设备链接。需要先在系统设置中打开无线调试，然后重启ide。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/U8avqDEYRVS3Stv-cvAIPQ/zh-cn_image_0000002835422859.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/IjmucztZRvybVi4HccnvZw/zh-cn_image_0000002835582841.png)
 
可以点击鸿蒙电脑版DevEco Studio下方运行按钮，编译元服务。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/fMS_Np6dS822vhZw4zN8wA/zh-cn_image_0000002807143196.png)
 
  
[]()[]()
#### 功能按钮介绍

同[功能按钮介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#功能按钮介绍)。
 
  
[]()[]()
#### 元服务图标生成工具

同[元服务图标生成工具](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#元服务图标生成工具)。
 
  
[]()[]()
#### 开发者主页

同[开发者主页](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#开发者主页)。
 
  
[]()[]()
#### 鸿蒙电脑版DevEco Studio顶部搜索框命令

按下快捷鍵Ctrl + Shift + A如图所示，可以执行ASCF相关的命令。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/qD6kmu5wSeeVCZ2fsRM86A/zh-cn_image_0000002807303130.png)
 
  
[]()[]()
#### [h2]插件内置命令

同[ASCF插件内置命令](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#插件内置命令)。
 
  
[]()[]()
#### 插件配置

可通过点击左上角图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/PlUKtlJ9QEenEOsKm_tqLQ/zh-cn_image_0000002835422861.png)选择“设置” -> 在搜索设置中输入ascf，可设置ASCF助手插件的行为。插件配置同[ASCF插件配置](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#插件配置)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/okME70ngSMaHAoGsRrrJpg/zh-cn_image_0000002835582843.jpeg)
 
  
[]()[]()
#### 功能限制说明

在鸿蒙电脑版 DevEco Studio上，存在以下限制：
 

- 
[]()[]()暂不支持视图层调试（webview调试）。
  

- 
[]()[]()暂不支持swc编译。
  

- 
[]()[]()暂不支持全局安装ASCF命令行。
  

- 
[]()[]()暂不支持中英文切换。
  

- 
[]()[]()暂不支持ASCF接口、组件语法提示和代码补全。
  

- 
[]()[]()暂不支持缓存。
