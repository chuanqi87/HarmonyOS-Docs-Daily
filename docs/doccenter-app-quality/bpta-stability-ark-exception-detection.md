[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-ark-exception-detection)

[]()[]()  
# 使用方舟异常信息增强检测
 
 
[]()[]()
#### 概述

在进行ArkTS项目开发中可能存在需要加载native模块的场景，开启方舟native模块加载异常信息增强功能后，可以丰富ArkTS项目中因加载native模块导致的报错信息，以便更准确地进行native问题定位。
 
  
[]()[]()
#### 启用方舟native模块加载异常信息增强

可以通过以下两种方式启用方舟native模块加载异常信息增强：
 

- 
方式一
 
点击Run > Edit Configurations >  Diagnostics，勾选Enhanced Error Info。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/cGy-UU71QcSGATC4NVkEfQ/zh-cn_image_0000002835662989.png)
  

- 
方式二
 
通过命令行开启。
  
```screen
aa start {abilityName} {bundleName} -E
```
  

 
  
[]()[]()
#### 启用方舟native模块加载异常信息增强后报错信息显示


- 
运行或调试当前应用。
  

- 
当程序出现因native模块加载导致的报错信息时，会显示更详细准确的错误信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/_jeMZiWmQ86a_3bREah3cQ/zh-cn_image_0000002835942991.png)
