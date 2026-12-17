[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/corner-radius-parameter-0000002556468705)

[]()[]()  
# 圆角参数
 

圆角是UI设计中对矩形的直角边缘进行圆弧化处理的视觉规范，用于定义容器或控件的边角样式。
 
在视觉效果上，圆角能够带来一定的活力，并可以起到多种核心作用，包括软化界面锐利感、降低视觉压迫感，明确控件层级与边界，优化触控区域识别性，提升操作舒适度与可访问性，传递产品友好、专业、现代的品牌调性等。
 
通过设定圆角半径控制圆弧曲率，按控件层级设定固定半径，可以统一界面风格、提升视觉亲和力与触控体验，是现代设计系统的基础视觉属性。
 
[]()[]()
#### 圆角使用原则

圆角的分层构建与使用，核心是建立不同视觉层级间的有序关联，同时确保同一层级的圆角保持统一。
 
 
[]()[]()
#### [h2]同层统一

为保障界面视觉秩序，同一功能层级、同一类型的控件或容器，需采用一致的圆角半径，避免视觉混乱。
  


 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/rM4lTju0S7m98-oBxbiZ_A/zh-cn_image_0000002556777747.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/WwMeA6ViQdi3BKhSPAPg7Q/zh-cn_image_0000002525777814.png)
 
推荐
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/9Sqs156bSa-R5lT3woTH5w/zh-cn_image_0000002556897713.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/XQCTriQZR92H4y4deSFsMw/zh-cn_image_0000002525617872.png)
 
不推荐
  
 
 | 
同一类型控件圆角相同
   | 
同一类型控件圆角不同
  
  
 
 
 
[]()[]()
#### [h2]层级正相关

圆角半径与界面元素的视觉、功能层级呈正相关，层级越高，圆角半径越大，例如半模态、弹出框等顶层元素圆角 > 图片、标签、角标等小控件，以此明确界面层级关系，提升视觉辨识度。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/H6lzssOCQ0SNh6Zwmwr_QQ/zh-cn_image_0000002547781416.png)
 
 
[]()[]()
#### 通用圆角尺寸

HarmonyOS 视觉系统目前最常使用的圆角参数，广泛应用于图标、卡片、按钮、菜单、半模态、弹出框等场景。
  


 | 
圆角示意图
   | 
数值
   | 
场景
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/NXe_UAcCTOShhQBcUzWwlA/zh-cn_image_0000002525321714.png)
   | 
4vp
   | 
系统通用超小圆角，适用于标签和角标等
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/pMeLhgIDRL6NDcYnCOAeew/zh-cn_image_0000002525320292.png)
   | 
8vp
   | 
系统通用小圆角，适用于各类图片和图标等
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/Zl-sC_YgShmf08qiBh6JsQ/zh-cn_image_0000002556521563.png)
   | 
16vp
   | 
系统通用圆角，适用于通知卡片和内容容器等
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/452b-s3gShqEvrXOZ5xBqg/zh-cn_image_0000002525481648.png)
   | 
20vp
   | 
系统通用大圆角，适用于按钮和菜单等
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/WV9J5DwaQjS2xA1yWiF0DQ/zh-cn_image_0000002556361597.png)
   | 
32vp
   | 
系统通用超大圆角，适用于半模态和弹出框等
  
  
 
 
 
[]()[]()
#### 通用圆角使用场景示例

 
[]()[]()
#### [h2]系统通用超小圆角

4vp，适用于界面中尺寸较小、起到辅助标识作用的元素，用于弱化边缘锐利感，保持整体精致、紧凑的视觉效果。
 
典型场景：标签、角标、小型状态标识、迷你图标背景、细小型控件等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/Ja6MjMAfTMGHEbNfmX_w8w/zh-cn_image_0000002556688061.png)
 
 
[]()[]()
#### [h2]系统通用小圆角

8vp，作为系统基础圆角，适用于各类常规展示类元素，保证视觉柔和、统一，是界面中使用频率较高的基础规格。
 
典型场景：各类图片、图标、小尺寸容器、列表内模块、基础功能控件等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/Fig_FKm4SuGUO22_xz3kUQ/zh-cn_image_0000002525528150.png)
 
 
[]()[]()
#### [h2]系统通用圆角

16vp，适用于需要突出信息、具备一定独立性的中层级容器与提示类组件，增强界面层次与可读性。
 
典型场景：通知卡片、普通卡片、内容容器、中型功能面板等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/V1MfK33FQvKZMCFBM6qm2Q/zh-cn_image_0000002556568083.png)
 
 
[]()[]()
#### [h2]系统通用大圆角

20vp，适用于高频交互、需要清晰可点击感知的功能型元素，提升操作辨识度与友好度。
 
典型场景：按钮、菜单、选项卡、功能入口、常用交互控件等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/31h_oJvJQC-Lia9NqW1N5w/zh-cn_image_0000002525368212.png)
 
 
[]()[]()
#### [h2]系统通用超大圆角

 
32vp，适用于高层级、强聚焦、占据较大视觉比重的弹出与半浮层类组件，强化层级感与现代感。
 
典型场景：半模态弹窗、大型弹出框、顶层浮层、重点展示容器等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/vRrYEmLFStquZaSP_3lC0Q/zh-cn_image_0000002525363476.png)
 
[]()[]()
#### 系统圆角Token全量表
 


 | 
Token
   | 
数值
  
 
 | 
corner_radius_none
   | 
0
  
 
 | 
corner_radius_level1
   | 
2
  
 
 | 
corner_radius_level2
   | 
4
  
 
 | 
corner_radius_level3
   | 
6
  
 
 | 
corner_radius_level4
   | 
8
  
 
 | 
corner_radius_level5
   | 
10
  
 
 | 
corner_radius_level6
   | 
12
  
 
 | 
corner_radius_level7
   | 
14
  
 
 | 
corner_radius_level8
   | 
16
  
 
 | 
corner_radius_level9
   | 
18
  
 
 | 
corner_radius_level10
   | 
20
  
 
 | 
corner_radius_level11
   | 
22
  
 
 | 
corner_radius_level12
   | 
24
  
 
 | 
corner_radius_level13
   | 
26
  
 
 | 
corner_radius_level16
   | 
32
  
 
 | 
corner_radius_level18
   | 
36
