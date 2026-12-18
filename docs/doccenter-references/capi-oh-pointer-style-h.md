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
  
 | DEFAULT = 0  | 应用未设置时显示的光标样式。  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/_cXTQp-yRLGEM7k2RTTsvQ/zh-cn_image_0000002838526591.png) 
 
 | EAST = 1  | 向东箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/bOp7GpL1QB2efDhT06hFAA/zh-cn_image_0000002810526688.png) 
 
 | WEST = 2  | 向西箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/P-AVSwJjRQS7hVWnL6O9Tg/zh-cn_image_0000002838486621.png) 
 
 | SOUTH = 3  | 向南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/_lmCab-lQDGjEZ7H0bsLow/zh-cn_image_0000002810366694.png) 
 
 | NORTH = 4  | 向北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/iuQ_jzF6T-GI6SCJv0XbQQ/zh-cn_image_0000002838526593.png) 
 
 | WEST_EAST = 5  | 向西东箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/CR6dg5PxSxCTiGdrsVq1fA/zh-cn_image_0000002810526690.png) 
 
 | NORTH_SOUTH = 6  | 向北南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/ASY8B8lYRJeZG7ao8ISuOA/zh-cn_image_0000002838486623.png) 
 
 | NORTH_EAST = 7  | 向东北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/dCrFmBijTbeQHTd3Wyz-WQ/zh-cn_image_0000002810366696.png) 
 
 | NORTH_WEST = 8  | 向西北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/fvyEEbqlSOy69Q1Ycv9KXQ/zh-cn_image_0000002838526595.png) 
 
 | SOUTH_EAST = 9  | 向东南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/LtukJBvdQcWKgE_K4APgNA/zh-cn_image_0000002810526692.png) 
 
 | SOUTH_WEST = 10  | 向西南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/V58JCmjoQj6Aw7hIztptxg/zh-cn_image_0000002838486625.png) 
 
 | NORTH_EAST_SOUTH_WEST = 11  | 东北西南调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/h6GorI3NS2m-DnzVwC4J1w/zh-cn_image_0000002810366698.png) 
 
 | NORTH_WEST_SOUTH_EAST = 12  | 西北东南调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/q7dNEkS4QHuByVVmbLZFlg/zh-cn_image_0000002838526597.png) 
 
 | CROSS = 13  | 准确选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/Qh761BeVT9GfD9mPWEeOrg/zh-cn_image_0000002810526694.png) 
 
 | CURSOR_COPY = 14  | 复制  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/g8vwMWkfTfaKRyo1ymydIA/zh-cn_image_0000002838486627.png) 
 
 | CURSOR_FORBID = 15  | 不可用  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/CJTHng6KS52KDnAE6KAS_Q/zh-cn_image_0000002810366700.png) 
 
 | COLOR_SUCKER = 16  | 取色器  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/hTl-CpOXTymZ88aMb0GgtA/zh-cn_image_0000002838526599.png) 
 
 | HAND_GRABBING = 17  | 并拢的手  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/GIJRIJUiRpK4EORBAc4mdQ/zh-cn_image_0000002810526696.png) 
 
 | HAND_OPEN = 18  | 张开的手  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/T8HyEtU2SNCSSJkqebzzZg/zh-cn_image_0000002838486629.png) 
 
 | HAND_POINTING = 19  | 手形指针  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/lqDLPSZJQk-cUfVePh9vFg/zh-cn_image_0000002810366702.png) 
 
 | HELP = 20  | 帮助选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/AdoruSYKRtC3NpWLM_oCUw/zh-cn_image_0000002838526601.png) 
 
 | MOVE = 21  | 移动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/MfNlMqMlR5uvKTqLFlWMIw/zh-cn_image_0000002810526698.png) 
 
 | RESIZE_LEFT_RIGHT = 22  | 内部左右调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/bCP6T0VWT4-9CKj3H0u6sw/zh-cn_image_0000002838486631.png) 
 
 | RESIZE_UP_DOWN = 23  | 内部上下调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/zxA9RWpuTle1-KAxsNmDXg/zh-cn_image_0000002810366704.png) 
 
 | SCREENSHOT_CHOOSE = 24  | 截图十字准星  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/4LoEBs6WRSqbkPoQft1aUw/zh-cn_image_0000002838526603.png) 
 
 | SCREENSHOT_CURSOR = 25  | 截图  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/BECF_PIzQI-f8ZDpmyS0pw/zh-cn_image_0000002810526700.png) 
 
 | TEXT_CURSOR = 26  | 文本选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/CMLANtSLSs6rj1aNrxaFZA/zh-cn_image_0000002838486633.png) 
 
 | ZOOM_IN = 27  | 放大  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/DDEoAB_oQsaL9B5mr4EdBQ/zh-cn_image_0000002810366706.png) 
 
 | ZOOM_OUT = 28  | 缩小  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/LLZ7h5hBRNa2oOMHl1IycA/zh-cn_image_0000002838526605.png) 
 
 | MIDDLE_BTN_EAST = 29  | 向东滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/ExJo_HSXS9aKlGhCUFTKFQ/zh-cn_image_0000002810526702.png) 
 
 | MIDDLE_BTN_WEST = 30  | 向西滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/fBuGhrjFRxqOthFd9Z98AA/zh-cn_image_0000002838486635.png) 
 
 | MIDDLE_BTN_SOUTH = 31  | 向南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/DNbaB38tSWOd9L0NY0UOIw/zh-cn_image_0000002810366708.png) 
 
 | MIDDLE_BTN_NORTH = 32  | 向北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/2soGqIyeTay5bAWXzFNanw/zh-cn_image_0000002838526607.png) 
 
 | MIDDLE_BTN_NORTH_SOUTH = 33  | 向南北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/_AyedmGCTIOSf0xzJoNPow/zh-cn_image_0000002810526704.png) 
 
 | MIDDLE_BTN_NORTH_EAST = 34  | 向东北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/YzGAP_MdSyK1VuEwtWnXQw/zh-cn_image_0000002838486637.png) 
 
 | MIDDLE_BTN_NORTH_WEST = 35  | 向西北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/OEPrpwPdQF6kRDj3LTxsCA/zh-cn_image_0000002810366710.png) 
 
 | MIDDLE_BTN_SOUTH_EAST = 36  | 向东南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/nkr-y65aS56Y7Zcyy9aYYQ/zh-cn_image_0000002838526609.png) 
 
 | MIDDLE_BTN_SOUTH_WEST = 37  | 向西南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/MMO44VBCTN2pHUenRkzjgA/zh-cn_image_0000002810526706.png) 
 
 | MIDDLE_BTN_NORTH_SOUTH_WEST_EAST = 38  | 四向锥形移动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/bUoEvlvnTcWVBXWtoVsmLA/zh-cn_image_0000002838486639.png) 
 
 | HORIZONTAL_TEXT_CURSOR = 39  | 水平文本选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/ASFquIQ7TpGNJN45Ng6WHA/zh-cn_image_0000002810366712.png) 
 
 | CURSOR_CROSS = 40  | 十字光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/Au8iTnwESTGSshWJpAIOuw/zh-cn_image_0000002838526611.png) 
 
 | CURSOR_CIRCLE = 41  | 圆形光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/mvhuQMX6SPWJeZ0waUI67Q/zh-cn_image_0000002810526708.png) 
 
 | LOADING = 42  | 正在载入动画光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/Se6aM_9iS5yI1gPGR2JvzQ/zh-cn_image_0000002838486641.png) 
 
 | RUNNING = 43  | 后台运行中动画光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/j7sWc-61SxO9g1nrj_LQbA/zh-cn_image_0000002810366714.png) 
 
 | MIDDLE_BTN_EAST_WEST = 44  | 向东西滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/2cs2eEwsTCmQHoixgxLfKQ/zh-cn_image_0000002838526613.png) 
 
 | RUNNING_LEFT = 45  | 后台运行中动画光标（拓展1）  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/crp_kjjmQ2i3_yUsVHTm1A/zh-cn_image_0000002810526710.png) 
 
 | RUNNING_RIGHT = 46  | 后台运行中动画光标（拓展2）  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/tN-Yj9NmQ6-ADySulPyYWg/zh-cn_image_0000002838486643.png) 
 
 | AECH_DEVELOPER_DEFINED_ICON = 47  | 圆形自定义光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/QkQNQ8oLRNCBuWGTqJMnNg/zh-cn_image_0000002810366716.png) 
 
 | SCREENRECORDER_CURSOR = 48  | 录屏光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/yp9QcdTZTIyQYb8WJ8v0OQ/zh-cn_image_0000002838526615.png) 
 
 | LASER_CURSOR = 49  | 
悬浮光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/dk49uIV7SDOv01sXx1E-Ag/zh-cn_image_0000002810526712.png) 
 
 | LASER_CURSOR_DOT = 50  | 
点击光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/af222N1PTJWeXSPnOdCqzQ/zh-cn_image_0000002838486645.png) 
 
 | LASER_CURSOR_DOT_RED = 51  | 
激光笔光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/UiCGtwdqSlSlYXByelTarw/zh-cn_image_0000002810366718.png) 
 
 | DEVELOPER_DEFINED_ICON = -100  | 自定义光标，开发者可使用[OH_Input_SetCustomCursor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setcustomcursor)设置自定义光标，不支持使用[OH_Input_SetPointerStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setpointerstyle)直接设置。  | 自定义光标样式，通过接口设置。
