[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-inspector)

[]()[]()  
# 布局分析
 

开发者可以使用ArkUI Inspector，在DevEco Studio上查看应用在真机上的UI显示效果，并通过查看多次操作后的界面状态，快速分析定位UI界面存在的问题。
 

 
ArkUI Inspector支持的功能包括：
 

- [查看设备上应用的UI显示效果](#section1645813371383)。

- [导出及导入应用UI界面快照](#section0442629153111)，脱离设备查看UI显示效果。

- 在组件树上选择组件，UI界面自动框选对应组件，属性列表显示当前组件的属性信息。

- 在UI界面点击选择组件，组件树对应组件变化为选中状态，属性列表显示当前组件的属性信息。

- [UI组件源码跳转](#section1226015494335)，选中UI组件后点击源码跳转按钮即可跳转至源码位置。

- [查看当前页面上所有组件显示区域](#section1137025915336)。

- 在组件树上选择自定义组件，属性列表显示当前组件配置的[状态变量信息以及影响组件](#section19923158103412)。

- [查看窗口交互事件](#section516993011576)，包括触屏、鼠标、按键、滚轮、窗口焦点变化事件。

- 按照组件粒度[3D展开应用](#section138812162416)，方便查看组件之间的嵌套、遮挡关系。

 
[]()[]()
#### 使用场景

针对界面较复杂的应用：
 

- 通过组件树查看组件的父子关系，检查是否存在冗余组件。

- 针对应用在真机或模拟器上运行出现UI界面显示异常，尤其经过多次界面复杂操作后产生的界面错误以及后台逻辑错误，进行问题分析定位。

 
 
[]()[]()
#### 使用约束


- 已通过USB或WLAN连接设备。

- 仅支持Stage工程。

- 仅支持运行在前台的应用。

- 仅支持全屏应用。

- 不支持应用市场上架的发布签名应用。

 
 
[]()[]()
#### 操作步骤


- 在菜单栏点击View > Tool Windows > ArkUI Inspector，或者在DevEco Studio下方点击ArkUI Inspector，打开ArkUI Inspector。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/L-9T5guAS7ikS5ME06CWrQ/zh-cn_image_0000002808886255.png)
 



- 点击RUN![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/RSKsh8PkTay46szm19NLNw/zh-cn_image_0000002808766167.png)或者DEBUG![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/i-bxXDWUTQKxH6aG2UiC4g/zh-cn_image_0000002779566542.png)按钮，将应用推送安装到设备上，在设备的应用列表中选择当前显示在前台的UI进程。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/5M4cw36pTNiC205NyBqGAg/zh-cn_image_0000002779566596.png)
 



- ArkUI Inspector左侧为当前的组件树结构，中间栏显示当前设备的UI界面，右侧在选中组件的情况下为当前组件的属性信息。可以在左侧组件树上或在中间UI界面点击选择组件。当设备上UI发生变化时，可点击中间栏右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/QXYNuc2kR1K5ZCo2f-5Hpw/zh-cn_image_0000002779406624.png)按钮同步设备上的UI效果。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/dwTaVdvgT4eXLAqELrAf1A/zh-cn_image_0000002779566608.png)
 



- 在设备框，点击设备列表的最后一项Stop inspector，可断开与设备的连接。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/NhlhXoJkT4SmzE8cy6N6Hg/zh-cn_image_0000002779406582.png)
 



 
 
[]()[]()
#### 显示组件信息


- 点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/JLXG_aVdRcqBIaxga46nTQ/zh-cn_image_0000002779566624.png)，勾选Show Tree Statistics，可显示组件树组件信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/c93R5A5rR_CjFpKh5RARBg/zh-cn_image_0000002808766153.png)
 

- 点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/3lYv--HjT5ipOKZIkaXYyw/zh-cn_image_0000002779406602.png)，勾选Show Hidden Components，可显示隐藏的组件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/_9UnwYI5QG6nqi7mpkxQHw/zh-cn_image_0000002808886211.png)
 

- 点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/hzM8_KCZQoSp1Kl6WNdAmA/zh-cn_image_0000002808886225.png)，勾选Show Custom Components，可过滤自定义组件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/vZeHVYTQSyqLdF85T3JrAg/zh-cn_image_0000002808886269.png)
 

- 点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/y5c9zY2JTeCtNIdoxoHEMg/zh-cn_image_0000002808886213.png)，勾选Show System Components，可过滤系统组件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/TtevSBjWSmi2ubYOFCWCcg/zh-cn_image_0000002779566564.png)
 

 
 
