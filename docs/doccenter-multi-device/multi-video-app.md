[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-video-app)

[]()[]()  
# 多设备长视频界面
 

[]()[]()
#### 概述

本文从当前常见的多设备应用场景中，选取长视频应用作为典型案例，详细介绍“一多”在实际开发中的应用。
 
长视频应用的核心是沉浸式播放与用户交互，主要功能涵盖视频推荐、视频搜索、视频详情、评论互动、全屏播放等。本文围绕上述核心功能，选取推荐页、搜索页及视频详情页作为典型页面进行开发实践。开发过程遵循多设备开发的“差异性”、“一致性”、“灵活性”和“兼容性”原则，助力开发者快速掌握“一多”开发能力，高效实现长视频应用相关功能。
 
目前该应用已适配设备包括：直板机、双折叠（Mate X系列）、三折叠、阔折叠、平板、电脑和智慧屏。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/Air2RlUiRoKEBIIH7l7nww/note_3.0-zh-cn.png) 

阅读本文前，建议开发者先了解[ArkUI（方舟UI框架）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkui)和[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)相关知识。
 

 
下文将从UX设计、工程管理、页面开发三个方面，系统介绍长视频应用在实际开发中的最佳实践，为开发者提供可借鉴的实现思路。
 

- [UX设计](#section17797105112306)：介绍长视频应用的交互逻辑和通用设计要点，可供同类长视频应用开发者直接参考复用。

- [工程管理](#section189781175313)：基于分层架构搭建“一多”应用代码工程，以清晰的目录结构明确各层逻辑，同时针对长视频业务场景提供适配的工程配置方案。

- [移动端页面](#section7318163817529)、[电脑端页面](#section6171185373615)和[智慧屏端页面](#section67231377369)：按照实际应用开发流程，以页面为基本单元，分别讲解移动端、电脑端、智慧屏端页面在窗口适配、页面开发、交互开发及功能开发等环节的设计思路与具体实现方法。

 
 
[]()[]()
#### UX设计

长视频应用的UX设计可参考影音娱乐类多设备响应式设计指南的[长视频](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/responsive-design-examples1-0000001957369849#section10309114311327)章节，设计参考图如下所示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/ZjYmV6UeTgaFkoAUa2p-Jw/zh-cn_image_0000002579786808.png)
 
 
[]()[]()
#### 工程管理

为提升“一多”工程代码的复用性和可维护性，推荐开发者使用分层架构组织代码工程。分层架构将项目工程划分为产品定制层（products）、基础特性层（features）和公共能力层（common），各层级权责明确且功能独立，为开发者提供了一套清晰、高效且可扩展的设计架构。关于分层架构的具体设计细节，可参考[分层架构设计](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)。
 
 
[]()[]()
#### [h2]创建工程

开发者可先参考[多设备工程部署与发布](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-ide)相关内容，掌握分层架构工程的创建与配置方法，并完成分层架构模板工程的搭建。后续再结合长视频应用的实际开发需求进行针对性调整，使工程架构与业务场景保持一致。
 
 
[]()[]()
#### [h2]工程结构

长视频应用基于推荐的分层架构，按products、features、common三个层级组织代码工程。各层级设计如下：
 

- products层：长视频应用需要适配的设备包括直板机、双折叠（Mate X系列）、三折叠、阔折叠、平板、电脑和智慧屏。由于智慧屏和电脑的界面布局与其他设备差异较大，因此在products层分别创建名称为“tv”和“pc”的HAP包，作为智慧屏和电脑的应用入口。直板机、双折叠（Mate X系列）、三折叠、阔折叠和平板的界面整体布局相似，部分差异可以通过“一多”的[自适应布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout)和[响应式布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout)进行适配，因此在products层创建名称为“default”的HAP包作为这类设备统一的应用入口。

- features层：长视频应用主要包含推荐（multivideorecommended）、搜索（multivideosearch）和视频详情（multivideodetail）三个核心业务模块。在features层为三个业务模块分别创建对应的HAR包，供products层按需引用。各业务模块相对独立，互不依赖，便于后续工程的维护与迭代。

- common层：为实现代码复用、减少冗余，在common层创建一个基础（multivideobase）能力HAR包，统一封装公共常量、媒体播放工具以及窗口管理工具等多模块共用的基础能力，便于上层模块直接调用。

 
工程结构如下：
```screen
├──common                                         // 公共能力层
│  ├──multivideobase/src/main/ets                 // 公共能力ArkTS源码
│  │  ├──constants
│  │  └──utils
│  └──base/Index.ets                              // 公共能力对外导出接口
├──features                                       // 基础特性层
│  ├──multivideorecommended/src/main/ets          // 推荐模块ArkTS源码
│  │  ├──constants
│  │  ├──model
│  │  ├──utils
│  │  ├──view
│  │  └──viewmodel
│  ├──multivideorecommended/src/main/resources    // 推荐模块资源文件
│  ├──multivideorecommended/Index.ets             // 推荐模块对外导出接口
│  ├──multivideosearch/src/main/ets               // 搜索模块ArkTS源码
│  │  ├──constants
│  │  ├──model
│  │  ├──view
│  │  └──viewmodel
│  ├──multivideosearch/src/main/resources         // 搜索模块资源文件
│  ├──multivideosearch/Index.ets                  // 搜索模块对外导出接口
│  ├──multivideodetail/src/main/ets               // 视频详情模块ArkTS源码
│  │  ├──constants
│  │  ├──model
│  │  ├──utils
│  │  ├──view
│  │  └──viewmodel
│  ├──multivideodetail/src/main/resources         // 视频详情模块资源文件
│  └──multivideodetail/Index.ets                  // 视频详情模块对外导出接口
└──products                                       // 产品定制层
   ├──default/src/main/ets                        // 直板机、双折叠（Mate X系列）、三折叠、阔折叠产品ArkTS源码
   │  ├──constants
   │  ├──defaultability
   │  ├──model
   │  ├──pages
   │  ├──view
   │  └──viewmodel
   ├──default/src/main/resources                 // 直板机、双折叠（Mate X系列）、三折叠、阔折叠产品资源文件
   ├──pc/src/main/ets                            // 电脑产品ArkTS源码
   │  ├──constants
   │  ├──model
   │  ├──pages
   │  ├──pcability
   │  ├──view
   │  └──viewmodel
   ├──pc/src/main/resources                      // 电脑产品资源文件
   ├──tv/src/main/ets                            // 智慧屏产品ArkTS源码
   │  ├──constants
   │  ├──tvability
   │  ├──pages
   │  └──view
   └──tv/src/main/resources                      // 智慧屏产品资源文件
```
 
 
 
[]()[]()
#### 移动端页面

本章介绍如何针对直板机、双折叠（Mate X系列）、三折叠、阔折叠和平板设备，使用“一多”布局能力，实现长视频应用页面层级“一套代码、多端适配”。同时，介绍上述设备的窗口适配方案，以及各页面的交互开发和功能开发方案。
 
 
[]()[]()
#### [h2]窗口适配


- 窗口模式
长视频应用在移动端设备上支持全屏、分屏、悬浮窗和自由窗口四种模式，具体实现可参考[窗口模式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-mode)。其中，分屏与悬浮窗模式无需特殊设计，可直接通过系统能力进入。应用内监听窗口尺寸变化，[通过断点刷新UI](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617)，即可自动适配各类窗口模式下的布局。
 

- []()[]()窗口方向
[]()[]()应用内可通过[window.setPreferredOrientation()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9)设置窗口显示方向，具体说明可参考[窗口方向](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-direction)。在长视频应用中，仅在视频详情页进行全屏播放切换时，执行特定的窗口方向设置，相关实现逻辑可参考[视频详情页 & 全屏播放页案例](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-direction#section0224819173914)。除该场景外，应用统一采用跟随桌面的旋转模式（参考[其他方向类型](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/window-rotation#其他方向类型)中的FOLLOW_DESKTOP），建议在HAP包的module.json5文件中[abilities标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#abilities标签)下配置orientation属性为follow_desktop。
 

- 窗口沉浸式
根据UX设计规范，需要在多种窗口模式（全屏、分屏、悬浮窗）下实现沉浸式效果，具体实现可参考[窗口沉浸式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-immersive)。在全屏、分屏和悬浮窗模式下，均可通过[window.setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9)实现沉浸式，并配合动态安全区避让，确保显示效果完整。
 

 
 
[]()[]()
#### [h2]推荐页

推荐页主要用于推荐精选内容，满足用户观看需求。按照功能设计，将应用推荐页相关内容划分为6个区域，效果图如下所示。
 
  


 | 
横向（/纵向）断点
   | 
sm/md
   | 
sm/lg
   | 
md
   | 
lg、xl
  
  
 | 
推荐页-精选页Tab
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/v08Em6W3SIiUhKbOHwKjzQ/zh-cn_image_0000002610066693.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/yKMyV0XPR_uzMShuvYjRkw/zh-cn_image_0000002610146811.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/ZxDs_3NCQ_2mI0dO1uG7-w/zh-cn_image_0000002579626932.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/GumYy2QSRnKnZ22IV-i42Q/zh-cn_image_0000002579786836.png)
  
  
 
 
界面开发
 
推荐页借助“一多”自适应布局的延伸能力、缩放能力和响应式布局的栅格系统，实现不同断点下的布局效果。具体介绍及实现方案如下表所示。
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
Banner图
   | 
使用响应式组件[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)实现。通过[displayCount](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#displaycount8)属性，控制视窗内显示元素数量。在横向断点为sm或md时，视窗内显示1个元素；在横向断点为lg或xl时，视窗内显示2个元素。结合[aspectRatio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio)属性，实现Banner图在不同断点下的自适应缩放。
  
 
 | 
2
   | 
图标列表
   | 
使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现。通过监听断点变化，动态调整图标间距。
  
 
 | 
3
   | 
热播视频
   | 
使用网格容器[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)实现。通过[columnsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#columnstemplate)属性，动态调整不同断点下的显示列数。结合[aspectRatio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio)属性，实现视频预览图在不同断点下的自适应缩放。
  
 
 | 
4
   | 
新片发布
  
 
 | 
5
   | 
每日佳片
   | 
使用响应式布局的栅格系统实现。通过挪移布局，实现不同断点下“上下布局”与“左右布局”之间的自适应切换。结合[aspectRatio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio)属性，实现视频预览图在不同断点下的自适应缩放。
  
 
 | 
6
   | 
往期回顾
  
  
 
 
在实际开发中，区域1-6为并列的推荐页内容，开发顺序为区域1-6。为进一步提升用户体验，推荐页实现了[社区页签沉浸式设计](#li12646116102317)和[Banner图创新排版](#li1330641852313)，效果图如下所示。
 

- []()[]()社区页签沉浸式设计 


 | 
横向（/纵向）断点
   | 
sm/md
   | 
sm/lg
   | 
md
   | 
lg、xl
  
  
 | 
推荐页-社区页Tab
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/lmCCZxtZSRS4RmBrcdGQFQ/zh-cn_image_0000002610066725.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/i3vwrXYHRF67shlHVXV-8Q/zh-cn_image_0000002610146833.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/0KmY9KSuTgesEx9pUM8oZg/zh-cn_image_0000002579626950.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/RoF8hCwfQ9W5QgkNsPhqYA/zh-cn_image_0000002579786850.png)
  
  
 
 

- []()[]()Banner图创新排版 


 | 
横向（/纵向）断点
   | 
sm/md
   | 
sm/lg
   | 
md
   | 
lg、xl
  
  
 | 
推荐页-视频页Tab
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/aLW3BRHqQCW0ZVjdNlcd8Q/zh-cn_image_0000002610066735.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/M7NF0T3iSqeLTgqheIj54g/zh-cn_image_0000002610146847.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/Jla349qXSSmfDX11iSg2CQ/zh-cn_image_0000002579626962.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/ZGk9WUKRRcu5fOUjUJ0v5Q/zh-cn_image_0000002579786866.png)
  
  
 
 

 
交互开发
 
为提升长视频应用推荐页的用户浏览体验，需结合用户潜在使用场景进行交互开发。用户在浏览过程中，通常会有快速预览视频内容、动态调整热播视频数量的需求。因此，在满足[多设备交互](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-interaction)开发基础操作适配的基础上，额外实现了两项交互功能：[热播视频区域长按预览](#li202846476502)和[热播视频区域缩放控制](#li16567125118)。
 

- []()[]()热播视频区域长按预览
长视频应用移动端实现了手机和平板设备的适配，支持的输入设备包括触控屏、手写笔、鼠标和键盘。
 
上述输入设备的长按预览操作，统一在热播视频区域首张图片的[LongPressGesture()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-longpressgesture)回调中实现，通过弹出[自定义弹窗 (CustomDialog)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-methods-custom-dialog-box)播放视频完成交互。效果图如下所示。
  


 | 
横向（/纵向）断点
   | 
sm/lg
   | 
md
   | 
lg、xl
  
  
 | 
推荐页-热播视频长按预览
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/hDnLoSlJTLCVaIBMiQymgA/zh-cn_image_0000002590254374.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/MqqSJEFiQuyHrVKW1RU8qw/zh-cn_image_0000002590254500.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/BxPGilPHSIis-OwMnnR6xg/zh-cn_image_0000002590259482.png)
  
  
 
 

- []()[]()热播视频区域缩放控制
长视频应用移动端实现了手机和平板设备的适配，支持的输入设备包括触控屏、手写笔、鼠标和键盘。缩放控制可以通过触摸屏上的双指操作触发，也可以通过键盘Ctrl键+鼠标滚轮的组合方式触发。
 
上述输入设备的缩放操作，统一在热播视频区域的[PinchGesture()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pinchgesture)回调中实现，通过修改网格布局的[columnsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#columnstemplate)属性动态调整布局效果。效果图如下所示。
  


 | 
横向断点
   | 
md
   | 
lg、xl
  
  
 | 
推荐页-热播视频区域缩放
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/em2JZ_rbTyqtPM4NUJniLA/zh-cn_image_0000002579786880.gif)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/A5mzIdggRi6A36Iqj4gYhg/zh-cn_image_0000002610066767.gif)
  
  
 
 

 
[]()[]()
#### [h2]搜索页

搜索页主要用于响应用户输入、展示搜索建议及搜索结果。按照功能设计，将应用搜索页相关内容划分为5个区域，效果图如下所示。
  


 | 
横向（/纵向）断点
   | 
sm/md
   | 
sm/lg
   | 
md
   | 
lg、xl
  
  
 | 
搜索页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/o41CsCRlTAmk14RfXOJJIQ/zh-cn_image_0000002610146875.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/5seP2eA2RhCIvH8kEEBO1g/zh-cn_image_0000002579626996.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/3N6G0-3bQNeXNVYKB9fOUw/zh-cn_image_0000002579786898.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/NjZr-LA9Qw2c9jdADO71Nw/zh-cn_image_0000002610066779.png)
  
 
 | 
搜索页-智能提示
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/7yTElYKaRlqXcLMVP9TuJw/zh-cn_image_0000002610146883.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/unc35ydqTsW9Zzt_T6hnIg/zh-cn_image_0000002579627002.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/j9GzmMQDRxiECdCT8xWR2Q/zh-cn_image_0000002579786906.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/a1MdmRqGS6OFGmEaP09MKw/zh-cn_image_0000002610066789.png)
  
 
 | 
搜索页-搜索结果
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/GhQRQtepTgCjAHPu3K1g1g/zh-cn_image_0000002610146887.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/wN76M_aGTqusN85Sug7lIw/zh-cn_image_0000002579627006.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/6ongd5erRwKPlXCaGTs7pQ/zh-cn_image_0000002579786912.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/6z-dxlh6QYaQQQgZkEeyOw/zh-cn_image_0000002610066797.png)
  
  
 
 
界面开发
 
搜索页借助“一多”自适应布局的延伸能力和响应式布局的栅格系统，实现不同断点下的布局效果。具体介绍及实现方案如下表所示。
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
搜索框
   | 
使用[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)组件实现。通过[layoutWeight](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight)属性实现自适应拉伸，确保在不同断点下均横向铺满屏幕。
  
 
 | 
2
   | 
搜索发现
   | 
使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现。通过[lanes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list#lanes9)属性控制列数：在sm和md横向断点下2列显示；在lg和xl横向断点下3列显示。标题栏的空白区域使用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件实现拉伸效果。
  
 
 | 
3
   | 
热搜
   | 
使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现。通过[lanes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list#lanes9)属性控制列数：在sm横向断点下1列显示；在md横向断点下2列显示；在lg和xl横向断点下3列显示。随断点变化自适应调整顶部页签的间距。
  
 
 | 
4
   | 
“华”搜索智能提示
   | 
使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现。通过[lanes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list#lanes9)属性控制列数：在sm和md横向断点下1列显示；在lg和xl横向断点下2列显示。
  
 
 | 
5
   | 
搜索结果
   | 
使用响应式栅格系统实现。通过挪移布局实现“上下布局”与“左右布局”切换。同时，结合[aspectRatio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio)属性，实现视频预览图的自适应缩放。
  
  
 
 
在实际开发中，区域1为导航栏，区域2、3、4和5为并列的搜索页内容，开发顺序为区域1，区域2-5。为提升搜索页使用体验，页面会根据用户在搜索框的输入动态切换展示内容。本示例中，默认状态下显示搜索发现和热搜内容。当用户输入“华”时，显示智能提示列表。当用户输入“华为发布会”或在智能提示中选择“华为发布会”时，显示搜索结果。开发者可根据需求自定义搜索发现、热搜、智能提示及搜索结果的触发条件与展示样式。
 
 
[]()[]()
#### [h2]视频详情页

视频详情页主要用于视频播放、评论互动及相关信息展示。根据页面的功能差异，将其划分为[边看边评页](#li790319142255)和[全屏播放页](#li3446284253)两部分。
 

- []()[]()边看边评页

 
边看边评页主要用于展示视频详细信息，并为用户提供评论互动功能。按照功能设计，将边看边评页相关内容划分为5个区域，效果图如下所示。
  


 | 
横向（/纵向）断点
   | 
sm/md
   | 
sm/lg
   | 
md
   | 
lg、xl
  
  
 | 
视频详情页-边看边评
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/KJ4bvAiYRc6DgxmDwoRK0A/zh-cn_image_0000002610146897.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/YsipTV8WQpKW1uERc4sNEg/zh-cn_image_0000002579627014.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/kJXiYG83R0SVF9L5AcfTPw/zh-cn_image_0000002579786922.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/zXFrAthmQamudr7ITCQcEg/zh-cn_image_0000002610066807.png)
  
  
 
 
界面开发
 
边看边评页借助“一多”自适应布局的延伸和缩放能力，结合不同断点下部分组件的显隐控制，实现多断点的布局适配。具体介绍及实现方案如下表所示。
 
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
视频播放
   | 
使用[AVPlayer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-media-avplayer)和[XComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-xcomponent)等视频播放相关组件实现。具体实现逻辑可查看[示例代码](#section18854194463114)。
  
 
 | 
2
   | 
相关列表
   | 
标题栏的空白区域通过[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件实现拉伸能力。视频列表区域通过[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力，横向显示视频相关列表。
  
 
 | 
3
   | 
全部评论
   | 
在sm和md横向断点下，该区域底部显示；在lg和xl横向断点下，该区域侧边显示。同时结合[aspectRatio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio)属性，实现评论区图片在不同断点下的自适应缩放。
  
 
 | 
4
   | 
写评论
   | 
使用[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)组件实现。通过[layoutWeight](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight)属性实现自适应拉伸，实现输入框在不同断点下均横向占满容器的剩余空间。
  
 
 | 
5
   | 
视频简介
   | 
视频简介区域的图标使用[Row](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-row)组件实现。通过将[justifyContent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-row#justifycontent8)属性设置为FlexAlign.SpaceBetween实现图标均分排列。选集列表和周边视频区域通过[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力，横向显示相关内容。在sm和md横向断点下，隐藏该区域；在lg和xl断点下，显示该区域。
  
  
 
 
实际开发中，在sm和md断点下，区域5不显示，区域1-4均显示在视频下方。区域1-3和区域4为并列的边看边评页内容，开发顺序为区域4，区域1-3；在lg和xl断点下，页面分为侧边栏和主内容区两部分，主内容区包含区域1、2、5，侧边栏包括区域3、4，两部分为并列的边看边评页内容，开发顺序为区域3、4，区域1、2、5。
 

- []()[]()全屏播放页

 
全屏播放页主要为用户提供沉浸式观看体验，并支持选集功能。按照功能设计，将全屏播放页相关内容划分为3个区域，效果图如下所示。
  


 | 
横向（/纵向）断点
   | 
sm/md
   | 
sm/lg
   | 
md
   | 
lg、xl
  
  
 | 
视频详情页-全屏播放
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/G0IpI6WjRN6zUTkGTxlzPg/zh-cn_image_0000002610146905.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/oyCCsYMYQpW4dAXqCyYvBg/zh-cn_image_0000002579627020.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/nDP8TE8LTRmhce7eqEl8Jg/zh-cn_image_0000002579786928.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/gfvmdgZlSqaIYfJbD4i-Iw/zh-cn_image_0000002610066813.png)
  
 
 | 
视频详情页-选集
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/7pPrCO4lS628WQMXbTZPaw/zh-cn_image_0000002610146911.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/ObJO9FlFQhefimzNEHIx3A/zh-cn_image_0000002579627024.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/BplztRJpSEG7-TjPnAACfg/zh-cn_image_0000002579786930.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/B4VGVYOVRieqfsXB934kiQ/zh-cn_image_0000002610066815.png)
  
  
 
 
界面开发
 
全屏播放页借助“一多”自适应布局的占比能力，实现不同断点下布局效果的自适应调整。具体介绍及实现方案如下表所示。
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
全屏视频播放
   | 
使用[AVPlayer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-media-avplayer)和[XComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-xcomponent)等视频播放相关组件实现，具体实现逻辑可查看[示例代码](#section18854194463114)。
  
 
 | 
2
   | 
进度条及工具栏
   | 
进度条使用[Slider](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-slider)组件实现。通过[layoutWeight](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight)属性，控制进度条在不同断点下均横向占满父组件剩余空间。
  
 
 | 
3
   | 
选集列表
   | 
使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现。通过[lanes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list#lanes9)属性控制选集列表的列数在不同断点下自适应变化。在不同断点下，该区域切换为侧边显示或底部显示。断点变化时，该区域尺寸支持两种配置方式：设置为固定大小，或通过[layoutWeight](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight)属性实现与区域1、区域2按固定占比分配空间。
  
  
 
 
实际开发中，区域1、2和区域3是并列的全屏播放页内容，开发顺序为区域1、2，区域3。全屏播放页的窗口适配可参考[窗口方向](#li672514218397)。为进一步提升用户体验，全屏播放页针对折叠屏半折叠状态，实现了[视频悬停播放功能](#li4648122318619)。
 

- []()[]()视频悬停播放功能
[]()[]()1. 悬停态触发条件：在双折叠/三折叠设备上浏览边看边评页或全屏播放页时，将设备旋转至横屏并切换为半折叠状态，即可自动进入悬停播放模式，获得沉浸式视频观看体验。
 
2. 悬停态页面布局：视频画面移至屏幕上半部分显示；屏幕中间设置为折叠屏折痕避让区；进度条及其他可操作组件统一排布在屏幕下半部分。效果图如下所示。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/G9LuTQsCQN-ls3-rDmCsmA/zh-cn_image_0000002610146917.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/ZhnJ4Q8mShyCKgqpJIz9yw/note_3.0-zh-cn.png) 

更多悬停态页面的开发方式，请参考[折叠屏悬停态](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-folded-hover)。
 

 
交互开发
 
长视频应用的全屏播放页面，主要为用户提供沉浸式视频观看体验。因此，在满足[多设备交互](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-interaction)开发基础操作适配的基础上，实现了[视频播放控制](#li12864112272313)的交互开发。
 

- []()[]()视频播放控制
[]()[]()长视频应用移动端实现了手机和平板设备的适配，支持的输入设备包括触控屏、手写笔、鼠标和键盘。需根据上述输入设备的不同交互方式，适配相应事件处理机制。
 
以实现播放/暂停控制为例，对于触控屏、手写笔和鼠标，统一在视频播放区域的播放/暂停控件上监听[onClick()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-click#onclick12)点击事件，实现播放和暂停控制。对于键盘，则通过监听空格键的[onKeyEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-key#onkeyevent)事件，实现播放和暂停控制。视频播放控制的具体交互逻辑，可查看[示例代码](#section18854194463114)。
 

 
[]()[]()
#### 电脑端页面

本章介绍如何基于现有移动端界面开发方案，实现代码逻辑与布局复用，高效完成长视频应用在电脑设备上的界面开发。同时，详细阐述各页面的交互开发实现方案。
 
 
[]()[]()
#### [h2]窗口适配


- 窗口模式
长视频应用在电脑端上支持全屏和自由窗口两种模式，具体实现可参考[窗口模式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-mode)。应用内监听窗口尺寸变化，[通过断点刷新UI](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617)，即可自动适配全屏和自由窗口模式下的布局。
 

- 窗口沉浸式
根据UX设计规范，需要实现全屏和自由窗口下的沉浸式效果，具体实现可参考[窗口沉浸式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-immersive)。全屏模式下，通过[window.setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9)实现沉浸式。自由窗口模式下，通过[window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11)隐藏标题栏，仅保留右上角三键，使页面内容延伸至标题栏区域，实现沉浸式显示效果。
 

 
 
[]()[]()
#### [h2]推荐页

电脑端推荐页与移动端功能定位一致，按照功能设计划分为6个区域，效果图如下所示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/Ud7ME74XSKeYJJTpExJPhw/zh-cn_image_0000002579627030.png)
 
 
界面开发
 
推荐页借助“一多”自适应布局的延伸能力、缩放能力和响应式布局的栅格系统，实现不同断点下的布局效果。
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
Banner图
   | 
与移动端[推荐页](#section109591922155720)区域1-6复用布局实现方案。
  
 
 | 
2
   | 
图标列表
  
 
 | 
3
   | 
热播视频
  
 
 | 
4
   | 
新片发布
  
 
 | 
5
   | 
每日佳片
  
 
 | 
6
   | 
往期回顾
  
  
 
 
实际开发中，电脑端各区域的开发顺序与移动端[推荐页](#section109591922155720)保持一致。同时，为确保与移动端一致的用户体验，电脑端推荐页也适配了[社区页签沉浸式设计](#li143831112164610)和[Banner图创新排版](#li638321294617)。效果图如下所示。
 

- []()[]()社区页签沉浸式设计
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/X3E1_leFQzOVW3UdnuIVHA/zh-cn_image_0000002579786936.png)
 

- []()[]()Banner图创新排版
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/BUfJwItiRBWDndfRI_iNfw/zh-cn_image_0000002610066823.png)
 

 
交互开发
 
为确保长视频应用电脑端推荐页与移动端保持一致的交互体验，电脑端推荐页同步实现了热播视频区域长按预览和热播视频区域缩放控制两项交互功能。
 
长视频应用电脑端需支持的输入设备包括触控屏、鼠标、键盘和触控板。长按和缩放操作控制复用移动端实现方案，效果图如下。
  

表1 
 | 
交互功能
   | 
效果图
  
  
 | 
热播视频区域长按预览
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/i3mGPXIvR7W2VkLREWuQXQ/zh-cn_image_0000002620776565.png)
  
 
 | 
热播视频区域缩放控制
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/gakVAHLHS36GS3Ay8wjXwQ/zh-cn_image_0000002579627032.gif)
  
  
 
 
[]()[]()
#### [h2]搜索页

电脑端搜索页与移动端功能定位一致，按照功能设计划分为5个区域，效果图如下所示。
  


 | 
搜索页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/j2CK24s0SUi-rO6BDhsFNg/zh-cn_image_0000002579786940.png)
  
 
 | 
搜索页-智能提示
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/-tPHMZB6Q9uZJxs-Yzf-jA/zh-cn_image_0000002610066825.png)
  
 
 | 
搜索页-搜索结果
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/8kzBlpwaQp6ydYT3pKLCEQ/zh-cn_image_0000002610146925.png)
  
  
 
 
界面开发
 
搜索页借助“一多”自适应布局的延伸能力和响应式布局的栅格系统，实现不同断点下的布局效果。
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
搜索框
   | 
与移动端[搜索页](#section1733591819510)区域1-5复用布局实现方案。
  
 
 | 
2
   | 
搜索发现
  
 
 | 
3
   | 
热搜
  
 
 | 
4
   | 
“华”搜索智能提示
  
 
 | 
5
   | 
搜索结果
  
  
 
 
实际开发中，电脑端各区域的开发顺序与移动端[搜索页](#section1733591819510)保持一致。
 
 
[]()[]()
#### [h2]视频详情页

电脑端视频详情页与移动端功能定位一致，可分为[边看边评页](#li9736151011198)和[全屏播放页](#li19738151011916)两部分。
 

- []()[]()边看边评页

 
边看边评页按照功能设计划分为5个区域，效果图如下所示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/CqpcqGF_QtWjueJ1uB2hBA/zh-cn_image_0000002579627036.png)
 
界面开发
 
边看边评页借助“一多”自适应布局的延伸和缩放能力，结合不同断点下部分组件的显隐控制，实现多断点的布局适配。
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
视频播放
   | 
与移动端[边看边评页](#li790319142255)区域1-5复用布局实现方案。
  
 
 | 
2
   | 
相关列表
  
 
 | 
3
   | 
全部评论
  
 
 | 
4
   | 
写评论
  
 
 | 
5
   | 
视频简介
  
  
 
 
实际开发中，电脑端各区域的开发顺序与移动端[边看边评页](#li790319142255)保持一致。
 
 

- []()[]()全屏播放页

 
全屏播放页按照功能设计划分为3个区域，效果图如下所示。
  


 | 
视频详情页-全屏播放
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/QjpUBdOLTWqpcDVgW8afWw/zh-cn_image_0000002579786944.png)
  
 
 | 
视频详情页-选集
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/aDpzBQqrRpydQI0GLcYYfA/zh-cn_image_0000002610066827.png)
  
  
 
 
界面开发
 
全屏播放页借助“一多”自适应布局的占比能力，实现不同断点下布局效果的自适应调整。
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
全屏视频播放
   | 
与移动端[全屏播放页](#li3446284253)区域1-3复用布局实现方案。
  
 
 | 
2
   | 
进度条及工具栏
  
 
 | 
3
   | 
选集列表
  
  
 
 
实际开发中，电脑端各区域的开发顺序与移动端[全屏播放页](#li3446284253)保持一致。
 
交互开发
 
为确保长视频应用电脑端全屏播放页与移动端保持一致的交互体验，电脑端全屏播放页同步实现了[视频播放控制](#li8739110151918)交互功能。
 

- []()[]()视频播放控制
[]()[]()长视频应用适配了电脑设备，需支持的输入设备包括触控屏、鼠标、触控板和键盘。需根据不同输入设备的交互方式，适配相应事件处理机制。
 
以实现播放/暂停控制为例，对于触控屏、鼠标和触摸板，统一在视频播放区域的播放/暂停控件上监听[onClick()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-click#onclick12)点击事件来进行播放和暂停控制。对于键盘，则监听空格键的[onKeyEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-key#onkeyevent)事件来进行播放和暂停控制。视频播放控制的具体交互逻辑，可查看[示例代码](#section18854194463114)。
 

 
[]()[]()
#### 智慧屏端页面

本章介绍如何基于现有移动端界面开发方案，实现代码逻辑与布局复用，高效完成长视频应用在智慧屏设备上的界面开发。同时，详细阐述各页面的交互开发实现方案。
 
 
[]()[]()
#### [h2]推荐页

智慧屏端推荐页与移动端功能定位一致，按照功能设计划分为6个区域，效果图如下所示。
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/k9XzwvvUTJWYbWar2KkyDw/zh-cn_image_0000002610146927.png)
 
界面开发
 
推荐页各区域具体介绍及实现方案如下表所示。
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
Banner图
   | 
使用响应式组件[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)实现。通过[displayCount](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#displaycount8)属性控制视窗内同时显示5个元素，当视窗内元素发生位置变换时，呈现不同的布局效果，提升视觉交互体验。
  
 
 | 
2
   | 
顶部页签
   | 
使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现。通过index变化实现下方区域显示内容的切换。
  
 
 | 
3
   | 
热播视频
   | 
与移动端设备复用布局方案，同移动端[推荐页](#section109591922155720)区域3、4的布局实现方案。
  
 
 | 
4
   | 
新片发布
  
 
 | 
5
   | 
每日佳片
   | 
与移动端设备复用布局方案，同移动端[推荐页](#section109591922155720)区域5、6的布局实现方案。
  
 
 | 
6
   | 
往期回顾
  
  
 
 
在实际开发中，区域1-6为并列的推荐页内容，开发顺序为区域1-6。
 
[]()[]()
#### [h2]搜索页

智慧屏端搜索页与移动端功能定位一致，按照功能设计划分为5个区域，效果图如下所示。
  


 | 
搜索页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/rwHSm4q4T7mX-j44-QGwRw/zh-cn_image_0000002579627038.png)
  
 
 | 
搜索页-搜索结果
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/_jn8b_GdS3unZ3-K4ws02Q/zh-cn_image_0000002579786946.png)
  
  
 
 
界面开发
 
搜索页具体介绍及实现方案如下表所示。
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
搜索框
   | 
使用[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)组件实现。设置为固定宽度，并在窗口水平方向居中显示。
  
 
 | 
2
   | 
自定义键盘
   | 
使用栅格组件[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)分别实现字母输入和数字输入两个自定义键盘。
  
 
 | 
3
   | 
搜索智能提示
   | 
使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现。
  
 
 | 
4
   | 
搜索推荐
   | 
上方标题栏使用[Text](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text)或响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现，下方视频区域使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现，在相同布局区域进行复用。
  
 
 | 
5
   | 
搜索结果
  
  
 
 
实际开发中，区域1、2为键盘输入操作区域，区域3-5为并列的搜索页内容，开发顺序为区域1、2，区域3-5。为提升搜索页使用体验，页面会根据用户在搜索框的输入动态切换展示内容。本示例中，默认状态下显示大家都在搜和热搜内容。当用户输入“H”时，显示搜索结果。开发者可根据需求自定义大家都在搜、热搜及搜索结果的触发条件与展示样式。
 
 
[]()[]()
#### [h2]视频详情页

智慧屏端视频详情页主要用于视频播放和相关信息的展示。按照功能设计，将视频详情页相关内容划分为6个区域，效果图如下所示。
  


 | 
视频详情页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/asPFPzQsSF-EyEx5m5XnNQ/zh-cn_image_0000002610066831.png)
  
 
 | 
视频详情页-全屏播放
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/T8x1ApgyRqK7jVqemjUY1A/zh-cn_image_0000002610146933.png)
  
 
 | 
视频详情页-选集
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/kvwpS-ydTumglXhRW_sBcg/zh-cn_image_0000002579627044.png)
  
  
 
 
界面开发
 
视频详情页具体介绍及实现方案如下表所示。
  


 | 
区域编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
视频播放
   | 
使用[AVPlayer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-media-avplayer)和[XComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-xcomponent)等视频播放相关组件实现。具体实现逻辑可查看[示例代码](#section18854194463114)。
  
 
 | 
2
   | 
标题栏
   | 
在父组件[Row](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-row)中分别实现标题和选集两个功能区。通过[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)组件控制视频详情页组件层级，确保标题栏始终显示在视频详情页最上层。
  
 
 | 
3
   | 
视频简介
   | 
使用[Text](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text)组件实现。进入视频详情页时默认显示该区域，视频播放时隐藏该区域。
  
 
 | 
4
   | 
选集列表
   | 
使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现。进入视频详情页时默认显示该区域，视频播放时自动隐藏该区域；用户执行选集操作时，重新显示该区域。
  
 
 | 
5
   | 
进度条
   | 
使用[Slider](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-slider)组件实现。进入视频详情页时默认隐藏该区域，视频播放时自动显示该区域；用户执行选集操作时，重新隐藏该区域。
  
 
 | 
6
   | 
视频推荐
   | 
上方标题栏使用[Text](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text)组件实现，下方视频区域使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现。进入视频详情页时默认显示该区域，视频播放时自动隐藏该区域；用户退出视频播放时，重新显示该区域。
  
  
 
 
实际开发中，区域1为视频播放主体内容、区域2-5为视频相关信息、区域6为视频推荐内容。三个区域均为视频详情页的并列展示模块，开发顺序为区域1，区域2-5，区域6。
 
交互开发
 
为确保长视频应用智慧屏端全屏播放页与移动端保持一致的交互体验，智慧屏端全屏播放页同步实现了[视频播放控制](#li98341811145013)交互功能。
 

- []()[]()视频播放控制
[]()[]()长视频应用适配了智慧屏设备，需支持的输入设备包括灵犀指向遥控、灵犀悬浮触控、键盘和鼠标。需根据不同输入设备的交互方式，适配相应事件处理机制。
 
以实现播放/暂停控制为例，对于灵犀悬浮触控和鼠标，统一在视频播放区域监听[onClick()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-click#onclick12)点击事件来进行播放和暂停控制。对于灵犀指向遥控，监听确定键的[onKeyEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-key#onkeyevent)事件来进行播放和暂停控制。对于键盘，则监听空格键的[onKeyEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-key#onkeyevent)事件来进行播放和暂停控制。视频播放控制的具体交互逻辑，可查看[示例代码](#section18854194463114)。
 

 
 
[]()[]()
#### 示例代码


- [多设备长视频界面](https://gitcode.com/harmonyos_samples/MultiVideoApplication)
