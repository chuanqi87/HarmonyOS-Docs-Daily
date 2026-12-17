[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-pointer-style-h)

[]()[]()  
# oh_pointer_style.h
 
 
[]()[]()
#### 概述

鼠标光标的样式。
 
引用文件： <multimodalinput/oh_pointer_style.h>
 
库： libohinput.so
 
系统能力： SystemCapability.MultimodalInput.Input.Core
 
起始版本： 22
 
相关模块： [input](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]枚举
 


 | 名称  | typedef关键字  | 描述 
  
 | [Input_PointerStyle](#input_pointerstyle)  | Input_PointerStyle  | 鼠标光标样式。 
  
 
 
  
[]()[]()
#### 枚举类型说明

  
[]()[]()
#### [h2]Input_PointerStyle

```c
enum Input_PointerStyle
```
 
描述
 
鼠标光标样式。
 
起始版本： 22
  


 | 枚举项  | 描述  | 图示 
  
 | DEFAULT = 0  | 应用未设置时显示的光标样式。  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/jLm4iuUNTAqfu_HFfU1ppw/zh-cn_image_0000002792879860.png) 
 
 | EAST = 1  | 向东箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/mnhY0YaBTg-N-Xl9K9X2tQ/zh-cn_image_0000002821839765.png) 
 
 | WEST = 2  | 向西箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/_AWEOyI3Ro2PiMdmNOEcmg/zh-cn_image_0000002821759767.png) 
 
 | SOUTH = 3  | 向南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/tQx-rzSORI-W2MHnXPU4fg/zh-cn_image_0000002793039834.png) 
 
 | NORTH = 4  | 向北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/uIei5Fn3Q5GWpBu9bGq-Dw/zh-cn_image_0000002792879862.png) 
 
 | WEST_EAST = 5  | 向西东箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/BMrWAslLTASQ98yK5d9t2Q/zh-cn_image_0000002821839767.png) 
 
 | NORTH_SOUTH = 6  | 向北南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/S4KG515nTlSP6kYRsBrS3w/zh-cn_image_0000002821759769.png) 
 
 | NORTH_EAST = 7  | 向东北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/tqPNAfgKQz2u4khBjg26bQ/zh-cn_image_0000002793039836.png) 
 
 | NORTH_WEST = 8  | 向西北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/A_NDE6ISS1unLr_X_lwfpA/zh-cn_image_0000002792879864.png) 
 
 | SOUTH_EAST = 9  | 向东南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/FVUDGavhS6e6pmrGoyteZA/zh-cn_image_0000002821839769.png) 
 
 | SOUTH_WEST = 10  | 向西南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/hMPMOMoVSkmxoo0L_du3gw/zh-cn_image_0000002821759771.png) 
 
 | NORTH_EAST_SOUTH_WEST = 11  | 东北西南调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/5l2QdeGlQQenK5EYdlL6Fw/zh-cn_image_0000002793039838.png) 
 
 | NORTH_WEST_SOUTH_EAST = 12  | 西北东南调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/k3V8ipkQTZa2lDMt5uXkzw/zh-cn_image_0000002792879866.png) 
 
 | CROSS = 13  | 准确选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/0RQKuL7GQFquQZiHy0yFIw/zh-cn_image_0000002821839771.png) 
 
 | CURSOR_COPY = 14  | 复制  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/suGRWQYrSMa5klYTdtMFzQ/zh-cn_image_0000002821759773.png) 
 
 | CURSOR_FORBID = 15  | 不可用  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/JBp8fDEoQ6qwLXfP0rx6Xw/zh-cn_image_0000002793039840.png) 
 
 | COLOR_SUCKER = 16  | 取色器  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/2eCuHGZxTTuwMYXGrM17Kg/zh-cn_image_0000002792879868.png) 
 
 | HAND_GRABBING = 17  | 并拢的手  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/89V7NlTMQ6Wh_AAo-20pOw/zh-cn_image_0000002821839773.png) 
 
 | HAND_OPEN = 18  | 张开的手  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/tkgT7lLQSZKdWg_lbkzQUQ/zh-cn_image_0000002821759775.png) 
 
 | HAND_POINTING = 19  | 手形指针  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/OurpnDlGSkynq7A92SmZFA/zh-cn_image_0000002793039842.png) 
 
 | HELP = 20  | 帮助选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/7XQB1IdcS8-U1R7ZFe5CPQ/zh-cn_image_0000002792879870.png) 
 
 | MOVE = 21  | 移动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/68j3K_UkTBW-O0YrJE8wlQ/zh-cn_image_0000002821839775.png) 
 
 | RESIZE_LEFT_RIGHT = 22  | 内部左右调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/b6cj0MUsTCKSDMFq_CbmfA/zh-cn_image_0000002821759777.png) 
 
 | RESIZE_UP_DOWN = 23  | 内部上下调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/w5JDapT3QrGnh6cEn2ksXw/zh-cn_image_0000002793039844.png) 
 
 | SCREENSHOT_CHOOSE = 24  | 截图十字准星  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/lHVAHxFtSfq2_lAGCPdkUw/zh-cn_image_0000002792879872.png) 
 
 | SCREENSHOT_CURSOR = 25  | 截图  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/3zUmOapQSaCI4A3GPTUH-A/zh-cn_image_0000002821839777.png) 
 
 | TEXT_CURSOR = 26  | 文本选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/YVWk-ERxSbyg5wmwOFxDwg/zh-cn_image_0000002821759779.png) 
 
 | ZOOM_IN = 27  | 放大  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/9cYemoaTR_m4YcJXKwqICg/zh-cn_image_0000002793039846.png) 
 
 | ZOOM_OUT = 28  | 缩小  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/ltBwokQ_THOrInQ6weFmDw/zh-cn_image_0000002792879874.png) 
 
 | MIDDLE_BTN_EAST = 29  | 向东滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/X0H-Ug11S_m3L9SAZm3XbQ/zh-cn_image_0000002821839779.png) 
 
 | MIDDLE_BTN_WEST = 30  | 向西滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/ufqCI5zSQWO02S-fRF_e-g/zh-cn_image_0000002821759781.png) 
 
 | MIDDLE_BTN_SOUTH = 31  | 向南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/msiQ0Li3RTm4ARxEZuttNQ/zh-cn_image_0000002793039848.png) 
 
 | MIDDLE_BTN_NORTH = 32  | 向北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/Shx8l8KtS6-pK8isJ4r9Ag/zh-cn_image_0000002792879876.png) 
 
 | MIDDLE_BTN_NORTH_SOUTH = 33  | 向南北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/-6_ccGwyROqnEjMrpFEh9w/zh-cn_image_0000002821839781.png) 
 
 | MIDDLE_BTN_NORTH_EAST = 34  | 向东北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/-4esRyDASreXTkJVXGDkNA/zh-cn_image_0000002821759783.png) 
 
 | MIDDLE_BTN_NORTH_WEST = 35  | 向西北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/UuzyTvd8TfqPv8BNRuNohQ/zh-cn_image_0000002793039850.png) 
 
 | MIDDLE_BTN_SOUTH_EAST = 36  | 向东南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/0x7g9zR1SlSVuJSIqgNReA/zh-cn_image_0000002792879878.png) 
 
 | MIDDLE_BTN_SOUTH_WEST = 37  | 向西南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/isRl6buuQmOVpmpBvxdn_g/zh-cn_image_0000002821839783.png) 
 
 | MIDDLE_BTN_NORTH_SOUTH_WEST_EAST = 38  | 四向锥形移动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/7bu_XN9RTNa1bk6fREJtyg/zh-cn_image_0000002821759785.png) 
 
 | HORIZONTAL_TEXT_CURSOR = 39  | 水平文本选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/nl9ruTgKRT24r2YQRjZidQ/zh-cn_image_0000002793039852.png) 
 
 | CURSOR_CROSS = 40  | 十字光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/EqHxYaRwTV28EY0lkOQb8Q/zh-cn_image_0000002792879880.png) 
 
 | CURSOR_CIRCLE = 41  | 圆形光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/n9P1A9dFSE2eAHAHngkd9w/zh-cn_image_0000002821839785.png) 
 
 | LOADING = 42  | 正在载入动画光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/JxE8gQGZTLqUHe_nxeqSTw/zh-cn_image_0000002821759787.png) 
 
 | RUNNING = 43  | 后台运行中动画光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/ZiHWQKDlQaqSUqyqyqEqLA/zh-cn_image_0000002793039854.png) 
 
 | MIDDLE_BTN_EAST_WEST = 44  | 向东西滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/GDMKLj9UQzSNK-98udm6Mg/zh-cn_image_0000002792879882.png) 
 
 | RUNNING_LEFT = 45  | 后台运行中动画光标（拓展1）  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/BUMiM5mGTUiSw7S6CfFZdQ/zh-cn_image_0000002821839787.png) 
 
 | RUNNING_RIGHT = 46  | 后台运行中动画光标（拓展2）  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/wc2wOoLEScmB97ddx5IvFA/zh-cn_image_0000002821759789.png) 
 
 | AECH_DEVELOPER_DEFINED_ICON = 47  | 圆形自定义光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/jTokY9jWRKC0eQ_COaGAFg/zh-cn_image_0000002793039858.png) 
 
 | SCREENRECORDER_CURSOR = 48  | 录屏光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/Ux7ZK180SVGC7kGIk2PXLw/zh-cn_image_0000002792879884.png) 
 
 | LASER_CURSOR = 49  | 
悬浮光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/mdmE6x12Taeh66HzA-IaPQ/zh-cn_image_0000002821839789.png) 
 
 | LASER_CURSOR_DOT = 50  | 
点击光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/AB1t5VBLTuG9JQe3U7BnCw/zh-cn_image_0000002821759791.png) 
 
 | LASER_CURSOR_DOT_RED = 51  | 
激光笔光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/RmHglF7ZTvKJ4-QCVN0DJQ/zh-cn_image_0000002793039860.png) 
 
 | DEVELOPER_DEFINED_ICON = -100  | 自定义光标，开发者可使用[OH_Input_SetCustomCursor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setcustomcursor)设置自定义光标，不支持使用[OH_Input_SetPointerStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setpointerstyle)直接设置。  | 自定义光标样式，通过接口设置。