[]()[]()
#### 导入/导出UI界面快照

ArkUI Inspector支持导出及导入应用UI界面快照，脱离设备查看应用UI界面显示效果。

- 在中间栏点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/5I4b4emNTueGwYuaOq8DYw/zh-cn_image_0000002779406634.png)可以导入本地的应用UI界面快照。导入成功后将在DevEco Studio中打开该快照。

- 在中间栏点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/-fybeiEkSYG_LzDc8xo1Cg/zh-cn_image_0000002808886281.png)可以将应用UI界面快照导出到本地。导出成功后将默认在DevEco Studio中打开该快照。

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/Mdyx97BRTZ2CrGpSnAWHKA/zh-cn_image_0000002779566558.png)
 
 
[]()[]()
#### UI组件源码跳转


- 单击Run > Edit Configurations，勾选“Enable DebugLine”，点击OK保存后，重新运行工程，表示开启源码跳转功能。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/1j8ymEfXSSSjVWwz16mx5A/zh-cn_image_0000002808886275.png)
 

- 在ArkUI Inspector中，选中要进行源码跳转的UI组件，点击右侧的源码跳转，即可跳转到UI组件源码位置。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/H2mOfKX3R7G1aAQMoyWmEw/zh-cn_image_0000002779566574.png)
 

 
 
[]()[]()
#### 显示布局边框

在UI显示设置上，勾选“Show Component Border”，可显示当前页面所有组件的布局信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/SsR6gtcIQAesGd0q7F_W5Q/zh-cn_image_0000002808766141.png)
 
 
[]()[]()
#### 查看UI组件的状态变量

点击自定义组件，可以查看自定义组件的状态变量，以及状态变量影响的下一层组件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/_Uwx-GlAR8-BqdKJm0zRxg/zh-cn_image_0000002808766195.png)
 
 
[]()[]()
#### 查看窗口交互事件

从DevEco Studio 6.1.0 Beta1版本开始，支持查看[窗口交互事件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-interaction-capability-overview)，包括触屏、鼠标、按键、滚轮、窗口焦点变化事件，帮助开发者定位窗口发生失焦、获焦、重绘等问题。
 
选择WindowEvents页签，点击Start按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/hWZ_0YyZQAGHwC_W66ylUw/zh-cn_image_0000002779406598.png)，开始上报事件消息，包括事件时间戳、窗口ID、事件类型、坐标等，支持按事件类型过滤。点击Stop按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/KQ4BW1ObQJem1wz6Oc3QWQ/zh-cn_image_0000002808886247.png)，即可停止上报事件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/dKd7PXLJT8uBK_xoTSuUjg/zh-cn_image_0000002808766197.png)
 
 
[]()[]()
#### 3D展开应用

ArkUI Inspector支持将应用按照组件粒度进行3D展开，即UI界面能够在Z轴展开，方便查看组件之间的嵌套、遮挡关系。
 
该功能从DevEco Studio 6.0.0 Beta1版本开始支持，同时设备系统版本需要升级到API 20。
 
 
[]()[]()
#### [h2]使用场景


- 点击图层可以精准选中和查看被遮挡的组件，可用于定位组件是否被遮挡等问题。

- 3D视图展示的图层均是组件树上参与渲染的组件，可帮助开发者判断组件是否需要进行渲染，例如过长的列表、不可见区域是否需要渲染，帮助开发者优化渲染性能。

- 对于页面复杂、小组件较多的场景，在组件树或者2D视图中难以选中，通过3D视图增加图层之间的距离，能够有效地突出小组件，使其更易于选中。

 
 
[]()[]()
#### [h2]进入3D视图

点击3D View按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/4teIUGWbSqingfD0-0WJfw/zh-cn_image_0000002779406592.png)，进入3D视图。首次进入3D视图会加载3D数据，请等待数据加载完成。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/2lNfMKcDTnOxXQnC2miENA/zh-cn_image_0000002808766191.png)
 
 
[]()[]()
#### [h2]基础操作


- 旋转视图：按住鼠标左键移动。

- 平移视图：按住鼠标右键移动。

- 放大/缩小视图：滚动鼠标滚轮。

 
 
[]()[]()
#### [h2]隐藏前方图层

选中图层后，图层会显示蓝色边框，点击Hide Views in Front按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/6dVj3ImIQqeJNHid3b8HIA/zh-cn_image_0000002779406566.png)，能够隐藏当前选中图层前方（朝向用户）的所有图层，避免不必要图层的干扰。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/GpLEs38oQ9WNM2sPSV6hhA/zh-cn_image_0000002779406588.png)
 
 
[]()[]()
#### [h2]隐藏后方图层

