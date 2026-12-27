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
  
 | DEFAULT = 0  | 应用未设置时显示的光标样式。  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/EW2AJuzpQwinRjcC55kcDQ/zh-cn_image_0000002815580822.png) 
 
 | EAST = 1  | 向东箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/0Nm_1BdjQhi6OrypCxlMHw/zh-cn_image_0000002843860563.png) 
 
 | WEST = 2  | 向西箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/uFdgAN3hSe-yMZfE2WY7TQ/zh-cn_image_0000002843780583.png) 
 
 | SOUTH = 3  | 向南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/Rp2socoGSDyDAOzi4qJ43A/zh-cn_image_0000002815740794.png) 
 
 | NORTH = 4  | 向北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/48u7nWX4TKWB5elmA-WyrQ/zh-cn_image_0000002815580824.png) 
 
 | WEST_EAST = 5  | 向西东箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/fNuDmOiuSYim4Vo0r9bDeA/zh-cn_image_0000002843860565.png) 
 
 | NORTH_SOUTH = 6  | 向北南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/-kp_UzVhQ3O-HBHvBbPipw/zh-cn_image_0000002843780585.png) 
 
 | NORTH_EAST = 7  | 向东北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/xZCspm0wSqKhWuGeS9pEcA/zh-cn_image_0000002815740796.png) 
 
 | NORTH_WEST = 8  | 向西北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/Jt3Jlu0WR1C7s_qOrDymZw/zh-cn_image_0000002815580826.png) 
 
 | SOUTH_EAST = 9  | 向东南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/gwkg6kepSnGLvI5OOEB5dw/zh-cn_image_0000002843860567.png) 
 
 | SOUTH_WEST = 10  | 向西南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/bfKEOA9ZTBiC3-36ZXZJpg/zh-cn_image_0000002843780587.png) 
 
 | NORTH_EAST_SOUTH_WEST = 11  | 东北西南调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/Fv0EalSQTwiuVoHpOfAvdw/zh-cn_image_0000002815740798.png) 
 
 | NORTH_WEST_SOUTH_EAST = 12  | 西北东南调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/Iyjmi8iUT4qOAwjfak__sQ/zh-cn_image_0000002815580828.png) 
 
 | CROSS = 13  | 准确选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/EM46GXNmQgy3-IfpxOHNGw/zh-cn_image_0000002843860569.png) 
 
 | CURSOR_COPY = 14  | 复制  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/JhmFirxMRH6U2aYNTMCaRQ/zh-cn_image_0000002843780589.png) 
 
 | CURSOR_FORBID = 15  | 不可用  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/YKB5JYnyRQeug5nntAWYUw/zh-cn_image_0000002815740800.png) 
 
 | COLOR_SUCKER = 16  | 取色器  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/FpXLzFV5QRu3zk9k_PR4Bw/zh-cn_image_0000002815580830.png) 
 
 | HAND_GRABBING = 17  | 并拢的手  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/JGANQ-1OT82tUJtOGd0HuA/zh-cn_image_0000002843860571.png) 
 
 | HAND_OPEN = 18  | 张开的手  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/Lqwm6xClT0yNc6HIyZ4q7A/zh-cn_image_0000002843780591.png) 
 
 | HAND_POINTING = 19  | 手形指针  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/Dyn48KILTa-E37KPnp7K6Q/zh-cn_image_0000002815740802.png) 
 
 | HELP = 20  | 帮助选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/pqLwW_UYR_6QjSqCBci1Gg/zh-cn_image_0000002815580832.png) 
 
 | MOVE = 21  | 移动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/TseKccvlRAyG_A-F1YNBkw/zh-cn_image_0000002843860573.png) 
 
 | RESIZE_LEFT_RIGHT = 22  | 内部左右调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/4sCy3Uv3RkqgCfL45HRkfw/zh-cn_image_0000002843780593.png) 
 
 | RESIZE_UP_DOWN = 23  | 内部上下调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/0pJpJpJLRlGJT7Mcbj1SiA/zh-cn_image_0000002815740804.png) 
 
 | SCREENSHOT_CHOOSE = 24  | 截图十字准星  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/nzsbQ_udTjaO_0b9V31_4Q/zh-cn_image_0000002815580834.png) 
 
 | SCREENSHOT_CURSOR = 25  | 截图  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/nn8Dpxr7Rpqar0MeEN_-kA/zh-cn_image_0000002843860575.png) 
 
 | TEXT_CURSOR = 26  | 文本选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/beS5tMc9R52SDyIYxqtt2g/zh-cn_image_0000002843780595.png) 
 
 | ZOOM_IN = 27  | 放大  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/URY77Y6HTgWjIOpi_ZeRYQ/zh-cn_image_0000002815740806.png) 
 
 | ZOOM_OUT = 28  | 缩小  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/l-XrLy1RQAi2Gkp6LBo7ZQ/zh-cn_image_0000002815580836.png) 
 
 | MIDDLE_BTN_EAST = 29  | 向东滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/lkokWsbtQ3WJRkpEx9G8sw/zh-cn_image_0000002843860577.png) 
 
 | MIDDLE_BTN_WEST = 30  | 向西滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/8i4WTEkjRBGmUatWS6q4jw/zh-cn_image_0000002843780597.png) 
 
 | MIDDLE_BTN_SOUTH = 31  | 向南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/r-xYwQ1fQvy7ebsvt1oXOQ/zh-cn_image_0000002815740808.png) 
 
 | MIDDLE_BTN_NORTH = 32  | 向北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/d_ivRMJyQDWyivD5Ww8Wnw/zh-cn_image_0000002815580838.png) 
 
 | MIDDLE_BTN_NORTH_SOUTH = 33  | 向南北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/CDNJ8-dmTbCM43DzHMzzgg/zh-cn_image_0000002843860579.png) 
 
 | MIDDLE_BTN_NORTH_EAST = 34  | 向东北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/MFWVop-eRraA1nJf9gMDZA/zh-cn_image_0000002843780599.png) 
 
 | MIDDLE_BTN_NORTH_WEST = 35  | 向西北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/B7JD5KrRRZKMpyrTqcgz9A/zh-cn_image_0000002815740810.png) 
 
 | MIDDLE_BTN_SOUTH_EAST = 36  | 向东南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/NAmaPGTlTQWV3qRcj9KWyw/zh-cn_image_0000002815580840.png) 
 
 | MIDDLE_BTN_SOUTH_WEST = 37  | 向西南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/VCQs2LdjSQ2novODkwhRsw/zh-cn_image_0000002843860581.png) 
 
 | MIDDLE_BTN_NORTH_SOUTH_WEST_EAST = 38  | 四向锥形移动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/XIHLAh9QQsir_5WaRHRhAQ/zh-cn_image_0000002843780601.png) 
 
 | HORIZONTAL_TEXT_CURSOR = 39  | 水平文本选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/1uNyORNFSeaa8H0gQA6qEQ/zh-cn_image_0000002815740812.png) 
 
 | CURSOR_CROSS = 40  | 十字光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/pKz6_OeOQGC82Zm0EO-YyQ/zh-cn_image_0000002815580842.png) 
 
 | CURSOR_CIRCLE = 41  | 圆形光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/tRJNeRpRSEy6IQyDjnBvPw/zh-cn_image_0000002843860583.png) 
 
 | LOADING = 42  | 正在载入动画光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/g6daoikqSfGe2JWxjwRuhA/zh-cn_image_0000002843780603.png) 
 
 | RUNNING = 43  | 后台运行中动画光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/hc_8o-btQGK7ioUIZnpXdg/zh-cn_image_0000002815740814.png) 
 
 | MIDDLE_BTN_EAST_WEST = 44  | 向东西滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/dUcaU82TT6Oph1ByHrmVBw/zh-cn_image_0000002815580844.png) 
 
 | RUNNING_LEFT = 45  | 后台运行中动画光标（拓展1）  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/SMEfqKGJSxq0t8IFQcEHbg/zh-cn_image_0000002843860585.png) 
 
 | RUNNING_RIGHT = 46  | 后台运行中动画光标（拓展2）  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/OsvKRb1LSk2w-soagaRarg/zh-cn_image_0000002843780605.png) 
 
 | AECH_DEVELOPER_DEFINED_ICON = 47  | 圆形自定义光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/AkeZ2gvgRtCjQ7IA48Rq3A/zh-cn_image_0000002815740816.png) 
 
 | SCREENRECORDER_CURSOR = 48  | 录屏光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/FpY7rYPaS-qzx7jXtO14XQ/zh-cn_image_0000002815580846.png) 
 
 | LASER_CURSOR = 49  | 
悬浮光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/ZLIkHB4jSp6HwVyypibssg/zh-cn_image_0000002843860587.png) 
 
 | LASER_CURSOR_DOT = 50  | 
点击光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/RtuLRUjbRVyY-zjPqdkRrA/zh-cn_image_0000002843780607.png) 
 
 | LASER_CURSOR_DOT_RED = 51  | 
激光笔光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/ubRl93FJTtqQxzoIgveiAQ/zh-cn_image_0000002815740818.png) 
 
 | DEVELOPER_DEFINED_ICON = -100  | 自定义光标，开发者可使用[OH_Input_SetCustomCursor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setcustomcursor)设置自定义光标，不支持使用[OH_Input_SetPointerStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setpointerstyle)直接设置。  | 自定义光标样式，通过接口设置。
