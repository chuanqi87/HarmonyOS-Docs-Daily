[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-arkui-inspector)

[]()[]()  
# 布局分析
 

开发者可以使用ArkUI 界面检查器，在鸿蒙电脑DevEco Studio上查看应用在真机上的UI显示效果，并通过查看多次操作后的界面状态，快速分析定位UI界面存在的问题。
 
ArkUI 检查器支持的功能包括：
 

- [查看设备上应用的UI显示效果](#section754645394618)。

- 在组件树上选择组件，UI界面自动框选对应组件，属性列表显示当前组件的属性信息。

- 在UI界面点击选择组件，组件树对应组件变化为选中状态，属性列表显示当前组件的属性信息。

- [UI组件源码跳转](#section44774145517)，选中UI组件后点击源码跳转按钮即可跳转至源码位置。

- [查看当前页面上所有组件显示区域](#section141101548183310)。

- 在组件树上选择自定义组件，属性列表显示当前组件配置的[状态变量信息以及影响组件](#section1267731618213)。

 
[]()[]()
#### 使用场景

针对界面较复杂的应用：
 

- 通过组件树查看组件的父子关系，检查是否存在冗余组件。

- 针对应用在真机上运行出现UI界面显示异常，尤其经过多次界面复杂操作后产生的界面错误以及后台逻辑错误，进行问题分析定位。

 
 
[]()[]()
#### 使用约束


- 已连接设备并运行应用或启动调试。

- 仅支持全屏应用。

- 不支持应用市场上架的发布签名应用。

 
 
[]()[]()
#### 操作步骤


- 在DevEco Studio右侧边栏点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/OpfghKRDRaShdG0O4M1qiw/zh-cn_image_0000002798751180.png)图标展开ArkUI 界面检查器。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/116D4odGTludqWDOn4VjoQ/zh-cn_image_0000002827191109.png)
 

- 在设备应用列表选择要查看的设备和设备上的进程。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/RJqFXB2pQb-f4VM_OUwL3A/zh-cn_image_0000002827031147.png)
 

- ArkUI 界面检查器上方区域显示当前设备的UI界面，左下方区域为当前的组件树结构，右下方区域为选中组件的属性信息。
可以在左下方区域组件树上或在上方UI界面点击选择组件。当设备上UI发生变化时，可点击右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/23EPrX1vT8WlfWYNwt3u-A/zh-cn_image_0000002827191107.png)按钮同步设备上的UI效果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/BVhyU7fNRFOCmVfCRNNLJQ/zh-cn_image_0000002798591260.png)
 

- 点击右上角的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/OqZAc_5jQNifL6_xwY1ISQ/zh-cn_image_0000002798591268.png)按钮，可断开与设备的连接。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/2NloSvUSSbuHINzae7BkPQ/zh-cn_image_0000002827191111.png)
 

 
 
[]()[]()
#### 显示组件信息


- 点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/IJktKeZ6SN27oZY4DQXgqw/zh-cn_image_0000002798751178.png)，勾选显示统计数据，可显示组件树组件信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/4uL0tiYkRE6cX_D7clWrGA/zh-cn_image_0000002827031155.png)
 

- 点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/LgP0HFP8RsSVswTZWTWAfA/zh-cn_image_0000002798591266.png)，勾选显示隐藏组件，可显示隐藏的组件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/nMfDv4XtQfaQeFbu6CKbNg/zh-cn_image_0000002827031157.png)
 

 
 
[]()[]()
#### UI组件源码跳转


- 点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/GIn8Sl7tR6eTwLcGGDR95w/zh-cn_image_0000002827031153.png)按钮，在菜单中点击Application并选择相应模块，点击右侧编辑![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/AuLq_WZPQa6hGFQa3SuQFQ/zh-cn_image_0000002798591256.png)按钮打开配置界面。在通用中，勾选启用源码行跳转，重新运行工程。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/C28SuPfcTBCjHNv9mI50LQ/zh-cn_image_0000002798751186.png)
 

- 在ArkUI 检查器中，选中要进行源码跳转的UI组件。点击右下方的源码跳转，即可跳转到UI组件源码位置。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/T3pkQhzxQBqXgVJwFZ18Dg/zh-cn_image_0000002827031145.png)
 

 
 
[]()[]()
#### 显示布局边框

点击组件树上方的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/NFCPehOsRL2KLkzu9HlQAw/zh-cn_image_0000002827191105.png)按钮，可显示当前页面组件的布局信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/_XqXNoTESG-88E2cz4A9Dg/zh-cn_image_0000002798751182.png)
 
 
[]()[]()
#### 查看UI组件的状态变量

点击组件，可以查看组件的状态变量，以及状态变量影响的下一层组件
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/iJ1LnWbrQU6C9sBR9fZPzg/zh-cn_image_0000002798751184.png)