和隐藏前方图层类似，选中图层后，点击Hide Views Behind按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/-hZrieOBTqeh6Hc1dpa7mg/zh-cn_image_0000002779406576.png)，能够隐藏当前选中图层后方的所有图层。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/igiuyrU-TX6kpKIXplcK7g/zh-cn_image_0000002808766133.png)
 
 
[]()[]()
#### [h2]恢复隐藏图层

点击Restore Hidden Views按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/cKBlIhnLQ-GP4GXVdMBgDg/zh-cn_image_0000002779566602.png)，能够恢复所有隐藏的前方图层和后方图层。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/9nYtT4s8Slygtf6sC0mjTA/zh-cn_image_0000002779566566.png)
 
 
[]()[]()
#### [h2]切换图层排列顺序

图层有两种排列顺序，id顺序和层级顺序。
 

- id顺序：默认顺序，即渲染的顺序，也是组件真实显示的顺序，图层的遮挡关系和实际应用一致，每个图层显示在一个Z轴平面上，但如果图层数量较多，会导致Z轴过长，操作不方便。

- 层级顺序：组件树上同一层级的组件，在3D视图中会显示在相同Z轴平面上，能够有效减少3D视图下Z轴长度。

 
切换方式：点击Switch to Layer Order/Switch to Id Order按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/awJ7iG87QGCggfbGZkIxqw/zh-cn_image_0000002808886251.png)，可以将图层的排列顺序分别切换至层级顺序/id顺序。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/Pvdo438WQnKbt4lxuWD8Dw/zh-cn_image_0000002808886219.png)
 
 
[]()[]()
#### [h2]调节图层间距

鼠标悬浮在Adjust the Gap of Layers按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/PlyZaw6-RU2ymwE2L8iqNw/zh-cn_image_0000002808766129.png)上，出现一个拖动条，拖动后可调节图层间的距离，范围是0~100px。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/lE0e_KYoRIa5vonqEe0JFA/zh-cn_image_0000002808886277.png)
 
 
[]()[]()
#### [h2]显示/隐藏图层边框

DevEco Studio默认给图层加了边框，此边框并非应用自身边框，便于查看透明图层。点击Hide Border按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/xoMdhBOpQjGtj3i8QzIm5A/zh-cn_image_0000002808886285.png)或Show Border![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/UXX4DQqdSl6553DPZ4vAtQ/zh-cn_image_0000002779566614.png)可以隐藏或显示图层边框。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/g3EP4EoYQQyt1d6Rf-wYcA/zh-cn_image_0000002779406590.png)
 
 
[]()[]()
#### [h2]放大/缩小视图

点击Zoom In按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/-ZraStfkS8q0er0FJLhWQA/zh-cn_image_0000002779566546.png)或Zoom Out按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/SbwPjkbsRumR8kArddHvig/zh-cn_image_0000002779406600.png)，能够放大或缩小3D视图。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/4mZEK0_CQAmaAGiGqqqtTw/zh-cn_image_0000002779566548.png)
 
 
[]()[]()
#### [h2]自适应窗口

点击Zoom to Fit Screen按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/V_T-Bq7GTP-W268snQfMcQ/zh-cn_image_0000002779406626.png)，能够自动根据窗口大小，调整3D图层的缩放比例，并使3D视图回到区域中间。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/dNEgYiZLQm2j2cvZdNA7kQ/zh-cn_image_0000002808886261.png)
 
 
[]()[]()
#### [h2]切换正面/侧面视图

DevEco Studio默认展示侧面视图，经过复杂的旋转后，可点击Switch to Front View按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/ZpzjimLoT5mrk_khpuUDzw/zh-cn_image_0000002779406570.png)或Switch to Side View按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/jKvynWrBS7esmWLlwDRtjw/zh-cn_image_0000002808766201.png)，将3D视图自动调整到预设的正面或侧面视角。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/8G1NQaboTrW5Ara371O7jg/zh-cn_image_0000002779406616.png)
 
 
[]()[]()
#### [h2]返回2D视图

点击2D View按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/BCS88GvUQLakoIN3_IQC0A/zh-cn_image_0000002808766171.png)，可切换至2D视图。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/MqNIKFrmQm2qtujP84HGjw/zh-cn_image_0000002808766177.png)
