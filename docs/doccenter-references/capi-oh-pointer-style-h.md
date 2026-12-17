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
  
 | DEFAULT = 0  | 应用未设置时显示的光标样式。  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/A_ubIrnJSYWuaDFufbCmYg/zh-cn_image_0000002805988230.png) 
 
 | EAST = 1  | 向东箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/4Ssz0LrzS1a0PuA9_H8ifQ/zh-cn_image_0000002834467925.png) 
 
 | WEST = 2  | 向西箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/WO0V5RasQxKyYEzl4uLVkQ/zh-cn_image_0000002806148168.png) 
 
 | SOUTH = 3  | 向南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/ydJYnVj0RaG9CEx7STYzgw/zh-cn_image_0000002834387925.png) 
 
 | NORTH = 4  | 向北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/aqsRk_24S7iVmSuXOI7t0A/zh-cn_image_0000002805988232.png) 
 
 | WEST_EAST = 5  | 向西东箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/FPa7-I7xRwWFc7SrMcuRlQ/zh-cn_image_0000002834467927.png) 
 
 | NORTH_SOUTH = 6  | 向北南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/I4svIbOIS767mkQ59fTa1Q/zh-cn_image_0000002806148170.png) 
 
 | NORTH_EAST = 7  | 向东北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/IIMaZ2FETmiSdI42eCs-hA/zh-cn_image_0000002834387927.png) 
 
 | NORTH_WEST = 8  | 向西北箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/RjLQuVusQROVmSN59j05jw/zh-cn_image_0000002805988234.png) 
 
 | SOUTH_EAST = 9  | 向东南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/exqoX26ZQaO24b5oUee5Vg/zh-cn_image_0000002834467929.png) 
 
 | SOUTH_WEST = 10  | 向西南箭头  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/Q9jRLrH4T-uikobL9zreCg/zh-cn_image_0000002806148172.png) 
 
 | NORTH_EAST_SOUTH_WEST = 11  | 东北西南调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/JFNyd9fTRKa0Cw1usteHYQ/zh-cn_image_0000002834387929.png) 
 
 | NORTH_WEST_SOUTH_EAST = 12  | 西北东南调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/G2C-J3PVQL-oXSKYiTHewQ/zh-cn_image_0000002805988236.png) 
 
 | CROSS = 13  | 准确选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/ghRBnyh3SuuXUDkjuyw_8A/zh-cn_image_0000002834467931.png) 
 
 | CURSOR_COPY = 14  | 复制  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/AQH1QIYnSqeeHuBYTzuHVg/zh-cn_image_0000002806148174.png) 
 
 | CURSOR_FORBID = 15  | 不可用  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/MTqNL7soSLa_nnliVG3IIg/zh-cn_image_0000002834387931.png) 
 
 | COLOR_SUCKER = 16  | 取色器  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/fdL4eTuuSs-juOTjoRUGEA/zh-cn_image_0000002805988238.png) 
 
 | HAND_GRABBING = 17  | 并拢的手  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/m8ezw5faSISNlRcCmQHE7w/zh-cn_image_0000002834467933.png) 
 
 | HAND_OPEN = 18  | 张开的手  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/8nSLmP62R5OjSsPbCecGQg/zh-cn_image_0000002806148176.png) 
 
 | HAND_POINTING = 19  | 手形指针  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/kUh49yxjRTeUr8BjttjnFQ/zh-cn_image_0000002834387933.png) 
 
 | HELP = 20  | 帮助选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/88EEG14DQj6-DkRHt_SQ2Q/zh-cn_image_0000002805988240.png) 
 
 | MOVE = 21  | 移动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/p5UJZ6sNTt6T2jDpBqW3cw/zh-cn_image_0000002834467935.png) 
 
 | RESIZE_LEFT_RIGHT = 22  | 内部左右调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/nypXyNDOTyC9f6xbj05HCA/zh-cn_image_0000002806148178.png) 
 
 | RESIZE_UP_DOWN = 23  | 内部上下调整  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/deaEmA7cTLCdVUf2UjTMMA/zh-cn_image_0000002834387935.png) 
 
 | SCREENSHOT_CHOOSE = 24  | 截图十字准星  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/SSU9txeuSYKV7ObgbSG1sg/zh-cn_image_0000002805988242.png) 
 
 | SCREENSHOT_CURSOR = 25  | 截图  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/Z6ynI7m-TH63BJA0XmAWHg/zh-cn_image_0000002834467937.png) 
 
 | TEXT_CURSOR = 26  | 文本选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/_KEPfqLsRM25_4DDRK6CpA/zh-cn_image_0000002806148180.png) 
 
 | ZOOM_IN = 27  | 放大  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/H7uV_NIRRomGVj73aHNwyA/zh-cn_image_0000002834387939.png) 
 
 | ZOOM_OUT = 28  | 缩小  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/a-5kbbjKRhaYleTs58ZWPQ/zh-cn_image_0000002805988246.png) 
 
 | MIDDLE_BTN_EAST = 29  | 向东滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/WoyMuUMLQXiCply7LNqF7A/zh-cn_image_0000002834467939.png) 
 
 | MIDDLE_BTN_WEST = 30  | 向西滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/XfB4t5lNQJ-xlQDxguE_Qg/zh-cn_image_0000002806148182.png) 
 
 | MIDDLE_BTN_SOUTH = 31  | 向南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/cy1USIVcTn6P3xrZDMGrEg/zh-cn_image_0000002834387941.png) 
 
 | MIDDLE_BTN_NORTH = 32  | 向北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/iaV3JJOlSDe6ehYoYsH2ag/zh-cn_image_0000002805988248.png) 
 
 | MIDDLE_BTN_NORTH_SOUTH = 33  | 向南北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/ExeRsv2ERIuCXdUUcbDgAw/zh-cn_image_0000002834467941.png) 
 
 | MIDDLE_BTN_NORTH_EAST = 34  | 向东北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/a7yQM9BMTo2LYKY61VIT1A/zh-cn_image_0000002806148186.png) 
 
 | MIDDLE_BTN_NORTH_WEST = 35  | 向西北滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/3l7HFy-_SgSmjNCnwoj3Vg/zh-cn_image_0000002834387943.png) 
 
 | MIDDLE_BTN_SOUTH_EAST = 36  | 向东南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/4xK0xGJnRaeRMQW2tMsnDQ/zh-cn_image_0000002805988250.png) 
 
 | MIDDLE_BTN_SOUTH_WEST = 37  | 向西南滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/21JidLg8R3e0YV2txxHIyA/zh-cn_image_0000002834467943.png) 
 
 | MIDDLE_BTN_NORTH_SOUTH_WEST_EAST = 38  | 四向锥形移动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/MG793v5nSRmJGjNdZ9FCBw/zh-cn_image_0000002806148188.png) 
 
 | HORIZONTAL_TEXT_CURSOR = 39  | 水平文本选择  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/ucdRCpEMQqSOvwtzxQUo6Q/zh-cn_image_0000002834387945.png) 
 
 | CURSOR_CROSS = 40  | 十字光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/I5Bt-83ZTU2l8pD0yJnxvw/zh-cn_image_0000002805988252.png) 
 
 | CURSOR_CIRCLE = 41  | 圆形光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/J2yu920ISGaWjOZESs-gXQ/zh-cn_image_0000002834467945.png) 
 
 | LOADING = 42  | 正在载入动画光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/vUgtVqCNQMmOtF3xJSWyPA/zh-cn_image_0000002806148190.png) 
 
 | RUNNING = 43  | 后台运行中动画光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/5BoCGoZBSHGvLGA5wOVZTg/zh-cn_image_0000002834387947.png) 
 
 | MIDDLE_BTN_EAST_WEST = 44  | 向东西滚动  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/50wrIi_7QICpDYOzk3mWvg/zh-cn_image_0000002805988254.png) 
 
 | RUNNING_LEFT = 45  | 后台运行中动画光标（拓展1）  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/zz5ZFF94QFOQyVvuedshcA/zh-cn_image_0000002834467947.png) 
 
 | RUNNING_RIGHT = 46  | 后台运行中动画光标（拓展2）  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/pDQLXTrlS1WlF0IlJ7Y5qw/zh-cn_image_0000002806148192.png) 
 
 | AECH_DEVELOPER_DEFINED_ICON = 47  | 圆形自定义光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/VkwOmibWQUe94WieXr9fPA/zh-cn_image_0000002834387949.png) 
 
 | SCREENRECORDER_CURSOR = 48  | 录屏光标  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/oHBTflW5QPyOi0XOd4uAbQ/zh-cn_image_0000002805988256.png) 
 
 | LASER_CURSOR = 49  | 
悬浮光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/5NEa6JjoQmKoRvrzkomNkA/zh-cn_image_0000002834467949.png) 
 
 | LASER_CURSOR_DOT = 50  | 
点击光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/OnAXuDrAT-Wwaknp74xaoQ/zh-cn_image_0000002806148194.png) 
 
 | LASER_CURSOR_DOT_RED = 51  | 
激光笔光标。手写笔进入空鼠模式时使用该光标，无法直接设置。
 
空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/5trKAbvtQmSN4aMvKkBBEw/zh-cn_image_0000002834387951.png) 
 
 | DEVELOPER_DEFINED_ICON = -100  | 自定义光标，开发者可使用[OH_Input_SetCustomCursor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setcustomcursor)设置自定义光标，不支持使用[OH_Input_SetPointerStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setpointerstyle)直接设置。  | 自定义光标样式，通过接口设置。
